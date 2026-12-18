"""Incremental indexer: discovery -> chunking -> embedding -> upsert.

One implementation for all engines. What differs per engine is only the profile:
chunk_file, corpus roots/extensions, chunk class. Features that used to exist on one
stack only are now universal:

* clipping/retry of oversized embedding inputs (via the shared Embedder);
* a breaker after EMBED_FAIL_LIMIT consecutive embedding failures so a dead server
  costs a moment instead of a connect attempt per batch (chunks still land text-only);
* `repair_vectors()` to fill vectors for chunks stored during an outage;
* pruning of files that disappeared from a corpus root (guarded on scanned>0).
"""
from __future__ import annotations

import hashlib
import sys
import time
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

from .profile import RagProfile

# Consecutive embedding failures before the run stops probing. A dead server costs a full
# connect attempt per batch (seconds, not milliseconds), and a full corpus is ~1000
# batches - retrying it every time turns a one-line "server is down" into an hour of
# waiting. The chunks still land, text-only; `--vectors` fills them in later.
EMBED_FAIL_LIMIT = 3


@dataclass
class IndexReport:
    source: str = ""
    scanned: int = 0
    changed: int = 0
    skipped: int = 0
    chunks: int = 0
    vectors: int = 0
    errors: int = 0
    embed_errors: int = 0
    pruned: int = 0
    seconds: float = 0.0
    sources: dict = field(default_factory=dict)

    def line(self) -> str:
        base = (f"{self.source:16s} scanned={self.scanned} changed={self.changed} "
                f"skipped={self.skipped} chunks={self.chunks} vectors={self.vectors} "
                f"time={self.seconds:.1f}s")
        if self.pruned:
            base += f" pruned={self.pruned}"
        if self.errors or self.embed_errors:
            base += f" errors={self.errors} embed_errors={self.embed_errors}"
        return base


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def iter_files(root: Path, exts, skip_dirs=(), max_bytes: int | None = None):
    """Yield indexable files under `root`.

    The skip-list is matched against the path *relative to root*. Matching against the
    absolute path (the original bug) meant any ancestor directory named `build`, `data`,
    `dist` ... silently disabled the whole corpus with no warning.
    """
    root = Path(root)
    if not root.exists():
        return
    try:
        root_res = root.resolve()
    except OSError:
        return
    for p in root.rglob("*"):
        if not p.is_file() or p.suffix.lower() not in exts:
            continue
        try:
            rel_parts = p.resolve().relative_to(root_res).parts
        except (OSError, ValueError):
            continue
        if skip_dirs and any(part in skip_dirs for part in rel_parts[:-1]):
            continue
        if max_bytes is not None:
            try:
                if p.stat().st_size > max_bytes:
                    continue
            except OSError:
                continue
        yield p


class Indexer:
    def __init__(self, store=None, embedder=None, verbose: bool = True,
                 profile: RagProfile | None = None):
        if profile is None:
            raise ValueError("Indexer needs a RagProfile")
        self.profile = profile
        self.config = profile.config
        self.store = store if store is not None else profile.make_store()
        self.embedder = embedder if embedder is not None else profile.make_embedder()
        self.verbose = verbose
        self._embed_fail_streak = 0
        self._embed_skip = False

    def _log(self, msg):
        if self.verbose:
            print(msg, file=sys.stderr, flush=True)

    # -- one file ----------------------------------------------------------
    def index_file(self, path: Path, rel_path: str, source: str, state: dict, force: bool = False):
        try:
            st = path.stat()
        except OSError:
            return [], False
        prev = state.get(rel_path)
        if prev and not force and abs(prev[0] - st.st_mtime) < 1e-6 and prev[1] == st.st_size:
            return [], False
        sha = sha256_file(path)
        if prev and prev[2] == sha and not force:
            self.store.record_file(rel_path, source, st.st_mtime, st.st_size, sha)
            return [], False
        return self.profile.chunk_file(path, rel_path, source), True

    # -- batch flush -------------------------------------------------------
    def _flush(self, batch: list, texts: list[str], rep: IndexReport) -> None:
        """Embed and store one batch. On embedding failure store text-only.

        Losing the vectors degrades recall for that batch but keeps the corpus intact -
        far better than aborting the run because the embedding server blinked. After
        EMBED_FAIL_LIMIT consecutive failures the run stops probing and stores the rest
        text-only, so a dead server costs a moment instead of a batch-by-batch wait.
        """
        vec = None
        if not self._embed_skip:
            try:
                vec = np.asarray(self.embedder.embed_many(texts), dtype=np.float32)
                if vec.shape[0] != len(batch):
                    raise ValueError(f"embedding count mismatch: {vec.shape[0]} != {len(batch)}")
            except Exception as e:  # noqa: BLE001
                self._embed_fail_streak += 1
                if self._embed_fail_streak >= EMBED_FAIL_LIMIT:
                    self._embed_skip = True
                    self._log(f"  ! embedding server unavailable ({type(e).__name__}: {e}) - "
                              f"storing the rest without vectors; run "
                              f"`gs {self.profile.name}-index --vectors` once it is up")
                else:
                    self._log(f"  ! embeddings unavailable ({type(e).__name__}: {e}); "
                              f"storing {len(batch)} chunks without vectors")
                vec = None
                rep.embed_errors += 1
            else:
                self._embed_fail_streak = 0
        else:
            rep.embed_errors += 1
        stored = self.store.upsert(batch, vec)
        rep.chunks += stored
        if vec is not None:
            rep.vectors += stored

    # -- one corpus --------------------------------------------------------
    def index_source(self, root, source: str, force: bool = False) -> IndexReport:
        rep = IndexReport(source=source)
        exts = self.profile.exts_by_source.get(source, set(self.profile.default_exts))
        state = self.store.file_state()
        t0 = time.time()
        batch: list = []
        texts: list[str] = []
        seen: set[str] = set()

        skip_dirs = self.config.PROJECT_SKIP_DIRS if source == "project" else ()
        max_bytes = getattr(self.config, "MAX_INDEX_FILE_BYTES", None)
        for path in iter_files(root, exts, skip_dirs, max_bytes):
            rep.scanned += 1
            try:
                rel = path.relative_to(root).as_posix()
            except ValueError:
                continue
            # Recorded before anything can fail: a file that exists but raised while being
            # parsed must NOT be pruned afterwards, or one bad parse deletes good rows.
            seen.add(rel)
            try:
                chunks, changed = self.index_file(path, rel, source, state, force)
            except Exception as e:  # noqa: BLE001 - one bad file must not kill the run
                rep.errors += 1
                self._log(f"  ! {rel}: {type(e).__name__}: {e}")
                continue
            if not changed:
                rep.skipped += 1
                continue

            rep.changed += 1
            # Drop the previous revision of this path. Chunk ids embed a content hash, so
            # without this the old rows survive forever and the model keeps seeing stale code.
            self.store.delete_paths([rel])

            batch.extend(chunks)
            texts.extend(c.text for c in chunks)
            rep.sources[source] = rep.sources.get(source, 0) + len(chunks)
            if len(batch) >= 256:
                self._flush(batch, texts, rep)
                batch, texts = [], []
            try:
                st = path.stat()
                self.store.record_file(rel, source, st.st_mtime, st.st_size, sha256_file(path))
            except OSError:
                pass

        if batch:
            self._flush(batch, texts, rep)

        # Prune files that left the corpus. `delete_paths` above only replaces a stale
        # revision of a file that still exists; without this sweep, deleting pages from
        # knowledge/ leaves their chunks answering queries forever. Guarded on
        # `rep.scanned`: an empty root (missing corpus, wrong path) must not wipe the source.
        if self.profile.prune_removed and rep.scanned:
            gone = sorted(self.store.source_paths(source) - seen)
            if gone:
                removed = self.store.delete_paths(gone)
                rep.pruned = len(gone)
                self._log(f"  - pruned {len(gone)} file(s) no longer in {source} ({removed} chunks)")
        # Remember WHICH project the `project` source belongs to. Every engine DB keeps
        # its own project chunks, and `data/active_project.txt` can point at another
        # project (or another engine) at any time - without this stamp a stale project
        # corpus is indistinguishable from the active one. Written only when it changes:
        # an unconditional write would bump the DB mtime on every sync and force the
        # long-lived MCP server to reload its vector matrix for nothing.
        if source == "project" and rep.scanned:
            root_s = str(Path(root).resolve())
            if self.store.meta_get("project_root") != root_s:
                self.store.meta_set("project_root", root_s)
            if self.store.meta_get("project_engine") != self.profile.name:
                self.store.meta_set("project_engine", self.profile.name)
        rep.seconds = time.time() - t0
        return rep

    # -- vectors only ------------------------------------------------------
    def repair_vectors(self, batch_size: int = 128) -> IndexReport:
        """Embed chunks that have no vector, without re-chunking anything.

        Needed because a normal re-index cannot fix them: `index_file` skips a file whose
        mtime+sha are unchanged, so chunks stored during an embedding outage would keep
        `vec IS NULL` forever and be invisible to `dense_search`. This walks just those
        rows, so it costs a fraction of a full `--force` rebuild.
        """
        rep = IndexReport(source="vectors")
        pending = self.store.chunks_without_vectors()
        rep.scanned = len(pending)
        if not pending:
            return rep
        self._log(f"[index] {len(pending)} chunks without vectors; embedding ...")
        t0 = time.time()
        for i in range(0, len(pending), batch_size):
            part = pending[i:i + batch_size]
            ids = [cid for cid, _ in part]
            texts = [txt for _, txt in part]
            try:
                vec = np.asarray(self.embedder.embed_many(texts), dtype=np.float32)
                if vec.shape[0] != len(ids):
                    raise ValueError(f"embedding count mismatch: {vec.shape[0]} != {len(ids)}")
            except Exception as e:  # noqa: BLE001
                rep.embed_errors += 1
                self._log(f"  ! embeddings unavailable ({type(e).__name__}: {e}); stopping")
                break
            rep.chunks += self.store.set_vectors(ids, vec)
            rep.vectors += len(ids)
            if rep.chunks % 2048 == 0:
                self._log(f"  ... {rep.chunks}/{len(pending)}")
        rep.seconds = time.time() - t0
        return rep

    # -- everything --------------------------------------------------------
    def run(self, project_root: Path | None = None, force: bool = False, only=None) -> list[IndexReport]:
        reports = []
        if project_root:
            reports.append(self.index_source(project_root, "project", force))
        for source, root in self.profile.source_dirs.items():
            if only and source not in only:
                continue
            reports.append(self.index_source(root, source, force))
        return reports

"""Keep the active project's code in the RAG index - automatically, per engine.

The RAG corpus of every engine (threejs / godot / roblox) is a pair:

* the pinned engine documentation - built once, lives in the engine's SQLite DB;
* `source="project"` - the code of the project you are working on right now.

Only the first half was ever automatic. The project half required a manual
`index.cmd --project ...` (or the engine equivalent), and nothing told the agent when
it was missing: `*_rag_search` simply never returned the project's own files. The
pointer `data/active_project.txt` already names the project, and every engine DB has a
`meta` table, so the only missing piece was the glue:

* `active_project()` - resolve the pointer to `(path, engine)` using `project_layout`;
* `ensure_project_indexed(profile)` - if the active project belongs to THIS engine,
  incrementally index it (mtime+sha: an unchanged project costs one directory walk),
  repair vectors left over from an embedding outage, and record `project_root` in the
  engine DB's `meta` so a different project's chunks are never mistaken for this one;
* `sync_project()` - the actual index_source("project") call, shared by all three stacks.

The MCP servers call `ensure_project_indexed` at startup and (throttled) before every
search, so a project switch or a file edit is picked up without restarting anything.
The launchers call it once before pi starts, so the first search already has the code.
"""
from __future__ import annotations

import importlib
import sys
import time
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[1]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

from project_layout import (  # noqa: E402
    engine_of_dir,
    nearest_engine,
    normalise_engine,
    repo_rel,
)

#: Module-level so tests can redirect the pointer without touching the real one.
POINTER = REPO / "data" / "active_project.txt"

#: profile.name -> (project_root, monotonic_ts, result) - throttle for the MCP loop.
_LAST_SYNC: dict[str, tuple[str, float, dict]] = {}


def reset_state() -> None:
    _LAST_SYNC.clear()


def load_profile(engine: str):
    """Import and return the `RagProfile` of one engine (threejs/godot/roblox)."""
    eng = normalise_engine(engine)
    base = Path(REPO)
    dirs = {
        "threejs": (base, "threejs.rag"),
        "godot": (base / "godot", "gdmaster.rag"),
        "roblox": (base / "roblox", "rbxmaster.rag"),
    }
    path, pkg = dirs[eng]
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))
    return importlib.import_module(pkg + ".profile").PROFILE


def active_project(pointer: Path | str | None = None) -> dict | None:
    """Resolve `data/active_project.txt` -> `{path, rel, engine, exists, raw}`.

    A pointer is a hint, not a fact: a vanished directory is reported as
    `exists=False`, never silently resolved into a path that is not on disk. `None`
    means there is no pointer at all (a session without a project).
    """
    pfile = Path(pointer) if pointer is not None else Path(POINTER)
    try:
        raw = pfile.read_text(encoding="utf-8", errors="replace").strip()
    except OSError:
        raw = ""
    if not raw:
        return None
    root = Path(REPO)
    p = Path(raw).expanduser()
    if not p.is_absolute():
        p = root / p
    try:
        p = p.resolve()
    except OSError:
        pass
    if not p.is_dir():
        return {"path": str(p), "rel": raw, "engine": None, "exists": False,
                "raw": raw, "engine_marker": None}

    marker, engine = nearest_engine(p, root)
    if engine is None:
        # A project outside the repository (explicit absolute path) still has its own
        # marker; nearest_engine deliberately refuses to walk outside the repo.
        own = engine_of_dir(p)
        if own:
            marker, engine = p, own
    eng = normalise_engine(engine) if engine else "threejs"
    return {
        "path": str(p),
        "rel": repo_rel(p),
        "engine": eng,
        "exists": True,
        "raw": raw,
        "engine_marker": str(marker) if marker else None,
    }


def _same_path(a, b) -> bool:
    try:
        return Path(a).resolve() == Path(b).resolve()
    except OSError:
        return str(a) == str(b)


def sync_project(profile, project_path: Path | str, store=None, embedder=None,
                 force: bool = False, verbose: bool = False,
                 repair_vectors: bool = True) -> dict:
    """Incrementally index `project_path` as `source=project` in the engine's DB.

    Re-indexing a different project replaces the old project corpus (files that left
    the root are pruned; a project with zero indexable files clears the old chunks
    explicitly because `index_source` guards pruning on `scanned > 0`).
    """
    project_path = Path(project_path).resolve()
    if not project_path.is_dir():
        raise ValueError(f"project directory does not exist: {project_path}")

    idx_mod = importlib.import_module(profile.package + ".indexer")
    own_store = store is None
    st = store if store is not None else profile.make_store()
    try:
        idx = idx_mod.Indexer(store=st, embedder=embedder, verbose=verbose)
        rep = idx.index_source(project_path, "project", force=force)

        pruned_chunks = 0
        if rep.scanned == 0:
            # A real, existing project with nothing indexable: the previous project's
            # chunks must not survive as if they were this project.
            old = sorted(st.source_paths("project"))
            if old:
                pruned_chunks = st.delete_paths(old)
                rep.pruned = len(old)

        vectors_added = 0
        vector_error = None
        if repair_vectors:
            pending = st.chunks_without_vectors(source="project")
            if pending:
                emb = embedder if embedder is not None else profile.make_embedder()
                for i in range(0, len(pending), 128):
                    part = pending[i:i + 128]
                    try:
                        vec = np.asarray(emb.embed_many([t for _, t in part]),
                                         dtype=np.float32)
                        if vec.shape[0] != len(part):
                            raise ValueError(
                                f"embedding count mismatch: {vec.shape[0]} != {len(part)}")
                    except Exception as exc:  # noqa: BLE001
                        vector_error = f"{type(exc).__name__}: {exc}"
                        break
                    vectors_added += st.set_vectors([cid for cid, _ in part], vec)

        root_s = str(project_path)
        if st.meta_get("project_root") != root_s:
            st.meta_set("project_root", root_s)
        if st.meta_get("project_engine") != profile.name:
            st.meta_set("project_engine", profile.name)
        changed = bool(rep.changed or pruned_chunks or vectors_added)
        if changed:
            st.meta_set("project_synced_at", f"{time.time():.0f}")
            # Our own write bypasses the DB-mtime check in `_load_vectors` only if the
            # WAL signature moves; drop the cached matrix explicitly so the very next
            # search sees the freshly indexed chunks.
            st.invalidate_cache()

        return {
            "status": "indexed" if changed else "unchanged",
            "project": root_s,
            "project_rel": repo_rel(project_path),
            "engine": profile.name,
            "scanned": rep.scanned,
            "changed_files": rep.changed,
            "skipped_files": rep.skipped,
            "chunks": rep.chunks,
            "vectors": rep.vectors,
            "vectors_added": vectors_added,
            "vector_error": vector_error,
            "pruned_files": rep.pruned,
            "pruned_chunks": pruned_chunks,
            "embed_errors": rep.embed_errors,
            "errors": rep.errors,
            "seconds": round(rep.seconds, 2),
        }
    finally:
        if own_store:
            st.close()


def ensure_project_indexed(profile, store=None, embedder=None, active: dict | None = None,
                           force: bool = False, interval: float = 5.0,
                           verbose: bool = False, repair_vectors: bool = True) -> dict:
    """Make the engine DB's `project` source match the active project, if it is ours.

    Returns a status dict; never raises for a missing/stale pointer or an index error -
    the caller is a search path and must still answer from the engine corpus.
    `interval` throttles repeated scans in a long-lived MCP server (0 = scan every call).
    """
    try:
        if active is None:
            active = active_project()
        if not active or not active.get("exists"):
            return {"status": "no_project"}
        if active.get("engine") != profile.name:
            return {"status": "other_engine", "active_project": active.get("rel"),
                    "active_engine": active.get("engine")}

        root = Path(active["path"]).resolve()
        own_store = store is None
        st = store if store is not None else profile.make_store()
        try:
            meta_root = st.meta_get("project_root")
            same = bool(meta_root) and _same_path(meta_root, root)
            last = _LAST_SYNC.get(profile.name)
            now = time.monotonic()
            if (not force and same and last is not None
                    and last[0] == str(root) and (now - last[1]) < interval):
                out = dict(last[2])
                out["cached"] = True
                return out

            res = sync_project(profile, root, store=st, embedder=embedder,
                               force=force, verbose=verbose, repair_vectors=repair_vectors)
            _LAST_SYNC[profile.name] = (str(root), time.monotonic(), dict(res))
            return res
        finally:
            if own_store:
                st.close()
    except Exception as exc:  # noqa: BLE001
        return {"status": "error", "error": f"{type(exc).__name__}: {exc}"}


def project_status(profile, store=None, active: dict | None = None) -> dict:
    """Snapshot for `*_rag_status`: active project, indexed project, in-sync flag."""
    own_store = store is None
    st = store if store is not None else profile.make_store()
    try:
        if active is None:
            active = active_project()
        meta_root = st.meta_get("project_root")
        by_source = st.stats().get("by_source", {})
        in_sync = bool(
            active and active.get("exists")
            and active.get("engine") == profile.name
            and meta_root and _same_path(meta_root, active["path"])
        )
        hidden_reason = None
        if not active or not active.get("exists"):
            hidden_reason = "no live active project"
        elif active.get("engine") != profile.name:
            hidden_reason = (f"active project belongs to {active.get('engine')}, "
                             f"not {profile.name}")
        elif meta_root and not _same_path(meta_root, active["path"]):
            hidden_reason = f"index holds another project ({repo_rel(meta_root)})"
        return {
            "active_project": active,
            "indexed_project": meta_root,
            "indexed_project_rel": repo_rel(meta_root) if meta_root else None,
            "indexed_project_engine": st.meta_get("project_engine"),
            "project_chunks": by_source.get("project", 0),
            "in_sync": in_sync,
            "hidden_reason": hidden_reason,
            "synced_at": st.meta_get("project_synced_at"),
        }
    finally:
        if own_store:
            st.close()

"""SQLite + FTS5 hybrid store (dense vectors + BM25), one implementation for all engines.

Layout: one file, WAL, one writer (indexer) + many readers (MCP servers).
`chunks` holds text and the float32 vector as a BLOB; `chunks_fts` mirrors it with
`chunks_fts.rowid == chunks.rowid` (see `_ensure_fts_alignment`). Engine differences
are limited to the extra columns declared in `RagProfile.extra_fields`.
"""
from __future__ import annotations

import json
import re
import sqlite3
import threading
import time
from pathlib import Path

import numpy as np

from .profile import RagProfile

TOKEN_RE = re.compile(r"[A-Za-z_$][A-Za-z0-9_$]{1,}")
FTS_SPECIAL = re.compile(r'["*():^\-]')

# Base column order is fixed; profile.extra_fields are spliced in before `section`.
BASE_HEAD = ("id", "source", "path", "file_type", "symbol", "class_name")
BASE_TAIL = ("section", "engine_version", "content_hash", "text", "meta", "vec")

# Columns that may be used as exact-match search filters on every engine.
BASE_FILTERS = frozenset({
    "source", "file_type", "class_name", "section", "engine_version", "symbol",
})


def _fts_tokens(query: str) -> list[str]:
    return TOKEN_RE.findall(query)


def _quote(tok: str) -> str:
    return '"' + FTS_SPECIAL.sub(" ", tok).strip() + '"'


def columns(profile: RagProfile) -> tuple[str, ...]:
    return BASE_HEAD + tuple(profile.extra_fields) + BASE_TAIL


def schema_sql(profile: RagProfile) -> str:
    extra = "".join(f"  {name} TEXT,\n" for name in profile.extra_fields)
    return f"""
PRAGMA journal_mode=WAL;
PRAGMA synchronous=NORMAL;
CREATE TABLE IF NOT EXISTS chunks (
  id TEXT PRIMARY KEY, source TEXT NOT NULL, path TEXT NOT NULL, file_type TEXT NOT NULL,
  symbol TEXT, class_name TEXT,
{extra}  section TEXT, engine_version TEXT, content_hash TEXT NOT NULL, text TEXT NOT NULL,
  meta TEXT, vec BLOB
);
CREATE INDEX IF NOT EXISTS idx_chunks_path ON chunks(path);
CREATE INDEX IF NOT EXISTS idx_chunks_source ON chunks(source);
CREATE INDEX IF NOT EXISTS idx_chunks_hash ON chunks(content_hash);
CREATE VIRTUAL TABLE IF NOT EXISTS chunks_fts USING fts5(
  id UNINDEXED, text, symbol, class_name, path,
  tokenize="unicode61 remove_diacritics 2 tokenchars '_'"
);
CREATE TABLE IF NOT EXISTS files (
  path TEXT PRIMARY KEY, source TEXT NOT NULL, mtime REAL, size INTEGER, sha256 TEXT, indexed_at REAL
);
CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, value TEXT);
"""


def build_where(filters: dict | None, profile: RagProfile, alias: str = "") -> tuple[str, list]:
    """Translate a search filter dict into a parameterized SQL WHERE clause.

    Unknown keys are ignored (same contract as the old per-engine copies). The allowed
    exact-match keys are the base filter columns plus the engine's own extra fields.
    """
    if not filters:
        return "", []
    pre = alias + "." if alias else ""
    allowed = BASE_FILTERS | set(profile.extra_fields)
    clauses, params = [], []
    for key, val in filters.items():
        if key in allowed:
            if isinstance(val, (list, tuple)):
                clauses.append(f"{pre}{key} IN ({','.join('?' * len(val))})")
                params.extend(val)
            else:
                clauses.append(f"{pre}{key} = ?")
                params.append(val)
        elif key == "path_prefix":
            clauses.append(f"{pre}path LIKE ?")
            params.append(f"{val}%")
        elif key == "path":
            clauses.append(f"{pre}path = ?")
            params.append(val)
    if not clauses:
        return "", []
    return " AND " + " AND ".join(clauses), params


def _row_to_chunk(r: sqlite3.Row, profile: RagProfile):
    kwargs = dict(
        text=r["text"], source=r["source"], path=r["path"], file_type=r["file_type"],
        symbol=r["symbol"] or "", class_name=r["class_name"] or "",
        section=r["section"] or "", engine_version=r["engine_version"] or "",
        content_hash=r["content_hash"], meta=json.loads(r["meta"] or "{}"),
    )
    for name in profile.extra_fields:
        kwargs[name] = r[name] or ""
    return profile.chunk_cls(**kwargs)


def _ensure_fts_alignment(conn: sqlite3.Connection) -> None:
    """Guarantee the invariant `chunks_fts.rowid == chunks.rowid`.

    Why it matters: `id` is UNINDEXED in FTS5, so `DELETE FROM chunks_fts WHERE id=?`
    cannot use the full-text index - it scans the whole table. The old `upsert` did that
    once per chunk, i.e. O(chunks x corpus) per batch: harmless for a few thousand
    documents, hopeless for a 26.7k-file corpus (measured: 15 chunks/s against a
    200 MB index vs 35k chunks/s against an empty one). Keying both tables by rowid turns
    that delete into an O(log n) lookup on the FTS primary key.

    An index built before this change has independent rowids, and a rowid join would then
    return the wrong row for a lexical hit - so align once and record it in `meta`.
    """
    row = conn.execute("SELECT value FROM meta WHERE key='fts_rowid_aligned'").fetchone()
    if row and row["value"] == "1":
        return
    conn.execute("DELETE FROM chunks_fts")
    conn.execute("INSERT INTO chunks_fts(rowid,id,text,symbol,class_name,path) "
                 "SELECT rowid,id,text,symbol,class_name,path FROM chunks")
    conn.execute("INSERT OR REPLACE INTO meta(key,value) VALUES ('fts_rowid_aligned','1')")
    conn.commit()


def open_connection(db_path: Path, profile: RagProfile) -> sqlite3.Connection:
    """Open the DB, making sure the schema exists.

    `executescript` implicitly commits, so it briefly needs the write lock. A connection
    opened while an index build is mid-commit fails with "unable to open database file"
    even though the file is perfectly readable - and the reader here is the agent's own
    `*_rag_search`. Retry briefly instead of failing the search outright.
    """
    conn = sqlite3.connect(str(db_path), check_same_thread=False, timeout=30.0)
    conn.row_factory = sqlite3.Row
    last: sqlite3.OperationalError | None = None
    for attempt in range(6):
        try:
            conn.executescript(schema_sql(profile))
            conn.commit()
            _ensure_fts_alignment(conn)
            return conn
        except sqlite3.OperationalError as exc:
            last = exc
            time.sleep(0.25 * (attempt + 1))
    conn.close()
    assert last is not None
    raise last


class IndexStore:
    def __init__(self, db_path: Path | str | None = None, profile: RagProfile | None = None):
        if profile is None:
            raise ValueError("IndexStore needs a RagProfile")
        self.profile = profile
        self.config = profile.config
        self.db_path = Path(db_path or self.config.LEXICAL_DB)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._lock = threading.RLock()
        self._vec_cache: np.ndarray | None = None
        self._ids_cache: list[str] | None = None
        # Signature of the DB files the cached matrix was read from. A separate process
        # (`index.cmd`, the MCP server's own project sync) writes in WAL mode, so the
        # main file's mtime alone does not move until a checkpoint - the -wal file is
        # part of the signature. Without this a long-lived MCP server kept answering
        # dense searches from a matrix that predates the re-index.
        self._vec_sig = None
        self._cols = columns(profile)
        self.BM25_WEIGHTS = profile.bm25_weights
        self._conn = open_connection(self.db_path, profile)

    # -- lifecycle ---------------------------------------------------------
    def close(self):
        self._conn.close()

    def invalidate_cache(self):
        with self._lock:
            self._vec_cache = None
            self._ids_cache = None
            self._vec_sig = None

    def preload(self) -> None:
        """Pull the vector matrix into RAM now instead of on the first dense search.

        `_load_vectors()` reads ~1.3 GB of BLOBs off disk on a large corpus: measured
        95 s cold, 2.9 s warm. The MCP server calls this on a daemon thread at startup,
        so the cost lands while the agent is still booting instead of stalling the user's
        first query. Errors are deliberately not handled here - `dense_search` reloads
        lazily and degrades to lexical, so a failed preload costs nothing.
        """
        self._load_vectors()

    # -- write -------------------------------------------------------------
    def upsert(self, chunks: list, vectors: np.ndarray | None) -> int:
        if not chunks:
            return 0
        if vectors is not None and len(vectors) != len(chunks):
            raise ValueError("vector/chunk count mismatch")
        # Deduplicate by id, keeping the last occurrence. `Chunk.id` is
        # sha1(source|path|symbol|section|content_hash), so a file containing two
        # byte-identical chunks under the same symbol and section (minified bundles)
        # yields a duplicate primary key and aborts the whole batch on the UNIQUE
        # constraint. The rows are identical anyway - keeping one loses nothing.
        if len({c.id for c in chunks}) != len(chunks):
            keep: dict[str, int] = {}
            for i, c in enumerate(chunks):
                keep[c.id] = i
            order = sorted(keep.values())
            chunks = [chunks[i] for i in order]
            if vectors is not None:
                vectors = np.asarray(vectors, dtype=np.float32)[order]
        extra = tuple(self.profile.extra_fields)
        insert_cols = ("rowid",) + self._cols
        sql = (f"INSERT INTO chunks ({','.join(insert_cols)}) "
               f"VALUES ({','.join('?' * len(insert_cols))})")
        with self._lock:
            cur = self._conn.cursor()
            ids = [c.id for c in chunks]
            # Drop previous revisions by rowid, not by id: `chunks_fts.rowid` mirrors
            # `chunks.rowid` and rowid is the FTS primary key; an `id` lookup scans the
            # whole FTS table per row.
            for i in range(0, len(ids), 400):
                part = ids[i:i + 400]
                old = [r["rowid"] for r in cur.execute(
                    "SELECT rowid FROM chunks WHERE id IN (%s)" % ",".join("?" * len(part)), part)]
                if old:
                    cur.executemany("DELETE FROM chunks_fts WHERE rowid=?", [(r,) for r in old])
            cur.executemany("DELETE FROM chunks WHERE id=?", [(x,) for x in ids])
            base = cur.execute("SELECT COALESCE(MAX(rowid),0) FROM chunks").fetchone()[0] + 1
            rows, fts_rows = [], []
            for i, c in enumerate(chunks):
                blob = None if vectors is None else np.asarray(vectors[i], dtype=np.float32).tobytes()
                rid = base + i
                values = [rid, c.id, c.source, c.path, c.file_type, c.symbol, c.class_name]
                values += [getattr(c, name, "") or "" for name in extra]
                values += [c.section, c.engine_version, c.content_hash, c.text,
                           json.dumps(c.meta, ensure_ascii=False), blob]
                rows.append(tuple(values))
                fts_rows.append((rid, c.id, c.text, c.symbol, c.class_name, c.path))
            cur.executemany(sql, rows)
            cur.executemany("INSERT INTO chunks_fts(rowid,id,text,symbol,class_name,path) "
                            "VALUES (?,?,?,?,?,?)", fts_rows)
            self._conn.commit()
        self.invalidate_cache()
        return len(chunks)

    def delete_paths(self, paths: list[str]) -> int:
        if not paths:
            return 0
        n = 0
        with self._lock:
            cur = self._conn.cursor()
            for p in paths:
                rows = [r["rowid"] for r in cur.execute("SELECT rowid FROM chunks WHERE path=?", (p,))]
                if rows:
                    cur.executemany("DELETE FROM chunks_fts WHERE rowid=?", [(r,) for r in rows])
                cur.execute("DELETE FROM chunks WHERE path=?", (p,))
                cur.execute("DELETE FROM files WHERE path=?", (p,))
                n += len(rows)
            self._conn.commit()
        self.invalidate_cache()
        return n

    def record_file(self, path: str, source: str, mtime: float, size: int, sha256: str) -> None:
        with self._lock:
            self._conn.execute(
                "INSERT OR REPLACE INTO files VALUES (?,?,?,?,?,?)",
                (path, source, mtime, size, sha256, time.time()))
            self._conn.commit()

    # -- state -------------------------------------------------------------
    def file_state(self) -> dict[str, tuple[float, int, str]]:
        with self._lock:
            return {r["path"]: (r["mtime"], r["size"], r["sha256"])
                    for r in self._conn.execute("SELECT path,mtime,size,sha256 FROM files")}

    def source_paths(self, source: str) -> set[str]:
        with self._lock:
            return {r["path"] for r in self._conn.execute(
                "SELECT DISTINCT path FROM chunks WHERE source=?", (source,))}

    def list_paths(self, source: str | None = None) -> list[str]:
        with self._lock:
            if source:
                rows = self._conn.execute("SELECT DISTINCT path FROM chunks WHERE source=?", (source,))
            else:
                rows = self._conn.execute("SELECT DISTINCT path FROM chunks")
            return [r["path"] for r in rows]

    # -- meta --------------------------------------------------------------
    def meta_get(self, key: str, default=None):
        """Read one `meta` value (e.g. `project_root` recorded by the project indexer)."""
        with self._lock:
            row = self._conn.execute("SELECT value FROM meta WHERE key=?", (key,)).fetchone()
        return row["value"] if row else default

    def meta_set(self, key: str, value) -> None:
        with self._lock:
            self._conn.execute("INSERT OR REPLACE INTO meta(key,value) VALUES (?,?)",
                               (key, str(value)))
            self._conn.commit()

    # -- vectors -----------------------------------------------------------
    def _db_signature(self):
        """`(mtime_ns, size)` of the DB and its WAL, enough to spot an external writer."""
        sig = []
        for p in (self.db_path, Path(str(self.db_path) + "-wal")):
            try:
                st = p.stat()
                sig.append((st.st_mtime_ns, st.st_size))
            except OSError:
                sig.append(None)
        return tuple(sig)

    def _load_vectors(self):
        sig = self._db_signature()
        with self._lock:
            if self._vec_cache is not None:
                if self._vec_sig == sig:
                    return self._vec_cache, self._ids_cache
                # Another connection (indexer, project sync, `index.cmd`) wrote since
                # this matrix was read; reload instead of answering from stale vectors.
                self._vec_cache = None
                self._ids_cache = None
            rows = list(self._conn.execute("SELECT id,vec FROM chunks WHERE vec IS NOT NULL ORDER BY rowid"))
        if not rows:
            # Deliberately NOT cached: `gs *-index --vectors` fills the table from another
            # process, and a cached empty matrix would keep this one answering
            # lexical-only for the rest of its life, with no error anywhere.
            # Re-querying is free while the table is empty.
            return np.zeros((0, self.config.EMBED_DIM), dtype=np.float32), []
        dim = len(rows[0]["vec"]) // 4
        mat = np.empty((len(rows), dim), dtype=np.float32)
        ids = []
        for i, r in enumerate(rows):
            mat[i] = np.frombuffer(r["vec"], dtype=np.float32)
            ids.append(r["id"])
        norms = np.linalg.norm(mat, axis=1, keepdims=True)
        np.divide(mat, norms, out=mat, where=norms > 0)
        self._vec_cache = mat
        self._ids_cache = ids
        self._vec_sig = sig
        return mat, ids

    def dense_search(self, qv, top_k: int = 20, filters: dict | None = None) -> list[tuple[str, float]]:
        mat, ids = self._load_vectors()
        if not len(ids):
            return []
        q = np.asarray(qv, dtype=np.float32)
        n = np.linalg.norm(q)
        q = q / n if n > 0 else q
        scores = mat @ q
        if filters:
            # Filter BEFORE the top-k cut. Taking top_k*4 first and filtering afterwards
            # returns fewer than top_k hits - or none at all - whenever the filtered
            # subset is not in the global head, which is the normal case for a narrow
            # filter (source=..., path_prefix=...).
            allowed = self._filter_ids(filters)
            mask = np.fromiter((cid in allowed for cid in ids), dtype=bool, count=len(ids))
            if not mask.any():
                return []
            scores = np.where(mask, scores, -np.inf)
        k = min(top_k, scores.shape[0])
        idx = np.argpartition(-scores, k - 1)[:k]
        idx = idx[np.argsort(-scores[idx])]
        # -inf entries are the masked-out rows; they sort last, drop them explicitly.
        out = [(ids[i], float(scores[i])) for i in idx if np.isfinite(scores[i])]
        return out[:top_k]

    def _filter_ids(self, filters: dict) -> set[str]:
        where, params = build_where(filters, self.profile)
        with self._lock:
            # build_where returns a clause that starts with " AND " (it is appended to a
            # WHERE that already exists, e.g. `MATCH ?` in lexical_search), so it needs a
            # placeholder predicate in front of it here.
            sql = "SELECT id FROM chunks WHERE 1=1" + where
            return {r["id"] for r in self._conn.execute(sql, params)}

    # -- lexical -----------------------------------------------------------
    def lexical_search(self, query: str, top_k: int = 20, filters: dict | None = None) -> list[tuple[str, float]]:
        toks = _fts_tokens(query)
        if not toks:
            return []
        where, params = build_where(filters, self.profile, alias="c")
        sql = (f"SELECT f.id AS id, bm25(chunks_fts, {self.BM25_WEIGHTS}) AS score "
               "FROM chunks_fts f JOIN chunks c ON c.rowid=f.rowid "
               f"WHERE chunks_fts MATCH ? {where} ORDER BY score LIMIT ?")
        for expr in (" AND ".join(_quote(t) for t in toks), " OR ".join(_quote(t) for t in toks)):
            try:
                with self._lock:
                    rows = list(self._conn.execute(sql, [expr, *params, top_k]))
            except sqlite3.OperationalError:
                rows = []
            if rows:
                return [(r["id"], -float(r["score"])) for r in rows]
        return []

    # -- read --------------------------------------------------------------
    def get_chunks(self, ids: list[str]) -> dict:
        out = {}
        if not ids:
            return out
        with self._lock:
            for i in range(0, len(ids), 400):
                part = ids[i:i + 400]
                q = "SELECT * FROM chunks WHERE id IN (%s)" % ",".join("?" * len(part))
                for r in self._conn.execute(q, part):
                    out[r["id"]] = _row_to_chunk(r, self.profile)
        return out

    def chunks_without_vectors(self, limit: int = 0, source: str | None = None) -> list[tuple[str, str]]:
        """`(id, text)` for every chunk whose `vec` is NULL, oldest rowid first.

        These are the chunks stored while the embedding server was down (`_flush` falls
        back to text-only rather than aborting the run). Without a repair pass they stay
        lexical-only forever, because a re-index sees an unchanged mtime+sha and skips
        the file - so `dense_search` silently never returns them.
        """
        sql = "SELECT id, text FROM chunks WHERE vec IS NULL"
        params: list = []
        if source:
            sql += " AND source=?"
            params.append(source)
        sql += " ORDER BY rowid"
        if limit:
            sql += f" LIMIT {int(limit)}"
        with self._lock:
            return [(r["id"], r["text"]) for r in self._conn.execute(sql, params)]

    def set_vectors(self, ids: list[str], vectors: np.ndarray) -> int:
        """Fill in `vec` for existing chunks. Text and FTS rows are left untouched."""
        if not ids:
            return 0
        if len(ids) != len(vectors):
            raise ValueError("vector/id count mismatch")
        rows = [(np.asarray(vectors[i], dtype=np.float32).tobytes(), cid)
                for i, cid in enumerate(ids)]
        with self._lock:
            self._conn.executemany("UPDATE chunks SET vec=? WHERE id=?", rows)
            self._conn.commit()
        self.invalidate_cache()
        return len(rows)

    def stats(self) -> dict:
        with self._lock:
            total = self._conn.execute("SELECT COUNT(*) c FROM chunks").fetchone()["c"]
            files = self._conn.execute("SELECT COUNT(*) c FROM files").fetchone()["c"]
            vecs = self._conn.execute("SELECT COUNT(*) c FROM chunks WHERE vec IS NOT NULL").fetchone()["c"]
            by_source = {r["source"]: r["c"] for r in self._conn.execute(
                "SELECT source,COUNT(*) c FROM chunks GROUP BY source")}
            by_type = {r["file_type"]: r["c"] for r in self._conn.execute(
                "SELECT file_type,COUNT(*) c FROM chunks GROUP BY file_type")}
        return {"chunks": total, "files": files, "with_vectors": vecs,
                "by_source": by_source, "by_type": by_type, "db": str(self.db_path)}

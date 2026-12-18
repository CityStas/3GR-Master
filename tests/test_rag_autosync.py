"""Auto-RAG runtime: shared server start, active-project sync, stale-project hiding.

These lock down the behaviour that used to be manual:

* `ragcore.services` spawns :8081/:8083 at most once and degrades loudly when a model
  is missing;
* `ragcore.project_sync` indexes the active project into the DB of ITS engine, replaces
  the previous project's chunks when the project switches (including an empty project),
  and records `project_root` in the DB meta;
* `Retriever` never serves a `source=project` chunk that belongs to another project or
  another engine, and `_load_vectors` reloads when an external writer changed the DB.

Run:  .venv\\Scripts\\python.exe tests\\test_rag_autosync.py
"""
from __future__ import annotations

import json
import sqlite3
import sys
import tempfile
import time
from pathlib import Path
from unittest import mock

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from ragcore import project_sync, services  # noqa: E402
from threejs.rag import chunkers, store as store_mod  # noqa: E402
from threejs.rag.profile import PROFILE  # noqa: E402
from threejs.rag.retriever import Retriever  # noqa: E402


def _fail(msg):
    raise AssertionError(msg)


class _FakeEmbedder:
    def embed_query(self, q):
        return [0.0] * 1024

    def embed_many(self, texts, batch=None):
        return [[0.0] * 4 for _ in texts]


def _chunk(text, source="project", path="a.js", symbol="Alpha"):
    return chunkers.Chunk(text=text, source=source, path=path, file_type="javascript",
                          symbol=symbol, class_name="", section="s")


# ------------------------------------------------------------------ services
def test_ensure_service_spawns_once_then_caches():
    with tempfile.TemporaryDirectory() as td:
        old_lock = services.LOCK_PATH
        services.LOCK_PATH = Path(td) / "rag.lock"
        services.reset_cache()
        state = {"up": False, "spawns": 0}

        def fake_probe(kind, config=None, timeout=1.5):
            return "ok" if state["up"] else "down"

        def fake_spawn(kind):
            state["spawns"] += 1
            state["up"] = True

        try:
            with mock.patch.object(services, "probe_health", fake_probe), \
                 mock.patch.object(services, "_port_open", lambda port, *a, **k: False), \
                 mock.patch.object(services, "_spawn", fake_spawn), \
                 mock.patch.object(services, "_missing_prerequisites", lambda kind: []):
                r1 = services.ensure_service("embed", timeout=3)
                if not (r1["ok"] and r1["started"] and state["spawns"] == 1):
                    _fail(f"first ensure should spawn once: {r1} spawns={state['spawns']}")
                r2 = services.ensure_service("embed", timeout=3)
                if not r2["ok"] or r2["started"] or state["spawns"] != 1:
                    _fail(f"second ensure should use the cache: {r2} spawns={state['spawns']}")
        finally:
            services.LOCK_PATH = old_lock
            services.reset_cache()


def test_ensure_service_reports_missing_model_without_waiting():
    with tempfile.TemporaryDirectory() as td:
        old_lock = services.LOCK_PATH
        services.LOCK_PATH = Path(td) / "rag.lock"
        services.reset_cache()
        calls = {"spawn": 0}

        def fake_probe(kind, config=None, timeout=1.5):
            return "down"

        def fake_spawn(kind):
            calls["spawn"] += 1

        try:
            with mock.patch.object(services, "probe_health", fake_probe), \
                 mock.patch.object(services, "_port_open", lambda port, *a, **k: False), \
                 mock.patch.object(services, "_spawn", fake_spawn), \
                 mock.patch.object(services, "_missing_prerequisites",
                                   lambda kind: ["bge-m3-q4_k_m.gguf"]):
                t0 = time.monotonic()
                r = services.ensure_service("embed", timeout=30)
                dt = time.monotonic() - t0
                if r["ok"] or "missing" not in (r.get("error") or ""):
                    _fail(f"missing model must be reported: {r}")
                if calls["spawn"] != 0:
                    _fail("must not spawn when the model file is missing")
                if dt > 3:
                    _fail(f"missing model waited {dt:.1f}s instead of failing fast")
        finally:
            services.LOCK_PATH = old_lock
            services.reset_cache()


# -------------------------------------------------------------- project sync
def test_sync_project_switches_and_clears_project_source():
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        proj_a, proj_b, proj_empty = base / "a", base / "b", base / "empty"
        for d in (proj_a, proj_b, proj_empty):
            d.mkdir()
        (proj_a / "alpha.md").write_text("# Alpha\n\nAlpha project content.\n", encoding="utf-8")
        (proj_b / "beta.md").write_text("# Beta\n\nBeta project content.\n", encoding="utf-8")
        st = store_mod.IndexStore(base / "lexical.db")
        try:
            r = project_sync.sync_project(PROFILE, proj_a, store=st,
                                          embedder=_FakeEmbedder(), repair_vectors=False)
            if r["status"] != "indexed" or st.meta_get("project_root") != str(proj_a.resolve()):
                _fail(f"first project not indexed/meta not set: {r} meta={st.meta_get('project_root')}")
            if "alpha.md" not in st.source_paths("project"):
                _fail(f"alpha.md missing from project source: {st.source_paths('project')}")

            r2 = project_sync.sync_project(PROFILE, proj_b, store=st,
                                           embedder=_FakeEmbedder(), repair_vectors=False)
            paths = st.source_paths("project")
            if "beta.md" not in paths or "alpha.md" in paths:
                _fail(f"switching projects did not replace old chunks: {paths}")
            if st.meta_get("project_root") != str(proj_b.resolve()):
                _fail("project_root meta not updated on switch")

            r3 = project_sync.sync_project(PROFILE, proj_empty, store=st,
                                           embedder=_FakeEmbedder(), repair_vectors=False)
            if st.source_paths("project"):
                _fail(f"empty project left stale chunks: {st.source_paths('project')}")
            if r3["pruned_chunks"] == 0:
                _fail(f"empty project did not report pruning: {r3}")
        finally:
            st.close()


def test_active_project_resolves_engine_from_project_marker():
    with tempfile.TemporaryDirectory() as td:
        proj = Path(td) / "g"
        proj.mkdir()
        (proj / "engine.json").write_text(json.dumps({"engine": "godot"}), encoding="utf-8")
        pointer = Path(td) / "active_project.txt"
        pointer.write_text(str(proj), encoding="utf-8")
        info = project_sync.active_project(pointer)
        if not info or not info["exists"] or info["engine"] != "godot":
            _fail(f"wrong active project info: {info}")

        pointer.write_text(str(Path(td) / "missing"), encoding="utf-8")
        info2 = project_sync.active_project(pointer)
        if not info2 or info2["exists"]:
            _fail(f"stale pointer must report exists=False: {info2}")


# ------------------------------------------------------- retriever visibility
def test_retriever_hides_project_chunks_of_another_project_or_engine():
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        proj_a, proj_b, proj_g = base / "a", base / "b", base / "g"
        for d, eng in ((proj_a, "threejs"), (proj_b, "threejs"), (proj_g, "godot")):
            d.mkdir()
            (d / "engine.json").write_text(json.dumps({"engine": eng}), encoding="utf-8")
        pointer = base / "active_project.txt"
        old_pointer = project_sync.POINTER
        project_sync.POINTER = pointer
        st = store_mod.IndexStore(base / "lexical.db")
        try:
            p_chunk = _chunk("Alpha project code", source="project", path="src/alpha.js")
            d_chunk = _chunk("Alpha official documentation", source="official_docs",
                             path="manual/alpha.html")
            st.upsert([p_chunk, d_chunk], None)
            st.meta_set("project_root", str(proj_a.resolve()))
            st.meta_set("project_engine", "threejs")
            ret = Retriever(store=st, embedder=_FakeEmbedder(), reranker=False)

            pointer.write_text(str(proj_a), encoding="utf-8")
            hits = ret.search("Alpha", top_k=5, alpha=0.0)
            if not any(h.chunk.source == "project" for h in hits):
                _fail(f"matching project must be visible: {[h.chunk.path for h in hits]}")

            pointer.write_text(str(proj_g), encoding="utf-8")
            hits = ret.search("Alpha", top_k=5, alpha=0.0)
            if any(h.chunk.source == "project" for h in hits):
                _fail("project chunks leaked while the active project is another engine")
            if not any(h.chunk.source == "official_docs" for h in hits):
                _fail("docs must still answer when the project source is hidden")

            pointer.write_text(str(proj_b), encoding="utf-8")
            hits = ret.search("Alpha", top_k=5, alpha=0.0)
            if any(h.chunk.source == "project" for h in hits):
                _fail("project chunks of project A leaked for active project B")
            if ret.search("Alpha", top_k=5, filters={"source": "project"}, alpha=0.0):
                _fail("explicit source=project must be empty when the project source is hidden")
        finally:
            project_sync.POINTER = old_pointer
            st.close()


# -------------------------------------------------------- vector cache reload
def test_vector_cache_reloads_after_an_external_writer():
    with tempfile.TemporaryDirectory() as td:
        db = Path(td) / "lexical.db"
        st = store_mod.IndexStore(db)
        try:
            a = [_chunk(f"alpha {i}", source="official_docs", path=f"a{i}.md", symbol=f"A{i}")
                 for i in range(3)]
            st.upsert(a, np.tile(np.array([1.0, 0.0, 0.0, 0.0], dtype=np.float32), (3, 1)))
            hits = st.dense_search(np.array([1.0, 0.0, 0.0, 0.0], dtype=np.float32), 3)
            if len(hits) != 3:
                _fail(f"initial dense search returned {len(hits)} hits")

            # A second writer (project sync / index.cmd) adds a chunk that is the nearest
            # neighbour of a different query. The long-lived reader must see it.
            st2 = store_mod.IndexStore(db)
            b = _chunk("beta", source="project", path="b.js", symbol="B")
            st2.upsert([b], np.array([[0.0, 1.0, 0.0, 0.0]], dtype=np.float32))
            st2.close()

            hits2 = st.dense_search(np.array([0.0, 1.0, 0.0, 0.0], dtype=np.float32), 1)
            if not hits2 or hits2[0][0] != b.id:
                _fail(f"reader kept a stale vector matrix: {hits2}")
        finally:
            st.close()


if __name__ == "__main__":
    import traceback
    fns = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    failed = 0
    for fn in fns:
        try:
            fn()
            print("PASS", fn.__name__)
        except Exception:
            failed += 1
            print("FAIL", fn.__name__)
            traceback.print_exc()
    print("\n%d/%d passed" % (len(fns) - failed, len(fns)))
    sys.exit(1 if failed else 0)

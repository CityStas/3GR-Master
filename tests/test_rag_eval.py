"""Tests for retrieval evaluation metrics, dataset resolution and the eval CLI core."""
from pathlib import Path
import math
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from ragcore import eval as ev  # noqa: E402
from threejs.rag.chunkers import Chunk  # noqa: E402
from threejs.rag.store import IndexStore  # noqa: E402
from threejs.rag.retriever import Retriever  # noqa: E402


def test_recall_mrr_ndcg_math():
    relevant = {"a", "b"}
    retrieved = ["x", "a", "y", "b"]
    assert ev.recall_at_k(retrieved, relevant, 1) == 0.0
    assert ev.recall_at_k(retrieved, relevant, 2) == 0.5
    assert ev.recall_at_k(retrieved, relevant, 4) == 1.0
    assert ev.reciprocal_rank(retrieved, relevant, 4) == 0.5
    assert ev.reciprocal_rank(["a", "b"], relevant) == 1.0
    assert ev.reciprocal_rank(["x", "y"], relevant) == 0.0
    # binary nDCG@4: DCG = 1/log2(3) + 1/log2(5); IDCG = 1 + 1/log2(3)
    expected = (1 / math.log2(3) + 1 / math.log2(5)) / (1 + 1 / math.log2(3))
    assert abs(ev.ndcg_at_k(retrieved, relevant, 4) - expected) < 1e-12
    assert ev.ndcg_at_k(["a", "b"], relevant, 2) == 1.0
    # no relevant ids -> zero, never a division error
    assert ev.recall_at_k(retrieved, set(), 3) == 0.0
    assert ev.ndcg_at_k(retrieved, set(), 3) == 0.0


def _store_with_docs(td):
    store = IndexStore(Path(td) / "lexical.db")
    chunks = [
        Chunk("Vector3.applyEuler rotates a vector by Euler angles; "
              "the optional order argument selects the rotation order and defaults to XYZ "
              "for compatibility with Object3D.rotateOnAxis and quaternion helpers.", "official_source",
              "src/math/Vector3.js", "javascript", symbol="Vector3.applyEuler", section="method"),
        Chunk("Box3.setFromObject computes a bounding box", "official_source",
              "src/math/Box3.js", "javascript", symbol="Box3.setFromObject", section="method"),
        Chunk("# Collision from art\n\nDeriving walkable collision from generated level art",
              "cookbook", "art_to_collision_platformer.md", "md",
              symbol="art:Deriving walkable collision from generated level art", section="section"),
    ]
    store.upsert(chunks, None)
    return store, chunks


class _FakeEmbedder:
    def embed_query(self, q):
        return [0.0] * 4


def test_resolve_relevant_expands_selectors():
    with tempfile.TemporaryDirectory() as td:
        store, chunks = _store_with_docs(td)
        try:
            by_id = ev.resolve_relevant(store, [{"id": chunks[0].id}])
            assert by_id == {chunks[0].id}
            by_path_symbol = ev.resolve_relevant(
                store, [{"path": "src/math/Box3.js", "symbol": "Box3.setFromObject"}])
            assert by_path_symbol == {chunks[1].id}
            by_prefix = ev.resolve_relevant(store, [{"path_prefix": "src/math/"}])
            assert by_prefix == {chunks[0].id, chunks[1].id}
            by_contains = ev.resolve_relevant(store, [{"contains": "walkable collision"}])
            assert by_contains == {chunks[2].id}
            try:
                ev.resolve_relevant(store, [{"pth": "typo"}])
            except ValueError:
                pass
            else:
                raise AssertionError("unknown selector key must raise")
        finally:
            store.close()


def test_evaluate_reports_recall_ndcg_and_counts_empty_relevant():
    with tempfile.TemporaryDirectory() as td:
        store, chunks = _store_with_docs(td)
        try:
            r = Retriever(store=store, embedder=_FakeEmbedder(), reranker=False)
            cases = [
                {"query": "Vector3.applyEuler", "relevant": [{"id": chunks[0].id}]},
                {"query": "Box3.setFromObject", "relevant": [{"id": chunks[1].id}]},
                {"query": "missing thing", "relevant": [{"path": "nope.md"}]},
            ]
            report = ev.evaluate(r, cases, ks=(1, 3), mode="lexical")
            assert report["cases"] == 3
            assert report["evaluated"] == 2
            assert report["empty_relevant"] == 1
            assert report["errors"] == []
            assert report["metrics"]["1"]["recall"] == 1.0
            assert report["metrics"]["1"]["ndcg"] == 1.0
            assert report["metrics"]["1"]["mrr"] == 1.0
            assert report["metrics"]["1"]["hit"] == 1.0
            assert report["degraded"]["dense_failures"] == 0
        finally:
            store.close()


def test_generate_cases_produces_resolvable_weak_labels():
    with tempfile.TemporaryDirectory() as td:
        store, _chunks = _store_with_docs(td)
        try:
            cases = ev.generate_cases(store, 3, seed=1)
            assert len(cases) >= 1
            for case in cases:
                assert case["query"]
                assert len(ev.resolve_relevant(store, case["relevant"])) == 1
            out = Path(td) / "gen.jsonl"
            ev.write_cases(out, cases)
            assert len(ev.load_cases(out)) == len(cases)
        finally:
            store.close()


def test_curated_datasets_are_valid_and_unique():
    for engine in ("threejs", "godot", "roblox"):
        path = ROOT / "eval" / "rag" / f"{engine}.jsonl"
        assert path.is_file(), path
        cases = ev.load_cases(path)
        assert len(cases) >= 15, (engine, len(cases))
        ids = [c.get("id") for c in cases if c.get("id")]
        assert len(ids) == len(set(ids)), f"duplicate case ids in {path}"
        cats = {}
        for c in cases:
            cats[c.get("category", "curated")] = cats.get(c.get("category", "curated"), 0) + 1
        # expanded set: 50+ human paraphrases, 10+ negatives, 10+ multi-relevant, 10+ filters
        assert cats.get("paraphrase", 0) >= 50, (engine, cats)
        assert cats.get("negative", 0) >= 10, (engine, cats)
        assert cats.get("multi", 0) >= 10, (engine, cats)
        assert cats.get("filters", 0) >= 10, (engine, cats)
        for c in cases:
            if c.get("category") == "multi":
                assert len(c["relevant"]) >= 2, c
            if c.get("category") == "filters":
                assert c.get("filters"), c
            if c.get("category") == "paraphrase":
                assert len(c["relevant"]) == 1, c
        queries = [c["query"].strip().lower() for c in cases]
        assert len(queries) == len(set(queries)), f"duplicate queries in {path}"


def test_generated_datasets_are_valid_weak_labels():
    for engine in ("threejs", "godot", "roblox"):
        path = ROOT / "eval" / "rag" / f"{engine}_generated.jsonl"
        assert path.is_file(), path
        cases = ev.load_cases(path)
        assert len(cases) >= 200, (engine, len(cases))
        ids = [c.get("id") for c in cases if c.get("id")]
        assert len(ids) == len(set(ids)), f"duplicate case ids in {path}"
        assert all(not c.get("negative") for c in cases)


def test_filtered_cases_stay_inside_their_filter():
    """Every relevant chunk of a filters case must match the filter dict it declares."""
    store = IndexStore()
    try:
        cases = ev.load_cases(ROOT / "eval" / "rag" / "threejs.jsonl")
        checked = 0
        for c in cases:
            if c.get("category") != "filters":
                continue
            relevant = ev.resolve_relevant(store, c["relevant"])
            assert relevant, c["id"]
            chunks = store.get_chunks(list(relevant))
            for cid in relevant:
                ch = chunks[cid]
                for key, val in c["filters"].items():
                    if key == "path_prefix":
                        assert ch.path.startswith(val), (c["id"], ch.path, val)
                    else:
                        assert getattr(ch, key) == val, (c["id"], key, getattr(ch, key), val)
            checked += 1
        assert checked >= 10
    finally:
        store.close()


def test_negative_cases_are_parsed_and_scored_separately():
    with tempfile.TemporaryDirectory() as td:
        path = Path(td) / "neg.jsonl"
        path.write_text(
            '{"query": "how to bake a cake", "negative": true}\n'
            '{"query": "Vector3.applyEuler", "relevant": [{"id": "x"}]}\n',
            encoding="utf-8")
        cases = ev.load_cases(path)
        assert len(cases) == 2 and cases[0].get("negative") is True
        # a negative case that also lists relevant ids is a dataset bug
        bad = Path(td) / "bad.jsonl"
        bad.write_text('{"query": "q", "negative": true, "relevant": [{"id": "x"}]}\n',
                       encoding="utf-8")
        try:
            ev.load_cases(bad)
        except ValueError:
            pass
        else:
            raise AssertionError("negative case with relevant ids must be rejected")

    with tempfile.TemporaryDirectory() as td:
        store, chunks = _store_with_docs(td)
        try:
            r = Retriever(store=store, embedder=_FakeEmbedder(), reranker=False)
            cases = [
                {"query": "Vector3.applyEuler", "relevant": [{"id": chunks[0].id}]},
                {"query": "zzzqqq nothing here", "negative": True},
            ]
            report = ev.evaluate(r, cases, ks=(1, 3), mode="lexical")
            assert report["evaluated"] == 1
            assert report["negatives"]["count"] == 1
            assert report["negatives"]["leaked"] == 0
            assert report["negatives"]["leak_rate"] == 0.0
            assert report["latency_ms"]["mean"] > 0.0
            assert report["prompt_budget"]["hit_rate"] == 1.0
            assert report["saturated_k"] == [1, 3]
            text = ev.format_report(report)
            assert "saturated" in text and "latency:" in text and "prompt budget:" in text
            assert "negatives:" in text
        finally:
            store.close()


def test_negative_leak_thresholds():
    assert ev.negative_leaked([], "hybrid") is False
    assert ev.negative_leaked([{"score": 1.0, "dense_score": 0.9, "rerank_score": 2.0}],
                              "hybrid") is True
    assert ev.negative_leaked([{"score": 1.0, "dense_score": 0.9, "rerank_score": -1.0}],
                              "denserank") is False
    assert ev.negative_leaked([{"score": 0.7, "dense_score": 0.7, "rerank_score": None}],
                              "dense") is True
    assert ev.negative_leaked([{"score": 0.3, "dense_score": 0.3, "rerank_score": None}],
                              "dense") is False
    # lexical/BM25 returned a row, so a query term matched -> leaked
    assert ev.negative_leaked([{"score": 1.0, "dense_score": None, "rerank_score": None}],
                              "lexical") is True


def test_prompt_budget_truncates_like_format_context():
    with tempfile.TemporaryDirectory() as td:
        store, chunks = _store_with_docs(td)
        try:
            # A tiny budget admits the first chunk only; the second must be dropped.
            ids = [chunks[0].id, chunks[1].id]
            first_only = ev.prompt_budget_ids(store, ids, max_total_chars=50)
            assert first_only == []
            big = ev.prompt_budget_ids(store, ids, max_total_chars=100000)
            assert big == ids
        finally:
            store.close()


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

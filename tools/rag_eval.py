#!/usr/bin/env python
"""Evaluate a stack's RAG retriever: recall@k, MRR@k, nDCG@k. No LangChain, stdlib only.

    python tools/rag_eval.py --engine threejs
    python tools/rag_eval.py --engine threejs --mode lexical --k 1,5,10
    python tools/rag_eval.py --engine godot --mode norerank --json
    python tools/rag_eval.py --engine roblox --dataset eval/rag/roblox.jsonl --details
    python tools/rag_eval.py --engine threejs --smoke 5          # quick regression
    python tools/rag_eval.py --engine threejs --dataset eval/rag/threejs_generated.jsonl

Modes:
  hybrid    Retriever.search() with the stack's config (dense+lexical+RRF+rerank)
  norerank  same but reranker disabled (RRF order)
  denserank dense shortlist -> cross-encoder, no BM25 and no RRF
  lexical   BM25/FTS only - no embedding server needed
  dense     cosine over stored vectors only

Default cutoffs are 1,3,5: the prompt gets at most ~5 chunks (format_context clips at
14000 chars), so recall@10 is reported as "saturated" when it reaches 0.98 and should
not be read as a quality signal. The report also carries per-query latency (after a
warmup query so model load is not counted), the share of queries whose relevant chunk
survives the prompt budget, and negative-case stats.

Curated datasets (eval/rag/<engine>.jsonl) mix human paraphrases, multi-relevant,
filtered and negative cases; weak-label generated sets for configuration sweeps live in
eval/rag/<engine>_generated.jsonl (300 cases per engine). A full curated run is the
release gate; `--smoke` is the 5-query regression check.

If the embedding server (:8081) or reranker (:8083) is down, hybrid silently degrades
to lexical/RRF; the report prints a WARNING and the `degraded` counters so a low score
is never mistaken for a corpus problem.

Dataset generation (weak labels, useful for comparing configurations at scale):

    python tools/rag_eval.py --engine threejs --generate 300 --out eval/rag/threejs_generated.jsonl
"""
from __future__ import annotations

import argparse
import importlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from ragcore import eval as rag_eval  # noqa: E402

ENGINES = {
    "threejs": {"path": ROOT, "package": "threejs.rag"},
    "godot": {"path": ROOT / "godot", "package": "gdmaster.rag"},
    "roblox": {"path": ROOT / "roblox", "package": "rbxmaster.rag"},
}


def _load_stack(engine: str):
    info = ENGINES[engine]
    if str(info["path"]) not in sys.path:
        sys.path.insert(0, str(info["path"]))
    store_mod = importlib.import_module(info["package"] + ".store")
    retriever_mod = importlib.import_module(info["package"] + ".retriever")
    return store_mod, retriever_mod


def _build_retriever(store_mod, retriever_mod, mode: str):
    store = store_mod.IndexStore()
    reranker = False if mode == "norerank" else None
    retriever = retriever_mod.Retriever(store=store, reranker=reranker)
    return store, retriever


def main() -> int:
    p = argparse.ArgumentParser(description="Evaluate a RAG stack (recall@k / MRR / nDCG).")
    p.add_argument("--engine", required=True, choices=sorted(ENGINES))
    p.add_argument("--dataset", type=Path, default=None,
                   help="JSONL dataset (default: eval/rag/<engine>.jsonl)")
    p.add_argument("--mode", default="hybrid",
                   choices=["hybrid", "norerank", "denserank", "lexical", "dense"])
    p.add_argument("--k", default="1,3,5", help="comma-separated cutoffs (default 1,3,5)")
    p.add_argument("--limit", type=int, default=0, help="evaluate only the first N cases")
    p.add_argument("--smoke", nargs="?", type=int, const=5, default=0, metavar="N",
                   help="quick regression: only the first N non-negative cases (default 5)")
    p.add_argument("--json", action="store_true", help="print the report as JSON")
    p.add_argument("--details", action="store_true", help="include per-query metrics")
    p.add_argument("--generate", type=int, default=0, metavar="N",
                   help="generate N weak-label cases from the live index instead of evaluating")
    p.add_argument("--seed", type=int, default=13)
    p.add_argument("--sources", default="", help="comma list of sources for --generate")
    p.add_argument("--out", type=Path, default=None, help="output file for --generate")
    a = p.parse_args()

    ks = [int(x) for x in a.k.split(",") if x.strip()]
    store_mod, retriever_mod = _load_stack(a.engine)

    if a.generate:
        store = store_mod.IndexStore()
        try:
            sources = [s.strip() for s in a.sources.split(",") if s.strip()] or None
            cases = rag_eval.generate_cases(store, a.generate, seed=a.seed, sources=sources)
        finally:
            store.close()
        out = a.out or (ROOT / "eval" / "rag" / f"{a.engine}_generated.jsonl")
        rag_eval.write_cases(out, cases)
        print(f"wrote {len(cases)} cases -> {out}")
        return 0

    dataset = a.dataset or (ROOT / "eval" / "rag" / f"{a.engine}.jsonl")
    if not dataset.is_file():
        print(f"dataset not found: {dataset}", file=sys.stderr)
        return 2
    cases = rag_eval.load_cases(dataset)
    if a.limit:
        cases = cases[:a.limit]
    if a.smoke:
        cases = [c for c in cases if not c.get("negative")][:a.smoke]

    store, retriever = _build_retriever(store_mod, retriever_mod, a.mode)
    try:
        eval_mode = "hybrid" if a.mode in ("hybrid", "norerank") else a.mode
        report = rag_eval.evaluate(retriever, cases, ks=ks, mode=eval_mode, details=a.details)
        report["engine"] = a.engine
        report["dataset"] = str(dataset)
        report["requested_mode"] = a.mode
    finally:
        store.close()

    if a.json:
        print(json.dumps(report, ensure_ascii=False, indent=1))
    else:
        print(f"engine={a.engine} dataset={dataset}")
        print(rag_eval.format_report(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Retrieval evaluation: recall@k, MRR@k, nDCG@k. Standard library only.

A dataset is JSONL: one JSON object per line.

    {"query": "how do I derive walkable collision from generated level art?",
     "filters": {"source": "cookbook"},          # optional, same dict as search()
     "relevant": [{"path": "art_to_collision_platformer.md",
                   "symbol": "art_to_collision_platformer:When to use"}]}

A `relevant` item is a selector expanded against the index at load time:
`{"id": ...}`, `{"path": ..., "symbol": ..., "section": ..., "class_name": ...,
"source": ..., "file_type": ...}`, `{"path_prefix": ...}`, `{"contains": ...}`.
All matching chunks count as relevant (a selector may legitimately expand to several
overloads / sections). Several selectors = multi-relevant case.

Metrics are binary-relevance: a retrieved chunk is relevant iff its id is in the
expanded relevant set. That is what a human grader means by "the answer was found".

Negative cases are `{"query": ..., "negative": true, "relevant": []}` (relevant may be
omitted): the expected behaviour is "nothing answers this". They are NOT part of the
recall/nDCG averages; they are reported separately as `negatives`, with a heuristic
`leaked` flag per mode (rerank logit > 0 for reranked modes, cosine >= 0.6 for dense,
any returned row for lexical/BM25 - see `negative_leaked`).

`prompt_budget` reports the share of evaluated queries whose relevant chunk survives
the real prompt truncation (`format_context`: 14000 chars total, 2600 per chunk), i.e.
reaches the LLM rather than merely sitting at rank 10.
"""
from __future__ import annotations

import json
import math
import random
import statistics
import time
from pathlib import Path

_SELECTOR_KEYS = {"id", "path", "path_prefix", "source", "symbol", "class_name",
                  "section", "file_type", "contains"}

#: Mirror ragcore.retriever.format_context(): total prompt context and per-chunk clip.
PROMPT_BUDGET_CHARS = 14000
PROMPT_CHUNK_CHARS = 2600
#: Dense-only negative threshold: bge-m3 cosine above this counts as "answered".
DENSE_NEG_COSINE = 0.6


# --------------------------------------------------------------------------- metrics
def recall_at_k(retrieved: list[str], relevant: set[str], k: int) -> float:
    if not relevant:
        return 0.0
    return len(set(retrieved[:k]) & relevant) / len(relevant)


def reciprocal_rank(retrieved: list[str], relevant: set[str], k: int | None = None) -> float:
    for rank, cid in enumerate(retrieved[:k] if k else retrieved, 1):
        if cid in relevant:
            return 1.0 / rank
    return 0.0


def ndcg_at_k(retrieved: list[str], relevant: set[str], k: int) -> float:
    if not relevant:
        return 0.0
    dcg = sum(1.0 / math.log2(i + 2) for i, cid in enumerate(retrieved[:k]) if cid in relevant)
    ideal = sum(1.0 / math.log2(i + 2) for i in range(min(len(relevant), k)))
    return dcg / ideal if ideal > 0 else 0.0


# --------------------------------------------------------------------------- dataset
def load_cases(path: Path | str) -> list[dict]:
    cases = []
    with Path(path).open(encoding="utf-8") as f:
        for lineno, line in enumerate(f, 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            try:
                case = json.loads(line)
            except ValueError as e:
                raise ValueError(f"{path}:{lineno}: invalid JSON: {e}") from e
            if not isinstance(case, dict) or not case.get("query"):
                raise ValueError(f"{path}:{lineno}: a case needs a non-empty 'query'")
            if case.get("negative"):
                if case.get("relevant"):
                    raise ValueError(f"{path}:{lineno}: a negative case must not list relevant ids")
            elif not case.get("relevant"):
                raise ValueError(f"{path}:{lineno}: a case needs a non-empty 'relevant' "
                                 "(or \"negative\": true)")
            cases.append(case)
    return cases


def resolve_relevant(store, selectors: list) -> set[str]:
    """Expand dataset selectors into chunk ids using the store's own SQLite index."""
    if not selectors:
        return set()
    ids: set[str] = set()
    conn = store._conn
    for sel in selectors:
        if isinstance(sel, str):
            sel = {"id": sel}
        if not isinstance(sel, dict):
            raise ValueError(f"selector must be an object or id string, got {sel!r}")
        unknown = set(sel) - _SELECTOR_KEYS
        if unknown:
            raise ValueError(f"unknown selector keys: {sorted(unknown)}")
        if "id" in sel:
            ids.add(str(sel["id"]))
            continue
        clauses, params = [], []
        for key in ("path", "source", "symbol", "class_name", "section", "file_type"):
            if key in sel:
                clauses.append(f"{key} = ?")
                params.append(sel[key])
        if "path_prefix" in sel:
            clauses.append("path LIKE ?")
            params.append(str(sel["path_prefix"]) + "%")
        if "contains" in sel:
            clauses.append("text LIKE ?")
            params.append("%" + str(sel["contains"]) + "%")
        if not clauses:
            raise ValueError(f"selector has no usable key: {sel!r}")
        sql = "SELECT id FROM chunks WHERE " + " AND ".join(clauses)
        ids.update(r[0] for r in conn.execute(sql, params))
    return ids


# --------------------------------------------------------------------------- evaluation
def search_hits(retriever, query: str, k: int, filters: dict | None, mode: str) -> list[dict]:
    """Run one query in `mode` and return `{id, score, dense_score, rerank_score}` rows."""
    if mode == "hybrid":
        return [{"id": h.id, "score": h.score, "dense_score": h.dense_score,
                 "rerank_score": h.rerank_score}
                for h in retriever.search(query, top_k=k, filters=filters)]
    if mode == "denserank":
        return [{"id": h.id, "score": h.score, "dense_score": h.dense_score,
                 "rerank_score": h.rerank_score}
                for h in retriever.dense_rerank(query, top_k=k, filters=filters)]
    if mode == "lexical":
        return [{"id": cid, "score": sc, "dense_score": None, "rerank_score": None}
                for cid, sc in retriever.store.lexical_search(query, k, filters)]
    if mode == "dense":
        qv = retriever.embedder.embed_query(query)
        return [{"id": cid, "score": sc, "dense_score": sc, "rerank_score": None}
                for cid, sc in retriever.store.dense_search(qv, k, filters)]
    raise ValueError(f"unknown mode: {mode}")


def search_ids(retriever, query: str, k: int, filters: dict | None, mode: str) -> list[str]:
    return [h["id"] for h in search_hits(retriever, query, k, filters, mode)]


def negative_leaked(hits: list[dict], mode: str) -> bool:
    """Did the retriever answer an off-topic question instead of returning nothing?

    Thresholds are deliberately simple and documented: a reranked hit with a positive
    cross-encoder logit (the 0.5 probability boundary), a dense hit with cosine >= 0.6,
    or - for lexical/BM25, which cannot score without a term match - any returned row.
    """
    if not hits:
        return False
    top = hits[0]
    if mode in ("hybrid", "denserank") and top.get("rerank_score") is not None:
        return top["rerank_score"] > 0.0
    if top.get("dense_score") is not None:
        return top["dense_score"] >= DENSE_NEG_COSINE
    return True


def prompt_budget_ids(store, ids: list[str], max_total_chars: int = PROMPT_BUDGET_CHARS,
                      per_chunk: int = PROMPT_CHUNK_CHARS) -> list[str]:
    """Ids that actually reach the prompt, mirroring `format_context` truncation."""
    chunks = store.get_chunks(list(ids))
    included: list[str] = []
    used = 0
    for cid in ids:
        c = chunks.get(cid)
        if c is None:
            continue
        head = f"[{c.source}] {c.path}"
        if c.symbol:
            head += f" :: {c.symbol}"
        body = c.text if len(c.text) <= per_chunk else c.text[:per_chunk] + "\n... [truncated]"
        block = f"--- {head} ---\n{body}"
        if used + len(block) > max_total_chars:
            break
        included.append(cid)
        used += len(block)
    return included


def _pct(values: list[float], q: float) -> float:
    if not values:
        return 0.0
    ordered = sorted(values)
    idx = min(len(ordered) - 1, max(0, math.ceil(q * len(ordered)) - 1))
    return ordered[idx]


def evaluate(retriever, cases: list[dict], ks=(1, 3, 5), mode: str = "hybrid",
             details: bool = False, warmup: bool = True) -> dict:
    ks = sorted({int(k) for k in ks})
    max_k = max(ks)
    store = retriever.store
    # One throwaway query before the timed loop: llama-server loads the model on the
    # first request (measured: 38 s cold vs 0.3-0.8 s warm), so without this the
    # latency block reports model load, not retrieval. Embeddings cost ~14 ms and are
    # NOT worth caching; the cross-encoder rerank of 50 chunks is the whole cost.
    if warmup and cases:
        try:
            search_hits(retriever, "warmup", 1, None, mode)
        except Exception:  # noqa: BLE001 - warmup must never abort the evaluation
            pass
    dense_before = getattr(retriever, "dense_failures", 0)
    rerank_before = getattr(retriever, "rerank_failures", 0)
    t0 = time.time()
    rows = []
    negatives = []
    latencies_ms = []
    budget_hits = []
    empty_relevant = 0
    errors = []
    for case in cases:
        query = case["query"]
        filters = case.get("filters") or None
        if case.get("negative"):
            try:
                hits = search_hits(retriever, query, max_k, filters, mode)
            except Exception as e:  # noqa: BLE001
                errors.append({"query": query, "error": f"{type(e).__name__}: {e}"})
                continue
            top = hits[0] if hits else None
            negatives.append({
                "query": query,
                "leaked": negative_leaked(hits, mode),
                "top1_score": top["score"] if top else None,
                "top1_rerank": top.get("rerank_score") if top else None,
            })
            continue
        try:
            relevant = resolve_relevant(store, case.get("relevant") or [])
        except Exception as e:  # noqa: BLE001
            errors.append({"query": query, "error": f"{type(e).__name__}: {e}"})
            continue
        if not relevant:
            empty_relevant += 1
            continue
        q_start = time.perf_counter()
        try:
            hits = search_hits(retriever, query, max_k, filters, mode)
        except Exception as e:  # noqa: BLE001
            errors.append({"query": query, "error": f"{type(e).__name__}: {e}"})
            continue
        latencies_ms.append((time.perf_counter() - q_start) * 1000.0)
        retrieved = [h["id"] for h in hits]
        budget_hits.append(bool(set(prompt_budget_ids(store, retrieved)) & relevant))
        per_k = {}
        for k in ks:
            per_k[str(k)] = {
                "recall": recall_at_k(retrieved, relevant, k),
                "ndcg": ndcg_at_k(retrieved, relevant, k),
                "mrr": reciprocal_rank(retrieved, relevant, k),
                "hit": 1.0 if set(retrieved[:k]) & relevant else 0.0,
            }
        row = {"query": query, "relevant": len(relevant), "metrics": per_k}
        if details:
            row["retrieved"] = retrieved[:max_k]
        rows.append(row)

    metrics = {}
    for k in ks:
        key = str(k)
        n = len(rows) or 1
        metrics[key] = {
            "recall": sum(r["metrics"][key]["recall"] for r in rows) / n,
            "ndcg": sum(r["metrics"][key]["ndcg"] for r in rows) / n,
            "mrr": sum(r["metrics"][key]["mrr"] for r in rows) / n,
            "hit": sum(r["metrics"][key]["hit"] for r in rows) / n,
        }
    saturated_k = [k for k in ks if metrics[str(k)]["recall"] >= 0.98]
    neg_leaked = sum(1 for n in negatives if n["leaked"])
    neg_scores = [n["top1_score"] for n in negatives if n["top1_score"] is not None]
    report = {
        "mode": mode,
        "cases": len(cases),
        "evaluated": len(rows),
        "empty_relevant": empty_relevant,
        "errors": errors,
        "ks": ks,
        "metrics": metrics,
        "saturated_k": saturated_k,
        "latency_ms": {
            "mean": round(statistics.fmean(latencies_ms), 2) if latencies_ms else 0.0,
            "p50": round(statistics.median(latencies_ms), 2) if latencies_ms else 0.0,
            "p95": round(_pct(latencies_ms, 0.95), 2),
            "max": round(max(latencies_ms), 2) if latencies_ms else 0.0,
        },
        "prompt_budget": {
            "max_total_chars": PROMPT_BUDGET_CHARS,
            "per_chunk_chars": PROMPT_CHUNK_CHARS,
            "evaluated": len(budget_hits),
            "hit_rate": (sum(budget_hits) / len(budget_hits)) if budget_hits else 0.0,
        },
        "negatives": {
            "count": len(negatives),
            "leaked": neg_leaked,
            "leak_rate": (neg_leaked / len(negatives)) if negatives else 0.0,
            "mean_top1_score": round(statistics.fmean(neg_scores), 4) if neg_scores else None,
        },
        "degraded": {
            "dense_failures": getattr(retriever, "dense_failures", 0) - dense_before,
            "rerank_failures": getattr(retriever, "rerank_failures", 0) - rerank_before,
        },
        "seconds": round(time.time() - t0, 2),
        "warmup": bool(warmup),
    }
    if details:
        report["per_query"] = rows
        report["negative_queries"] = negatives
    return report


def format_report(report: dict) -> str:
    lines = []
    lines.append(f"mode={report['mode']}  cases={report['cases']}  "
                 f"evaluated={report['evaluated']}  empty_relevant={report['empty_relevant']}  "
                 f"errors={len(report['errors'])}  time={report['seconds']}s")
    header = f"{'k':>3}  {'recall@k':>9}  {'ndcg@k':>9}  {'mrr@k':>9}  {'hit@k':>9}"
    lines.append(header)
    lines.append("-" * len(header))
    saturated = set(report.get("saturated_k") or [])
    for k in report["ks"]:
        m = report["metrics"][str(k)]
        mark = "  (saturated: >=0.98)" if k in saturated else ""
        lines.append(f"{k:>3}  {m['recall']:>9.4f}  {m['ndcg']:>9.4f}  "
                     f"{m['mrr']:>9.4f}  {m['hit']:>9.4f}{mark}")
    lat = report.get("latency_ms") or {}
    if lat:
        lines.append(f"latency: mean={lat.get('mean', 0):.1f} ms  p50={lat.get('p50', 0):.1f} ms  "
                     f"p95={lat.get('p95', 0):.1f} ms  max={lat.get('max', 0):.1f} ms")
    pb = report.get("prompt_budget") or {}
    if pb.get("evaluated"):
        lines.append(f"prompt budget: {pb['hit_rate']:.3f} of queries have a relevant chunk "
                     f"inside {pb['max_total_chars']} chars (per-chunk clip {pb['per_chunk_chars']})")
    neg = report.get("negatives") or {}
    if neg.get("count"):
        lines.append(f"negatives: {neg['count']}  leaked={neg['leaked']} "
                     f"(rate {neg['leak_rate']:.3f})  mean_top1_score={neg['mean_top1_score']}")
    degraded = report["degraded"]
    if degraded["dense_failures"] or degraded["rerank_failures"]:
        lines.append(f"WARNING degraded: dense_failures={degraded['dense_failures']} "
                     f"rerank_failures={degraded['rerank_failures']} "
                     f"(is :8081 / :8083 up? results are lexical/RRF-only)")
    for err in report["errors"][:5]:
        lines.append(f"ERROR {err['query']!r}: {err['error']}")
    return "\n".join(lines)


# --------------------------------------------------------------------------- generation
def _query_from_row(row) -> str:
    symbol = (row["symbol"] or "").strip()
    section = (row["section"] or "").strip()
    if symbol and ":" not in symbol and "." in symbol:
        q = symbol.replace(".", " ")
    elif symbol and ":" in symbol and ":" not in section:
        left, right = symbol.split(":", 1)
        q = f"{left} {right}" if left and right else (right or left)
    else:
        q = section or symbol
    q = q.replace("`", " ").replace("#", " ").replace("_", " ")
    q = " ".join(q.split())
    return q[:140]


def generate_cases(store, n: int, seed: int = 13, sources: list[str] | None = None) -> list[dict]:
    """Sample real chunks and turn their symbol/heading into a search query.

    Weak labels by construction (ground truth = the sampled chunk), but enough to
    compare retrieval configurations on the real corpus: lexical vs hybrid, with/without
    rerank, different RRF weights. Use curated datasets for absolute quality numbers.
    """
    sql = ("SELECT id, source, path, symbol, class_name, section, text FROM chunks "
           "WHERE length(text) >= 160")
    params: list = []
    if sources:
        sql += " AND source IN (%s)" % ",".join("?" * len(sources))
        params.extend(sources)
    rows = list(store._conn.execute(sql, params))
    rng = random.Random(seed)
    rng.shuffle(rows)
    cases, seen = [], set()
    for row in rows:
        if len(cases) >= n:
            break
        q = _query_from_row(row)
        if len(q) < 4 or q.lower() in seen:
            continue
        seen.add(q.lower())
        cases.append({
            "query": q,
            "relevant": [{"id": row["id"]}],
            "note": f"generated from {row['source']}:{row['path']}",
        })
    return cases


def write_cases(path: Path | str, cases: list[dict]) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for case in cases:
            f.write(json.dumps(case, ensure_ascii=False) + "\n")

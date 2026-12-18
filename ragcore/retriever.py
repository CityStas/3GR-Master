"""Hybrid retrieval: dense (bge-m3) + lexical (FTS5/BM25), RRF-fused, reranked.

The only per-engine difference is `profile.source_priority`, the multiplier applied to
the fused score so hand-written knowledge and the active project outrank bulk docs.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from .profile import RagProfile


@dataclass
class Hit:
    id: str
    score: float
    chunk: object
    dense_rank: int | None = None
    lexical_rank: int | None = None
    dense_score: float | None = None
    lexical_score: float | None = None
    rerank_score: float | None = None
    # Set by Retriever so `hit.to_dict()` keeps the engine's field layout without the
    # caller having to know which stack produced the hit.
    profile: RagProfile | None = field(default=None, repr=False, compare=False)

    def to_dict(self, max_chars: int = 2600, profile: RagProfile | None = None):
        profile = profile or self.profile
        c = self.chunk
        text = c.text if len(c.text) <= max_chars else c.text[:max_chars] + "\n... [truncated]"
        out = {"score": round(self.score, 5), "source": c.source, "path": c.path,
               "file_type": c.file_type, "symbol": c.symbol, "class": c.class_name}
        fields = profile.to_dict_fields if profile is not None else ()
        for name in fields:
            out[name] = getattr(c, name, "")
        out["section"] = c.section
        out["content"] = text
        if profile is None or profile.to_dict_with_meta:
            out["version"] = c.engine_version
            out["meta"] = c.meta
        return out


class Retriever:
    def __init__(self, store=None, embedder=None, reranker=None, profile: RagProfile | None = None):
        if profile is None:
            raise ValueError("Retriever needs a RagProfile")
        self.profile = profile
        self.config = profile.config
        self.store = store if store is not None else profile.make_store()
        self.embedder = embedder if embedder is not None else profile.make_embedder()
        # None = auto (use config.RERANK_ENABLED); False = explicitly disabled; an
        # object = use it. `False` is what the eval tool uses for the no-rerank baseline.
        if reranker is False:
            self.reranker = None
        elif reranker is not None:
            self.reranker = reranker
        else:
            self.reranker = profile.make_reranker() if self.config.RERANK_ENABLED else None
        # Counted, not merely swallowed: a dead embed server or reranker otherwise degrades
        # every answer silently and nothing anywhere records it.
        self.dense_failures = 0
        self.last_dense_error: str | None = None
        self.rerank_failures = 0
        self.last_rerank_error: str | None = None

    def _project_visible(self):
        """Is the `project` source allowed to answer for the current session?

        `True` = yes, `False` = no, `None` = cannot tell (test/fake store without meta).
        The engine DBs are separate, so a Godot DB keeps its last Godot project even
        when the active project is a Three.js one. Serving those chunks as "the current
        project" is worse than serving none, so:
          * no live pointer -> hide project;
          * active project belongs to another engine -> hide project;
          * DB records `project_root` and it differs from the active project -> hide it
            (the auto-sync will replace it; until then it is another project's code).
        """
        meta_get = getattr(self.store, "meta_get", None)
        if not callable(meta_get):
            return None
        try:
            from . import project_sync
            active = project_sync.active_project()
        except Exception:  # noqa: BLE001
            return None
        if not active or not active.get("exists"):
            return False
        if active.get("engine") != self.profile.name:
            return False
        indexed = meta_get("project_root")
        if indexed:
            try:
                if Path(indexed).resolve() != Path(active["path"]).resolve():
                    return False
            except OSError:
                pass
        return True

    def _apply_project_filter(self, filters):
        """Drop `source=project` from the filters when the project source is stale.

        Returns the (possibly new) filters dict, or `False` when the caller explicitly
        asked for `source=project` and that source must not answer (-> empty result).
        """
        if self._project_visible() is not False:
            return filters if filters is not None else None
        f = dict(filters or {})
        src = f.get("source")
        if src == "project":
            return False
        if src:
            if isinstance(src, (list, tuple, set)):
                vals = [s for s in src if s != "project"]
                if not vals:
                    return False
                f["source"] = vals
            return f
        allowed = sorted(set(self.profile.source_dirs) - {"project"})
        if not allowed:
            return False
        f["source"] = allowed
        return f

    def search(self, query, top_k=None, filters=None, dense_k=None, lexical_k=None, alpha=1.0):
        filters = self._apply_project_filter(filters)
        if filters is False:
            return []
        cfg = self.config
        top_k = top_k or cfg.FINAL_TOP_K
        dense_k = dense_k or cfg.DENSE_TOP_K
        lexical_k = lexical_k or cfg.LEXICAL_TOP_K
        dense = []
        if alpha > 0:
            try:
                # Positional call: the store contract every stack shares (tests stub it
                # with `dense_search(self, qv, k, filters)`).
                dense = self.store.dense_search(self.embedder.embed_query(query), dense_k, filters)
            except Exception as e:  # noqa: BLE001 - dense is optional; lexical still answers
                self.dense_failures += 1
                self.last_dense_error = f"{type(e).__name__}: {e}"
                dense = []
        lexical = self.store.lexical_search(query, lexical_k, filters)
        # 1-based, reporting only: `to_dict()` does not ship them, so the agent's prompt
        # budget is untouched. They exist so a dense/lexical mix is visible in a debugger
        # or a test instead of collapsing into one fused score.
        d_rank = {cid: i + 1 for i, (cid, _) in enumerate(dense)}
        l_rank = {cid: i + 1 for i, (cid, _) in enumerate(lexical)}
        d_score = dict(dense)
        l_score = dict(lexical)
        fused = self._rrf(dense, lexical, cfg.RRF_K, alpha)

        # Second pass over the fused shortlist only. The cross-encoder is O(pairs), and
        # the answer is inside the top RERANK_TOP_K anyway - measured: the best chunk for
        # a real query sat at lexical rank 46, so the shortlist has to be deep.
        order = fused[:cfg.RERANK_TOP_K] if self.reranker is not None else fused
        chunks = self.store.get_chunks([i for i, _ in order])
        r_score: dict[str, float] = {}
        if self.reranker is not None:
            ids = [cid for cid, _ in order if cid in chunks]
            try:
                r_score = dict(zip(ids, self.reranker.rerank(query, [chunks[cid].text for cid in ids])))
                order = sorted(r_score.items(), key=lambda kv: -kv[1])
            except Exception as e:  # noqa: BLE001 - a dead reranker must cost relevance, not answers
                self.rerank_failures += 1
                self.last_rerank_error = f"{type(e).__name__}: {e}"
                r_score = {}
                order = fused[:cfg.RERANK_TOP_K]
        out = []
        for cid, score in order:
            c = chunks.get(cid)
            if c:
                out.append(Hit(cid, score * self.profile.source_priority.get(c.source, 0.9), c,
                               dense_rank=d_rank.get(cid),
                               lexical_rank=l_rank.get(cid),
                               dense_score=d_score.get(cid),
                               lexical_score=l_score.get(cid),
                               rerank_score=r_score.get(cid),
                               profile=self.profile))
        out.sort(key=lambda x: -x.score)
        return out[:top_k]

    def dense_rerank(self, query, top_k=None, filters=None, dense_k=None):
        """Dense-only shortlist -> cross-encoder. No BM25, no RRF fusion.

        `dense_search` alone was the strongest single component on R@1 in the eval
        baseline; RRF with BM25 diluted its top when BM25's top-1 disagreed. This path
        keeps the dense ordering and hands the whole `RERANK_TOP_K` shortlist to the
        reranker, so the cross-encoder - not the fusion weights - decides the order.
        Failures are counted the same way as in `search()`: a dead embedder costs
        relevance (empty result), a dead reranker falls back to the dense order.
        """
        cfg = self.config
        top_k = top_k or cfg.FINAL_TOP_K
        dense_k = dense_k or cfg.RERANK_TOP_K
        filters = self._apply_project_filter(filters)
        if filters is False:
            return []
        dense = []
        try:
            dense = self.store.dense_search(self.embedder.embed_query(query), dense_k, filters)
        except Exception as e:  # noqa: BLE001 - dense is the only retriever here
            self.dense_failures += 1
            self.last_dense_error = f"{type(e).__name__}: {e}"
            dense = []
        if not dense:
            return []
        d_rank = {cid: i + 1 for i, (cid, _) in enumerate(dense)}
        d_score = dict(dense)
        order = dense[:cfg.RERANK_TOP_K]
        chunks = self.store.get_chunks([cid for cid, _ in order])
        r_score: dict[str, float] = {}
        if self.reranker is not None:
            ids = [cid for cid, _ in order if cid in chunks]
            try:
                r_score = dict(zip(ids, self.reranker.rerank(query, [chunks[cid].text for cid in ids])))
                order = sorted(r_score.items(), key=lambda kv: -kv[1])
            except Exception as e:  # noqa: BLE001 - a dead reranker must not lose the dense hits
                self.rerank_failures += 1
                self.last_rerank_error = f"{type(e).__name__}: {e}"
                r_score = {}
                order = dense[:cfg.RERANK_TOP_K]
        out = []
        for cid, score in order:
            c = chunks.get(cid)
            if c:
                out.append(Hit(cid, score * self.profile.source_priority.get(c.source, 0.9), c,
                               dense_rank=d_rank.get(cid),
                               dense_score=d_score.get(cid),
                               rerank_score=r_score.get(cid),
                               profile=self.profile))
        out.sort(key=lambda x: -x.score)
        return out[:top_k]

    @staticmethod
    def _rrf(dense, lexical, k=60, alpha=1.0):
        scores: dict[str, float] = {}
        for rank, (cid, _) in enumerate(dense):
            scores[cid] = scores.get(cid, 0) + alpha / (k + rank + 1)
        for rank, (cid, _) in enumerate(lexical):
            scores[cid] = scores.get(cid, 0) + 1 / (k + rank + 1)
        return sorted(scores.items(), key=lambda x: -x[1])


def format_context(hits, max_total_chars=14000):
    parts = []
    used = 0
    for h in hits:
        c = h.chunk
        head = f"[{c.source}] {c.path}"
        if c.symbol:
            head += f" :: {c.symbol}"
        body = c.text if len(c.text) <= 2600 else c.text[:2600] + "\n... [truncated]"
        block = f"--- {head} ---\n{body}"
        if used + len(block) > max_total_chars:
            break
        parts.append(block)
        used += len(block)
    return "\n\n".join(parts)

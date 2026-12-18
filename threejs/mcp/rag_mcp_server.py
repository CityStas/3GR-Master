from __future__ import annotations
import json,sys,threading
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from mcp.server.fastmcp import FastMCP
from threejs.rag.retriever import Retriever
from threejs.rag.profile import PROFILE
from ragcore import project_sync, services

mcp=FastMCP("threejs-rag")
_retriever=None
_LOCK=threading.RLock()
_PREP_LOCK=threading.RLock()

def _get():
    global _retriever
    with _LOCK:
        if _retriever is None:_retriever=Retriever()
        return _retriever

def _prepare(ret):
    """Bring the shared servers up and keep source=project in step with the active project.

    Called on startup (background) and before every tool call. Both helpers are
    throttled and never raise: a dead embedder still lets lexical search answer, and
    `degraded` in the tool payload says so.
    """
    with _PREP_LOCK:
        try:
            services.ensure_services(PROFILE.config)
        except Exception:
            pass
        try:
            project_sync.ensure_project_indexed(PROFILE, store=ret.store, embedder=ret.embedder)
        except Exception:
            pass

@mcp.tool()
def threejs_rag_search(query:str,top_k:int=8,source:str="",path_prefix:str="")->str:
    """Search local Three.js docs and the current project's indexed JS/TS/web code.

    Call this BEFORE answering a Three.js API question or writing Three.js code: the
    result is the pinned r187 reference and the project's own source, not a model's
    memory of the library. If an answer looks stale, run threejs_rag_status first.
    """
    top_k=max(1,min(int(top_k or 8),12)); filters={}
    if source: filters["source"]=source
    if path_prefix: filters["path_prefix"]=path_prefix
    ret=_get(); _prepare(ret); before=(ret.dense_failures,ret.rerank_failures)
    hits=ret.search(query,top_k,filters or None)
    payload={"query":query,"count":len(hits),"results":[h.to_dict() for h in hits]}
    # A dead embedder or reranker is silent: search() keeps answering, just worse.
    warn=[]
    if ret.dense_failures>before[0]: warn.append("dense search unavailable (:8081) - results are lexical-only")
    if ret.rerank_failures>before[1]: warn.append("reranker unavailable (:8083) - order is RRF, not cross-encoder")
    if warn: payload["degraded"]=warn
    return json.dumps(payload,ensure_ascii=False,indent=1)

@mcp.tool()
def threejs_rag_status()->str:
    """Return Three.js RAG index statistics, embedding server health and the project sync state."""
    ret=_get(); _prepare(ret)
    payload={"index":ret.store.stats(),
             "embedding_server":{"url":ret.embedder.base_url,**ret.embedder.health()},
             "reranker_server":{"url":ret.reranker.base_url,**ret.reranker.health()} if ret.reranker else {"status":"disabled"},
             "project":project_sync.project_status(PROFILE,store=ret.store),
             "three_version":__import__('threejs.config',fromlist=['THREE_VERSION']).THREE_VERSION}
    return json.dumps(payload,ensure_ascii=False,indent=1)

def _warm():
    try:
        ret=_get(); _prepare(ret); ret.store.preload()
    except Exception:
        pass

def main():
    threading.Thread(target=_warm,name="rag-prepare",daemon=True).start()
    mcp.run(transport="stdio")

if __name__=="__main__": main()

#!/usr/bin/env python
"""Bring the RAG runtime up for the active project before an agent session starts.

One command, shared by every launcher (`agent.cmd`, `pi` shim, `pi-here.cmd`,
`run_pi.py`, `ask.cmd`):

1. make sure the shared embedder (:8081) and reranker (:8083) are running -
   `ragcore.services` spawns `cmd\\serve-embed.cmd` / `cmd\\serve-rerank.cmd` if not;
2. incrementally index the active project as `source=project` in the DB of the engine
   that owns it (threejs / godot / roblox), and record `project_root` in the DB meta.

The MCP servers call the same two functions on their own (for external clients such as
WorkBuddy that never run a launcher), so this script is an optimisation for internal
pi: the first search already has everything hot instead of waiting for the server's
background prepare.

    python tools/rag_sync.py                       # pointer + services + project
    python tools/rag_sync.py --project projects/three/kidmenator
    python tools/rag_sync.py --no-services --quiet
    python tools/rag_sync.py --no-project          # only the servers
    python tools/rag_sync.py --engine godot --project projects/godot/my_game --force
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from project_layout import (  # noqa: E402
    engine_of_dir,
    find_project,
    nearest_engine,
    normalise_engine,
    repo_rel,
    resolve_project_dir,
)
from ragcore import project_sync, services  # noqa: E402

POINTER = ROOT / "data" / "active_project.txt"


def _project_from_path(raw: str) -> tuple[Path, str] | None:
    """Resolve a CLI project argument (path, repo-relative path, bare name, subfolder)."""
    p = Path(raw).expanduser()
    candidates = [p] if p.is_absolute() else [Path.cwd() / p, ROOT / p]
    hit = next((c for c in candidates if c.is_dir()), None)
    if hit is None:
        found = find_project(raw, ROOT)
        if found is None:
            return None
        hit = found
    hit = hit.resolve()
    marker, engine = nearest_engine(hit, ROOT)
    if engine is None:
        own = engine_of_dir(hit)
        if own:
            marker, engine = hit, own
    eng = normalise_engine(engine) if engine else "threejs"
    proj = resolve_project_dir(marker, hit, eng) if marker else hit
    return proj.resolve(), eng


def _write_pointer(proj: Path) -> None:
    try:
        POINTER.parent.mkdir(parents=True, exist_ok=True)
        POINTER.write_text(repo_rel(proj), encoding="utf-8")
    except OSError as exc:
        print(f"[rag] WARN: cannot write {POINTER}: {exc}", file=sys.stderr)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Ensure RAG servers and active project index.")
    ap.add_argument("--engine", default="", help="threejs | godot | roblox (default: from project)")
    ap.add_argument("--project", default="", help="project path or bare name")
    ap.add_argument("--no-services", action="store_true", help="do not probe/start embed+rerank")
    ap.add_argument("--no-project", action="store_true", help="do not index the project")
    ap.add_argument("--force", action="store_true", help="re-chunk project files ignoring mtime/sha")
    ap.add_argument("--timeout", type=float, default=60.0, help="seconds to wait for servers")
    ap.add_argument("--quiet", action="store_true", help="only warnings and the project line")
    a = ap.parse_args(argv)

    project: Path | None = None
    engine = normalise_engine(a.engine) if a.engine else ""

    if a.project:
        resolved = _project_from_path(a.project)
        if resolved is None:
            print(f"[rag] ERROR: project not found: {a.project!r}", file=sys.stderr)
            return 2
        project, proj_engine = resolved
        if not engine:
            engine = proj_engine
        if project == ROOT.resolve():
            # `pi-here.cmd` at the repo root: there is no project to point at.
            project = None
        else:
            _write_pointer(project)
    else:
        active = project_sync.active_project()
        if active and active.get("exists"):
            project = Path(active["path"])
            if not engine:
                engine = active.get("engine") or "threejs"
        elif active and not active.get("exists"):
            print(f"[rag] WARN: active project is stale: {active.get('raw')}", file=sys.stderr)

    if not engine:
        engine = "threejs"

    rc = 0
    if not a.no_services:
        res = services.ensure_services(timeout=a.timeout)
        emb, rr = res["embed"], res["rerank"] or {}
        if not emb["ok"]:
            rc = 1
            print(f"[rag] WARN: embed :8081 unavailable - RAG is lexical-only "
                  f"({emb.get('error')})", file=sys.stderr)
        elif not a.quiet:
            state = "started" if emb.get("started") else "ok"
            rr_state = ("started" if rr.get("started") else "ok") if rr.get("ok") else "down (optional)"
            print(f"[rag] services: embed {state}  rerank {rr_state}")
        elif not rr.get("ok"):
            print(f"[rag] WARN: reranker :8083 unavailable - order is RRF "
                  f"({rr.get('error')})", file=sys.stderr)

    if not a.no_project and project is not None:
        profile = project_sync.load_profile(engine)
        active = project_sync.active_project()
        if active and active.get("exists") and active.get("engine") == profile.name:
            out = project_sync.ensure_project_indexed(profile, active=active, force=a.force,
                                                      interval=0.0)
        elif active and active.get("exists"):
            out = {"status": "other_engine", "active_engine": active.get("engine")}
        else:
            out = {"status": "no_project"}
        status = out.get("status")
        if status in ("indexed", "unchanged"):
            if not a.quiet or status == "indexed":
                print(f"[rag] project : {out.get('project_rel')} ({engine}) "
                      f"{'indexed' if status == 'indexed' else 'up to date'} - "
                      f"{out.get('chunks', 0)} new chunks, {out.get('scanned', 0)} files")
            if out.get("vector_error"):
                print(f"[rag] WARN: project vectors not repaired: {out['vector_error']}",
                      file=sys.stderr)
        elif status == "other_engine":
            if not a.quiet:
                print(f"[rag] project : active project belongs to {out.get('active_engine')}, "
                      f"skipping {engine} project index")
        elif status == "error":
            rc = 1
            print(f"[rag] WARN: project index failed: {out.get('error')}", file=sys.stderr)
    return rc


if __name__ == "__main__":
    raise SystemExit(main())

"""Auto-start the shared RAG model servers (`:8081` embedder, `:8083` reranker).

Why this exists
---------------
The RAG stack degrades silently by design: with the embedding server down every search
is lexical-only and with the reranker down the order is plain RRF. Both are *shared* by
all three engines (one bge-m3, one bge-reranker for threejs / godot / roblox), and until
now nothing except `serve-all.cmd` started them. A session on a cloud model never runs
`serve-all.cmd`, so the RAG answered from BM25 and told nobody.

This module is the one place that knows how to bring them up:

* probe `/health` - "ok" means ready, anything else means down/loading;
* if down, spawn the existing `cmd\\serve-embed.cmd` / `cmd\\serve-rerank.cmd` in a
  separate console window (the same way `serve-all.cmd` does), so there is still one
  source of truth for the llama.cpp flags;
* serialise the spawn across processes with a lock file - WorkBuddy starts several MCP
  servers at once and three of them would otherwise race to open the same port;
* cache the outcome briefly so a search loop does not pay a probe + retry every call.

`GS_RAG_AUTOSTART=0` disables spawning (probe only) - useful for tests/CI and for a
machine where the servers are managed by hand.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from contextlib import contextmanager
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

#: Shared by every engine stack. A stack config may override the port (env var in tests),
#: so callers pass their `config` module and we read the attributes when present.
DEFAULT_PORTS = {"embed": 8081, "rerank": 8083}
SCRIPTS = {"embed": "serve-embed.cmd", "rerank": "serve-rerank.cmd"}
LOG_FILES = {"embed": "embed-server.log", "rerank": "rerank-server.log"}

#: Path of the cross-process spawn lock. Module-level so tests can redirect it.
LOCK_PATH = REPO / "data" / "rag-services.lock"

_OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))
_CACHE: dict[str, dict] = {}
_CACHE_LOCK = threading.RLock()
_KIND_LOCKS = {k: threading.RLock() for k in ("embed", "rerank")}
_SPAWN_LOCK = threading.RLock()


def _autostart_enabled() -> bool:
    raw = os.environ.get("GS_RAG_AUTOSTART", "1").strip().lower()
    return raw not in ("0", "false", "no", "off")


def _port(kind: str, config=None) -> int:
    attr = {"embed": "EMBED_PORT", "rerank": "RERANK_PORT"}[kind]
    try:
        return int(getattr(config, attr))
    except (AttributeError, TypeError, ValueError):
        return DEFAULT_PORTS[kind]


def _base_url(kind: str, config=None) -> str:
    attr = {"embed": "EMBED_BASE_URL", "rerank": "RERANK_BASE_URL"}[kind]
    url = getattr(config, attr, "") if config is not None else ""
    return (url or f"http://127.0.0.1:{_port(kind, config)}").rstrip("/")


def _port_open(port: int, host: str = "127.0.0.1", timeout: float = 0.4) -> bool:
    import socket

    s = socket.socket()
    s.settimeout(timeout)
    try:
        return s.connect_ex((host, port)) == 0
    finally:
        s.close()


def probe_health(kind: str, config=None, timeout: float = 1.5) -> str:
    """`ok` (ready), `loading` (port answers but model still loading) or `down`."""
    url = _base_url(kind, config) + "/health"
    try:
        with _OPENER.open(url, timeout=timeout) as r:
            try:
                data = json.loads(r.read().decode("utf-8", "replace"))
            except ValueError:
                return "ok" if r.status == 200 else "loading"
            status = str(data.get("status", "")).lower()
            return "ok" if status == "ok" else "loading"
    except urllib.error.HTTPError:
        # llama-server answers 503 with a JSON body while the model loads.
        return "loading"
    except Exception:  # noqa: BLE001
        return "down"


@contextmanager
def _spawn_lock(timeout: float = 15.0, stale: float = 180.0):
    """Cross-process lock around the probe -> spawn decision.

    A file lock (O_CREAT|O_EXCL) rather than msvcrt so the same code works from Git Bash
    and from the stdio MCP servers. If the lock cannot be taken in time we proceed
    anyway: the port check inside still prevents the common double-spawn, and a stuck
    launcher is worse than a rare race.
    """
    path = Path(LOCK_PATH)
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        yield
        return
    fd = None
    deadline = time.monotonic() + timeout
    while True:
        try:
            fd = os.open(str(path), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            try:
                os.write(fd, str(os.getpid()).encode())
            except OSError:
                pass
            break
        except FileExistsError:
            try:
                if time.time() - path.stat().st_mtime > stale:
                    path.unlink(missing_ok=True)
                    continue
            except OSError:
                pass
            if time.monotonic() >= deadline:
                break
            time.sleep(0.15)
        except OSError:
            break
    try:
        yield
    finally:
        if fd is not None:
            try:
                os.close(fd)
            except OSError:
                pass
            try:
                path.unlink(missing_ok=True)
            except OSError:
                pass


def _missing_prerequisites(kind: str) -> list[str]:
    """Files `serve-embed.cmd` / `serve-rerank.cmd` need. Empty list = ready to spawn."""
    import model_paths

    missing = []
    llama = REPO / "bin" / "llama" / "llama-server.exe"
    if not llama.is_file():
        missing.append(str(llama))
    model = model_paths.embed_gguf() if kind == "embed" else model_paths.rerank_gguf()
    if model is None or not Path(model).is_file():
        missing.append(model_paths.EMBED_NAME if kind == "embed" else model_paths.RERANK_NAME)
    script = REPO / "cmd" / SCRIPTS[kind]
    if not script.is_file():
        missing.append(str(script))
    return missing


def _spawn(kind: str) -> None:
    """Start `cmd\\serve-<kind>.cmd` hidden in the background, logging to `logs/`.

    No console window: auto-start happens on any agent/MCP call and popping two cmd
    windows mid-work is intrusive. Output goes to `logs/embed-server.log` /
    `logs/rerank-server.log` (appended), so a failed load is still diagnosable.

    CREATE_BREAKAWAY_FROM_JOB (0x01000000) + CREATE_NEW_PROCESS_GROUP (0x00000200):
    the launcher may itself sit in a Job Object with KILL_ON_JOB_CLOSE (the stdio
    MCP SDK does this, and so do tool runners). Without breakaway the llama-server
    dies the moment the launcher exits, which is exactly what happened before.
    Breakaway is ignored when the parent is not in a job, so a plain terminal is
    unaffected; if a job forbids breakaway CreateProcess raises OSError and we
    fall back to a plain hidden spawn.
    """
    script = REPO / "cmd" / SCRIPTS[kind]
    log_path = REPO / "logs" / LOG_FILES[kind]
    log_path.parent.mkdir(parents=True, exist_ok=True)
    comspec = os.environ.get("COMSPEC", "cmd.exe")
    with log_path.open("ab") as log:
        log.write(f"\n--- {time.strftime('%Y-%m-%d %H:%M:%S')} autostart {kind} ---\n".encode())
        log.flush()
        kwargs = dict(cwd=str(REPO), stdin=subprocess.DEVNULL, stdout=log,
                      stderr=subprocess.STDOUT)
        if os.name == "nt":
            base = getattr(subprocess, "CREATE_NO_WINDOW", 0)
            try:
                subprocess.Popen([comspec, "/c", str(script)],
                                 creationflags=base | 0x01000000 | 0x00000200, **kwargs)
            except OSError:
                subprocess.Popen([comspec, "/c", str(script)], creationflags=base, **kwargs)
        else:
            subprocess.Popen([comspec, "/c", str(script)], **kwargs)


def ensure_service(kind: str, config=None, timeout: float = 60.0, throttle: float = 3.0,
                   force: bool = False, autostart: bool | None = None) -> dict:
    """Make sure one server answers `/health`; spawn it if it does not.

    Returns `{"kind", "ok", "status", "url", "started", "error"}`. Never raises for a
    missing model or a failed spawn - the caller (MCP server / launcher) degrades or
    warns, it does not crash a session.
    """
    def _cached() -> dict | None:
        now = time.monotonic()
        with _CACHE_LOCK:
            cached = _CACHE.get(kind)
            if cached and not force:
                age = now - cached["_ts"]
                if cached["ok"] and age < throttle:
                    return dict({k: v for k, v in cached.items() if k != "_ts"},
                                started=False)
                if not cached["ok"] and age < max(throttle, 10.0):
                    return dict({k: v for k, v in cached.items() if k != "_ts"},
                                started=False)
            return None

    def _store(res: dict) -> dict:
        with _CACHE_LOCK:
            _CACHE[kind] = dict(res, _ts=time.monotonic())
        return {k: v for k, v in res.items() if k != "_ts"}

    hit = _cached()
    if hit is not None:
        return hit

    # Per-kind lock: embed and rerank are brought up in parallel threads, but two
    # concurrent calls for the SAME kind must not both spawn.
    with _KIND_LOCKS[kind]:
        hit = _cached()
        if hit is not None:
            return hit

        url = _base_url(kind, config)
        port = _port(kind, config)
        status = probe_health(kind, config)
        if status == "ok":
            return _store({"kind": kind, "ok": True, "status": "ok", "url": url,
                           "started": False, "error": None})

        if autostart is None:
            autostart = _autostart_enabled()

        started = False
        err = None
        if autostart:
            with _SPAWN_LOCK, _spawn_lock():
                # Re-probe under the lock: another process may have spawned it while we
                # were waiting for the lock, and a second llama-server on a busy port
                # dies silently while the first keeps answering.
                if probe_health(kind, config) != "ok" and not _port_open(port):
                    missing = _missing_prerequisites(kind)
                    if missing:
                        err = "missing: " + ", ".join(missing)
                    else:
                        try:
                            _spawn(kind)
                            started = True
                        except Exception as exc:  # noqa: BLE001
                            err = f"spawn failed: {type(exc).__name__}: {exc}"
        elif status == "down":
            err = "server is down (autostart disabled)"

        if err is None and (started or status == "loading" or _port_open(port)):
            deadline = time.monotonic() + max(0.0, timeout)
            while time.monotonic() < deadline:
                status = probe_health(kind, config)
                if status == "ok":
                    break
                time.sleep(0.5)
            else:
                status = probe_health(kind, config)
            if status != "ok":
                err = f"server did not become ready within {int(timeout)}s"
        elif err is None:
            err = "server is not listening"

        return _store({"kind": kind, "ok": err is None, "status": status, "url": url,
                       "started": started, "error": err})


def ensure_services(config=None, timeout: float = 60.0, include_rerank: bool = True,
                    force: bool = False) -> dict:
    """Bring both servers up (concurrently) and return their statuses.

    `ok` reflects the embedder only - the reranker is an accelerator, not a dependency.
    """
    kinds = ["embed"] + (["rerank"] if include_rerank else [])
    results: dict[str, dict] = {}
    if len(kinds) == 1:
        results[kinds[0]] = ensure_service(kinds[0], config, timeout=timeout, force=force)
    else:
        with ThreadPoolExecutor(max_workers=len(kinds)) as ex:
            futs = {ex.submit(ensure_service, k, config, timeout, 3.0, force): k for k in kinds}
            for fut in as_completed(futs):
                results[futs[fut]] = fut.result()
    return {"embed": results["embed"], "rerank": results.get("rerank"),
            "ok": bool(results["embed"]["ok"])}


def reset_cache() -> None:
    """Drop the in-process status cache (tests, or after a manual restart)."""
    with _CACHE_LOCK:
        _CACHE.clear()

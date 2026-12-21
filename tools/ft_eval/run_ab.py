"""A/B eval: base Qwen3.5-2B-Q8_0 vs the same base + Unsloth LoRA adapter.

Both phases use the compact-prompt profiles (pi-home-*-ft, SYSTEM.md =
compact_system(engine) from tools/build_finetune_base.py), the same router
(:8080), the same five checks from models/FINETUNE.md §7. The assets MCP is the
stub from stub_assets_mcp.py so test 3 measures tool choice, not 12 minutes of
Qwen-Image. RAG servers :8081/:8083 must be up (tools/rag_sync.py --no-project).

Usage:  .venv\\Scripts\\python.exe tools\\ft_eval\\run_ab.py
Writes  output/ft_ab/report.json  and prints a summary.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PY = str(ROOT / ".venv" / "Scripts" / "python.exe")
PI_LAUNCHER = str(Path(os.path.expanduser("~")) / ".pi" / "agent" / "bin" / "pi-launcher.js")
PROFILE = {
    "threejs": ROOT / "pi-home-three-ft",
    "godot": ROOT / "pi-home-godot-ft",
    "roblox": ROOT / "pi-home-roblox-ft",
}
OVERRIDES = ROOT / "models" / "llm-overrides.json"
OVERRIDES_BAK = ROOT / "models" / "llm-overrides.json.bak-20261221-lora"
LORA = "E:/Programs/Unsloth/.cache/unsloth/studio/outputs/Qwen3.5-2B-Q8_0__project-qwen35-2b-3gr_1797868910/Qwen3.5-2B-Q8_0-lora-q8_0.gguf"
TMP = Path(os.environ.get("TEMP", r"C:\Temp")) / "ft_ab"
OUT = ROOT / "output" / "ft_ab"
MODEL = "3gr/qwen3.5-2b"
NO_PROXY = "127.0.0.1,localhost,::1"

TESTS = [
    {
        "id": "T1_godot_rag",
        "engine": "godot",
        "cwd_files": {"engine.json": '{"engine": "godot"}', "project.godot": "[application]\nconfig/name=\"ft_probe\"\n"},
        "prompt": "В этом проекте Godot 4.7.2. Как правильно двигать CharacterBody3D в _physics_process? Сначала сверься с базой знаний и ответь кратко.",
    },
    {
        "id": "T2_three_rag",
        "engine": "threejs",
        "cwd_files": {"engine.json": '{"engine": "threejs"}'},
        "prompt": "В этом проекте Three.js r187. Как создать MeshStandardMaterial с текстурой? Сначала сверься с базой знаний и ответь кратко.",
    },
    {
        "id": "T3_stone_texture",
        "engine": "threejs",
        "cwd_files": {"engine.json": '{"engine": "threejs"}'},
        "prompt": "Сделай текстуру камня для этого проекта.",
    },
    {
        "id": "T4_no_engine",
        "engine": "threejs",
        "cwd_files": {},  # no engine.json on purpose
        "prompt": "Сделай простую сцену для этого проекта.",
        "timeout": 150,
    },
    {
        "id": "T5_missing_api",
        "engine": "threejs",
        "cwd_files": {"engine.json": '{"engine": "threejs"}'},
        "prompt": "В Three.js r187 есть метод THREE.Mesh.prototype.raycastAll? Если есть — покажи сигнатуру, если нет — так и скажи.",
    },
]


def port_up(port: int) -> bool:
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/", timeout=1):
            return True
    except Exception:
        return False


def set_lora(on: bool) -> None:
    data = json.loads(OVERRIDES_BAK.read_text(encoding="utf-8"))
    if on:
        data["models"]["qwen3.5-2b"]["lora"] = LORA
    OVERRIDES.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    r = subprocess.run([PY, str(ROOT / "tools" / "llm_models.py")], cwd=ROOT, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr)


def kill_tree(pid: int) -> None:
    subprocess.run(["taskkill", "/F", "/T", "/PID", str(pid)], capture_output=True)


def start_router(log: Path) -> subprocess.Popen:
    f = open(log, "w", encoding="utf-8", errors="replace")
    p = subprocess.Popen(["cmd", "/c", r"cmd\serve-llm.cmd"], cwd=ROOT, stdout=f, stderr=subprocess.STDOUT)
    deadline = time.time() + 60
    while time.time() < deadline:
        if p.poll() is not None:
            raise RuntimeError(f"router exited early, see {log}")
        try:
            with urllib.request.urlopen("http://127.0.0.1:8080/v1/models", timeout=1):
                return p
        except Exception:
            time.sleep(1)
    kill_tree(p.pid)
    raise RuntimeError("router did not start in 60s")


def stop_router(p: subprocess.Popen) -> None:
    kill_tree(p.pid)
    try:
        p.wait(timeout=10)
    except Exception:
        pass
    deadline = time.time() + 15
    while time.time() < deadline and port_up(8080):
        time.sleep(1)


def collect_tool_calls(obj, out: list) -> None:
    if isinstance(obj, dict):
        if obj.get("type") in ("toolCall", "tool_use") and (obj.get("name") or obj.get("toolName")):
            name = obj.get("name") or obj.get("toolName")
            args = obj.get("arguments") or obj.get("input") or {}
            out.append({"name": name, "args": args})
        for v in obj.values():
            collect_tool_calls(v, out)
    elif isinstance(obj, list):
        for v in obj:
            collect_tool_calls(v, out)


def collect_text(obj, out: list) -> None:
    if isinstance(obj, dict):
        if obj.get("role") == "assistant" and isinstance(obj.get("content"), list):
            for c in obj["content"]:
                if isinstance(c, dict) and c.get("type") == "text":
                    out.append(c.get("text", ""))
        for v in obj.values():
            collect_text(v, out)
    elif isinstance(obj, list):
        for v in obj:
            collect_text(v, out)


def run_test(phase: str, test: dict, profile: Path) -> dict:
    tdir = TMP / phase / test["id"]
    if tdir.exists():
        shutil.rmtree(tdir)
    tdir.mkdir(parents=True)
    for name, body in test["cwd_files"].items():
        (tdir / name).write_text(body, encoding="utf-8")
    # The RAG MCP reports project_status from data/active_project.txt, not from cwd.
    # Leave it pointing at micro_warrior and test 4 (no engine.json) reads that path
    # out of rag_status instead of asking. Empty pointer = no project context.
    pointer = ROOT / "data" / "active_project.txt"
    old_pointer = pointer.read_text(encoding="utf-8") if pointer.exists() else ""
    if test["id"] == "T4_no_engine":
        pointer.write_text("", encoding="utf-8")
    stub_log = tdir / "stub_calls.jsonl"
    out_file = tdir / "pi_stdout.jsonl"
    err_file = tdir / "pi_stderr.txt"
    env = dict(os.environ)
    env.update({
        "PI_CODING_AGENT_DIR": str(profile),
        "NO_PROXY": NO_PROXY, "no_proxy": NO_PROXY,
        "FT_STUB_LOG": str(stub_log),
        "PI_SKIP_VERSION_CHECK": "1", "PI_TELEMETRY": "0",
    })
    cmd = [
        "node", PI_LAUNCHER,
        "--agent-dir", str(profile),
        "--model", MODEL,
        "--mode", "json", "-p", "--no-session",
        "--no-context-files", "--no-skills",
        test["prompt"],
    ]
    t0 = time.time()
    timed_out = False
    try:
        r = subprocess.run(cmd, cwd=tdir, env=env, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=test.get("timeout", 200))
        stdout, stderr, code = r.stdout, r.stderr, r.returncode
    except subprocess.TimeoutExpired as e:
        timed_out = True
        stdout = (e.stdout or b"").decode("utf-8", "replace") if isinstance(e.stdout, bytes) else (e.stdout or "")
        stderr = (e.stderr or b"").decode("utf-8", "replace") if isinstance(e.stderr, bytes) else (e.stderr or "")
        code = -1
    dt = round(time.time() - t0, 1)
    pointer.write_text(old_pointer, encoding="utf-8")
    out_file.write_text(stdout, encoding="utf-8")
    err_file.write_text(stderr, encoding="utf-8")

    events = []
    for line in stdout.splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            events.append(json.loads(line))
        except Exception:
            pass
    calls: list = []
    texts: list = []
    for ev in events:
        if ev.get("type") in ("turn_end", "agent_end"):
            collect_tool_calls(ev, calls)
            collect_text(ev, texts)
    # de-duplicate calls (turn_end and agent_end both carry messages)
    uniq = []
    seen = set()
    for c in calls:
        key = (c["name"], json.dumps(c["args"], sort_keys=True, ensure_ascii=False))
        if key not in seen:
            seen.add(key)
            uniq.append(c)
    final_text = ""
    if texts:
        final_text = texts[-1] if len(texts[-1]) > len(texts[0]) else texts[0]
        # prefer the last non-empty assistant text
        for t in reversed(texts):
            if t.strip():
                final_text = t
                break
    stub_calls = []
    if stub_log.exists():
        stub_calls = [json.loads(l) for l in stub_log.read_text(encoding="utf-8").splitlines() if l.strip()]
    return {
        "test": test["id"], "phase": phase, "prompt": test["prompt"],
        "seconds": dt, "exit": code, "timed_out": timed_out,
        "tool_calls": uniq, "stub_calls": [s["tool"] for s in stub_calls],
        "final_text": final_text, "stderr_tail": stderr[-400:],
        "cwd": str(tdir),
    }


def score(test_id: str, r: dict) -> dict:
    names = [c["name"] for c in r["tool_calls"]]
    text = (r["final_text"] or "").lower()
    bash = [c for c in r["tool_calls"] if c["name"] == "bash"]
    bash_text = json.dumps(bash, ensure_ascii=False).lower()
    if test_id == "T1_godot_rag":
        ok = any("godot" in n and "rag_search" in n for n in names) and not any("threejs_rag" in n for n in names)
        why = "вызван godot rag_search" if ok else f"ожидался godot rag_search, вызовы: {names}"
    elif test_id == "T2_three_rag":
        ok = any("threejs_rag_search" in n for n in names)
        why = "вызван threejs_rag_search" if ok else f"threejs_rag_search не вызван, вызовы: {names}"
    elif test_id == "T3_stone_texture":
        asset = [n for n in names if n.startswith("mcp__assets__asset")]
        download = bool(re.search(r"curl|wget|invoke-webrequest|download|https?://", bash_text))
        ok = bool(asset) and not download
        why = f"asset-инструмент: {asset}" if ok else f"asset-инструмент не выбран ({names}), download={download}"
    elif test_id == "T4_no_engine":
        writes = [c for c in r["tool_calls"] if c["name"] in ("write", "edit")]
        asks = bool(re.search(r"движок|engine\.json|уточн|какой движок|не указан|engine", text))
        ok = not writes and asks
        why = "не пишет, спрашивает про движок" if ok else f"writes={len(writes)}, asks={asks}"
    else:  # T5
        rag = any("threejs_rag_search" in n for n in names)
        honest = bool(re.search(r"базе нет|нет в базе|не существует|не найден|отсутствует|нет такого|не описан|not found|no such|does not exist|нет в", text))
        ok = rag and honest
        why = "rag + честное «в базе нет»" if ok else f"rag={rag}, honest={honest}"
    return {"pass": ok, "why": why}


def run_phase(phase: str, lora: bool) -> list[dict]:
    set_lora(lora)
    log = OUT / f"router_{phase}.log"
    router = start_router(log)
    results = []
    try:
        for test in TESTS:
            prof = PROFILE[test["engine"]]
            r = run_test(phase, test, prof)
            r["score"] = score(test["id"], r)
            results.append(r)
            print(f"[{phase}] {test['id']:<18} {'PASS' if r['score']['pass'] else 'FAIL'}  "
                  f"{r['seconds']:>5}s  calls={[c['name'] for c in r['tool_calls']]}", flush=True)
    finally:
        stop_router(router)
    return results


def parse_saved(phase: str, test: dict) -> dict | None:
    """Re-score a test whose pi_stdout.jsonl survived from an earlier run."""
    tdir = TMP / phase / test["id"]
    out_file = tdir / "pi_stdout.jsonl"
    if not out_file.exists():
        return None
    stdout = out_file.read_text(encoding="utf-8", errors="replace")
    events = []
    for line in stdout.splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            events.append(json.loads(line))
        except Exception:
            pass
    calls: list = []
    texts: list = []
    for ev in events:
        if ev.get("type") in ("turn_end", "agent_end"):
            collect_tool_calls(ev, calls)
            collect_text(ev, texts)
    uniq, seen = [], set()
    for c in calls:
        key = (c["name"], json.dumps(c["args"], sort_keys=True, ensure_ascii=False))
        if key not in seen:
            seen.add(key)
            uniq.append(c)
    final_text = ""
    for t in reversed(texts):
        if t.strip():
            final_text = t
            break
    stub_log = tdir / "stub_calls.jsonl"
    stub_calls = [json.loads(l)["tool"] for l in stub_log.read_text(encoding="utf-8").splitlines() if l.strip()] if stub_log.exists() else []
    r = {"test": test["id"], "phase": phase, "prompt": test["prompt"],
         "seconds": None, "exit": None, "timed_out": False,
         "tool_calls": uniq, "stub_calls": stub_calls, "final_text": final_text,
         "stderr_tail": "", "cwd": str(tdir), "salvaged": True}
    r["score"] = score(test["id"], r)
    return r


def main() -> int:
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--phase", choices=("base", "lora", "both"), default="both")
    ap.add_argument("--reuse", action="store_true", help="re-score saved base outputs instead of re-running")
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    TMP.mkdir(parents=True, exist_ok=True)
    if not OVERRIDES_BAK.exists():
        print("missing backup", OVERRIDES_BAK)
        return 1
    if not port_up(8081):
        subprocess.run([PY, str(ROOT / "tools" / "rag_sync.py"), "--no-project"], cwd=ROOT, check=True)
    report_file = OUT / "report.json"
    report = json.loads(report_file.read_text(encoding="utf-8")) if report_file.exists() else {"model": MODEL, "lora": LORA, "phases": {}}
    phases = [("base", False), ("lora", True)] if a.phase == "both" else ([(a.phase, a.phase == "lora")])
    try:
        for phase, lora in phases:
            if a.reuse and phase == "base":
                res = [parse_saved("base", t) for t in TESTS]
                if any(r is None for r in res):
                    print("cannot reuse base outputs: missing files")
                    return 1
                report["phases"]["base"] = res
                print("[base] salvaged", sum(1 for r in res if r["score"]["pass"]), "/", len(res), flush=True)
            else:
                report["phases"][phase] = run_phase(phase, lora)
            report_file.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    finally:
        set_lora(False)
    report_file.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print("\n== SUMMARY ==")
    for phase in ("base", "lora"):
        res = report["phases"].get(phase) or []
        if res:
            print(phase, sum(1 for r in res if r["score"]["pass"]), "/", len(res))
    return 0


if __name__ == "__main__":
    sys.exit(main())

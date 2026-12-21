"""Wiring integrity: launchers, MCP registry, pi profiles, the test runner.

The runtime tests cover RAG, assets and the reliability layer. What they did not
cover is the glue: a `.cmd` pointing at a deleted script, an MCP server whose
`-m module` no longer exists, a pi profile that lost its `SYSTEM.md`, or a test
file nobody runs. All of those stay silent until the exact command is typed.

These checks read the repository only - no servers, no network, no writes.
"""
from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def _cmd_files() -> list[Path]:
    return sorted(ROOT.glob("*.cmd")) + sorted((ROOT / "cmd").glob("*.cmd"))


def _script_refs(line: str) -> list[str]:
    """Relative `.py`/`.cmd`/`.mjs` paths a cmd.exe line actually executes."""
    if re.match(r"\s*(rem\b|::)", line, re.I):
        return []
    if re.match(r"\s*echo\b", line, re.I):
        return []
    out = []
    # "%GS_ROOT%tools\doctor.py"  /  tools\doctor.py  /  roblox\tools\check.py
    pat = re.compile(
        r'"?%GS_ROOT%([^"%\s]+\.(?:py|cmd|mjs))"?'
        r'|(?<!["%\w])((?:tools|roblox|godot|cmd)[\\/][^"\s%]+\.(?:py|cmd|mjs))'
    )
    for m in pat.finditer(line):
        rel = (m.group(1) or m.group(2) or "").strip()
        if not rel or "%" in rel or "*" in rel or "?" in rel:
            continue
        if rel.endswith("local.env.cmd"):
            continue  # machine-local, absent on a fresh clone by design
        out.append(rel.replace("\\", "/"))
    return out


def test_every_launcher_points_at_an_existing_script():
    missing = []
    for f in _cmd_files():
        for lineno, line in enumerate(_read(f).splitlines(), 1):
            for rel in _script_refs(line):
                if not (ROOT / rel).is_file():
                    missing.append(f"{f.relative_to(ROOT).as_posix()}:{lineno} -> {rel}")
    assert not missing, "launchers reference missing files:\n" + "\n".join(missing)


def test_gs_routes_only_to_existing_launchers():
    text = _read(ROOT / "gs.cmd")
    targets = re.findall(r'set "T=([^"]+)"', text)
    assert targets, "gs.cmd has no routes"
    missing = [t for t in targets if not (ROOT / t.replace("\\", "/")).is_file()]
    assert not missing, f"gs.cmd routes to missing files: {missing}"


def test_test_runner_runs_every_test_and_nothing_missing():
    """`cmd/test.cmd` used to list three x_life files that no longer exist, so
    `gs test` always exited 1, and test_rag_eval.py was never run at all."""
    runner = "\n".join(l for l in _read(ROOT / "cmd" / "test.cmd").splitlines()
                       if not re.match(r"\s*rem\b", l, re.I))
    listed = [p.replace("\\", "/") for p in re.findall(r'[\w./\\-]+\.py', runner)]
    missing = [p for p in listed if not (ROOT / p).is_file()]
    assert not missing, f"cmd/test.cmd lists missing files: {missing}"
    wildcard = re.search(r"for\s+%%\w+\s+in\s*\(.*tests\\test_\*\.py", runner)
    on_disk = sorted(p.relative_to(ROOT).as_posix() for p in (ROOT / "tests").glob("test_*.py"))
    if wildcard:
        return
    assert sorted(listed) == on_disk, (
        "cmd/test.cmd is out of step with tests/:\n"
        f"  not run: {sorted(set(on_disk) - set(listed))}\n"
        f"  not on disk: {sorted(set(listed) - set(on_disk))}"
    )


def _module_file(module: str, cwd: Path) -> Path | None:
    rel = Path(*module.split("."))
    for base in (cwd, ROOT, ROOT / "godot", ROOT / "roblox"):
        for cand in (base / rel.with_suffix(".py"), base / rel / "__init__.py"):
            if cand.is_file():
                return cand
    return None


def test_mcp_registry_servers_resolve():
    reg = json.loads(_read(ROOT / "mcp" / "registry.json"))
    servers = reg["servers"]
    assert servers, "registry is empty"
    engines = {"threejs", "godot", "roblox", "any"}
    problems = []
    for name, cfg in servers.items():
        if not cfg.get("description"):
            problems.append(f"{name}: empty description")
        bad = set(cfg.get("engines", ["any"])) - engines
        if bad:
            problems.append(f"{name}: unknown engines {sorted(bad)}")
        if not isinstance((cfg.get("workbuddy") or {}).get("enabled"), bool):
            problems.append(f"{name}: workbuddy.enabled is not a bool")
        args = cfg.get("args", [])
        if "-m" in args:
            mod = args[args.index("-m") + 1]
            cwd = Path(str(cfg.get("cwd", "{repo}")).replace("{repo}", str(ROOT)))
            if not _module_file(mod, cwd):
                problems.append(f"{name}: python module {mod!r} not found")
        cmd = str(cfg.get("command", ""))
        if cmd.endswith(".py") and not Path(cmd).is_file():
            problems.append(f"{name}: script {cmd} not found")
    assert not problems, "mcp/registry.json is broken:\n" + "\n".join(problems)


def test_mcp_sync_renders_every_engine_without_placeholders():
    sys.path.insert(0, str(ROOT / "tools"))
    import mcp_sync  # noqa: PLC0415

    registry = json.loads(_read(ROOT / "mcp" / "registry.json"))
    ph = mcp_sync._placeholders()
    for engine in ("threejs", "godot", "roblox"):
        rendered = mcp_sync.render_pi(registry, engine, ph)
        blob = json.dumps(rendered)
        assert "{repo}" not in blob and "{python}" not in blob, engine
        for name, entry in rendered["mcpServers"].items():
            assert entry["command"] and entry["args"] is not None, (engine, name)
            assert entry["timeout"] > 0, (engine, name)
    wb = mcp_sync.render_workbuddy(registry, ph)
    assert set(wb) == set(registry["servers"]), "workbuddy must expose every server"
    for name, entry in wb.items():
        assert entry["type"] == "stdio", name
        assert "disabled" not in entry or entry["disabled"] is False, name


def test_each_pi_profile_has_its_system_and_mcp_servers():
    sys.path.insert(0, str(ROOT / "tools"))
    import mcp_sync  # noqa: PLC0415

    registry = json.loads(_read(ROOT / "mcp" / "registry.json"))
    expected = {
        "threejs": ("pi-home-three", "threejs-rag"),
        "godot": ("pi-home-godot", "godot"),
        "roblox": ("pi-home-roblox", "rbx-rag"),
    }
    for engine, (dirname, must_have) in expected.items():
        d = ROOT / dirname
        system = d / "SYSTEM.md"
        assert system.is_file() and system.stat().st_size > 200, f"{dirname}/SYSTEM.md missing"
        for name in ("settings.json", "mcp.json"):
            json.loads(_read(d / name))  # must parse
        # mcp.json must agree with the registry for this engine
        current = json.loads(_read(d / "mcp.json")).get("mcpServers", {})
        want = mcp_sync.render_pi(registry, engine, mcp_sync._placeholders())["mcpServers"]
        assert must_have in want, f"{must_have} not assigned to {engine}"
        assert must_have in current, f"{dirname}/mcp.json lost {must_have} - run gs mcp-sync"
        missing = sorted(set(want) - set(current))
        assert not missing, f"{dirname}/mcp.json missing {missing} - run gs mcp-sync"


def test_every_pi_profile_has_valid_json():
    for d in sorted(ROOT.glob("pi-home*")):
        if not d.is_dir():
            continue
        for name in ("settings.json", "mcp.json", "models.json"):
            p = d / name
            if p.exists():
                json.loads(_read(p))
        if d.name != "pi-home":  # the bare default profile has no SYSTEM.md
            assert (d / "SYSTEM.md").is_file(), f"{d.name}/SYSTEM.md missing"


def test_extension_stubs_resolve_to_the_shared_code():
    stubs = sorted(ROOT.glob("pi-home-*/extensions/*.ts"))
    assert stubs, "no extension stubs found"
    for stub in stubs:
        text = _read(stub)
        m = re.search(r'from\s+"(\.\./\.\./pi-extensions/[^"]+)"', text)
        assert m, f"{stub}: no re-export of pi-extensions/"
        target = (stub.parent / m.group(1)).resolve()
        assert target.is_file(), f"{stub} -> missing {target}"
        assert (ROOT / "pi-extensions" / target.name).is_file()


def test_model_roots_are_derived_not_hardcoded():
    import model_paths  # noqa: PLC0415

    root = model_paths.models_root()
    assert root.is_absolute()
    assert "E:" not in str(root).upper() or os.environ.get("GS_MODELS_ROOT"), root
    # the neutral shared variable wins over the repo default but not over GS_MODELS_ROOT
    saved = {k: os.environ.pop(k, None) for k in ("GS_MODELS_ROOT", "LOCAL_LLM_MODELS")}
    try:
        os.environ["GS_MODELS_ROOT"] = str(ROOT / "models")
        assert model_paths.models_root() == (ROOT / "models").resolve()
    finally:
        for k, v in saved.items():
            if v is not None:
                os.environ[k] = v
            else:
                os.environ.pop(k, None)


def test_engine_markers_exist_for_all_three_stacks():
    for folder in ("three", "godot", "roblox"):
        marker = ROOT / "projects" / folder / "engine.json"
        assert marker.is_file(), f"missing engine marker {marker}"
        json.loads(_read(marker))


def test_pi_launch_plan_picks_the_engine_profile():
    sys.path.insert(0, str(ROOT / "tools"))
    import pi_launch  # noqa: PLC0415

    saved = os.environ.pop("PI_CODING_AGENT_DIR", None)
    try:
        info = pi_launch.plan(ROOT / "projects" / "three", [])
        assert info["engine"] == "threejs", info
        assert Path(info["profile"]).name == "pi-home-three", info
        assert info["project_rel"].startswith("projects/three"), info
    finally:
        if saved is not None:
            os.environ["PI_CODING_AGENT_DIR"] = saved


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

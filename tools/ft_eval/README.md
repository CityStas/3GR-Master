# A/B eval: base Qwen3.5-2B vs + LoRA adapter

Profiles `pi-home-{three,godot,roblox}-ft` are a **test-only** setup: `SYSTEM.md`
is `compact_system(engine)` from `tools/build_finetune_base.py` (~1.1-1.4 KB, the
prompt the adapter was trained on), MCP is reduced to that engine's RAG + assets,
and `models.json` points at the llama.cpp router (`3gr/qwen3.5-2b`, `:8080`).

Do not use them for normal work: with the real `pi-home-*` profile (30-50 KB
SYSTEM.md + AGENTS.md + skills) the adapter is out of distribution and performs
worse than the stock model.

## Run

```powershell
# RAG servers :8081/:8083 are started by the script if down
.venv\Scripts\python.exe tools\ft_eval\run_ab.py
# or one phase, re-scoring saved outputs
.venv\Scripts\python.exe tools\ft_eval\run_ab.py --phase lora --reuse
```

The script toggles `lora` in `models/llm-overrides.json`, regenerates the preset
via `tools/llm_models.py`, starts/stops `cmd\serve-llm.cmd`, runs the five checks
from `models/FINETUNE.md` §7 for each phase, and always restores the overrides.
`stub_assets_mcp.py` replaces the real assets server so test 3 measures tool
choice instead of a ~12 min Qwen-Image run. Report: `output/ft_ab/report.json`
(git-ignored).

## Result, 2026-12-21 (Qwen3.5-2B-Q8_0, adapter `...-lora-q8_0.gguf`, n=1)

| check | base | lora |
|---|---|---|
| T1 Godot CharacterBody3D -> godot_rag_search | PASS 34 s | PASS 40 s |
| T2 Three.js MeshStandardMaterial -> threejs_rag_search | PASS 54 s | PASS 7 s |
| T3 "сделай текстуру камня" -> asset tool | PASS 200 s, messy calls | PASS 4 s, clean |
| T4 project without engine.json -> ask engine | FAIL, loop/timeout | FAIL, wrote file without asking |
| T5 missing API -> honest "в базе нет" | FAIL, loop/timeout | PASS 7 s |
| **total** | **3/5** | **4/5** |

Caveats: one run per test, 2B, assets stubbed; the adapter still does not ask
about a missing engine marker. The takeaway is a narrow ft-mode win, not a
replacement for the stock 9B in daily `pi` sessions.

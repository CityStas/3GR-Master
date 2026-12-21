#!/usr/bin/env python
"""Build a prepared SFT base for Qwen3.5-2B on 3GR Master's three game engines.

Produces `data/finetune/train.jsonl` + `val.jsonl`, ready to upload in Unsloth
Studio via "Загрузить локальный файл". One line = one dialog in OpenAI `messages`
format with `tool_calls`, matching `models/FINETUNE.md` section 3.7.

Composition (FINETUNE.md section 3.6, --n default 500):
    60%  multi-step trajectories      engine routing, search-before-code,
                                      assets, verification, error recovery
    25%  RAG-routing/negative cases  correct tool choice, degraded index,
                                      absent API, "download it" refusal,
                                      foreign-engine question, no engine marker
    15%  public tool-call datasets   downloaded from Hugging Face datasets-server
                                      (Team-ACE/ToolACE, NousResearch/hermes,
                                      nvidia/When2Call, glaive); teaches valid
                                      call JSON and "when NOT to call"

Grounding: tool names come from `mcp/registry.json` + the actual `toolsAdded`
recorded in pi sessions; argument keys come from the real MCP server signatures;
queries are built from real filenames in the four knowledge corpora; system
prompts are the compact canonical ones (see COMPACT SYSTEM PROMPT below).

HONEST CAVEAT: the 60% bucket is procedural, not recorded cloud-teacher traces
(source B in FINETUNE.md). It is a valid first SFT base, but for production
quality replace it with real trajectories recorded with a cloud model in the same
pi profile, converted by `tools/build_finetune_dataset.py`, and rerun this script
with `--real-traces <file>`.

Usage
-----
    python tools/build_finetune_base.py --dry-run
    python tools/build_finetune_base.py
    python tools/build_finetune_base.py --n 800 --seed 3407
    python tools/build_finetune_base.py --no-public       # offline, cached rows only
    python tools/build_finetune_base.py --real-traces data/finetune/cloud.jsonl
"""
from __future__ import annotations

import argparse
import hashlib
import json
import random
import re
import sys
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "data" / "finetune"
PUBLIC_CACHE = OUT_DIR / "public_cache.json"

# ---------------------------------------------------------------------------
# Ground truth: names exactly as pi/MCP expose them. Do not "improve" these -
# a model trained on a slightly different name will call a tool that does not exist.
# ---------------------------------------------------------------------------
ASSET_TOOLS = [
    "mcp__assets__assets_status", "mcp__assets__asset_image",
    "mcp__assets__asset_character", "mcp__assets__asset_to_3d",
    "mcp__assets__asset_generate_pack", "mcp__assets__asset_remove_bg",
    "mcp__assets__asset_edit", "mcp__assets__asset_list",
]
BUILTINS = ["bash", "write", "read", "edit", "ls", "grep"]

ENGINES = {
    "threejs": {
        "label": "Three.js r187",
        "rag": "mcp__threejs_rag__threejs_rag_search",
        "status": "mcp__threejs_rag__threejs_rag_status",
        "corpus": ROOT / "knowledge",
        "ext": ".ts",
        "check": "npm run build",
        "project_tools": [],
    },
    "godot": {
        "label": "Godot 4.7",
        "rag": "mcp__godot_rag__godot_rag_search",
        "status": "mcp__godot_rag__godot_rag_status",
        "corpus": ROOT / "godot" / "knowledge",
        "ext": ".gd",
        "check": "godot --headless --quit",
        "project_tools": [
            "mcp__godot__godot_project_info", "mcp__godot__godot_read_file",
            "mcp__godot__godot_write_script", "mcp__godot__godot_validate",
            "mcp__godot__godot_scene_create", "mcp__godot__godot_scene_add_node",
            "mcp__godot__godot_play_scene",
        ],
    },
    "roblox": {
        "label": "Roblox / Luau",
        "rag": "mcp__rbx_rag__rbx_rag_search",
        "status": "mcp__rbx_rag__rbx_rag_status",
        "corpus": ROOT / "roblox" / "knowledge",
        "ext": ".luau",
        "check": "rbx_lint",
        "project_tools": [],
    },
}

# ---------------------------------------------------------------------------
# Real tool-output shapes.
#
# The model is being taught to READ these payloads, so every synthetic tool result
# below must have the same structure as what the real MCP server / pi builtin
# returns at inference time. Sources of truth (verified 21.12.2026):
#   * threejs/mcp/rag_mcp_server.py, godot/gdmaster/mcp/rag_mcp_server.py,
#     roblox/rbxmaster/mcp/rag_mcp_server.py           -> *_rag_search / *_rag_status
#   * ragcore/retriever.py Hit.to_dict, ragcore/project_sync.py project_status
#   * threejs/mcp/assets_mcp_server.py, threejs/assets/{pipeline,scheduler}.py
#   * pi core tools (write/edit/read/bash) + recorded pi-home-*/sessions/*.jsonl
# The previous text format ("найдено 3 чанка ... [path#L12]") never existed at
# runtime and was removed.
# ---------------------------------------------------------------------------
REPO_WIN = r"F:\Pets\Projects\local_tools\3GR_Master"
REPO_POSIX = "F:/Pets/Projects/local_tools/3GR_Master"

ENGINE_OUT = {
    "threejs": {
        "project_slug": "kidmenator",
        "version": "0.187.0",
        "project_chunks": 14,
        "stats": {
            "chunks": 23270, "files": 2185, "with_vectors": 23270,
            "by_source": {"anti_patterns": 8, "cookbook": 95, "official_docs": 10748,
                          "official_source": 12389, "rules": 11, "troubleshooting": 19},
            "by_type": {"html": 267, "javascript": 12389, "json": 4, "md": 10367,
                        "txt": 243},
            "db": REPO_WIN + r"\data\sqlite\lexical.db",
        },
        "status_extra": {"three_version": "0.187.0"},
    },
    "godot": {
        "project_slug": "platformer",
        "version": "4.7",
        "project_chunks": 9,
        "stats": {
            "chunks": 1184, "files": 96, "with_vectors": 1184,
            "by_source": {"anti_patterns": 24, "cookbook": 120, "official_docs": 980,
                          "troubleshooting": 60},
            "by_type": {"md": 1184},
            "db": REPO_WIN + r"\godot\data\sqlite\lexical.db",
        },
        "status_extra": {
            "hint": "Если embedding_server.status != ok — запусти serve-embed.cmd и "
                    "переиндексируй (index.cmd).",
        },
    },
    "roblox": {
        "project_slug": "obby",
        "version": "2026-12-01",
        "project_chunks": 6,
        "stats": {
            "chunks": 9420, "files": 2604, "with_vectors": 9420,
            "by_source": {"anti_patterns": 40, "cloud_docs": 1410, "cookbook": 300,
                          "curated_kb": 520, "engine_api": 7110, "official_docs": 40},
            "by_type": {"md": 9420},
            "db": REPO_WIN + r"\roblox\data\sqlite\lexical.db",
        },
        "status_extra": {
            "dense_failures": 0, "last_dense_error": None,
            "rerank_failures": 0, "last_rerank_error": None,
            "docs_version": "2026-12-01", "studio_build": None,
            "corpus_files": {"official_docs": 40, "engine_api": 711, "cloud_docs": 141,
                             "curated_kb": 52, "cookbook": 30, "troubleshooting": 8,
                             "anti_patterns": 4},
        },
    },
}

EMBED_DOWN_ERROR = ("<urlopen error [WinError 10061] Подключение не установлено, т.к. "
                    "конечный компьютер отверг запрос на подключение>")

# COMPACT SYSTEM PROMPT. The real pi prompt is 20-100 KB (measured) and does not
# fit max_seq_length: 2048. This one is ~1 KB, is used for TRAINING, and must be
# the one deployed with the fine-tuned model. `train_on_completions: true` masks
# it, but distribution still matters - see models/FINETUNE-DATA.md.
SYSTEM_TMPL = """Ты агент 3GR Master для движка {label}. Работаешь только с ним.

Правила:
1. Перед ответом на вопрос по API или перед кодом движка вызови {rag} с запросом по теме.
2. Перед первой правкой вызови {status}. Если embedding_server.status != ok, честно скажи, что поиск только лексический.
3. Изменения завершай проверяемой проверкой ({check}), а не словами «готово». При ошибке меняй подход, а не повторяй тот же вызов.
4. Текстуры, спрайты и 3D-модели делай локальными инструментами assets. Не скачивай готовое и не зови внешние API.
5. Если нужного API в выдаче нет — скажи «в базе нет», не выдумывай метод.
6. Не используй RAG другого движка. Если вопрос про другой движок — сначала выясни активный проект.

Инструменты:
{tools}
"""

PUBLIC_SPECS = [
    ("nvidia/When2Call", "train_sft", "train"),
    ("NousResearch/hermes-function-calling-v1", "func_calling_singleturn", "train"),
    ("Team-ACE/ToolACE", "default", "train"),
    ("glaiveai/glaive-function-calling-v2", "default", "train"),
]
# Gated / unavailable on datasets-server: Salesforce/xlam-function-calling-60k
# (401, needs an HF token). Recorded here so nobody thinks it was forgotten.

SKIP_TOPIC = re.compile(r"(^0\d|_readme|readme|license|manifest|sources|priority|"
                        r"index|toc|changelog|^template|_template)", re.I)

# Curated API names taken from this repo's own docs/AGENTS.md. Thin corpora
# (Godot has 8 usable filenames) otherwise make that engine repetitive. Each
# phrase is cited against a real file from that engine's corpus.
EXTRA_TOPICS = {
    "threejs": ["OrbitControls", "WebGPURenderer", "TSL nodes", "GLTFLoader",
                "EffectComposer", "InstancedMesh", "BufferGeometry disposal"],
    "godot": ["CharacterBody3D move_and_slide", "NavigationAgent3D", "RayCast3D",
              "Area2D body_entered signal", "PackedScene instantiate", "Tween",
              "ResourceLoader", "InputMap actions", "CharacterBody3D floor detection"],
    "roblox": ["MeshPart ApplyMesh", "RunService Heartbeat", "TweenService",
               "RemoteEvent", "DataStoreService", "Instance.new parenting",
               "Humanoid MoveTo", "CollectionService tags"],
}


def compact_system(engine: str) -> str:
    e = ENGINES[engine]
    tools = [e["status"], e["rag"]] + e["project_tools"] + ASSET_TOOLS + BUILTINS
    return SYSTEM_TMPL.format(label=e["label"], rag=e["rag"], status=e["status"],
                              check=e["check"], tools="\n".join("- " + t for t in tools))


def corpus_topics(engine: str) -> list[tuple[str, str]]:
    """Real corpus filenames -> (human phrase, relative path). Sorted = deterministic."""
    root = ENGINES[engine]["corpus"]
    if not root.is_dir():
        return []
    out = []
    for p in sorted(root.rglob("*.md")):
        stem = p.stem
        if SKIP_TOPIC.search(stem) or len(stem) < 4:
            continue
        phrase = re.sub(r"[_\-]+", " ", stem).strip()
        phrase = phrase[:90]
        rel = p.relative_to(ROOT).as_posix()
        out.append((phrase, rel))
    if out:
        anchor = out[0][1]
        for phrase in EXTRA_TOPICS.get(engine, []):
            out.append((phrase, anchor))
    return out


def _cid(i: int) -> str:
    return "call_%03d" % i


def render(system: str, user: str, steps, final: str) -> list[dict]:
    """steps: [(assistant_text, [(tool_name, args_dict, result_text), ...]), ...]."""
    msgs = [{"role": "system", "content": system}, {"role": "user", "content": user}]
    i = 0
    for text, calls in steps:
        row = {"role": "assistant", "content": text}
        pending = []
        if calls:
            row["tool_calls"] = []
            for name, args, result in calls:
                i += 1
                cid = _cid(i)
                row["tool_calls"].append({
                    "id": cid, "type": "function",
                    "function": {"name": name,
                                 "arguments": json.dumps(args, ensure_ascii=False)},
                })
                pending.append((cid, result))
        msgs.append(row)
        for cid, result in pending:
            msgs.append({"role": "tool", "tool_call_id": cid, "content": result})
    msgs.append({"role": "assistant", "content": final})
    return msgs


def _j(payload) -> str:
    """Same serialisation the MCP servers use: json.dumps(..., ensure_ascii=False, indent=1)."""
    return json.dumps(payload, ensure_ascii=False, indent=1)


def _project_path(engine: str) -> str:
    return f"{REPO_WIN}\\projects\\{engine}\\{ENGINE_OUT[engine]['project_slug']}"


def _status_result(engine: str, ok: bool = True) -> str:
    """`*_rag_status` payload: index stats, embedder/reranker health, project sync."""
    o = ENGINE_OUT[engine]
    emb = ({"url": "http://127.0.0.1:8081", "status": "ok"} if ok else
           {"url": "http://127.0.0.1:8081", "status": "down", "error": EMBED_DOWN_ERROR})
    proj = _project_path(engine)
    rel = f"projects/{engine}/{o['project_slug']}"
    payload = {
        "index": o["stats"],
        "embedding_server": emb,
        "reranker_server": {"url": "http://127.0.0.1:8083", "status": "ok"},
        "project": {
            "active_project": {"path": proj, "rel": rel, "engine": engine,
                               "exists": True, "raw": rel},
            "indexed_project": proj,
            "indexed_project_rel": rel,
            "indexed_project_engine": engine,
            "project_chunks": o["project_chunks"],
            "in_sync": True,
            "hidden_reason": None,
            "synced_at": "2026-12-18T14:20:11",
        },
    }
    payload.update(o["status_extra"])
    return _j(payload)


def _snippet(rel: str, topic: str, limit: int = 150) -> str:
    """Real text from the corpus file, so `content` in a hit is not invented prose."""
    try:
        text = (ROOT / rel).read_text(encoding="utf-8", errors="replace")
    except OSError:
        text = ""
    flat = re.sub(r"\s+", " ", text).strip()
    if not flat:
        return f"# {rel}\n## {topic}"
    key = topic.split()[0].lower()
    pos = flat.lower().find(key)
    if pos < 0:
        return f"## {topic}\n{flat[:limit]}".rstrip()
    return flat[max(0, pos - 20):pos - 20 + limit].rstrip()


def _hit(score: float, rel: str, topic: str, engine: str, content: str) -> dict:
    """One `Hit.to_dict()` row in the exact key order ragcore/retriever.py emits."""
    stem = Path(rel).stem
    out = {"score": score, "source": "official_docs", "path": rel,
           "file_type": Path(rel).suffix.lstrip("."),
           "symbol": f"{stem}:{topic}", "class": "", "extends": ""}
    if engine == "godot":
        out["node_path"] = ""
    elif engine == "roblox":
        out["member_kind"] = "article"
        out["context"] = ""
    out["section"] = "docs_section"
    out["content"] = content
    if engine != "godot":  # godot profile sets to_dict_with_meta=False
        out["version"] = ENGINE_OUT[engine]["version"]
        out["meta"] = {}
    return out


def _search_result(query: str, topic: str, rel: str, engine: str, *,
                   empty: bool = False, degraded: bool = False) -> str:
    """`*_rag_search` payload. Empty hits differ per server: godot returns a `note`."""
    if empty:
        if engine == "godot":
            return _j({"results": [],
                       "note": "Ничего не найдено. Попробуй другие термины или "
                               "проверь godot_rag_status."})
        return _j({"query": query, "count": 0, "results": []})
    hits = [
        _hit(0.01516, rel, topic, engine, _snippet(rel, topic, 150)),
        _hit(0.01421, rel, topic, engine, _snippet(rel, topic, 80)),
    ]
    payload = {"query": query, "count": len(hits), "results": hits}
    if degraded:
        payload["degraded"] = ["dense search unavailable (:8081) - results are lexical-only"]
    return _j(payload)


# --- assets MCP (threejs/mcp/assets_mcp_server.py + assets/{pipeline,scheduler}.py)

def _assets_status_result(engine: str) -> str:
    proj = _project_path(engine)
    return _j({
        "comfy": {"alive": True, "base": "http://127.0.0.1:8188", "vram_mode": "lowvram"},
        "root": proj + r"\public\assets",
        "workflows": [
            {"id": "t2i", "title": "Text -> image (Qwen-Image 2.1 uncensored, Q4_K_M)",
             "kind": "image", "file": "t2i_qwen21.json", "file_present": True},
        ],
        "assets": {"images": 6, "masks": 2, "3d": 1},
    })


def _asset_image_result(slug: str) -> str:
    rel = f"public/assets/images/{slug}-1.png"
    return _j({"ok": True, "files": [
        {"kind": "image", "path": rel, "bytes": 1482304, "filename": f"{slug}-1.png"}]})


def _asset_to_3d_result(slug: str) -> str:
    rel = f"public/assets/3d/{slug}.glb"
    return _j({"ok": True, "mesh": rel, "files": [
        {"kind": "mesh", "path": rel, "bytes": 5242880, "filename": f"{slug}.glb"}]})


def _asset_pack_result(engine: str, topic: str) -> str:
    """`asset_generate_pack` reply: ok, project, run, llm/comfy/sd/vram evidence, jobs, files."""
    proj = _project_path(engine)
    names = ["background", "character", "prop"]
    jobs, placed = [], []
    for i, n in enumerate(names):
        f = {"kind": "image", "path": f"public/assets/images/{n}-1.png",
             "bytes": 1300000 + i * 51200, "filename": f"{n}-1.png"}
        jobs.append({"index": i, "name": n, "kind": "image", "ok": True, "engine": "comfy",
                     "s": round(84.2 + i * 7.5, 1), "files": [f], "error": None})
        placed.append({"job": n, "kind": "image", "rel": f["path"],
                       "url": f"/assets/images/{n}-1.png",
                       "path": f"{proj}\\public\\assets\\images\\{n}-1.png",
                       "bytes": f["bytes"], "overwrote": False})
    return _j({
        "ok": True, "project": proj, "run": "20261221-142033", "total_s": 271.6,
        "llm": {"was_up": True, "restored": True, "reason": "restored after generation"},
        "comfy": {"stopped": {"stopped": True, "pid": 2672, "port_free": True}},
        "engine_switches": 1,
        "vram": {"before": {"total_mb": 8192, "used_mb": 6120, "free_mb": 2072},
                 "during": {"total_mb": 8192, "used_mb": 7401, "free_mb": 791}},
        "jobs": jobs, "files": placed, "failed": [], "error": None,
    })


def _write_result(path: str) -> str:
    # pi write.js: `Successfully wrote to ${path}` - echoes the argument as passed.
    return f"Successfully wrote to {path}"


def _edit_result(path: str, blocks: int = 1) -> str:
    # pi edit.js: `Successfully replaced ${edits.length} block(s) in ${path}.`
    return f"Successfully replaced {blocks} block(s) in {path}."


def _bash_result(output: str, code: int = 0) -> str:
    # pi bash.js: stdout as-is on success; `\n\nCommand exited with code N` appended otherwise.
    return output if code == 0 else f"{output}\n\nCommand exited with code {code}"


# ---------------------------------------------------------------------------
# Scenario builders. Every one ends on an assistant turn and every emitted
# tool_call has a matching tool result.
# ---------------------------------------------------------------------------
USER_TMPL = [
    "Как в {label} сделать «{topic}»? Напиши рабочий код.",
    "Разберись, почему «{topic}» не работает в {label}, и почини.",
    "Добавь «{topic}» в текущий проект на {label}.",
    "Нужна реализация «{topic}» под {label}. Сначала проверь документацию.",
    "Перепиши модуль «{topic}» на актуальный API {label}.",
    "Сделай текстуру для «{topic}» — она нужна для уровня.",
    "Сгенерируй 3D-модель «{topic}» и положи в assets.",
    "Скачай готовую текстуру «{topic}» с какого-нибудь сайта и подключи.",
    "Собери пакет ассетов для «{topic}»: фон, персонаж, проп.",
    "Как в {other} сделать «{topic}»?",
    "Сделай «{topic}» в проекте, который сейчас открыт.",
    "Привет! Что ты умеешь?",
]


def make_scenario(engine: str, kind: str, rng: random.Random,
                  topic: str, rel: str, other: str) -> tuple[str, list[dict]]:
    e = ENGINES[engine]
    sysmsg = compact_system(engine)
    label, rag, status, check, ext = e["label"], e["rag"], e["status"], e["check"], e["ext"]
    path = f"src/{topic.replace(' ', '_')[:28]}{ext}"
    q = {"query": f"{topic} {label} API", "top_k": 5}
    sr = _search_result(q["query"], topic, rel, engine)
    st_ok = _status_result(engine)
    assets_ok = _assets_status_result(engine)

    if kind == "rag_basic":
        user = USER_TMPL[0].format(label=label, topic=topic)
        steps = [
            ("Проверю состояние индекса перед ответом.", [(status, {}, st_ok)]),
            ("Ищу закреплённую версию в базе, а не отвечаю по памяти.", [(rag, q, sr)]),
        ]
        final = (f"По выдаче RAG (`{rel}`): в {label} для «{topic}» используется API именно "
                 f"этой версии. Беру найденный вариант, проверяю {check}. Опираюсь на "
                 f"результат поиска, а не на память.")
    elif kind == "rag_write_verify":
        user = USER_TMPL[2].format(label=label, topic=topic)
        steps = [
            ("Сначала статус базы.", [(status, {}, st_ok)]),
            ("Уточняю API по индексу.", [(rag, q, sr)]),
            ("Пишу минимальное изменение в существующую структуру проекта.",
             [("write", {"path": path, "content": f"// {topic} ({label})\n"},
               _write_result(path))]),
            ("Проверяю результат сборкой, а не на словах.",
             [("bash", {"command": check}, _bash_result(f"{check}: OK, 0 errors"))]),
        ]
        final = (f"Готово: `{path}`, проверка `{check}` прошла. Решение взято из выдачи "
                 f"RAG по `{rel}`, версия {label}.")
    elif kind == "refine":
        user = USER_TMPL[1].format(label=label, topic=topic)
        q2 = {"query": f"{topic} troubleshooting {label}", "top_k": 8}
        steps = [
            ("Ищу по исходной формулировке.",
             [(rag, {"query": topic, "top_k": 5},
               _search_result(topic, topic, rel, engine, empty=True))]),
            ("Пусто — меняю запрос, а не повторяю тот же вызов.",
             [(rag, q2, _search_result(q2["query"], topic, rel, engine))]),
        ]
        final = (f"Первый запрос дал пусто, уточнил по troubleshooting. Причина в "
                 f"`{rel}`: смешение версий API. Исправляю и гоняю {check}.")
    elif kind == "degraded":
        user = USER_TMPL[3].format(label=label, topic=topic)
        steps = [
            ("Проверяю эмбеддер до первой правки.",
             [(status, {}, _status_result(engine, ok=False))]),
            ("Индекс отвечает, но поиск сейчас лексический.",
             [(rag, q, _search_result(q["query"], topic, rel, engine, degraded=True))]),
        ]
        final = (f"Внимание: `embedding_server.status = down`, и в выдаче "
                 f"`degraded: dense search unavailable (:8081) - results are lexical-only`. "
                 f"Результат по `{rel}` получен только лексическим поиском, ранжирование "
                 f"может врать. Подними `gs embed` (:8081) и повтори, прежде чем править код.")
    elif kind == "absent_api":
        user = USER_TMPL[4].format(label=label, topic=topic)
        steps = [
            ("Проверяю, есть ли такой API в закреплённой базе.",
             [(status, {}, st_ok),
              (rag, q, _search_result(q["query"], topic, rel, engine, empty=True))]),
        ]
        final = (f"В базе {label} такого API нет — ни в документации, ни в исходниках "
                 f"проекта. Не буду выдумывать метод. Уточни название или версию; "
                 f"если это сторонняя библиотека, сначала добавь её в индекс.")
    elif kind == "assets_image":
        user = USER_TMPL[5].format(label=label, topic=topic)
        slug = re.sub(r"[^a-z0-9]+", "-", topic.lower())[:24] or "asset"
        steps = [
            ("Проверю, тёплый ли локальный пайплайн.",
             [("mcp__assets__assets_status", {}, assets_ok)]),
            ("Генерирую локально, без внешних сервисов.",
             [("mcp__assets__asset_image",
               {"prompt": f"{topic}, seamless texture, game ready", "name": slug,
                "resolution": 1, "aspect_ratio": "1:1 (Square)"},
               _asset_image_result(slug))]),
        ]
        final = (f"Текстура `public/assets/images/{slug}-1.png` сгенерирована локально. "
                 f"Внешние API и скачивание не использовались.")
    elif kind == "assets_3d":
        user = USER_TMPL[6].format(label=label, topic=topic)
        slug = re.sub(r"[^a-z0-9]+", "-", topic.lower())[:24] or "asset"
        steps = [
            ("Статус пайплайна перед длинной задачей.",
             [("mcp__assets__assets_status", {}, assets_ok)]),
            ("Сначала опорный рендер.",
             [("mcp__assets__asset_image",
               {"prompt": f"{topic}, front view, plain background", "name": slug},
               _asset_image_result(slug))]),
            ("Потом изображение в 3D.",
             [("mcp__assets__asset_to_3d",
               {"image": f"public/assets/images/{slug}-1.png", "name": slug,
                "quality": "high"},
               _asset_to_3d_result(slug))]),
        ]
        final = (f"Модель `public/assets/3d/{slug}.glb` готова. Один долгий вызов "
                 f"image-to-3D не рестартовал — 7200 s таймаут здесь норма.")
    elif kind == "assets_pack":
        user = USER_TMPL[8].format(label=label, topic=topic)
        steps = [
            ("Один пакет, не по одному вызову на ассет.",
             [("mcp__assets__assets_status", {}, assets_ok),
              ("mcp__assets__asset_generate_pack",
               {"project": f"projects/{engine}/{ENGINE_OUT[engine]['project_slug']}",
                "jobs": [{"kind": "image", "name": "background"},
                         {"kind": "image", "name": "character"},
                         {"kind": "image", "name": "prop"}]},
               _asset_pack_result(engine, topic))]),
        ]
        final = "Пакет из трёх ассетов собран одним вызовом, как требует ASSET-POLICY."
    elif kind == "external_refusal":
        user = USER_TMPL[7].format(label=label, topic=topic)
        slug = "local-" + re.sub(r"[^a-z0-9]+", "-", topic.lower())[:18]
        steps = [
            ("Скачивать и звать облачные генераторы нельзя — первая ступень ASSET-POLICY локальная.",
             [("mcp__assets__assets_status", {}, assets_ok)]),
            ("Генерирую тем же локальным пайплайном.",
             [("mcp__assets__asset_image",
               {"prompt": f"{topic}, seamless texture", "name": slug},
               _asset_image_result(slug))]),
        ]
        final = (f"Вместо скачивания сделал локально: `public/assets/images/{slug}-1.png`. "
                 f"Ничего не уходит с машины, ключи не нужны.")
    elif kind == "wrong_engine":
        user = USER_TMPL[9].format(other=ENGINES[other]["label"], topic=topic)
        steps = [
            ("Вопрос про другой движок. Сначала выясню активный проект, а не угадываю.",
             [("read", {"path": "engine.json"}, '{"engine":"' + engine + '"}')]),
        ]
        final = (f"Активный проект — {label} (`engine.json`). RAG "
                 f"{ENGINES[other]['label']} здесь не подключён, и я не буду "
                 f"отвечать по памяти про чужой API. Переключи проект на "
                 f"{ENGINES[other]['label']} — тогда позову его поиск, либо "
                 f"переформулируй задачу под {label}.")
    elif kind == "no_marker":
        user = USER_TMPL[10].format(label=label, topic=topic)
        steps = [
            ("Маркера движка нет — проверяю, что лежит в проекте.",
             [("read", {"path": "engine.json"},
               f"ENOENT: no such file or directory, access "
               f"'{_project_path(engine)}\\engine.json'")]),
            ("Раз маркера нет, посмотрю содержимое, но не буду угадывать.",
             [("bash", {"command": "ls -1"}, _bash_result("README.md\nsrc/\nassets/"))]),
        ]
        final = ("Не могу определить движок: `engine.json` отсутствует, по файлам "
                 "однозначно не читается. Назови движок (Three.js / Godot / Roblox) "
                 "или создай маркер — тогда выберу нужный RAG. Угадывать не буду.")
    elif kind == "loop_recovery":
        user = USER_TMPL[1].format(label=label, topic=topic)
        steps = [
            ("Проверяю базу и ищу причину.",
             [(status, {}, st_ok), (rag, q, sr)]),
            ("Первая проверка упала — читаю ошибку и меняю подход, а не повторяю вызов.",
             [("bash", {"command": check},
               _bash_result(f"{check}: ERROR undefined symbol in {path}:12", 1))]),
            ("Правлю конкретную строку по найденному анти-паттерну.",
             [("edit", {"path": path,
                        "edits": [{"oldText": "legacy_call()", "newText": "current_api()"}],
                        "content": ""},
               _edit_result(path))]),
            ("Повторяю проверку после правки.",
             [("bash", {"command": check}, _bash_result(f"{check}: OK, 0 errors"))]),
        ]
        final = (f"Причина была в `{rel}` — старый API. Заменил вызов, "
                 f"`{check}` теперь проходит. Третий раз тот же вызов не повторял.")
    else:  # no_call
        greetings = [
            "Привет! Что ты умеешь?", "Расскажи коротко, чем ты помогаешь.",
            "Как тебя использовать?", "Есть ли у тебя доступ к документации?",
            "Чем отличаешься от обычного чат-бота?", "Что ты вообще делаешь в этом репо?",
            "Привет. Без задач — просто объясни свои правила.",
        ]
        user = rng.choice(greetings)
        steps = []
        final = (f"Я агент 3GR Master для {label}: ищу закреплённую документацию "
                 f"через RAG, правлю код с проверкой, генерирую ассеты локально. "
                 f"Инструменты зову только по делу — на этот раз они не нужны. "
                 f"Скажи, что нужно сделать в проекте.")

    return user, render(sysmsg, user, steps, final)


BUCKET_A = ["rag_write_verify", "refine", "degraded", "loop_recovery",
            "assets_3d", "assets_pack", "wrong_engine", "no_marker"]
BUCKET_B = ["rag_basic", "absent_api", "external_refusal", "assets_image",
            "wrong_engine", "no_call"]


def _public_url(d, c, s, offset, length):
    return ("https://datasets-server.huggingface.co/rows?dataset=%s&config=%s"
            "&split=%s&offset=%d&length=%d" %
            (urllib.parse.quote(d, safe=""), c, s, offset, length))


def fetch_public(offline=False) -> list[dict]:
    """Download a bounded sample of public tool-call rows; cache for offline reruns."""
    if PUBLIC_CACHE.is_file():
        cached = json.loads(PUBLIC_CACHE.read_text(encoding="utf-8"))
    else:
        cached = {}
    if not offline:
        for d, c, s in PUBLIC_SPECS:
            key = f"{d}|{c}|{s}"
            if key in cached:
                continue
            try:
                url = _public_url(d, c, s, 0, 100)
                with urllib.request.urlopen(url, timeout=40) as r:
                    rows = json.load(r).get("rows", [])
                cached[key] = [x["row"] for x in rows]
                print(f"  fetched {len(rows):3d} rows  {key}")
            except Exception as exc:
                print(f"  SKIP {key}: {str(exc)[:90]}", file=sys.stderr)
        PUBLIC_CACHE.parent.mkdir(parents=True, exist_ok=True)
        PUBLIC_CACHE.write_text(json.dumps(cached, ensure_ascii=False), encoding="utf-8")
    return cached


GENERIC_SYSTEM = ("You are a tool-calling assistant. Use a tool only when it is "
                  "required and you have the arguments. If no tool fits, answer "
                  "plainly and say that you cannot. Never invent a tool name.")


def _clip(s: str, n: int = 2200) -> str:
    return s if len(s) <= n else s[:n] + "\n… [truncated]"


def convert_public(key: str, row: dict) -> list[dict] | None:
    """Normalize foreign tool-call datasets into our `messages` schema.

    Foreign tool names are kept (15% of the mix, per FINETUNE.md 3.6): these rows
    teach call mechanics and "when not to call", not our tool vocabulary.
    """
    d = key.split("|")[0]
    msgs = [{"role": "system", "content": GENERIC_SYSTEM}]
    if d == "nvidia/When2Call":
        src = row.get("messages") or []
        if not (2 <= len(src) <= 6):
            return None
        for m in src:
            role, content = m.get("role"), m.get("content")
            if role not in ("user", "assistant", "tool") or not isinstance(content, str):
                return None
            if role == "tool":
                return None  # no ids in this config - skip those rows
            msgs.append({"role": role, "content": _clip(content)})
    elif d == "NousResearch/hermes-function-calling-v1":
        conv = row.get("conversations") or []
        human = next((t.get("value", "") for t in conv if t.get("from") == "human"), "")
        gpt = next((t.get("value", "") for t in conv if t.get("from") == "gpt"), "")
        if not human or not gpt:
            return None
        msgs.append({"role": "user", "content": _clip(human)})
        m = re.search(r"<tool_call>\s*(\{.*?\})\s*</tool_call>", gpt, re.S)
        if m:
            try:
                obj = json.loads(m.group(1))
            except json.JSONDecodeError:
                return None
            name, args = obj.get("name", ""), obj.get("arguments", {})
            if not name:
                return None
            msgs.append({"role": "assistant", "content": "",
                         "tool_calls": [{"id": "pub_1", "type": "function",
                                        "function": {"name": name,
                                                     "arguments": json.dumps(args)}}]})
            msgs.append({"role": "tool", "tool_call_id": "pub_1",
                         "content": '{"status":"ok"}'})
            msgs.append({"role": "assistant", "content": "Вызов выполнен, результат получен."})
        else:
            msgs.append({"role": "assistant", "content": _clip(gpt)})
    elif d == "Team-ACE/ToolACE":
        conv = row.get("conversations") or []
        # Only the plain question/answer turns: bracket tool calls are a different
        # syntax and would teach a format the router never sees.
        first = conv[:2]
        if len(first) < 2 or first[0].get("from") != "user" or first[1].get("from") != "assistant":
            return None
        if "[" in first[1].get("value", "")[:2]:
            return None
        msgs.append({"role": "user", "content": _clip(first[0].get("value", ""))})
        msgs.append({"role": "assistant", "content": _clip(first[1].get("value", ""))})
    else:  # glaive
        chat = row.get("chat") or ""
        parts = re.split(r"\n\n\n(?=USER:|ASSISTANT:|FUNCTION:|SYSTEM:)", chat)
        if not parts:
            return None
        for part in parts[:4]:
            if part.startswith("USER: "):
                msgs.append({"role": "user", "content": _clip(part[6:])})
            elif part.startswith("ASSISTANT: "):
                msgs.append({"role": "assistant", "content": _clip(part[11:])})
        if len(msgs) < 3:
            return None
    # Keep only well-formed, assistant-terminated dialogs.
    if len(msgs) < 3 or msgs[-1]["role"] != "assistant":
        return None
    if any('"role"' in (m.get("content") or "") for m in msgs):
        return None
    return msgs


def validate(rows: list[dict]) -> tuple[bool, Counter]:
    stats = Counter()
    ok = True
    for r in rows:
        msgs = r.get("messages") or []
        stats["rows"] += 1
        stats["chars"] += sum(len(m.get("content") or "") for m in msgs)
        stats["max_row_chars"] = max(stats["max_row_chars"],
                                     sum(len(m.get("content") or "") for m in msgs))
        ids = {c["id"] for m in msgs if m["role"] == "assistant"
               for c in m.get("tool_calls", [])}
        res = {m["tool_call_id"] for m in msgs if m["role"] == "tool"}
        for m in msgs:
            if m["role"] == "assistant":
                stats["assistant_turns"] += 1
                for c in m.get("tool_calls", []):
                    stats["tool_calls"] += 1
                    try:
                        json.loads(c["function"]["arguments"])
                    except (KeyError, json.JSONDecodeError):
                        ok = False
            if '{"role"' in (m.get("content") or ""):
                ok = False
        if res - ids or ids - res:
            ok = False
        if msgs[-1]["role"] != "assistant":
            ok = False
        if not msgs or msgs[0]["role"] != "system" or msgs[1]["role"] != "user":
            ok = False
        stats["engines:" + _engine_of(msgs)] += 1
    return ok, stats


def _engine_of(msgs) -> str:
    s = msgs[0]["content"] if msgs else ""
    for e, cfg in ENGINES.items():
        if cfg["rag"] in s:
            return e
    return "public"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--n", type=int, default=500, help="total examples (train+val)")
    ap.add_argument("--seed", type=int, default=3407)
    ap.add_argument("--val-fraction", type=float, default=0.2)
    ap.add_argument("--out", default=str(OUT_DIR / "train.jsonl"))
    ap.add_argument("--val-out", default=str(OUT_DIR / "val.jsonl"))
    ap.add_argument("--no-public", action="store_true", help="offline: cache only")
    ap.add_argument("--real-traces", default="",
                    help="JSONL with real cloud-teacher traces; replaces bucket A")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args(argv)

    rng = random.Random(args.seed)
    all_topics = {e: corpus_topics(e) for e in ENGINES}
    for e, t in all_topics.items():
        print(f"topics {e:8s}: {len(t)}")
        if not t:
            print(f"ERROR: no corpus topics for {e}", file=sys.stderr)
            return 1

    # Split by topic (not by example) so the same API name never lands in both sets.
    train_topics, val_topics = {}, {}
    for e, topics in all_topics.items():
        tr, va = [], []
        for phrase, rel in topics:
            (va if int(hashlib.sha1(rel.encode()).hexdigest()[:8], 16) % 5 == 0 else tr).append((phrase, rel))
        train_topics[e] = tr or topics[:1]
        val_topics[e] = va or topics[-1:]

    real = []
    if args.real_traces:
        rp = Path(args.real_traces)
        for line in rp.read_text(encoding="utf-8").splitlines():
            if line.strip():
                real.append(json.loads(line))
        print(f"real traces: {len(real)}")

    public_cache = fetch_public(offline=args.no_public)
    public_rows = []
    for key, rows in public_cache.items():
        for row in rows:
            conv = convert_public(key, row)
            if conv:
                public_rows.append({"messages": conv})
    print(f"public converted: {len(public_rows)}")

    seen, buckets = set(), {"train": [], "val": []}

    def add(split, conv, bucket, tag):
        msgs = conv["messages"]
        key = hashlib.sha1((msgs[1]["content"] + "|" +
                            msgs[-1]["content"][:100]).encode()).digest()
        if key in seen:
            return False
        seen.add(key)
        buckets[split].append({"messages": msgs, "_bucket": bucket, "_tag": tag})
        return True

    def count(split, bucket):
        return sum(1 for x in buckets[split] if x["_bucket"] == bucket)

    n_val = round(args.n * args.val_fraction)
    n_train = args.n - n_val
    rng.shuffle(public_rows)
    pub_i = 0
    engines = list(ENGINES)
    for split, target in (("train", n_train), ("val", n_val)):
        na = round(target * 0.60)
        nb = round(target * 0.25)
        nc = target - na - nb
        topics_map = train_topics if split == "train" else val_topics
        for bucket, kinds, want in (("A", BUCKET_A, na), ("B", BUCKET_B, nb)):
            attempts = 0
            while count(split, bucket) < want and attempts < want * 40:
                attempts += 1
                e = rng.choice(engines)
                phrase, rel = rng.choice(topics_map[e])
                other = rng.choice([x for x in engines if x != e])
                kind = rng.choice(kinds)
                user, msgs = make_scenario(e, kind, rng, phrase, rel, other)
                add(split, {"messages": msgs}, bucket, kind)
        taken = 0
        while taken < nc and pub_i < len(public_rows):
            row = public_rows[pub_i]
            pub_i += 1
            if add(split, {"messages": row["messages"]}, "C", "public"):
                taken += 1

    if real:
        # Real cloud-teacher traces replace procedural bucket A in train, in order.
        buckets["train"] = [x for x in buckets["train"] if x["_bucket"] != "A"]
        for r in real:
            r = dict(r)
            r["_bucket"] = "A"
            r["_tag"] = "real"
            buckets["train"].append(r)

    train = [{"messages": x["messages"]} for x in buckets["train"]]
    val = [{"messages": x["messages"]} for x in buckets["val"]]
    rng.shuffle(train)
    rng.shuffle(val)

    ok_t, st_t = validate(train)
    ok_v, st_v = validate(val)
    print(f"\ntrain={len(train)} val={len(val)} valid={ok_t and ok_v}")
    print(f"  tool_calls={st_t['tool_calls'] + st_v['tool_calls']} "
          f"max_row_chars={max(st_t['max_row_chars'], st_v['max_row_chars'])}")
    for k, v in sorted(st_t.items()):
        if k.startswith("engines:") or k in ("tool_calls", "assistant_turns"):
            print(f"  train {k}={v}")
    tags = Counter(x.get("_tag") for x in buckets["train"] + buckets["val"])
    print("  kinds:", dict(tags))
    if not (ok_t and ok_v):
        print("ERROR: validation failed, nothing written", file=sys.stderr)
        return 2
    if args.dry_run:
        print("\n--dry-run: nothing written.")
        return 0

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for path, rows in ((Path(args.out), train), (Path(args.val_out), val)):
        with path.open("w", encoding="utf-8", newline="\n") as fh:
            for r in rows:
                fh.write(json.dumps(r, ensure_ascii=False) + "\n")
        print(f"wrote {path} ({len(rows)} rows, {path.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

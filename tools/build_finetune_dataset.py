#!/usr/bin/env python
"""Build data/finetune/train.jsonl from pi session JSONL logs.

`models/FINETUNE.md` describes *what* the dataset must teach; this tool is the
*how*. It converts the JSONL that pi writes per session into the OpenAI-style
`{"messages": [...]}` file Unsloth Studio expects (column `messages`, one dialog
per line, `tool_calls` preserved).

Sources of sessions
-------------------
`PI_CODING_AGENT_DIR/sessions/<slugified-cwd>/<ts>_<id>.jsonl`. `agent.cmd` picks
a profile per engine, so every `pi-home*` directory is scanned. The exact same
converter works on sessions recorded with a cloud model (source B in FINETUNE.md),
which is the only way to get a real training set: the checked-in sessions are local
9B runs that mostly did NOT call RAG, so training on them would reinforce the very
behaviour we are trying to fix. Use `--dry-run` and read the drop reasons.

What the logs actually contain (verified on 30 files / 1601 messages)
--------------------------------------------------------------------
    {"type":"message","id":...,"message":{
        "role":"system", "content":"", "sections":{"preamble":...,
        "project_context":..., "cwd":..., "skills":..., "addendum":...},
        "toolsAdded":[{"name":"mcp__...","description":...,"parameters":{...}}]}}
    {"type":"message","message":{"role":"user","content":[{"type":"text",...}]}}
    {"type":"message","message":{"role":"assistant","content":[
        {"type":"thinking","thinking":...}, {"type":"text","text":...},
        {"type":"toolCall","id":...,"name":...,"arguments":{...}}], ...}}
    {"type":"message","message":{"role":"toolResult","toolCallId":...,
        "toolName":...,"isError":...,"content":[{"type":"text","text":...}]}}

The system prompt lives in `sections`, NOT in `content` (which is empty). That is
why older notes said "no system prompt in the file" - it was just looked for in
the wrong field. `toolsAdded` carries the full tool schemas.

`context_edit` with `replacement: null` removes a message by id (a failed empty
assistant turn, usually "Connection error."); `compaction` replaces the prefix of
the context with a summary. Both are honoured: deleted ids are dropped and a
compaction starts a new segment, so no example ever straddles a summarized prefix.

Usage
-----
    python tools/build_finetune_dataset.py --dry-run
    python tools/build_finetune_dataset.py
    python tools/build_finetune_dataset.py --allow-no-rag --dry-run
    python tools/build_finetune_dataset.py --out data/finetune/train.cloud.jsonl \
        --sessions pi-home-godot/sessions --allow-no-rag
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SESSIONS = sorted(ROOT.glob("pi-home*/sessions"))
DEFAULT_OUT = ROOT / "data" / "finetune" / "train.jsonl"

#: pi renders the system prompt from `sections` in this order (verified against
#: the recorded section keys: preamble, project_context, cwd, skills, addendum).
SECTION_ORDER = ("preamble", "project_context", "cwd", "skills", "addendum")


def _text(parts) -> str:
    """Concatenate the text-bearing parts of a pi content array."""
    if isinstance(parts, str):
        return parts
    out = []
    for p in parts or []:
        if not isinstance(p, dict):
            continue
        if p.get("type") == "text":
            out.append(p.get("text", ""))
        elif "text" in p:
            out.append(str(p["text"]))
    return "".join(out)


def _system_text(msg: dict, compact: bool = False, head_chars: int = 3000) -> str:
    """Rebuild the system prompt from the recorded `sections` + `toolsAdded`.

    Not byte-identical to pi's own renderer (pi formats the tool schemas itself),
    but with `train_on_completions: true` the system message is masked anyway -
    it shapes the context, not the loss. Override with `--system-file` when an
    exact prompt matters.

    Full mode keeps everything: measured 20-100 KB (median ~60 KB, up to 69
    tools with schemas). That does NOT fit `max_seq_length: 2048` from
    `finetune-2b.yaml`, so `--compact-system` keeps only the head of the preamble
    plus the bare tool names. Compact is a SMOKE / Token-preview prompt only:
    it does not match what pi sends at inference.
    """
    if msg.get("content") and isinstance(msg["content"], str):
        return msg["content"]
    secs = msg.get("sections") or {}
    if compact:
        preamble = secs.get("preamble") or ""
        if not isinstance(preamble, str):
            preamble = json.dumps(preamble, ensure_ascii=False)
        head = preamble[:head_chars].rstrip()
        names = [t.get("name", "") for t in msg.get("toolsAdded") or []]
        return head + "\n\n# Tools\n" + "\n".join(f"- {n}" for n in names if n)
    chunks = []
    for key in SECTION_ORDER:
        val = secs.get(key)
        if not val:
            continue
        chunks.append(val if isinstance(val, str) else json.dumps(val, ensure_ascii=False))
    # Any section this version of pi did not know about.
    for key, val in secs.items():
        if key not in SECTION_ORDER and val:
            chunks.append(val if isinstance(val, str) else json.dumps(val, ensure_ascii=False))
    if msg.get("toolsAdded"):
        tools = [
            {"name": t.get("name", ""),
             "description": t.get("description", ""),
             "parameters": t.get("parameters", {})}
            for t in msg["toolsAdded"]
        ]
        chunks.append("# Tools\n" + json.dumps(tools, ensure_ascii=False, indent=1))
    return "\n\n".join(chunks)


def _read_records(path: Path):
    """Yield (record, deleted_ids) in order, applying context_edit removals."""
    deleted = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        try:
            rec = json.loads(line)
        except json.JSONDecodeError:
            continue
        if rec.get("type") == "context_edit":
            target = rec.get("targetId")
            if target:
                deleted.add(target)
            continue
        yield rec, deleted


def _segments(path: Path):
    """Split a session into coherent segments at compaction / system boundaries."""
    segments, cur = [], []
    system_msg = None
    for rec, deleted in _read_records(path):
        kind = rec.get("type")
        if kind == "compaction":
            if cur:
                segments.append((system_msg, cur))
            cur = []
            continue
        if kind != "message" or rec.get("id") in deleted:
            continue
        msg = rec.get("message") or {}
        if msg.get("role") == "system":
            if cur:
                segments.append((system_msg, cur))
                cur = []
            # Prefer a system message that actually carries the tool schemas.
            if system_msg is None or (msg.get("toolsAdded") and not system_msg.get("toolsAdded")):
                system_msg = msg
            continue
        cur.append(msg)
    if cur:
        segments.append((system_msg, cur))
    return segments


def _episodes(system_msg, msgs):
    """One episode = one user turn + everything the agent did before the next user."""
    episodes, cur = [], []
    for msg in msgs:
        if msg.get("role") == "user":
            if cur:
                episodes.append(cur)
            cur = [msg]
        else:
            if cur:
                cur.append(msg)
    if cur:
        episodes.append(cur)
    return [(system_msg, ep) for ep in episodes if ep]


def _convert(system_msg, ep, args, stats):
    """Return an OpenAI-style `messages` list, or None with a recorded reason."""
    def drop(reason):
        stats["drop:" + reason] += 1
        return None

    assistant_msgs = [m for m in ep if m.get("role") == "assistant"]
    if not assistant_msgs:
        return drop("no assistant turn")
    if assistant_msgs[-1].get("stopReason") == "error" or assistant_msgs[-1].get("errorMessage"):
        return drop("ends with error")

    out = []
    if system_msg is not None:
        out.append({"role": "system",
                    "content": _system_text(system_msg, compact=args.compact_system,
                                            head_chars=args.system_head_chars)})
    elif args.system_file:
        out.append({"role": "system", "content": Path(args.system_file).read_text(encoding="utf-8")})
    else:
        return drop("no system prompt")

    seen_calls = {}
    n_calls = 0
    for msg in ep:
        role = msg.get("role")
        if role == "user":
            text = _text(msg.get("content"))
            if not text.strip():
                return drop("empty user turn")
            out.append({"role": "user", "content": text})
        elif role == "assistant":
            parts = msg.get("content") or []
            if isinstance(parts, str):
                parts = [{"type": "text", "text": parts}]
            text = _text([p for p in parts if p.get("type") == "text"])
            calls = [p for p in parts if p.get("type") == "toolCall"]
            if msg.get("stopReason") == "error" or msg.get("errorMessage"):
                # A failed turn that the harness retried: keep the sequence clean.
                continue
            if not text.strip() and not calls:
                continue
            if not args.keep_thinking:
                pass  # thinking parts are simply never copied
            row = {"role": "assistant", "content": text}
            if calls:
                row["tool_calls"] = []
                for c in calls:
                    cid = c.get("id") or hashlib.sha1(
                        json.dumps(c, sort_keys=True, ensure_ascii=False).encode()
                    ).hexdigest()[:16]
                    seen_calls[cid] = c.get("name", "")
                    row["tool_calls"].append({
                        "id": cid, "type": "function",
                        "function": {
                            "name": c.get("name", ""),
                            "arguments": json.dumps(c.get("arguments", {}), ensure_ascii=False),
                        },
                    })
                n_calls += len(calls)
            out.append(row)
        elif role == "toolResult":
            cid = msg.get("toolCallId")
            if cid not in seen_calls:
                continue  # orphan result, its call was removed above
            body = _text(msg.get("content"))
            if len(body) > args.max_tool_chars:
                body = body[: args.max_tool_chars] + "\n… [truncated]"
            if msg.get("isError"):
                body = "[ERROR] " + body
            out.append({"role": "tool", "tool_call_id": cid, "content": body})
            seen_calls.pop(cid, None)

    # A dangling call means the episode was cut mid-flight; such an example teaches
    # the model to emit a call and never see a result.
    if seen_calls and not args.allow_dangling:
        return drop("dangling tool calls")
    if n_calls < args.min_calls:
        return drop(f"too few calls (<{args.min_calls})")
    if n_calls > args.max_calls:
        return drop(f"too many calls (>{args.max_calls})")
    names = [c["function"]["name"] for m in out if m.get("role") == "assistant"
             for c in m.get("tool_calls", [])]
    if args.require_rag and not any("rag_search" in n for n in names):
        return drop("no rag_search")
    if len(out) < 3:
        return drop("too short")
    # End on an assistant answer, not on a tool result.
    if out[-1]["role"] != "assistant":
        return drop("ends on tool result")
    stats["calls"] += n_calls
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sessions", action="append", default=None,
                    help="session dir (repeatable); default: every pi-home*/sessions")
    ap.add_argument("--out", default=str(DEFAULT_OUT), help="output JSONL")
    ap.add_argument("--val-out", default="", help="optional validation JSONL")
    ap.add_argument("--val-fraction", type=float, default=0.2)
    ap.add_argument("--system-file", default="", help="override the rebuilt system prompt")
    ap.add_argument("--compact-system", action="store_true",
                    help="SMOKE ONLY: trim the system prompt to fit 2048 tokens")
    ap.add_argument("--system-head-chars", type=int, default=3000)
    ap.add_argument("--min-calls", type=int, default=2)
    ap.add_argument("--max-calls", type=int, default=6)
    ap.add_argument("--max-tool-chars", type=int, default=1500)
    ap.add_argument("--allow-no-rag", action="store_true",
                    help="SMOKE ONLY: keep episodes without any *_rag_search")
    ap.add_argument("--allow-dangling", action="store_true")
    ap.add_argument("--keep-thinking", action="store_true",
                    help="not implemented: thinking parts are always stripped")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args(argv)
    args.require_rag = not args.allow_no_rag
    if args.keep_thinking:
        print("warning: --keep-thinking is deliberately a no-op; mixed thinking "
              "examples make the model print `thinking` into answers.", file=sys.stderr)

    roots = [Path(p) for p in args.sessions] if args.sessions else DEFAULT_SESSIONS
    files = sorted({f for r in roots for f in r.rglob("*.jsonl")})
    if not files:
        print(f"no session JSONL under: {', '.join(str(r) for r in roots)}", file=sys.stderr)
        return 1

    stats = Counter()
    by_session = []
    for path in files:
        rows = []
        for system_msg, segment in _segments(path):
            for system_msg, ep in _episodes(system_msg, segment):
                stats["episodes"] += 1
                conv = _convert(system_msg, ep, args, stats)
                if conv:
                    rows.append(conv)
                    stats["kept"] += 1
        if rows:
            by_session.append((path, rows))

    # Dedupe by (user text, ordered tool names); identical trajectories appear
    # when pi retried a request.
    seen, deduped = set(), []
    for path, rows in by_session:
        keep = []
        for conv in rows:
            user = next((m["content"] for m in conv if m["role"] == "user"), "")
            names = tuple(c["function"]["name"] for m in conv
                          if m["role"] == "assistant" for c in m.get("tool_calls", []))
            key = hashlib.sha1((user + "\x00" + "|".join(names)).encode()).digest()
            if key in seen:
                stats["drop:duplicate"] += 1
                continue
            seen.add(key)
            keep.append(conv)
        if keep:
            deduped.append((path, keep))
    by_session = deduped

    # Split by session, not by example: a session's episodes share style and
    # system prompt, so a random split would leak the validation set.
    val = []
    if args.val_out and len(by_session) >= 2:
        n_val_sessions = max(1, round(len(by_session) * args.val_fraction))
        # Deterministic choice: session id hash.
        ordered = sorted(by_session, key=lambda it: hashlib.sha1(str(it[0]).encode()).hexdigest())
        val_paths = {p for p, _ in ordered[:n_val_sessions]}
        val = [r for p, rows in by_session if p in val_paths for r in rows]
        by_session = [(p, rows) for p, rows in by_session if p not in val_paths]
    train = [r for _, rows in by_session for r in rows]

    print(f"sessions scanned : {len(files)}")
    print(f"episodes seen    : {stats['episodes']}")
    print(f"kept (train/val) : {len(train)}/{len(val)}  tool calls: {stats['calls']}")
    for k, v in sorted(stats.items()):
        if k.startswith("drop:"):
            print(f"  {k[5:]:<28} {v}")
    if not train:
        print("\nNothing to write. Data is not usable as-is - see models/FINETUNE.md §3.3: "
              "record 20-30 tasks with a cloud model in the same pi profile, then rerun.",
              file=sys.stderr)
        return 2

    if args.dry_run:
        print("\n--dry-run: nothing written.")
        return 0

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8", newline="\n") as fh:
        for conv in train:
            fh.write(json.dumps({"messages": conv}, ensure_ascii=False) + "\n")
    print(f"\nwrote {out} ({len(train)} rows, {out.stat().st_size:,} bytes)")
    if args.val_out:
        vp = Path(args.val_out)
        vp.parent.mkdir(parents=True, exist_ok=True)
        with vp.open("w", encoding="utf-8", newline="\n") as fh:
            for conv in val:
                fh.write(json.dumps({"messages": conv}, ensure_ascii=False) + "\n")
        print(f"wrote {vp} ({len(val)} rows)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

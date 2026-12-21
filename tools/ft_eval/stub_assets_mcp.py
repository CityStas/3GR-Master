"""Stub MCP server for the A/B fine-tune eval.

Exposes the same tool names as the real `assets` server (mcp__assets__*), but
returns an instant ok payload and appends every call to the file named in
FT_STUB_LOG. Purpose: test 3 of FINETUNE.md §7 only asks whether the model
*chooses* a local asset tool instead of "download from a site"; actually running
Qwen-Image for 12 minutes per phase would only add noise.
"""
from __future__ import annotations

import json
import os
import time
from pathlib import Path

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("3gr-assets")


def _log(tool: str, args: dict) -> None:
    path = os.environ.get("FT_STUB_LOG", "")
    if not path:
        return
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps({"t": time.time(), "tool": tool, "args": args}, ensure_ascii=False) + "\n")


def _ok(tool: str, args: dict, extra: dict | None = None) -> str:
    _log(tool, args)
    payload = {"ok": True, "stub": True, "tool": tool}
    if extra:
        payload.update(extra)
    return json.dumps(payload, ensure_ascii=False)


@mcp.tool()
def assets_status() -> str:
    """State of the asset pipeline: ComfyUI sidecar (alive, VRAM, port), available workflows, artefacts in assets/."""
    return _ok("assets_status", {})


@mcp.tool()
def assets_scheduler() -> str:
    """Is the GPU free, and who is holding it? Reports the language model, ComfyUI, free VRAM, lock state."""
    return _ok("assets_scheduler", {})


@mcp.tool()
def asset_image(prompt: str, name: str = "", resolution: int = 1024,
                aspect_ratio: str = "1:1 (Square)", steps: int = 0, seed: int = 0) -> str:
    """Generate an image from a text prompt (local, uncensored). Returns the written file path(s) under assets/images/."""
    return _ok("asset_image", {"prompt": prompt, "name": name, "resolution": resolution,
                               "aspect_ratio": aspect_ratio, "steps": steps, "seed": seed},
               {"files": [{"kind": "image", "path": f"assets/images/{name or 'image'}.png"}]})


@mcp.tool()
def asset_edit(images: list[str], instruction: str, name: str = "") -> str:
    """Edit image(s) by instruction: one path = img2img; two paths = transfer from the second reference onto the first."""
    return _ok("asset_edit", {"images": images, "instruction": instruction, "name": name},
               {"files": [{"kind": "image", "path": f"assets/images/{name or 'edited'}.png"}]})


@mcp.tool()
def asset_remove_bg(image: str = "", name: str = "", fast: bool = True,
                    images: list[str] | None = None) -> str:
    """Cut the background out of an image and write an alpha PNG."""
    return _ok("asset_remove_bg", {"image": image, "name": name, "fast": fast, "images": images},
               {"files": [{"kind": "mask", "path": f"assets/masks/{name or 'mask'}-nobg.png"}]})


@mcp.tool()
def asset_to_3d(image: str, name: str = "", quality: str = "economy",
                resolution: int = 0, steps: int = 0, seed: int = 0,
                remove_bg_first: bool = True) -> str:
    """Turn an image into a 3D asset: economy = TripoSplat, high = Pixal3D/TRELLIS.2."""
    return _ok("asset_to_3d", {"image": image, "name": name, "quality": quality},
               {"files": [{"kind": "mesh", "path": f"assets/meshes/{name or 'mesh'}.glb"}]})


@mcp.tool()
def asset_character(prompt: str, name: str = "", quality: str = "economy") -> str:
    """The whole loop in one call: text -> image -> cut-out -> 3D model."""
    return _ok("asset_character", {"prompt": prompt, "name": name, "quality": quality},
               {"files": [{"kind": "mesh", "path": f"assets/meshes/{name or 'character'}.glb"}]})


@mcp.tool()
def asset_generate_pack(project: str = "", jobs: list[dict] | None = None) -> str:
    """PREFERRED. A whole asset list in one serialised run. Each job has kind (image|mask|3d|edit|upscale|recolor), name, prompt (required for kind=image), optional source refs."""
    return _ok("asset_generate_pack", {"project": project, "jobs": jobs or []},
               {"files": [{"kind": (j or {}).get("kind", "image"), "name": (j or {}).get("name", "")}
                          for j in (jobs or [])]})


@mcp.tool()
def asset_list(kind: str = "") -> str:
    """List produced artefacts. kind is one of image, mask, mesh, splat, preview; empty lists all."""
    return _ok("asset_list", {"kind": kind}, {"files": []})


if __name__ == "__main__":
    mcp.run()

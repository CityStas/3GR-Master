"""Тонкий адаптер: индексатор живёт в `ragcore.indexer`.

Локально остаётся только `run()`: CLI gdm.py ждёт от него dict-отчёт с прогрессом
по стадиям, а не список IndexReport, как у остальных стеков.
"""
from __future__ import annotations

import time
from pathlib import Path

from ragcore import indexer as _core
from .profile import PROFILE, SOURCE_BY_DIR, EXTS_BY_SOURCE, DEFAULT_EXTS

IndexReport = _core.IndexReport
EMBED_FAIL_LIMIT = _core.EMBED_FAIL_LIMIT
_sha256 = _core.sha256_file


class Indexer(_core.Indexer):
    def __init__(self, store=None, embedder=None, verbose=True):
        super().__init__(store=store, embedder=embedder, verbose=verbose, profile=PROFILE)

    def run(self, project_root: Path | None = None, force: bool = False,
            only: list[str] | None = None) -> dict:
        config = self.config
        only = only or ["official_docs", "project", "cookbook", "troubleshooting",
                        "anti_patterns", "external_assets"]
        reports: dict[str, IndexReport] = {}
        t0 = time.time()

        if "official_docs" in only:
            self._log("[1/5] official Godot 4.7 docs")
            reports["official_docs"] = self.index_source(
                config.GODOT_DOCS_DIR, "official_docs", force=force)
            self._log("  " + reports["official_docs"].line())

        if "project" in only:
            root = Path(project_root) if project_root else config.godot_project_root()
            if root and root.exists():
                self._log(f"[2/5] project: {root}")
                reports["project"] = self.index_source(root, "project", force=force)
                self._log("  " + reports["project"].line())
            else:
                self._log("[2/5] project: не задан (GDM_PROJECT), пропуск")

        for name, folder in (("cookbook", config.COOKBOOK_DIR),
                             ("troubleshooting", config.TROUBLESHOOTING_DIR),
                             ("anti_patterns", config.ANTIPATTERNS_DIR),
                             ("external_assets", config.EXTERNAL_ASSETS_DIR)):
            if name not in only:
                continue
            self._log(f"[*] {name}")
            reports[name] = self.index_source(folder, name, force=force)
            self._log("  " + reports[name].line())

        total = IndexReport(seconds=time.time() - t0)
        for r in reports.values():
            total.scanned += r.scanned
            total.changed += r.changed
            total.skipped += r.skipped
            total.chunks += r.chunks
            total.vectors += r.vectors
        return {
            "total": total.line(),
            "seconds": total.seconds,
            "chunks_added": total.chunks,
            "vectors_added": total.vectors,
            "files_changed": total.changed,
            "files_skipped": total.skipped,
            "per_source": {k: v.line() for k, v in reports.items()},
            "stats": self.store.stats(),
        }

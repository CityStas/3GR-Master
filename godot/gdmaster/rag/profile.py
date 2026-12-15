"""Godot RAG profile: only what differs from the shared `ragcore` core."""
from __future__ import annotations

from .. import config
from . import chunkers
from ragcore.profile import RagProfile

# приоритет источников истины (§20 спеки): project > official docs > cookbook
SOURCE_PRIORITY = {
    "project": 1.0,
    "official_docs": 0.92,
    "cookbook": 0.88,
    "troubleshooting": 0.86,
    "anti_patterns": 0.84,
    # Знания о внешних ассетах — справочные, не про текущий проект. Держим ниже
    # cookbook, чтобы описание источников не перебивало ответ про сам код.
    "external_assets": 0.82,
    "rules": 1.0,
}

SOURCE_BY_DIR = {
    "official_docs": config.GODOT_DOCS_DIR,
    "cookbook": config.COOKBOOK_DIR,
    "troubleshooting": config.TROUBLESHOOTING_DIR,
    "anti_patterns": config.ANTIPATTERNS_DIR,
    "external_assets": config.EXTERNAL_ASSETS_DIR,
}

EXTS_BY_SOURCE = {
    "project": config.PROJECT_TEXT_EXTS,
    "official_docs": {".xml", ".md", ".rst"},
    "cookbook": {".md", ".txt", ".gd", ".json"},
    "troubleshooting": {".md", ".txt", ".gd", ".json"},
    "anti_patterns": {".md", ".txt", ".gd", ".json"},
    "external_assets": {".md", ".txt", ".gd", ".json"},
}
DEFAULT_EXTS = frozenset({".md", ".txt"})


def chunk_file(path, rel_path, source):
    """Godot's class-reference XML has its own chunker; everything else is generic."""
    if path.suffix.lower() == ".xml" and source == "official_docs":
        try:
            raw = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            return []
        return chunkers.chunk_class_ref(raw, rel_path, source)
    return chunkers.chunk_file(path, rel_path, source)


PROFILE = RagProfile(
    name="godot",
    package="gdmaster.rag",
    config=config,
    chunk_cls=chunkers.Chunk,
    chunk_file=chunk_file,
    extra_fields=("extends", "node_type", "scene_path", "node_path"),
    to_dict_fields=("extends", "node_path"),
    to_dict_with_meta=False,
    source_priority=SOURCE_PRIORITY,
    env_prefix="GDM",
    source_dirs=SOURCE_BY_DIR,
    exts_by_source=EXTS_BY_SOURCE,
    default_exts=DEFAULT_EXTS,
)

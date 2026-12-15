"""Three.js RAG profile: only what differs from the shared `ragcore` core."""
from __future__ import annotations

from .. import config
from . import chunkers
from ragcore.profile import RagProfile

# Corpus priority after RRF fusion: the project's own code and hand-written rules win.
SOURCE_PRIORITY = {
    "project": 1.00, "rules": 1.00, "official_docs": 0.94, "official_source": 0.92,
    "official_examples": 0.90, "cookbook": 0.88, "troubleshooting": 0.86, "anti_patterns": 0.84,
}

SOURCE_BY_DIR = {
    "official_docs": config.OFFICIAL_DOCS_DIR,
    "official_source": config.OFFICIAL_SOURCE_DIR,
    "cookbook": config.COOKBOOK_DIR,
    "troubleshooting": config.TROUBLESHOOTING_DIR,
    "anti_patterns": config.ANTIPATTERNS_DIR,
    "rules": config.RULES_DIR,
}

# Extensions accepted per source. `project` keeps the wide web set; the corpora are
# narrower on purpose - we do not want stray assets or configs polluting the index.
EXTS_BY_SOURCE = {
    "project": config.PROJECT_TEXT_EXTS,
    "official_docs": {".md", ".txt", ".html", ".htm", ".json"},
    "official_source": {".js", ".mjs", ".cjs", ".ts", ".wgsl", ".glsl"},
    "cookbook": {".md", ".txt"},
    "troubleshooting": {".md", ".txt"},
    "anti_patterns": {".md", ".txt"},
    "rules": {".md", ".txt"},
}
DEFAULT_EXTS = frozenset({".md", ".txt", ".html", ".htm", ".json"})

PROFILE = RagProfile(
    name="threejs",
    package="threejs.rag",
    config=config,
    chunk_cls=chunkers.Chunk,
    chunk_file=chunkers.chunk_file,
    extra_fields=("extends", "node_type", "scene_path", "node_path"),
    to_dict_fields=("extends",),
    source_priority=SOURCE_PRIORITY,
    env_prefix="THREE",
    source_dirs=SOURCE_BY_DIR,
    exts_by_source=EXTS_BY_SOURCE,
    default_exts=DEFAULT_EXTS,
)

"""Roblox RAG profile: only what differs from the shared `ragcore` core."""
from __future__ import annotations

from .. import config
from . import chunkers
from ragcore.profile import RagProfile

# Corpus priority after RRF fusion. `project` and the hand-written knowledge outrank the
# bulk documentation: the curated kit was written for *this* stack in Russian, while the
# guides are thousands of pages of everything Roblox has ever shipped.
#
# `engine_api` sits just under the guides rather than above them: a member chunk is the
# precise answer for "what does X do", but for "how do I structure a shop" the guides and
# the curated kit are what the model should read. The lexical weights in the store are
# what make the exact-symbol case win, not this table.
SOURCE_PRIORITY = {
    "project": 1.00,
    "curated_kb": 0.99,
    "cookbook": 0.96,
    "troubleshooting": 0.95,
    "anti_patterns": 0.93,
    "official_docs": 0.92,
    "engine_api": 0.90,
    "cloud_docs": 0.88,
}

SOURCE_BY_DIR = dict(config.SOURCE_DIRS)

# Extensions accepted per source. `project` keeps the wide Luau/Rojo set; the corpora are
# narrower on purpose so stray assets and configs do not pollute the index.
EXTS_BY_SOURCE = {
    "project": config.PROJECT_TEXT_EXTS,
    "official_docs": {".md", ".txt"},
    "engine_api": {".md"},
    "cloud_docs": {".md"},
    "curated_kb": {".md", ".txt"},
    "cookbook": {".md", ".txt"},
    "troubleshooting": {".md", ".txt"},
    "anti_patterns": {".md", ".txt"},
}
DEFAULT_EXTS = frozenset({".md", ".txt"})

PROFILE = RagProfile(
    name="roblox",
    package="rbxmaster.rag",
    config=config,
    chunk_cls=chunkers.Chunk,
    chunk_file=chunkers.chunk_file,
    extra_fields=("member_kind", "context"),
    to_dict_fields=("member_kind", "context"),
    source_priority=SOURCE_PRIORITY,
    env_prefix="RBX",
    source_dirs=SOURCE_BY_DIR,
    exts_by_source=EXTS_BY_SOURCE,
    default_exts=DEFAULT_EXTS,
)

"""Thin adapter: the indexer lives in `ragcore.indexer`."""
from __future__ import annotations

from ragcore import indexer as _core
from .profile import PROFILE, SOURCE_BY_DIR, EXTS_BY_SOURCE, DEFAULT_EXTS

IndexReport = _core.IndexReport
EMBED_FAIL_LIMIT = _core.EMBED_FAIL_LIMIT
_sha256 = _core.sha256_file
_iter_files = _core.iter_files


class Indexer(_core.Indexer):
    def __init__(self, store=None, embedder=None, verbose=True):
        super().__init__(store=store, embedder=embedder, verbose=verbose, profile=PROFILE)

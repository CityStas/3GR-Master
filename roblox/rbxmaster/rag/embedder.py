"""Thin adapter: the embedder lives in `ragcore.embedder`."""
from __future__ import annotations

from ragcore import embedder as _core
from .profile import PROFILE

EmbeddingError = _core.EmbeddingError
_clip = _core._clip


class Embedder(_core.Embedder):
    def __init__(self, base_url=None, dim=None, timeout=120.0, max_chars=None):
        super().__init__(base_url=base_url, dim=dim, timeout=timeout,
                         max_chars=max_chars, profile=PROFILE)

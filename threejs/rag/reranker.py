"""Thin adapter: the reranker lives in `ragcore.reranker`."""
from __future__ import annotations

from ragcore import reranker as _core
from .profile import PROFILE

RerankError = _core.RerankError
_clip = _core._clip


class Reranker(_core.Reranker):
    def __init__(self, base_url=None, timeout=None, max_chars=None, batch=None):
        super().__init__(base_url=base_url, timeout=timeout, max_chars=max_chars,
                         batch=batch, profile=PROFILE)

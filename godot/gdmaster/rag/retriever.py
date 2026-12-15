"""Тонкий адаптер: гибридный ретривер живёт в `ragcore.retriever`."""
from __future__ import annotations

from ragcore import retriever as _core
from .profile import PROFILE, SOURCE_PRIORITY

Hit = _core.Hit
format_context = _core.format_context


class Retriever(_core.Retriever):
    def __init__(self, store=None, embedder=None, reranker=None):
        super().__init__(store=store, embedder=embedder, reranker=reranker, profile=PROFILE)

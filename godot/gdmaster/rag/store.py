"""Тонкий адаптер: хранилище живёт в `ragcore.store`, локально только профиль.

Здесь остаётся то, что есть только у Godot: опциональный Qdrant-бэкенд
(`GDM_VECTOR_BACKEND=qdrant`) и `open_store()`.
"""
from __future__ import annotations

import hashlib
import os
import uuid

from ragcore import store as _core
from .profile import PROFILE

sqlite3 = _core.sqlite3
time = _core.time

SCHEMA = _core.schema_sql(PROFILE)


def _build_where(filters, alias=""):
    return _core.build_where(filters, PROFILE, alias)


class IndexStore(_core.IndexStore):
    def __init__(self, db_path=None):
        super().__init__(db_path, PROFILE)


# --------------------------------------------------------------------------
# Опциональный бэкенд Qdrant (GDM_VECTOR_BACKEND=qdrant)
# --------------------------------------------------------------------------

class QdrantVectorStore:
    """Тонкая обёртка над qdrant-client local mode.

    Не используется по умолчанию: local mode держит эксклюзивный лок на
    каталог, а RAG MCP-сервер живёт постоянно. Включать, только если
    индексация и поиск гарантированно не пересекаются по времени.
    """

    def __init__(self, path=None, collection: str = "godot_chunks"):
        from qdrant_client import QdrantClient  # локальный импорт: опциональная зависимость
        self.client = QdrantClient(path=str(path or PROFILE.config.QDRANT_DIR))
        self.collection = collection

    def upsert(self, chunks, vectors) -> int:
        from qdrant_client import models as qm
        if not chunks:
            return 0
        self.client.upsert(
            collection_name=self.collection,
            points=[
                qm.PointStruct(id=_uuid_from(c.id), vector=vectors[i].tolist(), payload=c.payload())
                for i, c in enumerate(chunks)
            ],
        )
        return len(chunks)


def _uuid_from(s: str) -> str:
    return str(uuid.UUID(hashlib_sha1_hex(s)))


def hashlib_sha1_hex(s: str) -> str:
    h = hashlib.sha1(s.encode("utf-8")).hexdigest()
    return f"{h[:8]}-{h[8:12]}-{h[12:16]}-{h[16:20]}-{h[20:32]}"


def open_store() -> IndexStore:
    backend = os.environ.get("GDM_VECTOR_BACKEND", "sqlite").lower()
    if backend == "qdrant":
        # dense в Qdrant, метаданные/lexical всё равно в SQLite
        pass
    return IndexStore()

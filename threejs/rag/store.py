"""Thin adapter: the store lives in `ragcore.store`; only the profile is local."""
from __future__ import annotations

from ragcore import store as _core
from .profile import PROFILE

# Re-exported so tests can monkeypatch `store_mod.sqlite3.connect` / `store_mod.time.sleep`:
# those are the same module objects the core reads, so patching here patches the core.
sqlite3 = _core.sqlite3
time = _core.time

SCHEMA = _core.schema_sql(PROFILE)


def _build_where(filters, alias=""):
    return _core.build_where(filters, PROFILE, alias)


class IndexStore(_core.IndexStore):
    def __init__(self, db_path=None):
        super().__init__(db_path, PROFILE)

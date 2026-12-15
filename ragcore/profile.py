"""Engine profile: everything the shared RAG core needs to know about one stack.

The core never imports an engine `config` or `chunkers` directly. It receives a
`RagProfile`, which carries the engine config module (same attribute names on all
three stacks), the engine `Chunk` class, its `chunk_file` callable, the extra chunk
columns, the source priority table, and the corpus layout.

`package` is the dotted path of the engine's rag package (`threejs.rag`,
`rbxmaster.rag`, ...). `make_store()` / `make_embedder()` / `make_reranker()` import
from it lazily, so the profile module does not create an import cycle with the shims.
"""
from __future__ import annotations

import importlib
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable


@dataclass
class RagProfile:
    name: str
    package: str
    config: Any
    chunk_cls: type
    chunk_file: Callable[[Path, str, str], list]
    # Ordered chunk columns beyond the base set. They become real columns in the
    # `chunks` table and the only extra fields allowed in search filters.
    extra_fields: tuple[str, ...] = ()
    # Extra chunk fields shipped by `Hit.to_dict()` (subset of extra_fields).
    to_dict_fields: tuple[str, ...] = ()
    to_dict_with_meta: bool = True
    source_priority: dict[str, float] = field(default_factory=dict)
    env_prefix: str = "THREE"
    bm25_weights: str = "0.0, 1.0, 8.0, 4.0, 1.0"
    # Corpus layout for the generic Indexer.run(): source name -> root directory.
    source_dirs: dict[str, Path] = field(default_factory=dict)
    # source name -> accepted extensions; `default_exts` when the source is unknown.
    exts_by_source: dict[str, set[str]] = field(default_factory=dict)
    default_exts: frozenset[str] = frozenset({".md", ".txt"})
    # Prune chunks of files that disappeared from a corpus root (guarded on scanned>0).
    prune_removed: bool = True

    # -- factories used by the core when a caller passes no instance -----------
    def make_store(self):
        return importlib.import_module(self.package + ".store").IndexStore()

    def make_embedder(self):
        return importlib.import_module(self.package + ".embedder").Embedder()

    def make_reranker(self):
        return importlib.import_module(self.package + ".reranker").Reranker()

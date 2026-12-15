"""Shared RAG core for every engine stack (Three.js / Godot / Roblox).

The four stacks used to carry four copies of the same store, embedder, reranker,
retriever and indexer. They drifted: a fix landed in one tree and not the others
(the FTS rowid bug was fixed three times, Godot never got the embedder clipping,
Three.js never got `preload`/`repair_vectors`/pruning). This package is the single
implementation; each engine keeps only a `rag/profile.py` (what differs: schema
columns, Chunk class, chunk_file, source priority, config module) and thin shims
that preserve the old import paths.
"""

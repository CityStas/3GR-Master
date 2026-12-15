"""Embedding client for the local `llama-server` (:8081, bge-m3), one implementation.

No HTTP client dependency: `urllib` only. The server rejects a single input whose token
count exceeds its physical batch (`-ub`, per-slot `-c / -np`) with HTTP 500, and that
500 kills the whole batch of EMBED_BATCH texts. So inputs are clipped before sending,
and if a clipped input is still rejected the batch degrades to per-item retries that
halve the clip - while a dead server propagates immediately (retrying an outage 32
times just turns one clear failure into 32 slow ones).
"""
from __future__ import annotations

import json
import os
import re
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed

from .profile import RagProfile

_TOO_LARGE = re.compile(r"too large to process|larger than|exceed", re.I)


class EmbeddingError(RuntimeError):
    pass


def _clip(text: str, limit: int) -> str:
    # An empty string is not a valid server input; a single space is.
    t = text if text.strip() else " "
    return t if len(t) <= limit else t[:limit]


class Embedder:
    def __init__(self, base_url: str | None = None, dim: int | None = None,
                 timeout: float = 120.0, max_chars: int | None = None,
                 profile: RagProfile | None = None):
        if profile is None:
            raise ValueError("Embedder needs a RagProfile")
        self.profile = profile
        self.config = profile.config
        self.base_url = (base_url or self.config.EMBED_BASE_URL).rstrip("/")
        self.dim = dim or self.config.EMBED_DIM
        self.timeout = timeout
        env_max = os.environ.get(f"{profile.env_prefix}_EMBED_MAX_CHARS", "6000")
        self.max_chars = int(max_chars or env_max)
        # The local server must be reached directly: an HTTP_PROXY in the environment
        # would otherwise send 127.0.0.1:8081 through the proxy and get a 502.
        self._opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))

    def _post(self, path: str, payload: dict) -> dict:
        data = json.dumps(payload).encode()
        req = urllib.request.Request(self.base_url + path, data=data,
                                     headers={"Content-Type": "application/json"}, method="POST")
        try:
            with self._opener.open(req, timeout=self.timeout) as r:
                return json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            body = ""
            try:
                body = e.read().decode(errors="replace")[:300]
            except Exception:  # noqa: BLE001
                pass
            raise EmbeddingError(f"HTTP {e.code} from {self.base_url}{path}: {body}") from e
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            raise EmbeddingError(f"embedding server unavailable at {self.base_url}: {e}") from e

    def health(self) -> dict:
        try:
            with self._opener.open(self.base_url + "/health", timeout=5) as r:
                return json.loads(r.read().decode())
        except Exception as e:  # noqa: BLE001
            return {"status": "down", "error": str(e)}

    def wait_ready(self, timeout: float = 120.0) -> bool:
        t0 = time.time()
        while time.time() - t0 < timeout:
            if self.health().get("status") == "ok":
                return True
            time.sleep(1.0)
        return False

    def embed_many(self, texts: list[str], batch: int | None = None) -> list[list[float]]:
        if not texts:
            return []
        batch = batch or self.config.EMBED_BATCH
        parts = [texts[i:i + batch] for i in range(0, len(texts), batch)]
        env_workers = os.environ.get(f"{self.profile.env_prefix}_EMBED_WORKERS",
                                     str(self.config.EMBED_WORKERS))
        workers = min(max(1, int(env_workers)), len(parts))
        results: list = [None] * len(parts)
        if workers == 1:
            for i, p in enumerate(parts):
                results[i] = self._embed_batch(p)
        else:
            with ThreadPoolExecutor(max_workers=workers) as ex:
                futs = {ex.submit(self._embed_batch, p): i for i, p in enumerate(parts)}
                for f in as_completed(futs):
                    results[futs[f]] = f.result()
        return [v for part in results if part for v in part]

    def _embed_batch(self, part: list[str]) -> list[list[float]]:
        try:
            return self._embed_request(part, self.max_chars)
        except EmbeddingError as e:
            # Distinguish "this input is too big" from "the server is gone". Only the
            # former is worth retrying item by item.
            if not _TOO_LARGE.search(str(e)):
                raise
            return [self._embed_one(x) for x in part]

    def _embed_request(self, part: list[str], limit: int) -> list[list[float]]:
        resp = self._post("/v1/embeddings", {"input": [_clip(x, limit) for x in part]})
        data = sorted(resp.get("data", []), key=lambda x: x.get("index", 0))
        if len(data) != len(part):
            raise EmbeddingError("embedding count mismatch")
        return [x["embedding"] for x in data]

    def _embed_one(self, text: str) -> list[float]:
        """Embed a single text, halving the clip until the server accepts it.

        The floor is 64 characters: below that a "too large" rejection cannot be about
        the input any more, it means the server itself is broken - and swallowing that
        would hide a real outage.
        """
        limit = self.max_chars
        while True:
            try:
                return self._embed_request([text], limit)[0]
            except EmbeddingError as e:
                if not _TOO_LARGE.search(str(e)) or limit <= 64:
                    raise
                limit //= 2

    def embed_one(self, text: str) -> list[float]:
        return self.embed_many([text])[0]

    def embed_query(self, text: str) -> list[float]:
        return self.embed_many([text.strip()])[0]

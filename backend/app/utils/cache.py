import hashlib
import time
from collections import OrderedDict, defaultdict, deque
from typing import Any


class InMemoryRateLimiter:
    """Sliding-window rate limiter with optional Redis upgrade path.

    Supports both per-user and global per-minute / per-day free-tier quotas.
    """

    def __init__(self) -> None:
        self._hits: dict[str, deque[float]] = defaultdict(deque)

    def allow(self, key: str, limit: int, window_seconds: int = 60) -> bool:
        if limit <= 0:
            return False
        now = time.monotonic()
        bucket = self._hits[key]
        while bucket and now - bucket[0] > window_seconds:
            bucket.popleft()
        if len(bucket) >= limit:
            return False
        bucket.append(now)
        return True

    def reset(self, prefix: str = "") -> None:
        if not prefix:
            self._hits.clear()
            return
        for key in [k for k in self._hits if k.startswith(prefix)]:
            del self._hits[key]


class BoundedTTLCache:
    """Memory-bounded LRU + TTL cache suited for Render Free tier (512 MB RAM)."""

    def __init__(self, max_entries: int = 256) -> None:
        self._max_entries = max_entries
        self._items: OrderedDict[str, tuple[float, Any]] = OrderedDict()

    @staticmethod
    def make_key(*parts: str) -> str:
        digest = hashlib.sha256("|".join(parts).encode("utf-8")).hexdigest()
        return digest[:32]

    def get(self, key: str) -> Any | None:
        entry = self._items.get(key)
        if not entry:
            return None
        expires_at, value = entry
        if time.monotonic() >= expires_at:
            self._items.pop(key, None)
            return None
        self._items.move_to_end(key)
        return value

    def set(self, key: str, value: Any, ttl_seconds: int = 3600) -> None:
        if ttl_seconds <= 0:
            return
        if key in self._items:
            self._items.move_to_end(key)
        self._items[key] = (time.monotonic() + ttl_seconds, value)
        while len(self._items) > self._max_entries:
            self._items.popitem(last=False)

    def clear(self) -> None:
        self._items.clear()


rate_limiter = InMemoryRateLimiter()
ai_cache = BoundedTTLCache(max_entries=256)

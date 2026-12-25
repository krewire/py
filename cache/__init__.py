import time


class MemoryCache:
    def __init__(self, clock=time.monotonic) -> None:
        self._clock = clock
        self._entries: dict[str, tuple[object, float | None]] = {}

    def set(self, key: str, value: object, ttl: float | None = None) -> None:
        exp = self._clock() + ttl if ttl is not None and ttl > 0 else None
        self._entries[key] = (value, exp)

    def get(self, key: str, default: object = None) -> object:
        item = self._entries.get(key)
        if item is None:
            return default
        value, exp = item
        if exp is not None and self._clock() >= exp:
            del self._entries[key]
            return default
        return value

    def delete(self, key: str) -> None:
        self._entries.pop(key, None)

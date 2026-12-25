from collections.abc import Callable


def retry(attempts: int, fn: Callable):
    limit = max(1, attempts)
    for idx in range(1, limit + 1):
        try:
            return fn()
        except Exception:
            if idx >= limit:
                raise


class FeatureFlags:
    def __init__(self) -> None:
        self._flags: dict[str, bool] = {}

    def set(self, name: str, enabled: bool) -> None:
        self._flags[name] = enabled

    def is_enabled(self, name: str, fallback: bool = False) -> bool:
        return self._flags.get(name, fallback)

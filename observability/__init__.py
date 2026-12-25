class HealthRegistry:
    def __init__(self) -> None:
        self._checks: dict[str, bool] = {}

    def record(self, name: str, ok: bool) -> None:
        self._checks[name] = ok

    def report(self) -> dict:
        return {"ok": all(self._checks.values()), "checks": dict(self._checks)}


class MetricCounter:
    def __init__(self) -> None:
        self._counts: dict[str, int] = {}

    def inc(self, name: str, by: int = 1) -> int:
        val = self._counts.get(name, 0) + by
        self._counts[name] = val
        return val

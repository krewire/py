"""Structured JSON logger with levels and base fields."""

from datetime import datetime, timezone
import json
import sys
from typing import Any, Callable

_RANKS = {"debug": 10, "info": 20, "warn": 30, "error": 40}


class Logger:
    def __init__(
        self,
        level: str = "info",
        service: str | None = None,
        base_fields: dict[str, Any] | None = None,
        sink: Callable[[str], None] | None = None,
    ) -> None:
        self._min_rank = _RANKS.get(level, 20)
        self._service = service
        self._base = dict(base_fields or {})
        self._sink = sink or (lambda line: print(line, file=sys.stderr))

    def info(self, msg: str, **fields: Any) -> None:
        self._emit("info", msg, fields)

    def debug(self, msg: str, **fields: Any) -> None:
        self._emit("debug", msg, fields)

    def error(self, msg: str, **fields: Any) -> None:
        self._emit("error", msg, fields)

    def _emit(self, level: str, msg: str, fields: dict[str, Any]) -> None:
        if _RANKS.get(level, 20) < self._min_rank:
            return
        record: dict[str, Any] = {
            "ts": datetime.now(timezone.utc).isoformat(),
            "level": level,
            "msg": msg,
        }
        if self._service is not None:
            record["service"] = self._service
        record.update(self._base)
        record.update(fields)
        self._sink(json.dumps(record))

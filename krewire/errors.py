"""Structured error codes and exceptions for Krewire Python."""

from enum import StrEnum
from typing import Any


class ErrorCode(StrEnum):
    INVALID_ARGUMENT = "INVALID_ARGUMENT"
    NOT_FOUND = "NOT_FOUND"
    UNAUTHORIZED = "UNAUTHORIZED"
    FORBIDDEN = "FORBIDDEN"
    CONFLICT = "CONFLICT"
    TIMEOUT = "TIMEOUT"
    UNAVAILABLE = "UNAVAILABLE"
    INTERNAL = "INTERNAL"


class KrewireError(Exception):
    def __init__(
        self,
        code: ErrorCode,
        message: str,
        *,
        metadata: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.metadata = metadata or {}

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {
            "name": "KrewireError",
            "code": self.code.value,
            "message": self.message,
        }
        if self.metadata:
            out["metadata"] = self.metadata
        return out

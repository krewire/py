"""Cross-language Krewire polyglot bridge contract for Python services."""

from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Mapping


@dataclass(frozen=True)
class BridgeContext:
    """Krewire runtime context resolved from KRW_* environment variables."""

    env: str
    debug: bool
    auth_url: str
    request_id: str = ""


def read_bridge_context(
    environ: Mapping[str, str] | None = None, request_id: str = ""
) -> BridgeContext:
    """Resolve Krewire runtime context from KRW_ENV, KRW_DEBUG, and KRW_AUTH_URL."""
    source = environ if environ is not None else os.environ
    raw_debug = (source.get("KRW_DEBUG") or "").strip().lower()
    return BridgeContext(
        env=(source.get("KRW_ENV") or "").strip() or "local",
        debug=raw_debug in {"1", "true", "yes"},
        auth_url=(source.get("KRW_AUTH_URL") or "").strip(),
        request_id=request_id or (source.get("KRW_REQUEST_ID") or "").strip(),
    )


def extract_bearer_token(authorization_header: str | None) -> str:
    """Extract a Bearer token from an HTTP Authorization header."""
    if not authorization_header:
        return ""
    trimmed = authorization_header.strip()
    if len(trimmed) < 7 or trimmed[:7].lower() != "bearer ":
        return ""
    return trimmed[7:].strip()


def error_envelope(code: str, message: str, request_id: str = "") -> dict[str, dict[str, str]]:
    """Build a canonical Krewire cross-service JSON error envelope."""
    err: dict[str, str] = {"code": code, "message": message}
    if request_id:
        err["request_id"] = request_id
    return {"error": err}

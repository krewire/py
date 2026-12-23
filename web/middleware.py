"""Framework-agnostic web/HTTP adapters bridging Python apps to Krewire contracts."""

from __future__ import annotations

import json
from typing import Any, Callable, Mapping

from core.bridge import BridgeContext, error_envelope, extract_bearer_token, read_bridge_context


class RequestAdapter:
    """Extracts Krewire runtime context and Bearer auth from any HTTP header mapping."""

    @staticmethod
    def from_headers(
        headers: Mapping[str, str], environ: Mapping[str, str] | None = None
    ) -> tuple[BridgeContext, str]:
        req_id = headers.get("X-Request-Id") or headers.get("x-request-id") or ""
        auth = headers.get("Authorization") or headers.get("authorization")
        return read_bridge_context(environ=environ, request_id=req_id), extract_bearer_token(auth)

    @staticmethod
    def unauthorized(message: str = "missing or invalid bearer token", request_id: str = "") -> dict[str, Any]:
        return error_envelope("UNAUTHORIZED", message, request_id)


class WSGIBridgeMiddleware:
    """Minimal WSGI middleware attaching Krewire BridgeContext to environ."""

    def __init__(self, app: Callable[..., Any], require_auth: bool = False) -> None:
        self.app = app
        self.require_auth = require_auth

    def __call__(self, environ: dict[str, Any], start_response: Callable[..., Any]) -> Any:
        headers = {
            "Authorization": environ.get("HTTP_AUTHORIZATION", ""),
            "X-Request-Id": environ.get("HTTP_X_REQUEST_ID", ""),
        }
        ctx, token = RequestAdapter.from_headers(headers)
        if self.require_auth and not token:
            body = json.dumps(RequestAdapter.unauthorized(request_id=ctx.request_id)).encode("utf-8")
            start_response(
                "401 Unauthorized",
                [("Content-Type", "application/json"), ("Content-Length", str(len(body)))],
            )
            return [body]
        environ["krewire.bridge"] = ctx
        environ["krewire.token"] = token
        return self.app(environ, start_response)

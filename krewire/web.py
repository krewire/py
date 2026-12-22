"""Zero-dependency typed JSON HTTP client with SSRF protection."""

import json
import urllib.error
import urllib.request
from collections.abc import Mapping
from typing import Any

from krewire.errors import ErrorCode, KrewireError
from krewire.security import safe_url


class HttpClient:
    """Minimal JSON HTTP client that enforces safe_url SSRF checks."""

    def __init__(
        self,
        *,
        allow_private: bool = False,
        timeout: float = 15.0,
        default_headers: Mapping[str, str] | None = None,
    ) -> None:
        self.allow_private = allow_private
        self.timeout = timeout
        self.default_headers = dict(default_headers or {})

    def _validate(self, url: str) -> str:
        return safe_url(url, allow_private=self.allow_private)

    def request_json(
        self,
        method: str,
        url: str,
        body: Any = None,
        headers: Mapping[str, str] | None = None,
    ) -> Any:
        target = self._validate(url)
        merged_headers = {"Accept": "application/json", **self.default_headers, **(headers or {})}
        data: bytes | None = None
        if body is not None:
            data = json.dumps(body).encode("utf-8")
            merged_headers.setdefault("Content-Type", "application/json")

        req = urllib.request.Request(target, data=data, headers=merged_headers, method=method.upper())
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                raw = resp.read().decode("utf-8")
                return json.loads(raw) if raw else None
        except urllib.error.HTTPError as exc:
            raise KrewireError(
                ErrorCode.UNAVAILABLE if exc.code >= 500 else ErrorCode.INVALID_ARGUMENT,
                f"HTTP {exc.code} for {method.upper()} {target}",
            ) from exc
        except urllib.error.URLError as exc:
            raise KrewireError(ErrorCode.UNAVAILABLE, f"request failed: {exc.reason}") from exc

    def get_json(self, url: str, headers: Mapping[str, str] | None = None) -> Any:
        return self.request_json("GET", url, headers=headers)

    def post_json(self, url: str, body: Any, headers: Mapping[str, str] | None = None) -> Any:
        return self.request_json("POST", url, body=body, headers=headers)

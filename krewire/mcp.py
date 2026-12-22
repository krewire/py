"""Zero-dependency JSON-RPC 2.0 MCP client built on krewire.web.HttpClient."""

from collections.abc import Mapping
from typing import Any

from krewire.errors import ErrorCode, KrewireError
from krewire.web import HttpClient


class McpClient:
    """Minimal Model Context Protocol (JSON-RPC 2.0) HTTP client."""

    def __init__(
        self,
        endpoint: str,
        *,
        client: HttpClient | None = None,
        headers: Mapping[str, str] | None = None,
    ) -> None:
        self.endpoint = endpoint
        self.client = client or HttpClient()
        self.headers = dict(headers or {})
        self._next_id = 0

    def call(self, method: str, params: Mapping[str, Any] | None = None) -> Any:
        self._next_id += 1
        payload: dict[str, Any] = {
            "jsonrpc": "2.0",
            "id": self._next_id,
            "method": method,
        }
        if params is not None:
            payload["params"] = dict(params)
        resp = self.client.post_json(self.endpoint, payload, headers=self.headers)
        if not isinstance(resp, dict):
            raise KrewireError(ErrorCode.INTERNAL, "invalid JSON-RPC response")
        if "error" in resp and resp["error"] is not None:
            err = resp["error"]
            msg = err.get("message", "RPC error") if isinstance(err, dict) else str(err)
            raise KrewireError(ErrorCode.INTERNAL, f"MCP error: {msg}")
        return resp.get("result")

    def list_tools(self) -> list[dict[str, Any]]:
        result = self.call("tools/list")
        if isinstance(result, dict) and isinstance(result.get("tools"), list):
            return result["tools"]
        return []

    def call_tool(self, name: str, arguments: Mapping[str, Any] | None = None) -> Any:
        return self.call("tools/call", {"name": name, "arguments": dict(arguments or {})})

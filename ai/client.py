"""AI / MCP bridge connecting Python AI workflows with Krewire MCP servers."""

from __future__ import annotations

from typing import Any

from core.bridge import BridgeContext, read_bridge_context
from core.mcp import McpClient


class AgentBridge:
    """High-level helper for invoking Krewire MCP audit, docs, and project tools."""

    def __init__(self, mcp_url: str = "https://krewire.com/mcp", context: BridgeContext | None = None) -> None:
        self.mcp_url = mcp_url
        self.context = context or read_bridge_context()
        self.client = McpClient(mcp_url)

    def build_audit_payload(self, path: str = ".", strict: bool = False) -> dict[str, Any]:
        return {"name": "krew_audit", "arguments": {"path": path, "strict": strict}}

    def build_search_docs_payload(self, query: str, locale: str = "en") -> dict[str, Any]:
        return {"name": "search_docs", "arguments": {"query": query, "locale": locale}}

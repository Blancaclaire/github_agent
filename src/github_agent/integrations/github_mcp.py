"""Cliente MCP de GitHub."""

from contextlib import asynccontextmanager

import httpx2
from mcp.client.streamable_http import streamable_http_client
from strands.tools.mcp import MCPClient

from github_agent.config import Settings

# Principio de mínimo privilegio: el agente solo ve lo que necesita.
ALLOWED_TOOLS = ["get_me", "get_file_contents", "search_repositories"]


def build_github_mcp_client(settings: Settings) -> MCPClient:
    @asynccontextmanager
    async def transport():
        async with httpx2.AsyncClient(
            headers={"Authorization": f"Bearer {settings.github_token}"},
            timeout=httpx2.Timeout(30.0, read=300.0),
        ) as http_client:
            async with streamable_http_client(
                settings.github_mcp_url, http_client=http_client
            ) as streams:
                yield streams

    return MCPClient(transport, tool_filters={"allowed": ALLOWED_TOOLS})

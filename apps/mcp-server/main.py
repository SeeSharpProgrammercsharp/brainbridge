"""
BrainBridge MCP Server.

Exposes `remember` and `recall` as MCP tools, making BrainBridge memory
available to any MCP-compatible client: Claude Code, Cursor, Windsurf, etc.

Usage:
  export BRAINBRIDGE_API_KEY=bb_...
  export BRAINBRIDGE_GATEWAY_URL=http://localhost:8000
  python main.py
"""
import asyncio
import os

import httpx
from mcp import types
from mcp.server import Server
from mcp.server.stdio import stdio_server

GATEWAY_URL = os.getenv("BRAINBRIDGE_GATEWAY_URL", "http://localhost:8000")
API_KEY = os.getenv("BRAINBRIDGE_API_KEY", "")

server = Server("brainbridge")


@server.list_tools()
async def list_tools() -> list[types.Tool]:
    return [
        types.Tool(
            name="remember",
            description="Save content to BrainBridge long-term memory",
            inputSchema={
                "type": "object",
                "properties": {
                    "content":    {"type": "string", "description": "Text to remember"},
                    "project_id": {"type": "string", "description": "Project to file it under"},
                },
                "required": ["content", "project_id"],
            },
        ),
        types.Tool(
            name="recall",
            description="Retrieve relevant memories from BrainBridge",
            inputSchema={
                "type": "object",
                "properties": {
                    "query":      {"type": "string", "description": "What to look for"},
                    "project_id": {"type": "string", "description": "Project to search in"},
                },
                "required": ["query", "project_id"],
            },
        ),
    ]


@server.call_tool()
async def call_tool(name: str, arguments: dict) -> list[types.TextContent]:
    headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}

    async with httpx.AsyncClient() as client:
        if name == "remember":
            resp = await client.post(
                f"{GATEWAY_URL}/memory/remember",
                headers=headers,
                json={"content": arguments["content"], "project_id": arguments["project_id"]},
            )
            data = resp.json()
            return [types.TextContent(type="text", text=f"Memory saved (id={data.get('id')})")]

        if name == "recall":
            resp = await client.post(
                f"{GATEWAY_URL}/memory/recall",
                headers=headers,
                json={"query": arguments["query"], "project_id": arguments["project_id"]},
            )
            data = resp.json()
            return [types.TextContent(type="text", text=data.get("context") or "No memories found.")]

    return [types.TextContent(type="text", text=f"Unknown tool: {name}")]


async def main():
    async with stdio_server() as (read, write):
        await server.run(read, write, server.create_initialization_options())


if __name__ == "__main__":
    asyncio.run(main())

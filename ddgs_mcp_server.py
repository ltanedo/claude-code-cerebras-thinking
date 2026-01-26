#!/usr/bin/env python3
"""
DDGS MCP Server - A stdio MCP server for DDGS (Dux Distributed Global Search).
"""

from typing import Any

from ddgs import DDGS

from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

# Create server instance
server = Server("ddgs-search")


@server.list_tools()
async def list_tools() -> list[Tool]:
    """List available tools."""
    return [
        Tool(
            name="search_text",
            description="Perform a text metasearch across multiple search engines",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {"type": "string"},
                    "max_results": {"type": "integer", "default": 10}
                },
                "required": ["query"]
            }
        ),
        Tool(
            name="search_images",
            description="Perform an image search",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {"type": "string"},
                    "max_results": {"type": "integer", "default": 10}
                },
                "required": ["query"]
            }
        ),
        Tool(
            name="search_news",
            description="Perform a news search",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {"type": "string"},
                    "max_results": {"type": "integer", "default": 10}
                },
                "required": ["query"]
            }
        ),
        Tool(
            name="search_videos",
            description="Perform a video search",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {"type": "string"},
                    "max_results": {"type": "integer", "default": 10}
                },
                "required": ["query"]
            }
        ),
        Tool(
            name="search_books",
            description="Perform a book search",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {"type": "string"},
                    "max_results": {"type": "integer", "default": 10}
                },
                "required": ["query"]
            }
        ),
    ]


@server.call_tool()
async def call_tool(name: str, arguments: dict[str, Any]) -> list[TextContent]:
    """Handle tool calls."""
    ddgs = DDGS()
    max_results = arguments.get("max_results", 10)

    try:
        if name == "search_text":
            results = ddgs.text(query=arguments["query"], max_results=max_results)
            return [TextContent(type="text", text=str(results))]
        elif name == "search_images":
            results = ddgs.images(query=arguments["query"], max_results=max_results)
            return [TextContent(type="text", text=str(results))]
        elif name == "search_news":
            results = ddgs.news(query=arguments["query"], max_results=max_results)
            return [TextContent(type="text", text=str(results))]
        elif name == "search_videos":
            results = ddgs.videos(query=arguments["query"], max_results=max_results)
            return [TextContent(type="text", text=str(results))]
        elif name == "search_books":
            results = ddgs.books(query=arguments["query"], max_results=max_results)
            return [TextContent(type="text", text=str(results))]
        else:
            return [TextContent(type="text", text=f"Unknown tool: {name}")]
    except Exception as e:
        return [TextContent(type="text", text=f"Error: {e}")]


async def main() -> None:
    """Main entry point."""
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            server.create_initialization_options()
        )


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
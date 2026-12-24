#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""test_client.py —— 本地验证 asset_library_server 的 MCP 工具是否可用"""

import asyncio
import os

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

SERVER_DIR = os.path.dirname(os.path.abspath(__file__))


async def main():
    params = StdioServerParameters(
        command="python",
        args=[os.path.join(SERVER_DIR, "asset_library_server.py")],
        cwd=SERVER_DIR,
    )
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            print("工具列表:", [t.name for t in tools.tools])
            print("=" * 50)

            cases = [
                ("list_categories", {}),
                ("search_assets", {"query": "草地"}),
                ("search_assets", {"category": "icons"}),
                ("search_assets", {"tag": "seamless"}),
                ("get_asset", {"asset_id": "tileset_grass"}),
                ("get_asset", {"asset_id": "不存在的id"}),
                ("get_license", {}),
            ]
            for name, args in cases:
                r = await session.call_tool(name, args)
                texts = [c.text for c in r.content if hasattr(c, "text")]
                print(f"\n[{name}] {args}")
                print("  ->", (texts[0][:400] if texts else r.content))


asyncio.run(main())

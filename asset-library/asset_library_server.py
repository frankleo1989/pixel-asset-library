#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
asset_library_server.py —— 治愈系田园奇幻像素素材库 MCP Server

让 AI 编程工具（Cursor / Claude Code / WorkBuddy / CodeBuddy / Codex 等）
能搜索、查看、下载素材，并把素材文件装进用户游戏项目。

工具：
  search_assets    按关键词 / 分类 / 标签搜索素材
  get_asset        获取单个素材详情（含文件绝对路径）
  list_categories  列出素材分类与数量
  get_license      返回授权条款

运行（stdio 传输，默认）：
  python asset_library_server.py

依赖：pip install mcp
"""

import json
import os
from pathlib import Path

from mcp.server.fastmcp import FastMCP

BASE_DIR = Path(__file__).resolve().parent
MANIFEST_PATH = BASE_DIR / "manifest.json"


def load_manifest() -> dict:
    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


mcp = FastMCP("田园奇幻像素素材库")


@mcp.tool()
def search_assets(query: str = "", category: str = "", tag: str = "") -> list[dict]:
    """搜索素材库。query 匹配名称/描述/标签，category 过滤分类，tag 过滤标签。返回匹配的素材列表。"""
    manifest = load_manifest()
    q = (query or "").lower().strip()
    results = []
    for a in manifest["assets"]:
        if category and a["category"] != category:
            continue
        if tag and tag not in a["tags"]:
            continue
        if q:
            hay = " ".join(
                [a["name"], a.get("description", ""), " ".join(a["tags"]), a["category"]]
            ).lower()
            if q not in hay:
                continue
        results.append(a)
    return results


@mcp.tool()
def get_asset(asset_id: str) -> dict:
    """获取单个素材详情，返回字段含 absolute_path（文件绝对路径）和 exists，可据此复制素材文件到项目。"""
    manifest = load_manifest()
    for a in manifest["assets"]:
        if a["id"] == asset_id:
            abs_path = str((BASE_DIR / a["file"]).resolve())
            detail = dict(a)
            detail["absolute_path"] = abs_path
            detail["exists"] = os.path.exists(abs_path)
            return detail
    return {
        "error": f"未找到素材: {asset_id}",
        "available_ids": [a["id"] for a in manifest["assets"]],
    }


@mcp.tool()
def list_categories() -> dict:
    """列出素材库的分类及各类素材数量。"""
    manifest = load_manifest()
    cats: dict[str, int] = {}
    for a in manifest["assets"]:
        c = a["category"]
        cats[c] = cats.get(c, 0) + 1
    return {"categories": cats, "total": len(manifest["assets"])}


@mcp.tool()
def get_license() -> dict:
    """返回素材库的名称与授权条款。"""
    manifest = load_manifest()
    return {
        "name": manifest["name"],
        "license": manifest.get("license", ""),
        "terms": manifest.get("license_terms", ""),
    }


if __name__ == "__main__":
    mcp.run()

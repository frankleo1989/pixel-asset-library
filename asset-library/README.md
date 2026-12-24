# 治愈系田园奇幻像素素材库 · MCP Server

让 AI 编程工具（Cursor / Claude Code / WorkBuddy / CodeBuddy / Codex）直接搜索、查看、下载你的素材。

## 文件结构

```
asset-library/
├── asset_library_server.py   # MCP Server 主程序
├── manifest.json             # 素材清单（元数据）
├── llms.txt                  # 给 AI 工具读的说明
├── test_client.py            # 本地测试脚本
└── assets/                   # 素材文件
    ├── character/  tileset/  icons/  building/  decor/  ui/  preview/
```

## 工具

| 工具 | 作用 |
|---|---|
| `search_assets(query, category, tag)` | 搜索素材（关键词/分类/标签） |
| `get_asset(asset_id)` | 获取详情 + 文件绝对路径 |
| `list_categories()` | 列出分类与数量 |
| `get_license()` | 返回授权条款 |

## 本地运行（依赖 mcp<2）

```bash
pip install "mcp<2"
python asset_library_server.py
```

## 接入各 AI 工具（stdio 方式）

通用配置片段（本地 stdio server）：

```json
{
  "mcpServers": {
    "asset-library": {
      "command": "python",
      "args": ["C:/Users/14842/WorkBuddy/2026-12-24-12-59-09/asset-library/asset_library_server.py"]
    }
  }
}
```

### Cursor
编辑 `~/.cursor/mcp.json`，把上面的 `asset-library` 条目合并进 `mcpServers`。

### Claude Code
```bash
claude mcp add asset-library -- python "C:/Users/14842/WorkBuddy/2026-12-24-12-59-09/asset-library/asset_library_server.py"
```

### WorkBuddy
1. 打开连接器管理页 → 右上角「自定义连接器」→ 添加；
2. 类型选 stdio，命令填 `python`，参数填 `C:/Users/14842/WorkBuddy/2026-12-24-12-59-09/asset-library/asset_library_server.py`；
3. 或直接改 `~/.workbuddy/mcp.json` 合并上面的条目。

### CodeBuddy / Codex
分别编辑各自的 `mcp.json`，合并上面的 `asset-library` 条目。

## 使用示例（接入后在 AI 工具里说）

- 「搜索一下素材库里有没有草地 tile」
- 「把草帽农夫的角色 spritesheet 复制到我的项目 assets 目录」
- 「这个素材库的授权是什么？能商用吗？」

## 扩展素材

往 `assets/` 加文件，并在 `manifest.json` 的 `assets` 数组里加一条记录即可，重启 server 生效。

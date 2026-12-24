# 治愈系田园奇幻像素素材库
### Cozy Fantasy Pixel Art Asset Library

> 给「用 AI 做游戏的人」的开箱即用成套像素 RPG 素材 —— 角色、怪物、场景、图标、UI 成套搭配，画风统一，直接进引擎。
>
> Open-and-use pixel RPG assets for people building games with AI — characters, monsters, tilesets, icons and UI in one consistent style, ready for your engine.

一套 **16-bit · 治愈系田园奇幻** 风格的像素素材。区别于市面常见的「黑暗地牢 / 血腥怪物」像素包，走温暖、自然、低龄友好的路线。

A **16-bit cozy fantasy** pixel art pack — warm, natural and kid-friendly, unlike the usual dark-dungeon or gory-monster pixel packs.

---

## ✨ 特性

- **成套搭配**：角色、怪物、NPC、地面 tileset、图标、UI、建筑、装饰统一风格，不用自己东拼西凑
- **画风统一**：16×16 网格 + 32 色统一调色板，一张「风格基准图」锚定全套
- **引擎就绪**：PNG + Tiled JSON，可导入 RPG Maker / Godot / Unity
- **可商用**：用于个人与商业游戏项目，无需署名

---

## 🗂 素材库内容（27 个素材 · 9 分类）

| 分类 | 数量 | 内容 |
|---|---|---|
| character | 1 | 草帽农夫（四方向行走） |
| npc | 4 | 村长 / 铁匠 / 女商人 / 农妇 |
| monsters | 8 | 6 敌人（史莱姆/野猪/蘑菇怪/蝙蝠/狼/石头人）+ 2 Boss（树精/石头巨人） |
| tileset | 7 | 草地 / 泥土 / 水面 / 地牢石板 / 木地板 / 地牢砖块 / 室内地砖 |
| icons | 3 | 图标集 / 木材 / 钥匙（另有 170 图标清单） |
| building / decor / ui / preview | 4 | 小屋 / 树木 / UI 套件 / 风格基准图 |

---

## 🚀 在线体验

- **落地页（免费 Starter Kit 下载）**：https://pixel-asset-library.app.workbuddy.host/?sharecode=D475VW5M5K

---

## 📁 目录结构

```
├── asset-library/          # 素材库 + MCP Server
│   ├── asset_library_server.py   # MCP 服务端（搜索/获取/分类/授权）
│   ├── manifest.json             # 素材清单（元数据）
│   ├── llms.txt                  # 给 AI 工具读的说明
│   └── assets/                   # 素材文件（按分类分目录）
├── asset-site/             # 落地页（展示 + 免费下载）
│   ├── index.html
│   └── free-starter-kit.zip      # 免费包（11 素材打包）
└── tileset-tools/          # tileset 无缝化工具
    └── tileset_processor.py      # 去边框 / 无缝化 / 切片 / edge bleeding
```

---

## 🤖 MCP 使用（让 AI 工具直接搜索下载素材）

素材库通过 MCP（Model Context Protocol）接入 AI 编程工具，可在 Cursor / Claude Code / WorkBuddy / CodeBuddy 中直接搜索、下载素材。

**工具**：

| 工具 | 作用 |
|---|---|
| `search_assets(query, category, tag)` | 搜索素材 |
| `get_asset(asset_id)` | 获取详情 + 文件绝对路径 |
| `list_categories()` | 列出分类与数量 |
| `get_license()` | 返回授权条款 |

**本地运行**：

```bash
pip install "mcp<2"
python asset-library/asset_library_server.py
```

**接入配置**（stdio）：

```json
{
  "mcpServers": {
    "asset-library": {
      "command": "python",
      "args": ["asset-library/asset_library_server.py"]
    }
  }
}
```

---

## 🧩 tileset 无缝化工具

AI 生成的 tile 常带边框、不能无缝平铺。`tileset_processor.py` 解决这个问题：

```bash
# 去边框 + 无缝化（偏移一半法）
python tileset-tools/tileset_processor.py seamless -i 草地.png -o 草地_无缝.png --crop 150

# 切片 + 生成 Tiled JSON
python tileset-tools/tileset_processor.py slice -i tileset.png -o out --tile 32

# edge bleeding（防引擎渲染缝隙）
python tileset-tools/tileset_processor.py bleed -i tileset.png -o out.png --tile 32
```

---

## 📄 授权说明

- ✅ 可免费用于个人与商业游戏项目
- ✅ 无需署名（欢迎署名）
- ❌ 禁止将素材本身单独转售、再分发或上传至其他素材平台

---

## 🛠 技术栈

- Python 3（MCP Server、tileset 工具）
- MCP（Model Context Protocol）
- 像素素材：AI 生成 + 后处理（去边框 / 无缝化）

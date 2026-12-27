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

## 🗂 素材库内容（158 个素材 · 免费 50 + 付费 108）

| 分类 | 免费 | 付费 | 内容 |
|---|---|---|---|
| character | 4 | 0 | 农夫 / 农场女孩 / 渔夫 / 面包师 |
| npc | 0 | 10 | 村长 / 铁匠 / 女商人 / 农妇 / 医生 / 酒馆老板 / 猎人 / 裁缝 / 小孩 / 老奶奶 |
| monsters | 0 | 16 | 敌人 14 + Boss 2 |
| tileset | 7 | 10 | 草地 / 泥土 / 水面 / 雪地 / 沙地 / 地牢 / 火山 / 冰面 等 |
| icons | 23 | 60 | 食物 / 材料 / 武器 / 防具 / 魔法 / 货币图标 |
| decor | 12 | 8 | 栅栏 / 石头 / 箱子 / 井 / 稻草人 / 铁砧 / 陶罐 / 木桌 / 木椅 等 |
| building | 2 | 4 | 小屋 / 谷仓 + 铁匠铺 / 酒馆 / 杂货店 / 教堂 |
| ui / preview | 2 | 0 | UI 套件 / 风格基准图 |

---

## ❄️ 第二套 · 冰雪主题包（104 素材 · 付费）

| 分类 | 数量 | 内容 |
|---|---|---|
| icons | 64 | 冰雪食物 / 材料 / 武器防具 / 魔法货币图标 |
| monsters | 16 | 冰史莱姆 / 雪人怪 / 企鹅战士 / 雪狼 / 白熊 等 + Boss 冰霜巨人 / 雪之女王 |
| npc | 10 | 冰法师 / 雪人村民 / 企鹅商人 / 冰之女王 等 |
| tileset | 10 | 雪地 / 冰面 / 冻土 / 冰砖 / 冰川 / 冰湖 等 |
| building / decor | 4 | 冰屋 / 雪城堡 / 冰晶簇 / 雪松 |

与田园奇幻包同规格（16×16 网格、32 色、PNG），冰雪蓝白配色。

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

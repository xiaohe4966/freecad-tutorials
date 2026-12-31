# freecad-tutorials · FreeCAD 新手实战教程（真实截图版）

> 由 AI 驱动**真实运行 FreeCAD** 自动操作并截图生成的中文入门教程系列。
> 每篇教程的截图都带 ⭕红圈 + 数字标注：**告诉你点哪里、看哪里**，并复现真实报错。

## 📖 教程列表

| 教程 | 内容 | 链接 |
|---|---|---|
| ① 草图 ↔ 零件实体入门 | 工作台/Body/基准面/约束/Pad 拉伸 + 报错复现 + 自查表 | [HTML 教程](tutorials/FreeCAD草图与实体入门教程.html) |
| ② 新手避坑指南 | 10 大高频坑 + 报错对照表 + 快捷键 | [docs/新手避坑指南.md](docs/新手避坑指南.md) |
| ③ 尺寸约束速查图 | 真实图标 + 快捷键对照 | [docs/尺寸约束速查图.png](docs/尺寸约束速查图.png) |

*（后续新教程会持续加入这个表格）*

## 🧠 一句话心法

> **「Body 装一切，草图锁形状，Pad 变实体，双击树里随时改。」**

## 🤖 这些教程是怎么生成的

所有截图**不是手画的示意图**，而是由 AI 在真实 FreeCAD 中自动执行操作、逐步截屏、复现报错后标注生成的：

1. PySide/Qt 脚本驱动 FreeCAD GUI（切工作台 → 建 Body → 选基准面 → 画草图 → 加约束 → Pad → 复现「草图在 Body 外」报错）
2. `screencapture` 分屏截取真实窗口
3. PIL 自动标注（红圈 + 编号徽章）
4. 截图内嵌 base64，产出**单文件自包含 HTML**（发谁都能看）

完整的自动化脚本和踩坑记录在 [`skill/`](skill/freecad-tutorial/) 目录：

```
skill/freecad-tutorial/
├── SKILL.md                        # 技能说明
├── scripts/
│   ├── freecad_flow.py             # GUI 自动化主流程（含完整踩坑规避）
│   ├── annotate.py                 # 截图标注（红圈+编号徽章）
│   ├── dump_shortcuts.py           # 从本机 FreeCAD 提取权威快捷键+图标
│   ├── make_cheatsheet.py          # 生成速查图
│   └── embed_images.py             # 截图内嵌 HTML
├── references/
│   ├── automation-lessons.md       # GUI 自动化踩坑实录（9 大坑）
│   ├── pitfalls.md                 # 新手坑知识库
│   └── shortcuts.md                # Sketcher 快捷键权威数据
└── assets/
    ├── tutorial-template.html      # 教程 HTML 模板（深色/自适应/点击放大）
    └── icons/                      # 本机 FreeCAD 真实工具图标（50 个）
```

## 📦 环境说明

- 实测版本：FreeCAD 26.3.0（macOS）
- UI 文案为简体中文；不同版本快捷键可能不同，请以 `dump_shortcuts.py` 输出为准

## 📄 License

[MIT](LICENSE)

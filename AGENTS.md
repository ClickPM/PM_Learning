# AGENTS.md

PM_Learning 是一个公开的 Obsidian 学习仓库：AI 原生产品经理的学习路线、Harness 源码拆解、编程语言教程、技术博客归档与分享稿。本文件是面向所有 Agent 的仓库约定正本。

## 仓库结构

```text
PM_Learning/
├── README.md          # 公开首页：目录地图与系列入口
├── AGENTS.md          # 本文件：结构、写作与隐私约定
├── 学习分享/          # 体系化教程与专题
│   ├── Agent基础知识/ # 14 阶段学习路线：每阶段「讲义-*.md」+「实践-*.md」，另有术语表与资料索引
│   ├── Pi/、Claude Code Harness/、Codex Harness/、DeepSeek Harness/、Zed Agent/
│   ├── Harness Engineering/、Encore/
│   ├── TypeScript深度教程/、Rust深度教程/
│   ├── AI native软件工程教程/、AI资料/（技术博客归档 + 索引）
│   └── 内容分享/      # 分享稿，只保留定稿版，一主题一目录
├── Raws/              # 外部原文剪藏，按原文标题存放
├── 通用知识/          # 工具笔记：Obsidian 语法、提示词模板
├── 外部活动/          # 活动纪要：<YYYY-MM-DD-活动名>/纪要.md
└── .agents/skills/notes-package-builder/
                       # 笔记打包技能：plan JSON + 构建/校验脚本（见其 SKILL.md）
```

新增内容按上表归类，不在根目录散落文件，不新建上表之外的顶层目录（确有需要先更新本文件与 README）。

## 写作约定（Obsidian Markdown）

- 仓库内引用一律使用根相对双链：`[[目录/文件名]]`、`[[目录/文件名|显示名]]`、`[[文件名#章节]]`；不要用 `[[../路径]]`，也不要带已废弃的旧前缀。
- Markdown 表格单元格内的双链管道符必须转义为 `\|`，例如 `[[目录/文件名\|显示名]]`，否则会切裂表格列。
- 仅外部网页使用普通链接 `[文本](url)`；图片附件用 `![[附件.png]]` 或标准 Markdown 图片语法，路径相对所在文档。
- 每篇正式文档保留 Frontmatter（`title` / `tags` 等既有字段按系列惯例）与文末 `Related Documents` 章节；不手改自动生成的内容（如有）。
- 教程系列用 `README-教程总览.md` 或学习路线入口串联章节；新增章节时同步更新系列入口与本仓库 README 的目录地图。
- 标题与正文默认中文；代码、命令、路径与英文技术术语保持原样，首次出现的重要术语可附英文原名。

## 公开仓库卫生（红线）

本仓库公开发布，任何文件（正文、Frontmatter、文件名、HTML/SVG/JSON、脚本注释）不得包含：

- 凭据与密钥、令牌、Cookie、私有服务器地址与内网 IP、本机绝对路径、个人账号名与真实姓名等个人标识；
- 任何雇主名称、内部工具名、内部服务名、内部目录名与未脱敏的专有业务案例、数据与链接；
-指向未收录附件的链接（大体积课件、录音、截图包不进仓库，纪要只留正文）。

示例一律泛化为通用场景（通用电商 / 订单与履约、通用差旅、企业级 SaaS 客服等），保留方法与结构，不保留来源信息。提交前自查一遍：`grep` 敏感词与绝对路径、检查双链可达、确认无新增大体积二进制文件。

## notes-package-builder

把 `学习分享/`（或任意 Markdown 语料树）打包为 Notes 发布包时使用 `.agents/skills/notes-package-builder/`：

1. 复制 `reference/examples/example-notes.plan.json` 为自己的计划 JSON，改 `sourceRoot`（如指向 `学习分享/`）与系列映射；
2. 跑 `scripts/build_package.py <plan.json> --no-publish` 先构建校验，阅读报告；
3. 确认无误后再替换目标目录；发布到站点是独立步骤，用目标站点的 MCP 工具（如 `<notes-site-mcp>` 的 `notes_series_upsert` / `notes_asset_put` / `notes_chapter_upsert`），配图先于引用章节上传；
4. 只校验已有包时跑 `scripts/validate_package.py <package-dir> --plan <plan.json>`。

技能的契约、发现规则与转换细节见该目录的 `SKILL.md` 与 `reference/`；改动技能脚本后跑一遍 Python 编译检查，保证脚本可运行。

## 维护原则

- 仓库约定只写在本文件；系列专属说明写在系列的路线/总览入口，不重复抄写。
- 规则变更时在同一次修改中同步更新 README 目录地图（结构变化）与相关系列入口。

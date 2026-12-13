# notes-package-builder

把 markdown 语料库（Obsidian vault 或任意目录树）打包成 Notes 站点可直接发布的**标准交付包**：
分类 → 系列 → 章节，每系列一份 `series.json`，正文重写为标准 GFM，
配图本地化并转成内容哈希命名的 WebP，交付前跑完一整套契约自检。

## 功能特性

- **配置驱动**：一份 plan JSON 描述「哪些目录 → 哪个系列 / 分类 / 章节序」，
  同一套管道可复用于任意来源树
- **五类章节发现规则**：`file` / `numbered` / `glob` / `folders` / `select`，覆盖
  教程章节、阶段式讲义+实践、第三方文章档案等结构
- **正文重写**：去 frontmatter、去零宽/控制字符、callout 转引用块、wikilink 解析（含跨系列）、
  相对链接重映射或退化、标题层级归一、setext 标题陷阱修复
- **配图管道**：外链下载 + 本地图统一转 WebP（宽 ≤1600px）、按内容哈希改名、
  正文改写为 `/notes/<系列slug>/<hash>.webp`、同名去重
- **原子发布**：先构建到 `<out>.build` 并通过校验，再整体替换目标目录；
  失败不会留下半成品，也不会毁掉上一版
- **可独立复跑的校验器**：`validate_package.py` 可在任何时候对已有包做全量契约自检

## 安装依赖

```bash
pip install -r scripts/requirements.txt
```

（Pillow 用于图像转换，PyYAML 用于读取源文件 frontmatter；本仓 `.venv` 已具备。）

## 快速开始

> 示例 `reference/examples/example-notes.plan.json` 中的 `sourceRoot` / `outputRoot` 仅为占位路径；执行前请复制并按本机实际路径替换（例如把 `sourceRoot` 指向本仓库的 `学习分享/`），或通过 `--out` / `--stage` 参数覆盖。

```bash
# macOS / Linux（Windows 下将 .venv/bin/python 替换为 .venv/Scripts/python.exe）

# 构建 + 校验 + 发布到 plan 里的 outputRoot（或用 --out 覆盖目标路径）
.venv/bin/python scripts/build_package.py <your-plan.json> --out /tmp/notes-package

# 只构建并校验，不动目标目录（先看结果）
.venv/bin/python scripts/build_package.py <your-plan.json> --no-publish --stage /tmp/notes-check

# 只校验一个已有的包
.venv/bin/python scripts/validate_package.py /tmp/notes-package --plan <your-plan.json>
```

## 参数说明

### build_package.py

| 参数 | 说明 |
|---|---|
| `plan`（位置参数） | plan JSON 路径 |
| `--out DIR` | 覆盖 plan 里的 `outputRoot` |
| `--stage DIR` | 暂存目录，默认 `<out>.build` |
| `--no-publish` | 只构建和校验，不替换目标目录 |
| `--skip-validate` | 跳过自检（不建议） |

### validate_package.py

| 参数 | 说明 |
|---|---|
| `package`（位置参数） | 包根目录 |
| `--plan` | 从 plan 读取分类白名单与「必须有 sourceUrl」的系列 |
| `--max-content-bytes` | 单篇正文上限，默认 1048576 |
| `--max-asset-bytes` | 单张配图上限，默认 4194304 |
| `--allow-non-webp` | 放宽 WebP 要求（仅调试用） |

## 使用场景

### 场景 1：新增一个教程目录并并入交付包

1. 在 plan 的 `series[]` 里加一项：`slug` / `categorySlug` / `name` / `sourceDir`，
   章节用 `file`（README，`pinned: true`、`ordinal: 0`）+ `numbered`（`第*章-*.md`）
2. 跑构建；若新系列里的 wikilink 指向其它系列章节，会自动解析成站内链接
3. 校验通过后即可交给发布流程

### 场景 2：第三方文章档案（只收中译、必须有原文链接）

`select` 规则按文件名过滤 + 按 frontmatter 字段门禁：

```jsonc
{
  "kind": "select",
  "glob": "**/*.md",
  "excludeIf": [{ "match": "*Original*" }, { "match": "*Detailed*", "unless": "*Chinese*" }],
  "requireFrontmatter": ["source"],     // 没有 source 字段的篇目不收
  "slugStrip": ["-Chinese-\\d{8}$", "-\\d{8}$"],
  "sort": "published-desc",
  "labelPattern": "{i:03d}"
}
```

### 场景 3：只想知道一个包能不能发

```bash
# macOS / Linux（Windows 用 .venv/Scripts/python.exe 及对应本地路径）
.venv/bin/python scripts/validate_package.py /tmp/notes-package --plan <your-plan.json>
```

逐条打印问题（slug 非法、缺 frontmatter、相对链接、非 WebP 配图、标题层级……），
全绿时输出 `[SUCCESS] ... satisfies the publishing contract`。

## 输出结构

```text
<outputRoot>/
  <系列slug>/
    series.json          # 系列与章节元数据
    <章节slug>.md        # 标准 GFM 正文，无 frontmatter
    assets/
      <16位十六进制>.webp
```

## 注意事项

- **发布不在本 skill 内**：交付包通过你的 Notes 站点 MCP（`<notes-site-mcp>`）管理面工具发布，顺序是
  `notes_series_upsert` → `notes_asset_put` → `notes_chapter_upsert`；
  配图必须先于引用它的章节上传
- **排序稳定**：`select` 的章节 slug 由文件名派生，改名会改变线上 URL
- **歧义 wikilink 退化为纯文本**：同名文件（如多个 `README-教程总览`）不做猜测
- **排除目录按名剪枝**：默认 `原始资料`、`assets`；原始资料不会被收录，也不会生成指向它的链接
- **外链图片尽力而为**：下载失败的保留原 `https://` 地址并在报告中列出
- **不可见字符会被清除**：零宽空格 / 双向控制符 / C0-C1 控制字符会污染肉眼审查，
  其中「零宽空格当链接文字」会发布出一个看不见的链接；validator 会标出残留项及其码位

## 更新日志

- 2026-09-10：初版。抽取自 Notes 交付包的手工整理过程；
  已覆盖 14 系列 / 241 章 / 103 图，并与人工修正后的已发布版本逐字节对齐。

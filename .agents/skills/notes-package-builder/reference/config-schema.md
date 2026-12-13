# Plan schema

A plan is a single JSON file. Paths in `series[].sourceDir` and every chapter
`path` / `glob` are relative to `sourceRoot`; absolute paths are also accepted.

```jsonc
{
  "sourceRoot": "<your-vault>/学习分享",     // where the markdown lives
  "outputRoot": "D:/tmp/notes-package",  // where the package is published

  "categories": [                         // the site's fixed category set
    { "slug": "pm", "name": "产品经理", "dot": "#2563eb" }
  ],

  "options": {
    "localizeExternalImages": true,       // false = leave http(s) images as URLs
    "maxImageWidth": 1600,
    "webpQuality": 82,
    "maxAssetBytes": 4194304,
    "maxContentBytes": 1048576,
    "excludeDirNames": ["原始资料", "assets"],
    "stripFrontmatter": true
  },

  "series": [
    {
      "slug": "pi",                       // = directory name in the package
      "categorySlug": "deep-dive",
      "name": "Pi",                       // display name, may be Chinese
      "description": "…",                 // ≤512 chars, may be ""
      "sortOrder": 40,                    // 0–9999, ordering inside the category
      "sourceDir": "Pi",
      "requireSourceUrl": false,           // true = validator demands sourceUrl
      "chapters": [ /* discovery rules, see below */ ]
    }
  ]
}
```

`categories` is used by the validator as the allowed set for `categorySlug`. The
`dot` colour and `name` are only consumed by whoever creates the categories over
MCP — the builder does not write them into the package.

## Chapter discovery rules

Rules run in the order written; each contributes chapters, and ordinals must stay
unique across the whole series. Templates accept `{n}`, `{n:02d}`, `{i}`,
`{stage}`, `{stage:02d}`.

### `file` — one named chapter

```jsonc
{ "kind": "file", "path": "README-教程总览.md",
  "slug": "readme", "label": "README", "ordinal": 0, "pinned": true }
```

Use for a course overview, a research summary, a hand-written index. `title` and
`summary` can be given explicitly to override what is extracted from the body.

### `numbered` — files carrying an ordinal

```jsonc
{ "kind": "numbered", "glob": "第*章-*.md",
  "slugPattern": "chapter-{n:02d}", "labelPattern": "{n:02d}", "ordinalOffset": 0 }
```

The number is read with `numberRegex` (default `第(\d+)章`) and is used for
sorting, so chapter 2 precedes chapter 10. `ordinalOffset` shifts the ordinal base
— a series with a pinned README (0) and a research summary (1) starts its chapters
at 2, so `ordinalOffset: 1`.

### `glob` — anything else

```json
{ "kind": "glob", "glob": "*.md", "slugPattern": "{i:02d}-{n}",
  "labelPattern": "{i:02d}", "ordinalStart": 1 }
```

Ordered by the first number found in the filename, then alphabetically. Fine for
small hand-ordered sets; prefer `file` when the order is a deliberate decision.

### `folders` — one chapter per sub-folder

```jsonc
{ "kind": "folders", "folders": "阶段*", "stageRegex": "阶段(\\d+)", "ordinalStart": 10,
  "slots": [
    { "glob": "讲义-*.md", "slug": "stage-{stage:02d}-lecture", "label": "S{stage:02d}-讲义" },
    { "glob": "实践-*.md", "slug": "stage-{stage:02d}-practice", "label": "S{stage:02d}-实践" }
  ] }
```

For a curriculum laid out as one directory per stage, each holding a lecture and a
practice file. Folders are ordered by `_natural_key` (the first number in the
name), slots in declaration order, ordinals assigned sequentially from
`ordinalStart`. A missing slot file is an error, not a skip — it usually means a
stage was renamed.

### `select` — a filtered, sourced subset

```jsonc
{ "kind": "select", "glob": "**/*.md",
  "include": ["*Chinese*"],
  "excludeIf": [
    { "match": "*Original*" },
    { "match": "*原文*" },
    { "match": "*Detailed*", "unless": "*Chinese*" }
  ],
  "requireFrontmatter": ["source"],
  "slugStrip": ["-Chinese-\\d{8}$", "-\\d{8}$", "\\s*\\(Chinese Translation\\)$"],
  "sort": "published-desc",       // or "path"
  "slugify": true,
  "labelPattern": "{i:03d}",
  "ordinalStart": 1 }
```

Built for third-party article archives where *whether a file belongs* depends on
its content rather than its location:

- `include` (optional) keeps only filenames matching at least one pattern.
- `excludeIf` drops a file when it matches `match`, unless it also matches
  `unless` — that is how "drop `*Detailed*` but keep its Chinese translation" is
  expressed.
- `requireFrontmatter` drops files lacking those frontmatter fields, and reports
  what it skipped. In practice this is the gate that keeps summaries and index
  files out of the archive, and it is what makes an index file safely usable as a
  chapter elsewhere.
- `slugStrip` regexes run against the filename stem in order, then `slugify`
  lowercases and hyphenates. Long results get an 8-char hash suffix so two long
  titles sharing a prefix cannot collide.
- `sort: "published-desc"` orders by frontmatter `date` (newest first), which is
  what these archives want.

Slugs derived from filenames are stable across runs. That is deliberate — a
re-publish must update a chapter, not create a second one — and it means renaming
a source file changes the live URL.

## Worked example: the example plan

`reference/examples/example-notes.plan.json` is a worked example plan: 14
series, 241 chapters, 103 images. Copy it and adapt `sourceRoot` and the series
mappings to your own tree. It exercises every rule kind:

| Series | Rules used |
|---|---|
| `agent-basics` | 3 × `file` + `folders` (15 stages × lecture/practice) |
| `claude-code-harness`, `codex-harness`, `deepseek-harness`, `pi`, `rust-deep-dive`, `typescript-deep-dive` | `file` (README, pinned) + `numbered` |
| `encore`, `zed-agent` | 2 × `file` + `numbered` with `ordinalOffset: 1` |
| `harness-engineering` | single pinned `file` |
| `ai-native-engineering`, `content-sharing` | hand-ordered `file` list |
| `big-tech-blog-archive` | `select` (Chinese translations of third-party posts, `requireSourceUrl`) |
| `ai-blog-index` | single pinned `file` |

Two series share `sourceDir: "AI资料"` — the archive selects the translations by
frontmatter, the index takes one root file. That is intentional: the archive's
`requireFrontmatter` gate is what keeps the index out of it.

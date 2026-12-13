---
name: notes-package-builder
description: Turn an Obsidian vault tree (or any markdown corpus) into a publishable "Notes" package — category → series → chapter, one series.json per series, Obsidian syntax rewritten to standard GFM, images localised and converted to content-hashed WebP, and an executable self-check run before publishing. Use when asked to 打包/导出/整理 notes 交付包, build a 发布包 for a notes site, prepare 学习分享 content for MCP publishing, regenerate a package after adding a directory of chapters, or when a publish has to satisfy the notes content contract (slug 正则, series.json, /notes/<series>/<file> 配图引用). Also use when only the validation part is wanted — 自检/校验交付包/检查发布包是否合规.
---

# Notes Package Builder

Convert a markdown source tree into the contract-shaped package the notes site
publishes from. The pipeline is config-driven: a **plan JSON** declares the
category → series → chapter mapping, and the same builder runs it for every
source tree.

The site never rewrites what you send (server-side validation only, R6), so every
rule below is a hard gate: a violation is either a publish-time rejection or a
broken page in production. That is why the builder validates before it publishes
anything.

## Two entry points

| Task | Do this |
|---|---|
| Build (or rebuild) a package | Write/adjust a plan JSON, run `build_package.py <plan.json>` |
| Just check an existing package | Run `validate_package.py <package-dir> --plan <plan.json>` |

The builder assembles into `<out>.build`, validates, and only then swaps it into
place — a failed run leaves the previous package untouched.

## Workflow

1. **Write the plan.** Copy `reference/examples/example-notes.plan.json` and
   edit. Read `reference/config-schema.md` for the chapter-discovery rules.
2. **Build.** `python scripts/build_package.py <plan.json>` — discovers chapters,
   rewrites text, localises images, writes `series.json`, validates, publishes.
   Use `--no-publish` to inspect the result before it replaces anything.
3. **Read the report.** Warnings are non-fatal but meaningful (an unreachable
   external image stays an external URL; an SVG is dropped).
4. **Publish via your Notes site's MCP tools** (separate step, using the
   `<notes-site-mcp>` tool names your deployment exposes — typically
   `notes_category_upsert` → `notes_series_upsert` → `notes_asset_put` →
   `notes_chapter_upsert`). Images must be uploaded before the chapters that
   reference them.

Ask before publishing. Building is local and reversible; publishing reaches a
production service and is not.

## The contract, in one screen

Read `reference/content-contract.md` when you need the reasoning; the rules are:

- **Three layers:** fixed categories → series (a directory, `/notes/<slug>`) →
  chapters. Slugs match `^[a-z0-9][a-z0-9-]{0,63}$` — lowercase ASCII only, so
  Chinese directory names must be mapped to English/pinyin slugs.
- **No frontmatter.** Metadata lives in `series.json`; the site stores body
  markdown verbatim, so anything above the first heading would render as content.
- **No Obsidian syntax.** Wikilinks become links or plain text, callouts become
  ordinary blockquotes.
- **Images are site-absolute:** `![](/notes/<series-slug>/<hash>.webp)`. A
  relative path renders as a broken image, always.
- **No relative links anywhere else either** — remap to an included chapter or
  degrade to text/inline code.
- **Body headings start at `##`.** The page already renders `series.json`'s
  `title` as the H1; a body that opens with `# <the same title>` shows it twice.
- **`---` needs a blank line before it**, or CommonMark turns the paragraph above
  it into a setext H2 and every following anchor shifts.
- **No invisible characters.** Scraped text carries zero-width spaces and bidi
  controls; they pass every visual check and break copy-paste.
- **Assets:** WebP only (SVG is an executable document in the origin — refused),
  width ≤1600px, ≤4 MiB, lowercase hash filename, each one referenced.

## Chapter discovery

A series lists one or more rules; each rule emits chapters in order. Five kinds:

| kind | Use for | Key options |
|---|---|---|
| `file` | A named chapter: README, research summary, an index | `path`, `slug`, `label`, `ordinal`, `pinned` |
| `numbered` | Files with an ordinal in the name (`第N章-…`) | `glob`, `slugPattern`, `labelPattern`, `ordinalOffset` |
| `glob` | Any other glob, ordered by name/number | `glob`, `slugPattern`, `labelPattern`, `ordinalStart` |
| `folders` | One chapter per sub-folder (e.g. a stage dir holding a lecture + a practice) | `folders`, `stageRegex`, `slots[]` |
| `select` | A filtered subset of a tree — third-party article archives where inclusion depends on frontmatter | `glob`, `excludeIf`, `requireFrontmatter`, `slugStrip`, `sort` |

Ordinals must be unique within a series; the `pinned` chapter (at most one) uses
ordinal `0` and is the README row that doesn't count toward the chapter total.

Details, including the `select` filter semantics and template placeholders
(`{n:02d}`, `{stage:02d}`, `{i}`), are in `reference/config-schema.md`.

## What the pipeline does, and why

`reference/transformations.md` has the long version. The short one:

| Stage | Why it exists |
|---|---|
| Strip frontmatter | The site stores the body verbatim; frontmatter would render as text |
| Strip invisible characters | Zero-width/bidi/C0-C1 controls are invisible to review but break copy-paste and can hide text |
| Callouts → blockquote | GitHub shows `> [!note]` as a literal line |
| Wikilinks → link or text | Resolved against included chapters, then against source-bearing documents (translations link to their original), else plain text |
| Relative links cleaned | A relative href becomes a dead link; source paths degrade to inline code so the path survives |
| Images localised | Downloaded, converted to WebP, renamed to their content hash, referenced as `/notes/<series>/<hash>.webp` |
| Leading title H1 dropped | Otherwise the page shows the title twice |
| Headings normalised to start at `##` | Same reason, plus skipped levels break the page's table of contents |
| Blank line before `---` | Prevents the setext-H2 trap |

## Gotchas worth knowing before you debug

- **Ambiguous wikilinks degrade to plain text, never to a guess.** A bare
  filename that matches several chapters (e.g. `README-教程总览` in six series)
  is unresolvable by design; prefix it in the source, or accept the plain text.
- **Excluded directories are pruned by name** (`原始资料` and `assets` by
  default). Nothing inside them can leak into a package, and no link to them is
  generated — the contract forbids both.
- **Asset filenames are content hashes**, so identical images dedupe within a
  series and the same image used by two series is stored twice (assets are
  addressed per series).
- **`select` slugs come from filenames** and are therefore stable across runs;
  renaming a source file changes its URL and creates a new chapter on the site.
- **External images are best-effort.** Unreachable ones stay as their original
  `https://` URL (the contract allows external URLs), and the run reports them.

## Files

- `scripts/build_package.py` — build + validate + publish (CLI).
- `scripts/validate_package.py` — the contract self-check, runnable standalone.
- `scripts/discovery.py` — plan → series/chapter model.
- `scripts/md_transform.py` — the text transformations.
- `scripts/assets.py` — the image pipeline.
- `reference/config-schema.md` — plan JSON reference and worked examples.
- `reference/transformations.md` — every rewrite rule, with failure modes.
- `reference/content-contract.md` — the publishing contract this package targets.
- `reference/examples/example-notes.plan.json` — an example plan for a Notes
  site (14 series, 241 chapters). Copy it and adapt `sourceRoot` / series
  mappings to your own tree before use.

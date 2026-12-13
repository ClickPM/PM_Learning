# The publishing contract

What the notes site accepts, and what happens when a rule is broken. The server
**validates but never rewrites** (R6 removed the Obsidian rewriter), so nothing
here is softened downstream — a violation is a publish-time error or a live-site
defect.

Source of truth: your Notes site deployment's content spec and MCP tool
schemas. If this file and that spec disagree, the spec wins.

## 1. Three layers

| Layer | Is | Constraint |
|---|---|---|
| category | Fixed set, not extensible | Site-specific slugs (e.g. `pm` / `deep-dive` / `engineering` / `frontier`) |
| series | One directory; URL `/notes/<series-slug>` | slug matches `^[a-z0-9][a-z0-9-]{0,63}$` |
| chapter | One `.md`; URL `/notes/<series-slug>/<chapter-slug>` | Same regex; unique within the series |

The slug regex is a real validation: first character lowercase alphanumeric, then
lowercase alphanumerics and hyphens, ≤64 total. **Chinese, underscores, spaces,
uppercase and dots are all invalid.** Chinese directory names must be mapped to
English or pinyin slugs in the plan — that mapping is a human decision, which is
why it lives in the plan rather than in a slugify heuristic.

Consequence of getting it wrong: the MCP tool rejects the call.

## 2. `series.json`, not frontmatter

`notes_chapter_upsert` needs `ordinal` / `label` / `pinned` / `title` / `summary` /
`sourceUrl` / `publishedAt`, and **the database stores no frontmatter**. A `---`
block at the top of a body is stored and rendered as content — the server changes
not a single byte. Metadata therefore travels in the manifest; the body is body.

Consequence: a frontmatter block shows up as literal text on the article page.

## 3. Body requirements

1. **Standard GFM.** No `[[wikilink]]`, no `![[embed]]`.
2. **No frontmatter.**
3. **Images are site-absolute**: `![](/notes/<series-slug>/<file>)` or an
   `http(s)://` URL. **Relative paths are never valid** — there is no such path on
   the site, so the image is broken. Mind the one syntax trap: a filename
   containing `)` makes a bare CommonMark destination ambiguous; wrap the URL in
   `<...>`.
4. **No other relative links.** They point at paths that don't exist in the
   package (`/tables/customers.md`, `./docs/typescript/`, `mention://user/id`).
   Either give a real absolute URL or degrade to plain text / inline code.
5. **Blank line before `---`.** "Text directly followed by `---`" is a *setext
   H2* in CommonMark and in Obsidian: the paragraph above the rule becomes a
   heading and every following anchor shifts.
6. **Body ≤ 1 MiB** (UTF-8).
7. **No invisible or control characters.** Zero-width spaces, bidi controls and
   C0/C1 controls survive every visual check and break copy-paste; a zero-width
   space used as link text publishes an invisible link.
8. **The body must not repeat the title.** The page renders `series.json`'s
   `title` as its own H1, so a body starting with `# <the same title>` shows the
   reader the title twice. Section headings in the body **start at `##`** and
   must not skip levels; code fences must be balanced (rule 5's detection depends
   on fence parity).

## 4. Inclusion scope

Site-specific but worth stating because the exclusions are the point:

- **Raw-material directories are never included**, and no link may point into
  them. They are third-party source dumps with no publishing value.
- **Translations are included, originals are not** — and each translation must
  carry `sourceUrl` in the manifest pointing at the original. A translation whose
  original link cannot be established is not published.
- Anything else in the agreed directory list is included.

## 5. Assets

| Item | Requirement |
|---|---|
| Format | **WebP.** png/jpeg/gif/webp accepted as input; **SVG is never accepted** (an executable document served from the site's own origin is stored XSS) |
| Size | Width ≤1600px; ≤4 MiB per file |
| Filename | Lowercase, `^[a-z0-9][a-z0-9._-]{0,95}$`. A content hash is recommended |
| Extension ↔ contentType | Must agree (`.webp` ↔ `image/webp`), or the upload is rejected |
| Reference | `![alt](/notes/<series-slug>/<file>)` |
| Location | `<series-slug>/assets/`, flat — filenames are already globally unique |

Uppercase extensions 404 in production: both the Caddy matcher and the dev-server
rewrite only match lowercase.

## 6. Publishing order

1. `notes_category_upsert` for each category (once).
2. Per series: `notes_series_upsert` → `notes_asset_put` (all of that series'
   images) → `notes_chapter_upsert` per chapter.

Assets must be uploaded **before** the chapters that reference them, or the
article is live with broken images for a while.

`notes_chapter_upsert` is idempotent: when the content matches what is stored, the
row is untouched and `updatedAt` is not refreshed, so RSS does not fake an
update. Re-running is safe.

## 7. Delivery self-check

The checklist the owner runs before publishing. `validate_package.py` implements
it as executable checks:

- [ ] Directory name = `series.json`'s `slug`, and matches the slug regex
- [ ] `categorySlug` is one of the fixed categories
- [ ] Every `.md` is declared exactly once; every declared `file` exists
- [ ] `slug` / `ordinal` / `label` unique within a series; at most one `pinned`,
      and it uses `ordinal: 0`
- [ ] No `[[` anywhere
- [ ] No `.md` starts with `---`
- [ ] No `.md` contains invisible or control characters (zero-width, bidi, C0/C1)
- [ ] No `.md`'s first non-blank line is `# <the manifest title>`
- [ ] Every image reference is `/notes/<series>/…` or `http(s)://` — zero relative
- [ ] No non-image link points at a relative path
- [ ] No thematic break directly follows a non-blank line (outside fences)
- [ ] All assets are WebP, lowercase, ≤4 MiB, and each is referenced
- [ ] Every referenced `/notes/<series>/<file>` exists in that series' `assets/`
- [ ] Translations all carry `sourceUrl`
- [ ] Excluded directories are absent

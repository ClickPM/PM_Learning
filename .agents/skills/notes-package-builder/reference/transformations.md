# Transformations

Every rewrite the pipeline performs, why it is needed, and how it fails. The
implementation is `scripts/md_transform.py`; this file is the reasoning you need
before changing a rule.

Order matters and is fixed in `apply_pipeline`:

```
frontmatter → comments → callouts → wikilinks → block refs
            → relative links → images → setext fix → headings → normalise
```

Wikilinks must be converted before relative links are cleaned, or `[[x]]` looks
like a malformed link. Images are rewritten after links so a rewritten URL is
never re-scanned as a relative path.

## Frontmatter

Split at the very start of the file only: a leading blank line means it is not
frontmatter. The metadata is not discarded — `build_package.parse_doc` reads
`title`, `description`, `source` and `date` out of it for the manifest.

*Failure mode if skipped:* the `---` block and its YAML render as article text,
and the manifest loses `title` / `sourceUrl` / `publishedAt`.

## Invisible characters

Zero-width spaces, bidi controls, soft hyphens and C0/C1 control characters are
removed from the whole body, before any other rewrite.

*Why:* they are invisible, so a defect checks clean by eye. Real case: a scraped
article used `[\u200b](https://…)` as a source link — link text consisting of a
zero-width space, which renders as an invisible link. Bidi controls
(`U+202A–U+202E`, `U+2066–U+2069`) are the Trojan-Source hazard, and get the same
treatment. They are never intentional in a content corpus, so the pipeline
removes rather than reports them; `validate_package.py` still flags any that
survive, with the exact line and codepoint.

Tab, LF and CR are excluded from the strip — CR/LF are handled by line-ending
normalisation, and a tab is real content inside code fences.

## Callouts

`> [!note] Title` becomes `> **Title**`; a nested callout keeps its depth. Without
a title the type name is used, capitalised.

*Why:* GitHub renders the Obsidian form as a literal `[!note] Title` line.

## Wikilinks

`[[target|display]]` and `![[embed]]` resolve in this order:

1. **A chapter in the package** → `/notes/<series>/<slug>`.
2. **A source document that isn't published but has a frontmatter `source:`**
   → that URL. This is how a translation's reference to the English original
   becomes a real link.
3. **Plain text** — the display half, or the last meaningful path segment of the
   target.

Resolution keys are generous because Obsidian's own resolution is: for every
chapter the index registers the vault-relative path, every ancestor-relative
form, the source-root-prefixed form, and the bare filename. Lookup then tries the
target as written, the target with leading `../` segments collapsed, and finally
the filename — which is what makes `[[../../Encore/Encore 研究摘要]]` work.

**Ambiguity resolves to plain text, never to a guess.** If a key matches two
chapters (`README-教程总览` exists in six series) the link degrades. Pointing a
reader at the wrong article is worse than showing unlinked text.

The `\|` escape (an escaped pipe inside a table cell) is handled before alias
splitting, because it is a real Obsidian idiom and not an alias separator.

## Block references

Trailing `^id` anchors are removed — they are link targets inside Obsidian and
meaningless once links are gone.

## Relative links

Non-image links pointing at relative paths are handled in three ways:

- `repo/...` and friends degrade to **inline code**, keeping the source path
  visible, including any `#L367` line anchor.
- A path that resolves to an included chapter becomes that chapter's URL, anchor
  preserved.
- Everything else degrades to its visible label.

*Why:* a relative href survives the move into the package as a dead link. The
published site has no such path.

## Images

For each `![alt](url)`:

| Source | Result |
|---|---|
| `http(s)://…` | Downloaded, converted, stored, referenced as `/notes/<series>/<hash>.webp`. If the download fails, the original URL is kept (external URLs are legal) and the run reports it |
| `//host/…` | Treated as `https://host/…` |
| `/notes/…` or other `/…` | Left alone — already site-absolute |
| `assets/…` (relative) | Read from disk next to the document, converted, stored, referenced as `/notes/<series>/<hash>.webp` |
| missing / unreadable / SVG | The reference is dropped to its alt text |

Two mechanical details that are easy to get wrong:

- **Parsing must be paren-aware.** A filename like `01-图(阶段-0).png` makes a
  plain `\([^)]+\)` regex stop early and the image silently disappears.
- **Output URLs containing `)` or a space are wrapped in `<...>`**, because
  CommonMark ends a link destination at the first unescaped `)`. That is exactly
  the case the publishing contract calls "syntactically broken".

Conversion is uniform: assets are resized to ≤1600px wide, re-encoded at quality
82 (animated GIFs keep their frames and delays), and named `<sha256[:16]>.webp`.
Content-addressing means identical images dedupe inside a series; the same image
in two series is stored twice, since assets are addressed per series.

## Setext-heading hazard

A blank line is inserted before any thematic break (`---`) that directly follows a
non-blank line, outside code fences.

*Why:* `text\n---` is a setext **H2** in CommonMark. The paragraph above the rule
is swallowed and promoted to a heading, and every anchor after it shifts.

## Headings

Three repairs, in one pass:

1. **A leading `# X` where `X` equals the manifest `title` is deleted.** The page
   already renders that title as its H1, so keeping it shows the title twice.
   Comparison folds whitespace and markup, because the title is plain text while
   the source heading may carry emphasis or links.
2. **The first remaining section heading is forced to `##`**, and every later
   heading is clamped to at most one level deeper than its predecessor.
3. No heading may end up shallower than `##` — a stray `#` mid-document becomes
   `##` rather than competing with the page title.

*Why repair instead of report:* third-party translations routinely start at H3 or
jump H3 → H5, the external source will not be fixed, and a skipped level breaks
the table of contents the site derives from headings. The `title` is a required
argument for rule 1 — a caller that omits it gets rules 2 and 3 only.

## Normalisation

Finally: LF line endings, no trailing whitespace, no runs of four or more blank
lines, exactly one trailing newline. Keeps `content_hash` stable so a re-publish
of unchanged content is detected as unchanged.
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Markdown transformations: Obsidian flavour in, standard GFM out.

Every function here is pure (text in, text out) except the two that need to
resolve references, which take a resolver callable. That keeps the pipeline
testable and lets the builder reuse the logic for any source tree.

Why each transform exists is documented in reference/transformations.md -- read
that before changing a rule, the failure modes are not obvious from the code.
"""

from __future__ import annotations

import re
from typing import Callable, Iterable, Iterator, Optional

IMAGE_EXTENSIONS = (".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".bmp")

# A resolver maps a reference target (as written in the document, normalised)
# to a replacement href. Return None to fall through to the next resolver.
Resolver = Callable[[str], Optional[str]]


# ---------------------------------------------------------------- frontmatter

# Characters that are invisible yet survive a round-trip through markdown.
# Scrapers and copy-paste inject them; a zero-width space used as link text
# publishes an invisible link, and bidi controls are a Trojan-Source-shaped
# hazard. None of them are ever intentional in a content corpus, so they are
# removed rather than reported -- this is the publisher's "no control
# characters" gate. Tab, LF and CR are deliberately excluded (LF/CR are handled
# by line-ending normalisation).
INVISIBLE_RE = re.compile(
    "[\u0000-\u0008\u000b\u000c\u000e-\u001f\u007f-\u009f"
    "\u00ad\u200b-\u200f\u202a-\u202e\u2060-\u2064\u2066-\u2069\ufeff]"
)


def strip_invisible(text: str) -> str:
    """Remove zero-width, bidi-control and C0/C1 control characters."""
    return INVISIBLE_RE.sub("", text)


def split_frontmatter(text: str) -> tuple[dict, str]:
    """Split YAML frontmatter from the body.

    Returns ({}, text) when the document has none. Frontmatter must be the very
    first thing in the file -- a leading blank line means it is not frontmatter
    and is left alone.
    """
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end < 0:
        return {}, text
    raw = text[4:end]
    data: dict = {}
    try:
        import yaml  # imported lazily: body-only callers must not need PyYAML

        loaded = yaml.safe_load(raw)
        if isinstance(loaded, dict):
            data = loaded
    except Exception:
        data = {}
    return data, text[end + 5 :]


# ------------------------------------------------------------------- callouts

def convert_callouts(text: str) -> str:
    """> [!type] Title -> > **Title** (nested callouts keep their depth).

    GitHub renders the Obsidian form as a literal "[!type] Title" line, so
    leaving it in place leaks markup into the published page.
    """
    pattern = re.compile(r"^((?:\s*> ?)+)\[!([a-zA-Z-]+)\]\s*(.*)", re.MULTILINE)

    def repl(m: re.Match) -> str:
        prefix, kind, title = m.group(1), m.group(2), m.group(3).strip()
        return f"{prefix}**{title or kind.capitalize()}**"

    return pattern.sub(repl, text)


def remove_obsidian_comments(text: str) -> str:
    """Drop %%...%% comments, including multi-line ones."""
    return re.sub(r"%%.*?%%", "", text, flags=re.S)


def strip_block_refs(text: str) -> str:
    """Drop trailing block-reference ids (^abc123) that anchor links target."""
    return re.sub(r"\^[a-zA-Z][a-zA-Z0-9-]*\s*$", "", text, flags=re.MULTILINE)


# ------------------------------------------------------------------ wikilinks

def normalize_wiki_target(target: str) -> str:
    """Normalise a wikilink/relative target into a comparable key.

    Backslashes become forward slashes and a trailing .md is dropped, so
    "学习分享\\A\\B.md" and "学习分享/A/B" compare equal.
    """
    target = target.replace("\\", "/").strip()
    target = re.sub(r"\.md$", "", target)
    return target


def wiki_display(target: str, display: str = "") -> str:
    """Readable text for a wikilink that could not be resolved to a URL.

    Falls back to the last meaningful path segment. Empty segments matter: a
    placeholder like `[[学习分享/AI资料/]]` has a trailing slash, and naively
    taking the last segment yields "" -- which publishes as an empty bullet.
    """
    if display and display.strip():
        return display.strip()
    tail = target.split("#")[-1]
    segments = [s for s in tail.split("/") if s not in ("", ".")]
    return (segments[-1] if segments else tail).strip()


def _wiki_display(target: str, display: str) -> str:
    return wiki_display(target, display)


def convert_wikilinks(
    text: str,
    site_resolver: Optional[Resolver] = None,
    origin_resolver: Optional[Resolver] = None,
) -> str:
    """Convert [[wikilinks]] and ![[embeds]].

    Resolution order matters: an internal chapter link is always better than an
    external source link, and both beat plain text. A wikilink that resolves to
    nothing degrades to its display text -- never to a broken relative href,
    because the published site has no such path.

    Note `\\|` (escaped pipe inside a table cell) is a real Obsidian idiom and
    must not be mistaken for an alias separator.
    """
    pattern = re.compile(r"!?\[\[([^\]]+)\]\]")

    def repl(m: re.Match) -> str:
        inner = m.group(1).replace("\\|", "\x00")
        if "\x00" in inner:
            target, display = inner.split("\x00", 1)
        elif "|" in inner:
            target, display = inner.split("|", 1)
        else:
            target, display = inner, ""

        key = normalize_wiki_target(target)
        label = _wiki_display(key, display) or key

        for resolver in (site_resolver, origin_resolver):
            if resolver is None:
                continue
            href = resolver(key)
            if href:
                return f"[{label}]({href})"
        return label

    return pattern.sub(repl, text)


# -------------------------------------------------------------- inline links

def clean_relative_links(
    text: str,
    page_resolver: Optional[Resolver] = None,
    degrade_to_code_prefixes: Iterable[str] = ("repo/",),
) -> str:
    """Rewrite or retire markdown links that point at relative paths.

    A relative href survives the move into the package as a dead link, so each
    one is either remapped to an included chapter or degraded. Source paths that
    carry meaning (`repo/packages/...`) become inline code so the reader still
    sees the path; everything else degrades to its visible label.
    """
    pattern = re.compile(r"(?<!!)\[([^\]]+)\]\(([^)]+)\)")
    code_prefixes = tuple(degrade_to_code_prefixes)

    def repl(m: re.Match) -> str:
        label, url = m.group(1), m.group(2).strip().strip("<>")
        if url.startswith(("http://", "https://", "#", "mailto:", "/notes/")):
            return m.group(0)
        plain = url.split("#", 1)[0]
        if plain.startswith(code_prefixes):
            # Keep the full url here, not `plain`: the "#L367" line anchor is the
            # useful half of a source citation.
            return f"{label}（`{url}`）" if label != plain else f"`{url}`"
        if page_resolver is not None:
            href = page_resolver(plain)
            if href:
                anchor = "#" + url.split("#", 1)[1] if "#" in url else ""
                return f"[{label}]({href}{anchor})"
        if url.startswith("mention://"):
            return label
        return label

    return pattern.sub(repl, text)


# --------------------------------------------------------------------- images

def find_image_refs(text: str) -> Iterator[tuple[int, int, int, str, str]]:
    """Yield (start, close_bracket, end, alt, url) for every ![alt](url).

    A plain `\\([^)]+\\)` regex breaks on filenames that themselves contain a
    parenthesis -- "01-图(阶段-0).png" makes the match stop early and the image
    silently disappears. Scan with paren depth instead.
    """
    n = len(text)
    i = 0
    while True:
        start = text.find("![", i)
        if start < 0:
            return
        close = text.find("]", start + 2)
        if close < 0 or close + 1 >= n or text[close + 1] != "(":
            i = start + 2
            continue
        depth, k = 1, close + 2
        while k < n:
            if text[k] == "(":
                depth += 1
            elif text[k] == ")":
                depth -= 1
                if depth == 0:
                    break
            k += 1
        if depth:
            i = close + 2
            continue
        alt = text[start + 2 : close]
        url = text[close + 2 : k].strip()
        if url.startswith("<") and url.endswith(">"):
            url = url[1:-1].strip()
        yield start, close, k + 1, alt, url
        i = k + 1


def rewrite_images(
    text: str,
    mapper: Callable[[str, str], str],
    drop_unresolvable: bool = True,
) -> str:
    """Rewrite every image reference through `mapper(url, alt) -> new_url`.

    A mapper that returns "" means "no URL available": the reference is dropped
    to its alt text rather than published as a broken link. `<...>` wrapping is
    applied when the new URL still needs it (spaces or parentheses), since
    CommonMark ends the destination at the first unescaped ")".
    """
    out: list[str] = []
    last = 0
    for start, close, end, alt, url in find_image_refs(text):
        out.append(text[last:start])
        new_url = mapper(url, alt)
        if not new_url:
            if drop_unresolvable:
                out.append(alt)
            else:
                out.append(text[start:end])
        elif re.search(r"[)\s(]", new_url):
            out.append(f"![{alt}](<{new_url}>)")
        else:
            out.append(f"![{alt}]({new_url})")
        last = end
    out.append(text[last:])
    return "".join(out)


# ------------------------------------------------------------------ structure

def fix_setext_hazards(text: str) -> str:
    """Ensure a blank line before every thematic break.

    "text\\n---" is a setext H2 in CommonMark: the paragraph above the rule is
    swallowed and promoted to a heading, which also corrupts every anchor that
    follows. Fenced blocks are skipped because their content is not markdown.
    """
    lines = text.split("\n")
    out: list[str] = []
    fence = False
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("```"):
            fence = not fence
        if not fence and stripped == "---" and out and out[-1].strip() != "":
            out.append("")
        out.append(line)
    return "\n".join(out)


def _heading_key(value: str) -> str:
    """Fold a heading/title to its bare text so the two can be compared.

    `series.json`'s title has already been flattened to plain text, while the
    source heading may still carry emphasis, links, or unusual spacing.
    """
    value = re.sub(r"!?\[\[([^\]|]+)(?:\|([^\]]+))?\]\]", lambda m: m.group(2) or m.group(1), value)
    value = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", value)
    value = re.sub(r"[*_`~]", "", value)
    return re.sub(r"\s+", "", value).strip()


def normalize_heading_levels(text: str, title: str | None = None) -> str:
    """Make the body's headings sit one level below the page title.

    The article page already renders `series.json`'s `title` as its own H1, so a
    body opening with `# <the same title>` shows the reader that title twice, and
    any other body H1 competes with the page title. Per spec §4.7 that means:

      1. a leading H1 that repeats the title is dropped;
      2. every remaining section heading starts at `##`, and no level is skipped.

    Third-party translations often start at H3 or jump H3 -> H5. Repairing the
    levels rather than reporting them is deliberate: the source is external and
    will not be fixed, and a skipped level breaks the page's own table of contents.
    """
    lines = text.split("\n")

    # 1. drop a leading H1 that repeats the page title
    if title:
        want = _heading_key(title)
        for i, line in enumerate(lines):
            if not line.strip():
                continue
            m = re.match(r"^#\s+(.*)$", line)
            if m and _heading_key(m.group(1)) == want:
                del lines[i]
                if i < len(lines) and not lines[i].strip():
                    del lines[i]
            break

    # 2. shift so the first section heading is H2, then clamp upward jumps
    out: list[str] = []
    fence = False
    first = True
    last_level = 0
    for line in lines:
        if line.strip().startswith("```"):
            fence = not fence
            out.append(line)
            continue
        if fence:
            out.append(line)
            continue
        m = re.match(r"^(#{1,6})(\s+.*)$", line)
        if not m:
            out.append(line)
            continue
        level = len(m.group(1))
        if first:
            level = 2
            first = False
        else:
            level = max(min(level, last_level + 1), 2)
        out.append("#" * level + m.group(2))
        last_level = level
    return "\n".join(out)


def normalize_markdown(text: str) -> str:
    """LF endings, no trailing spaces, no 4+ blank runs, single trailing newline."""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"[ \t]+$", "", text, flags=re.MULTILINE)
    text = re.sub(r"\n{4,}", "\n\n\n", text)
    return text.strip() + "\n"


def apply_pipeline(
    body: str,
    *,
    title: str | None = None,
    site_resolver: Optional[Resolver] = None,
    origin_resolver: Optional[Resolver] = None,
    page_resolver: Optional[Resolver] = None,
    image_mapper: Optional[Callable[[str, str], str]] = None,
    strip_frontmatter: bool = True,
) -> str:
    """Run the full transform chain in its required order.

    Order is not arbitrary: wikilinks must be converted before inline links are
    cleaned (or `[[x]]` would be seen as a malformed link), images are rewritten
    last so a rewritten URL is never re-scanned as a relative link, and heading
    repair runs after everything so it sees the final line set.
    """
    text = body
    if strip_frontmatter:
        _, text = split_frontmatter(text)
    text = strip_invisible(text)
    text = remove_obsidian_comments(text)
    text = convert_callouts(text)
    text = convert_wikilinks(text, site_resolver, origin_resolver)
    text = strip_block_refs(text)
    text = clean_relative_links(text, page_resolver)
    if image_mapper is not None:
        text = rewrite_images(text, image_mapper)
    text = fix_setext_hazards(text)
    text = normalize_heading_levels(text, title)
    return normalize_markdown(text)

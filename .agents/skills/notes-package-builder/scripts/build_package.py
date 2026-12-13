#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build a publishable Notes package from a source tree, driven by a plan JSON.

    python build_package.py path/to/plan.json [--out DIR] [--no-publish] [--keep-stage]

Pipeline: discover chapters -> resolve references -> localise images ->
write bodies + series.json -> validate -> publish.

The output root is replaced atomically at the end: the package is assembled in
`<out>.build`, validated, and only then swapped in. A failed run therefore never
leaves a half-written package behind, and the previous good package survives
until the new one passes.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from dataclasses import dataclass, field
from datetime import date, datetime
from pathlib import Path
from typing import Any, Optional

# Allow both `python scripts/build_package.py` and `python -m scripts.build_package`.
_SCRIPTS_DIR = Path(__file__).resolve().parent
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))

from assets import AssetStore  # noqa: E402
from discovery import Chapter, Series, discover_series  # noqa: E402
from md_transform import (  # noqa: E402
    INVISIBLE_RE,
    apply_pipeline,
    find_image_refs,
    normalize_wiki_target,
    split_frontmatter,
    wiki_display,
)

# --------------------------------------------------------------- doc parsing

MAX_TITLE, MAX_SUMMARY, MAX_DESCRIPTION = 256, 512, 512


def plain_text(markdown: str) -> str:
    """Strip markdown down to readable prose, for titles and summaries.

    Order matters: wikilinks are resolved to their visible half before the
    generic `|` -> space cleanup, otherwise the alias separator is destroyed and
    the raw `[[path]]` leaks into a summary card.
    """
    text = re.sub(r"```.*?```", " ", markdown, flags=re.S)
    text = INVISIBLE_RE.sub("", text)
    text = re.sub(r"\[![a-zA-Z-]+\]", " ", text)
    text = re.sub(
        r"!?\[\[([^\]]+)\]\]",
        lambda m: wiki_display(m.group(1).replace("\\|", "|").split("|", 1)[0],
                               m.group(1).replace("\\|", "|").split("|", 1)[-1]),
        text,
    )
    text = re.sub(r"`([^`]+)`", r"\1", text)
    text = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"[*_~>#|]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text.lstrip("：:；;—- ")


def iso_date(value: Any) -> Optional[str]:
    if value in (None, ""):
        return None
    if isinstance(value, datetime):
        return value.isoformat().replace("+00:00", "Z") if value.tzinfo else value.strftime("%Y-%m-%dT%H:%M:%SZ")
    if isinstance(value, date):
        return value.strftime("%Y-%m-%dT00:00:00Z")
    text = str(value).strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
        return text + "T00:00:00Z"
    try:
        return datetime.fromisoformat(text.replace("Z", "+00:00")).isoformat().replace("+00:00", "Z")
    except Exception:
        return None


def extract_h1(body: str) -> Optional[str]:
    fence = False
    for line in body.splitlines():
        if line.strip().startswith("```"):
            fence = not fence
            continue
        if not fence and line.startswith("# "):
            return plain_text(line[2:])
    return None


def extract_summary(body: str, limit: int = 160) -> str:
    """First real paragraph of the body, skipping headings and callout labels."""
    fence = False
    chunks: list[str] = []
    for line in body.splitlines():
        s = line.strip()
        if s.startswith("```"):
            fence = not fence
            continue
        if fence or not s or s.startswith("#") or s == "---":
            if chunks:
                break
            continue
        if s.startswith("!"):
            continue
        s = re.sub(r"^>\s*(?:\*\*[^*]+\*\*\s*)?", "", s)
        if s:
            chunks.append(s)
        if len(" ".join(chunks)) >= limit:
            break
    return plain_text(" ".join(chunks))


@dataclass
class Doc:
    source: Path
    frontmatter: dict = field(default_factory=dict)
    body: str = ""
    title: str = ""
    summary: str = ""
    source_url: Optional[str] = None
    published_at: Optional[str] = None


def parse_doc(chapter: Chapter) -> Doc:
    raw = chapter.source.read_text(encoding="utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")
    fm, body = split_frontmatter(raw)
    title = chapter.title_override or extract_h1(body) or str(fm.get("title") or chapter.source.stem)
    raw_summary = chapter.summary_override or str(fm.get("description") or "") or extract_summary(body)
    url = fm.get("source")
    url = str(url).strip().strip('"').strip("'") if url else None
    return Doc(
        source=chapter.source,
        frontmatter=fm,
        body=body,
        title=plain_text(title)[:MAX_TITLE],
        summary=plain_text(raw_summary)[:MAX_SUMMARY],
        source_url=url or None,
        published_at=iso_date(fm.get("date") or fm.get("created")),
    )


# ----------------------------------------------------------- reference index

def vault_aliases(path: Path, source_root: Path) -> set[str]:
    """Every spelling a wikilink could use for this file.

    Obsidian resolves wikilinks by unique filename suffix, so authors write
    anything from the full vault path to a bare stem. Registering the ancestor-
    relative forms is what makes `[[Pi/README-教程总览]]` and
    `[[The-X/The-X-Chinese-20260311]]` both resolve.
    """
    try:
        rel = path.relative_to(source_root).with_suffix("")
    except ValueError:
        return set()
    parts = rel.parts
    out = {normalize_wiki_target(rel.as_posix()), normalize_wiki_target(f"{source_root.name}/{rel.as_posix()}")}
    for i in range(1, len(parts)):
        out.add(normalize_wiki_target("/".join(parts[i:])))
    out.add(normalize_wiki_target(path.stem))
    return {a for a in out if a}


class ReferenceIndex:
    """Resolves wikilinks and relative links to published URLs.

    Two maps, consulted in this order:
      site   -> a chapter that ships in the package (internal link)
      origin -> a source document that does NOT ship but records a frontmatter
                `source:` (external link; e.g. the English original of a
                translation)
    A key that matches more than one candidate is deliberately unresolvable:
    guessing would silently point readers at the wrong article.
    """

    def __init__(self) -> None:
        self._site: dict[str, set[str]] = {}
        self._origin: dict[str, set[str]] = {}
        self._page: dict[Path, str] = {}

    @staticmethod
    def _add(index: dict[str, set[str]], aliases: set[str], url: str) -> None:
        for alias in aliases:
            index.setdefault(alias, set()).add(url)

    def add_site(self, path: Path, url: str, source_root: Path) -> None:
        self._add(self._site, vault_aliases(path, source_root), url)
        self._page[path.resolve()] = url

    def add_origin(self, path: Path, source_url: str, source_root: Path) -> None:
        self._add(self._origin, vault_aliases(path, source_root), source_url)

    @staticmethod
    def _candidates(key: str) -> list[str]:
        """Progressively broader lookup keys, most specific first.

        Authors write wikilinks in every shape Obsidian accepts, including
        relative ones (`[[../../Encore/Encore 研究摘要]]`). Collapsing the leading
        `..` segments and finally trying the bare filename reproduces Obsidian's
        unique-suffix resolution without a real filesystem walk.
        """
        key = key.split("#")[0].strip()
        if not key:
            return []
        out = [key]
        parts = [p for p in key.split("/") if p not in ("", ".")]
        while parts and parts[0] == "..":
            parts.pop(0)
        if parts:
            collapsed = "/".join(parts)
            if collapsed not in out:
                out.append(collapsed)
            if parts[-1] not in out:
                out.append(parts[-1])
        return out

    def _lookup(self, index: dict[str, set[str]], key: str) -> Optional[str]:
        for candidate in self._candidates(key):
            hits = index.get(candidate)
            if not hits:
                continue
            # Ambiguity is treated as failure, never as a coin flip: pointing a
            # reader at the wrong article is worse than showing plain text.
            return next(iter(hits)) if len(hits) == 1 else None
        return None

    def site_resolver(self):
        return lambda key: self._lookup(self._site, key)

    def origin_resolver(self):
        return lambda key: self._lookup(self._origin, key)

    def page_resolver(self, doc_dir: Path):
        def resolve(rel: str) -> Optional[str]:
            try:
                return self._page.get((doc_dir / rel).resolve())
            except OSError:
                return None

        return resolve


# ------------------------------------------------------------------ assembly

def collect_external_image_urls(docs: list[Doc]) -> set[str]:
    urls: set[str] = set()
    for doc in docs:
        for *_ignored, url in find_image_refs(doc.body):
            if url.startswith(("http://", "https://")):
                urls.add(url)
            elif url.startswith("//"):
                urls.add("https:" + url)
    return urls


def make_image_mapper(doc: Doc, series_slug: str, store: AssetStore):
    """Map one document's image URLs onto /notes/<series>/<hash>.webp."""
    def mapper(url: str, _alt: str) -> str:
        if url.startswith(("http://", "https://")):
            name = store.remote(url, series_slug)
            return f"/notes/{series_slug}/{name}" if name else url
        if url.startswith("//"):
            absolute = "https:" + url
            name = store.remote(absolute, series_slug)
            return f"/notes/{series_slug}/{name}" if name else absolute
        if url.startswith("/"):
            return url  # already site-absolute, nothing to move
        local = (doc.source.parent / url).resolve()
        if not local.exists():
            return ""  # caller drops it to the alt text
        name = store.local(local, series_slug)
        return f"/notes/{series_slug}/{name}" if name else ""

    return mapper


def build(plan: dict, stage: Path, publish_target: Path) -> dict:
    options = plan.get("options", {})
    source_root = Path(plan["sourceRoot"]).resolve()
    exclude_dirs = tuple(options.get("excludeDirNames", ["原始资料"]))

    if stage.exists():
        shutil.rmtree(stage)
    stage.mkdir(parents=True)

    series_list = discover_series(plan)
    series_dirs = {s.slug: stage / s.slug for s in series_list}
    for path in series_dirs.values():
        path.mkdir(parents=True, exist_ok=True)

    # --- parse every chapter, then index references before any rendering
    docs: dict[Path, Doc] = {}
    for series in series_list:
        for chapter in series.chapters:
            docs[chapter.source.resolve()] = parse_doc(chapter)

    index = ReferenceIndex()
    for series in series_list:
        for chapter in series.chapters:
            index.add_site(chapter.source, f"/notes/{series.slug}/{chapter.slug}", source_root)

    origin_scanned = 0
    for path in sorted(source_root.rglob("*.md")):
        if any(part in exclude_dirs for part in path.parts) or any(p.startswith(".") for p in path.parts):
            continue
        if path.resolve() in docs:
            continue
        fm, _ = split_frontmatter(path.read_text(encoding="utf-8-sig"))
        src = fm.get("source")
        if src:
            index.add_origin(path, str(src).strip(), source_root)
            origin_scanned += 1

    # --- images: download external ones once, before the render loop
    external_urls = collect_external_image_urls(list(docs.values()))
    store = AssetStore(
        series_dirs,
        max_width=int(options.get("maxImageWidth", 1600)),
        quality=int(options.get("webpQuality", 82)),
        max_bytes=int(options.get("maxAssetBytes", 4 * 1024 * 1024)),
        localize_external=bool(options.get("localizeExternalImages", True)),
        remote_urls=external_urls,
    )

    # --- render
    stats = {"series": len(series_list), "chapters": 0, "externalImages": len(external_urls)}
    for series in series_list:
        manifest_chapters = []
        for chapter in sorted(series.chapters, key=lambda c: c.ordinal):
            doc = docs[chapter.source.resolve()]
            text = apply_pipeline(
                doc.body,
                title=doc.title,
                site_resolver=index.site_resolver(),
                origin_resolver=index.origin_resolver(),
                page_resolver=index.page_resolver(doc.source.parent),
                image_mapper=make_image_mapper(doc, series.slug, store),
                strip_frontmatter=bool(options.get("stripFrontmatter", True)),
            )
            file_name = f"{chapter.slug}.md"
            (series_dirs[series.slug] / file_name).write_text(text, encoding="utf-8")
            manifest_chapters.append({
                "slug": chapter.slug,
                "file": file_name,
                "ordinal": chapter.ordinal,
                "label": chapter.label,
                "pinned": chapter.pinned,
                "title": doc.title,
                "summary": doc.summary,
                "sourceUrl": doc.source_url,
                "publishedAt": doc.published_at,
            })
            stats["chapters"] += 1

        manifest = {
            "slug": series.slug,
            "categorySlug": series.category_slug,
            "name": series.name,
            "description": series.description[:MAX_DESCRIPTION],
            "sortOrder": series.sort_order,
            "chapters": manifest_chapters,
        }
        (series_dirs[series.slug] / "series.json").write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )

    stats.update(store.stats())
    stats["originDocuments"] = origin_scanned
    return stats


def publish(stage: Path, target: Path, keep_stage: bool = False) -> None:
    """Swap the validated stage into place, keeping the old package until then."""
    backup = target.with_name(target.name + ".previous")
    if backup.exists():
        shutil.rmtree(backup)
    if target.exists():
        target.rename(backup)
    try:
        stage.rename(target)
    except Exception:
        if backup.exists() and not target.exists():
            backup.rename(target)
        raise
    if backup.exists():
        shutil.rmtree(backup)
    if keep_stage and stage.exists():
        pass


def main() -> int:
    ap = argparse.ArgumentParser(description="Build a Notes package from a plan JSON.")
    ap.add_argument("plan", help="path to the plan JSON")
    ap.add_argument("--out", help="override the plan's outputRoot")
    ap.add_argument("--stage", help="staging directory (default <out>.build)")
    ap.add_argument("--no-publish", action="store_true", help="build and validate, but do not swap into place")
    ap.add_argument("--skip-validate", action="store_true", help="skip the contract self-check (not recommended)")
    args = ap.parse_args()

    from validate_package import validate

    plan = json.loads(Path(args.plan).read_text(encoding="utf-8"))
    target = Path(args.out or plan["outputRoot"])
    stage = Path(args.stage) if args.stage else target.with_name(target.name + ".build")

    print(f"[INFO] plan: {args.plan}")
    print(f"[INFO] source root: {plan['sourceRoot']}")
    print(f"[INFO] staging: {stage}")
    stats = build(plan, stage, target)

    if not args.skip_validate:
        errors = validate(stage, plan.get("categories", []))
        if errors:
            print("[ERROR] validation failed")
            for err in errors[:200]:
                print("       -", err)
            print(f"[ERROR] {len(errors)} problem(s); staging kept at {stage}")
            return 1

    if args.no_publish:
        print(f"[INFO] --no-publish: validated package left at {stage}")
    else:
        publish(stage, target)
        print(f"[SUCCESS] published to {target}")

    print(json.dumps(stats, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

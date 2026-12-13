#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Validate a built Notes package against the publishing contract.

    python validate_package.py <package-dir> [--plan plan.json] [--max-content-bytes N]

Runs as a library too (build_package imports `validate`), so the checks that gate
a build are exactly the checks you can re-run by hand later.

Every rule here exists because a violation is either a hard rejection at publish
time or a broken page on the live site -- see reference/content-contract.md for
the mapping from rule to consequence.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

_SCRIPTS_DIR = Path(__file__).resolve().parent
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))

from md_transform import INVISIBLE_RE  # noqa: E402

SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,63}$")
ASSET_NAME_RE = re.compile(r"^[a-z0-9][a-z0-9._-]{0,95}$")
NOTES_ASSET_RE = re.compile(r"^/notes/([a-z0-9][a-z0-9-]{0,63})/([a-z0-9][a-z0-9._-]{0,95})$")

DEFAULT_CATEGORIES = ["pm", "deep-dive", "engineering", "frontier"]
DEFAULT_MAX_ASSET_BYTES = 4 * 1024 * 1024
DEFAULT_MAX_CONTENT_BYTES = 1024 * 1024
DEFAULT_MAX_IMAGE_WIDTH = 1600


def _same_heading(a: str, b: str) -> bool:
    """Compare a source heading with the manifest title, ignoring markup."""
    def fold(value: str) -> str:
        value = re.sub(r"!?\[\[([^\]|]+)(?:\|([^\]]+))?\]\]", lambda m: m.group(2) or m.group(1), value)
        value = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", value)
        value = re.sub(r"[*_`~]", "", value)
        return re.sub(r"\s+", "", value).strip()

    return fold(a) == fold(b)


def _image_refs(text: str):
    """(url) for every markdown image, paren-aware (filenames may contain ')')."""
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
        url = text[close + 2 : k].strip()
        yield url[1:-1].strip() if url.startswith("<") and url.endswith(">") else url
        i = k + 1


def validate(
    package: Path,
    categories: list | None = None,
    *,
    require_source_url_categories: set[str] | None = None,
    max_asset_bytes: int = DEFAULT_MAX_ASSET_BYTES,
    max_content_bytes: int = DEFAULT_MAX_CONTENT_BYTES,
    max_image_width: int = DEFAULT_MAX_IMAGE_WIDTH,
    require_webp: bool = True,
) -> list[str]:
    """Return a list of human-readable problems; empty means publishable."""
    errors: list[str] = []
    package = Path(package)
    allowed_categories = set()
    for c in categories or []:
        allowed_categories.add(c["slug"] if isinstance(c, dict) else str(c))
    if not allowed_categories:
        allowed_categories = set(DEFAULT_CATEGORIES)
    require_source = require_source_url_categories or set()

    manifests = sorted(package.glob("*/series.json"))
    if not manifests:
        return [f"no series.json found under {package}"]

    declared: dict[Path, dict] = {}

    for manifest_path in manifests:
        series_dir = manifest_path.parent
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
        slug = data.get("slug")

        if slug != series_dir.name:
            errors.append(f"{manifest_path}: slug '{slug}' does not match directory '{series_dir.name}'")
        if not SLUG_RE.match(str(slug or "")):
            errors.append(f"{manifest_path}: invalid series slug '{slug}'")
        category = data.get("categorySlug")
        if category not in allowed_categories:
            errors.append(f"{manifest_path}: categorySlug '{category}' is not one of {sorted(allowed_categories)}")

        chapters = data.get("chapters") or []
        if not chapters:
            errors.append(f"{manifest_path}: no chapters declared")

        for field_name in ("slug", "ordinal", "label"):
            values = [c.get(field_name) for c in chapters]
            dupes = sorted({v for v in values if values.count(v) > 1}, key=str)
            if dupes:
                errors.append(f"{manifest_path}: duplicate {field_name}: {dupes}")

        pinned = [c for c in chapters if c.get("pinned")]
        if len(pinned) > 1:
            errors.append(f"{manifest_path}: {len(pinned)} pinned chapters (at most one allowed)")
        for c in pinned:
            if c.get("ordinal") != 0:
                errors.append(f"{manifest_path}: pinned chapter must use ordinal 0, got {c.get('ordinal')}")

        for chapter in chapters:
            ch_slug = str(chapter.get("slug", ""))
            if not SLUG_RE.match(ch_slug):
                errors.append(f"{manifest_path}: invalid chapter slug '{ch_slug}'")
            file_ref = series_dir / str(chapter.get("file", ""))
            if not file_ref.exists():
                errors.append(f"{manifest_path}: missing chapter file '{chapter.get('file')}'")
            else:
                declared[file_ref.resolve()] = chapter
            if slug in require_source and not chapter.get("sourceUrl"):
                errors.append(f"{manifest_path}: '{ch_slug}' needs a sourceUrl (third-party translation)")
            url = chapter.get("sourceUrl")
            if url and not str(url).startswith(("http://", "https://")):
                errors.append(f"{manifest_path}: '{ch_slug}' has a non-http sourceUrl: {url}")

    # --- every markdown file in the package must be declared exactly once
    actual_files = {p.resolve() for p in package.rglob("*.md")}
    for extra in sorted(actual_files - set(declared)):
        errors.append(f"undeclared markdown file: {extra}")
    for missing in sorted(set(declared) - actual_files):
        errors.append(f"declared but absent: {missing}")

    referenced_assets: set[Path] = set()

    for md in sorted(actual_files):
        text = md.read_text(encoding="utf-8")
        title = str((declared.get(md) or {}).get("title") or "")
        if text.startswith("---"):
            errors.append(f"{md}: starts with frontmatter (metadata belongs in series.json)")
        if len(text.encode("utf-8")) > max_content_bytes:
            errors.append(f"{md}: exceeds {max_content_bytes} bytes")

        invisible = INVISIBLE_RE.search(text)
        if invisible:
            line = text.count("\n", 0, invisible.start()) + 1
            errors.append(
                f"{md}:{line}: invisible or control character "
                f"U+{ord(invisible.group()):04X} (breaks copy-paste and can hide text)"
            )

        # The page renders series.json's title as the H1, so the body must not
        # repeat it or use an H1 of its own (spec §4.7).
        first_content = next((ln for ln in text.splitlines() if ln.strip()), "")
        title_h1 = re.match(r"^#\s+(.*)$", first_content)
        if title and title_h1 and _same_heading(title_h1.group(1), title):
            errors.append(f"{md}: body opens with an H1 identical to the manifest title (renders the title twice)")

        fence = False
        first_heading = True
        last_level = 0
        lines = text.splitlines()
        for i, line in enumerate(lines, 1):
            stripped = line.strip()
            if stripped.startswith("```"):
                fence = not fence
                continue
            if fence:
                continue
            if "[[" in line:
                errors.append(f"{md}:{i}: Obsidian wikilink survives")
            if stripped == "---" and i > 1 and lines[i - 2].strip():
                errors.append(f"{md}:{i}: thematic break directly after text (setext H2 hazard)")
            heading = re.match(r"^(#{1,6})\s+", line)
            if heading:
                level = len(heading.group(1))
                if level == 1:
                    errors.append(f"{md}:{i}: body uses an H1; section headings start at H2")
                if first_heading:
                    if level != 2:
                        errors.append(f"{md}:{i}: first heading is H{level}, expected H2")
                    first_heading = False
                elif level > last_level + 1:
                    errors.append(f"{md}:{i}: heading level jumps from H{last_level} to H{level}")
                last_level = level
        if fence:
            errors.append(f"{md}: unclosed code fence")

        for url in _image_refs(text):
            if url.startswith(("http://", "https://")):
                continue
            match = NOTES_ASSET_RE.match(url)
            if not match:
                errors.append(f"{md}: image reference is not site-absolute: {url}")
                continue
            series_slug, name = match.groups()
            asset = package / series_slug / "assets" / name
            referenced_assets.add(asset.resolve())
            if not asset.exists():
                errors.append(f"{md}: referenced image missing: {url}")

        for match in re.finditer(r"(?<!!)\[([^\]]+)\]\(([^)]+)\)", text):
            url = match.group(2).strip().strip("<>")
            if not url.startswith(("http://", "https://", "#", "mailto:", "/notes/")):
                errors.append(f"{md}: relative link survives: {url}")

    # --- assets
    all_assets = {p.resolve() for p in package.rglob("*") if p.is_file() and p.parent.name == "assets"}
    for asset in sorted(all_assets):
        name = asset.name
        if require_webp and asset.suffix.lower() != ".webp":
            errors.append(f"{asset}: asset is not WebP")
        if name != name.lower():
            errors.append(f"{asset}: asset filename must be lowercase")
        if not ASSET_NAME_RE.match(name):
            errors.append(f"{asset}: invalid asset filename")
        size = asset.stat().st_size
        if size > max_asset_bytes:
            errors.append(f"{asset}: {size} bytes exceeds {max_asset_bytes}")
        data = asset.read_bytes()
        if not (len(data) >= 12 and data[:4] == b"RIFF" and data[8:12] == b"WEBP"):
            errors.append(f"{asset}: not a WebP file (bad magic bytes)")
        else:
            try:
                from PIL import Image

                with Image.open(asset) as im:
                    if im.width > max_image_width:
                        errors.append(f"{asset}: width {im.width}px exceeds {max_image_width}px")
            except Exception as exc:
                errors.append(f"{asset}: unreadable WebP ({exc})")

    for orphan in sorted(all_assets - referenced_assets):
        errors.append(f"{orphan}: asset is never referenced by any chapter")

    return errors


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate a Notes package.")
    ap.add_argument("package", help="package root directory")
    ap.add_argument("--plan", help="plan JSON, used to read the category whitelist")
    ap.add_argument("--max-content-bytes", type=int, default=DEFAULT_MAX_CONTENT_BYTES)
    ap.add_argument("--max-asset-bytes", type=int, default=DEFAULT_MAX_ASSET_BYTES)
    ap.add_argument("--allow-non-webp", action="store_true")
    args = ap.parse_args()

    categories = None
    require_source: set[str] = set()
    if args.plan:
        plan = json.loads(Path(args.plan).read_text(encoding="utf-8"))
        categories = plan.get("categories")
        for spec in plan.get("series", []):
            if spec.get("requireSourceUrl"):
                require_source.add(spec["slug"])

    errors = validate(
        Path(args.package),
        categories,
        require_source_url_categories=require_source,
        max_content_bytes=args.max_content_bytes,
        max_asset_bytes=args.max_asset_bytes,
        require_webp=not args.allow_non_webp,
    )
    if errors:
        print(f"[ERROR] {len(errors)} problem(s) in {args.package}")
        for err in errors[:300]:
            print("       -", err)
        return 1
    print(f"[SUCCESS] {args.package} satisfies the publishing contract")
    return 0


if __name__ == "__main__":
    sys.exit(main())

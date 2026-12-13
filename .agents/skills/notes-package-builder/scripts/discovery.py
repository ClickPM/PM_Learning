#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Config-driven chapter discovery.

A plan describes a series' chapters declaratively instead of hardcoding a
directory layout. Five rules cover the shapes found in practice; see
reference/config-schema.md for the full option list.

    file      one named file (READMEs, research summaries, an index)
    numbered  files carrying an ordinal in the name (第N章 / 01- / N.)
    glob      any other glob, ordered by embedded number or by name
    folders   one chapter per sub-folder (a stage/lesson directory holding a
               lecture file and a practice file)
    select    a filtered, sourced subset of a tree -- used for third-party
               article archives where inclusion depends on frontmatter

Chapter ordinals must be unique inside a series; labels must be unique too and
should read as the left column of a chapter table (README / 01 / 02 / ...).
"""

from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Optional

from md_transform import split_frontmatter


@dataclass
class Chapter:
    source: Path
    slug: str
    label: str
    ordinal: int
    pinned: bool = False
    title_override: Optional[str] = None
    summary_override: Optional[str] = None


@dataclass
class Series:
    slug: str
    category_slug: str
    name: str
    description: str
    sort_order: int
    chapters: list[Chapter] = field(default_factory=list)
    source_dir: Path = field(default_factory=Path)


NUMBER_RE = re.compile(r"(\d+)")


def _template(pattern: str, **values: Any) -> str:
    """Render {n}, {n:02d}, {stage}, {i} style placeholders."""
    class _Fmt(dict):
        def __missing__(self, key):
            return ""

    return pattern.format_map(_Fmt(values))


def slugify(value: str, max_len: int = 64) -> str:
    """ASCII slug from arbitrary text; long inputs get a hash suffix.

    The hash keeps truncated slugs unique -- two long titles sharing a 55-char
    prefix would otherwise collide and one of them would silently overwrite the
    other on publish.
    """
    value = value.lower()
    value = re.sub(r"[^a-z0-9]+", "-", value).strip("-")
    if not value:
        value = "chapter"
    if len(value) > max_len:
        digest = hashlib.sha256(value.encode()).hexdigest()[:8]
        value = value[: max_len - 9].rstrip("-") + "-" + digest
    return value


def _natural_key(path: Path) -> tuple:
    """Sort '第2章' before '第10章' (plain string sort gets this wrong)."""
    nums = NUMBER_RE.findall(path.stem)
    return (int(nums[0]) if nums else 10**9, path.stem)


def _chapter_number(path: Path, regex: str) -> Optional[int]:
    m = re.search(regex, path.name) or re.search(regex, path.stem)
    return int(m.group(1)) if m else None


def _glob_files(source_dir: Path, pattern: str, exclude_dirs: tuple[str, ...]) -> list[Path]:
    """Glob inside source_dir, skipping excluded directory names.

    Excluded directory names are pruned from the result so a raw-material folder
    (原始资料) can never leak into a package, even when the pattern is recursive.
    Note: strip the `**/` prefix by slicing, never with lstrip("*/") -- lstrip
    takes a character set and would eat the `*` of `*.md` too.
    """
    if pattern.startswith("**/"):
        candidates = [p for p in source_dir.rglob(pattern[3:]) if p.is_file()]
    elif pattern.startswith("**"):
        candidates = [p for p in source_dir.rglob(pattern) if p.is_file()]
    else:
        candidates = [p for p in source_dir.glob(pattern) if p.is_file()]
    return [p for p in candidates if not any(part in exclude_dirs for part in p.parts)]


def _resolve(source_dir: Path, rel: str) -> Path:
    p = Path(rel)
    return p if p.is_absolute() else source_dir / p


def discover_chapters(
    rule: dict,
    *,
    source_dir: Path,
    exclude_dirs: tuple[str, ...],
) -> list[Chapter]:
    """Turn one rule into a list of chapters, ordinals assigned in rule order."""
    kind = rule.get("kind")
    if kind == "file":
        path = _resolve(source_dir, rule["path"])
        if not path.exists():
            raise FileNotFoundError(f"chapter file not found: {path}")
        return [Chapter(
            source=path,
            slug=rule["slug"],
            label=rule["label"],
            ordinal=rule.get("ordinal", 0),
            pinned=bool(rule.get("pinned", False)),
            title_override=rule.get("title"),
            summary_override=rule.get("summary"),
        )]

    if kind == "numbered":
        pattern = rule.get("glob", "第*章-*.md")
        number_regex = rule.get("numberRegex", r"第(\d+)章")
        offset = int(rule.get("ordinalOffset", 0))
        files = _glob_files(source_dir, pattern, exclude_dirs)
        found = [(n, p) for p in files if (n := _chapter_number(p, number_regex)) is not None]
        if not found:
            raise FileNotFoundError(f"no files matched {pattern!r} under {source_dir}")
        chapters = []
        for n, path in sorted(found):
            chapters.append(Chapter(
                source=path,
                slug=_template(rule["slugPattern"], n=n, i=n),
                label=_template(rule["labelPattern"], n=n, i=n),
                ordinal=n + offset,
            ))
        return chapters

    if kind == "glob":
        pattern = rule.get("glob", "*.md")
        start = int(rule.get("ordinalStart", 1))
        files = sorted(_glob_files(source_dir, pattern, exclude_dirs), key=_natural_key)
        return [
            Chapter(
                source=path,
                slug=_template(rule["slugPattern"], i=i, n=i),
                label=_template(rule["labelPattern"], i=i, n=i),
                ordinal=start + i - 1,
            )
            for i, path in enumerate(files, 1)
        ]

    if kind == "folders":
        folder_pattern = rule.get("folders", "*")
        stage_regex = rule.get("stageRegex", r"(\d+)")
        slots = rule.get("slots", [])
        ordinal = int(rule.get("ordinalStart", 1))
        folders = sorted(
            [p for p in source_dir.glob(folder_pattern) if p.is_dir()],
            key=_natural_key,
        )
        chapters: list[Chapter] = []
        for folder in folders:
            m = re.search(stage_regex, folder.name)
            stage = int(m.group(1)) if m else 0
            for slot in slots:
                matches = sorted(folder.glob(slot["glob"]))
                if not matches:
                    raise FileNotFoundError(f"no {slot['glob']!r} in {folder}")
                chapters.append(Chapter(
                    source=matches[0],
                    slug=_template(slot["slug"], stage=stage, i=stage),
                    label=_template(slot["label"], stage=stage, i=stage),
                    ordinal=ordinal,
                ))
                ordinal += 1
        if not chapters:
            raise FileNotFoundError(f"no folders matched {folder_pattern!r} under {source_dir}")
        return chapters

    if kind == "select":
        pattern = rule.get("glob", "**/*.md")
        include = rule.get("include", [])
        exclude_if = rule.get("excludeIf", [])
        require_fm = rule.get("requireFrontmatter", [])
        strip_res = [re.compile(r) for r in rule.get("slugStrip", [])]
        candidates = sorted(_glob_files(source_dir, pattern, exclude_dirs))

        picked: list[tuple[Optional[str], Path, dict]] = []
        skipped: list[str] = []
        for path in candidates:
            if include and not any(path.match(p) for p in include):
                continue
            rejected = None
            for cond in exclude_if:
                if path.match(cond["match"]) and not (cond.get("unless") and path.match(cond["unless"])):
                    rejected = cond["match"]
                    break
            if rejected:
                continue
            fm: dict = {}
            if require_fm:
                fm, _ = split_frontmatter(path.read_text(encoding="utf-8-sig"))
                missing = [f for f in require_fm if not fm.get(f)]
                if missing:
                    skipped.append(f"{path.name} (missing {','.join(missing)})")
                    continue
            picked.append((fm.get("date") and str(fm["date"]), path, fm))

        order = rule.get("sort", "published-desc")
        if order == "published-desc":
            picked.sort(key=lambda t: (t[0] or "1970-01-01", t[1].stem), reverse=True)
        else:
            picked.sort(key=lambda t: _natural_key(t[1]))

        chapters = []
        for i, (_date, path, _fm) in enumerate(picked, 1):
            stem = path.stem
            for rx in strip_res:
                stem = rx.sub("", stem)
            chapters.append(Chapter(
                source=path,
                slug=slugify(stem) if rule.get("slugify", True) else stem,
                label=_template(rule.get("labelPattern", "{i:03d}"), i=i, n=i),
                ordinal=int(rule.get("ordinalStart", 1)) + i - 1,
            ))
        if skipped:
            print(f"[INFO] select rule skipped {len(skipped)} file(s) without required frontmatter")
            for line in skipped[:10]:
                print(f"       - {line}")
        return chapters

    raise ValueError(f"unknown chapter rule kind: {kind!r}")


def discover_series(plan: dict) -> list[Series]:
    source_root = Path(plan["sourceRoot"])
    exclude_dirs = tuple(plan.get("options", {}).get("excludeDirNames", ["原始资料"]))
    series_list: list[Series] = []

    for spec in plan["series"]:
        source_dir = _resolve(source_root, spec.get("sourceDir", "."))
        if not source_dir.is_dir():
            raise FileNotFoundError(f"series source dir not found: {source_dir}")
        series = Series(
            slug=spec["slug"],
            category_slug=spec["categorySlug"],
            name=spec["name"],
            description=spec.get("description", ""),
            sort_order=int(spec.get("sortOrder", 0)),
            source_dir=source_dir,
        )
        for rule in spec.get("chapters", []):
            series.chapters.extend(discover_chapters(rule, source_dir=source_dir, exclude_dirs=exclude_dirs))

        slugs = [c.slug for c in series.chapters]
        ordinals = [c.ordinal for c in series.chapters]
        labels = [c.label for c in series.chapters]
        for name, values in (("slug", slugs), ("ordinal", ordinals), ("label", labels)):
            dupes = {v for v in values if values.count(v) > 1}
            if dupes:
                raise ValueError(f"series {series.slug}: duplicate {name}: {sorted(dupes)}")
        pinned = [c for c in series.chapters if c.pinned]
        if len(pinned) > 1:
            raise ValueError(f"series {series.slug}: at most one pinned chapter allowed")
        if pinned and pinned[0].ordinal != 0:
            raise ValueError(f"series {series.slug}: the pinned chapter must use ordinal 0")

        series_list.append(series)
    return series_list

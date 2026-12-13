#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Shared helpers for notes-package-builder.

Exposes get_project_root / save_to_temporary / save_to_formal helpers
for writing to a repo-local output area. Keep the signatures identical across skills so callers can
move between them without surprises.
"""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import Union

VALID_CATEGORIES = ("scripts", "data", "drafts")


def get_project_root() -> Path:
    """Return the vault root (the directory that owns `.claude/`).

    Walk up from this file instead of hardcoding an absolute path: the same
    skill runs on several machines and under different mount points.
    """
    current = Path(__file__).resolve()
    for parent in current.parents:
        if (parent / ".claude").is_dir():
            return parent
    # Fallback: .claude/skills/<skill>/scripts/common_utils.py -> vault root
    return current.parents[3]


def _write(path: Path, content: Union[str, dict]) -> str:
    path.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(content, dict):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(content, f, indent=2, ensure_ascii=False)
    else:
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
    print(f"[SAVED] {path}")
    return str(path)


def save_to_temporary(
    content: Union[str, dict],
    filename: str,
    task_name: str,
    file_summary: str,
    category: str = "data",
) -> str:
    """Save to <output>/temporary/<category>/{task}-{summary}-{YYYYMMDD}.ext"""
    if category not in VALID_CATEGORIES:
        raise ValueError(f"category must be one of {VALID_CATEGORIES}, got '{category}'")

    root = get_project_root()
    date_str = datetime.now().strftime("%Y%m%d")
    name, ext = filename.rsplit(".", 1)
    out = root / "产出" / "临时" / category / f"{task_name}-{file_summary}-{date_str}.{ext}"
    return _write(out, content)


def save_to_formal(content: Union[str, dict], filename: str) -> str:
    """Save to <output>/formal/{name}-{YYYYMMDD}.ext"""
    root = get_project_root()
    date_str = datetime.now().strftime("%Y%m%d")
    name, ext = filename.rsplit(".", 1)
    out = root / "产出" / "正式" / f"{name}-{date_str}.{ext}"
    return _write(out, content)

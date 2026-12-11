#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Verify local Markdown links and built HTML targets resolve cleanly."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {
    ".git",
    ".venv",
    "node_modules",
    "htmlcov",
    "dist",
    "build",
    "site",
}
SKIP_FILES = {
    ROOT / "docs" / "readme-template.md",
    ROOT / ".github" / "pull_request_template.md",
}
CODE_RE = re.compile(r"```.*?```|`[^`\n]*`", re.DOTALL)
LINK_RE = re.compile(r"\]\(([^)\s]+)\)|(?:src|href)=\"([^\"]+)\"")
SUITE_RE = re.compile(
    r"https://github\.com/sebastienrousseau/pain001[\w.-]*/"
    r"((?:blob|tree)/[^)\s\"]+)"
)


def _markdown_files(root: Path) -> list[Path]:
    """Return every tracked Markdown file outside skipped directories."""
    found: list[Path] = []
    for path in sorted(root.rglob("*.md")):
        parts = path.relative_to(root).parts
        hidden = any(p.startswith(".") and p != ".github" for p in parts)
        if (
            not hidden
            and not SKIP_DIRS.intersection(parts)
            and path not in SKIP_FILES
        ):
            found.append(path)
    return found


def _local_targets(text: str) -> list[str]:
    """Extract relative link targets outside fenced and inline code blocks."""
    cleaned = CODE_RE.sub("", text)
    raw = [a or b for a, b in LINK_RE.findall(cleaned)]
    return [
        t for t in raw if "://" not in t and not t.startswith(("#", "mailto:"))
    ]


def check_repository(root: Path = ROOT) -> list[str]:
    """Return broken relative links or non-main suite branch references."""
    errors: list[str] = []
    for path in _markdown_files(root):
        rel = path.relative_to(root).as_posix()
        text = path.read_text(encoding="utf-8")
        for target in _local_targets(text):
            resolved = path.parent / target.split("#", 1)[0]
            if not resolved.exists():
                errors.append(f"{rel}: missing target {target}")
        for branch_path in SUITE_RE.findall(text):
            if not branch_path.startswith(("blob/main/", "tree/main/")):
                errors.append(f"{rel}: non-main suite link {branch_path}")
    return errors


def main() -> int:
    """Run link checks across repository Markdown documentation."""
    errors = check_repository(ROOT)
    for err in errors:
        print(f"ERROR: {err}", file=sys.stderr)
    if errors:
        return 1
    print("OK: all documentation links resolve")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

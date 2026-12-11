#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Check public Python API signatures for breaking changes via stdlib AST.

Provides an in-house griffe-equivalent public API surface check against
``api-baseline.json`` without adding third-party dependencies.
"""

from __future__ import annotations

import ast
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "pain001_mockbank"
BASELINE = ROOT / "api-baseline.json"


def _signature(func: ast.FunctionDef | ast.AsyncFunctionDef) -> list[str]:
    """Return an ordered parameter descriptor list for a public callable."""
    args = func.args
    pos = [a.arg for a in args.posonlyargs + args.args if a.arg != "self"]
    defaults_offset = len(pos) - len(args.defaults)
    described = [
        f"{name}=" if idx >= defaults_offset else name
        for idx, name in enumerate(pos)
    ]
    if args.vararg:
        described.append(f"*{args.vararg.arg}")
    for kw, default in zip(args.kwonlyargs, args.kw_defaults, strict=True):
        described.append(
            f"*{kw.arg}=" if default is not None else f"*{kw.arg}"
        )
    if args.kwarg:
        described.append(f"**{args.kwarg.arg}")
    return described


def _walk_public(
    node: ast.AST, prefix: str, out: dict[str, list[str]]
) -> None:
    """Record public classes, methods and functions under prefix."""
    for child in ast.iter_child_nodes(node):
        if isinstance(child, ast.ClassDef) and not child.name.startswith("_"):
            qual = f"{prefix}.{child.name}"
            out[qual] = ["class"]
            _walk_public(child, qual, out)
        elif isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)) and (
            not child.name.startswith("_") or child.name == "__init__"
        ):
            out[f"{prefix}.{child.name}"] = _signature(child)


def extract_api(pkg_dir: Path = PACKAGE) -> dict[str, list[str]]:
    """Extract the public API map across all modules in pkg_dir."""
    surface: dict[str, list[str]] = {}
    for path in sorted(pkg_dir.rglob("*.py")):
        rel = path.relative_to(pkg_dir.parent).with_suffix("")
        parts = rel.parts
        if any(p.startswith("_") and p != "__init__" for p in parts):
            continue
        mod = ".".join(p for p in parts if p != "__init__") or parts[0]
        tree = ast.parse(path.read_text(encoding="utf-8"))
        _walk_public(tree, mod, surface)
    return dict(sorted(surface.items()))


def diff_api(
    baseline: dict[str, list[str]], current: dict[str, list[str]]
) -> list[str]:
    """Return breaking removals or incompatible signature changes."""
    issues: list[str] = []
    for symbol, old_sig in sorted(baseline.items()):
        if symbol not in current:
            issues.append(f"removed public symbol: {symbol}")
        elif current[symbol] != old_sig:
            issues.append(
                f"changed signature for {symbol}: "
                f"{old_sig} -> {current[symbol]}"
            )
    return issues


def main(argv: list[str] | None = None) -> int:
    """Update or check api-baseline.json against current sources."""
    args = sys.argv[1:] if argv is None else argv
    current = extract_api(PACKAGE)
    if "--update" in args:
        BASELINE.write_text(json.dumps(current, indent=2) + "\n")
        print(f"Wrote API baseline ({len(current)} symbols)")
        return 0
    if not BASELINE.is_file():
        print(
            "ERROR: api-baseline.json missing; run --update", file=sys.stderr
        )
        return 1
    baseline = json.loads(BASELINE.read_text(encoding="utf-8"))
    issues = diff_api(baseline, current)
    for issue in issues:
        print(f"BREAKING: {issue}", file=sys.stderr)
    if issues:
        return 1
    print(f"OK: public API compatible ({len(current)} symbols checked)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

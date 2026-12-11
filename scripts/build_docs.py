#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Build the static HTML user manual and API reference with warnings denied.

Renders Markdown documentation and AST-extracted API docs into ``site/``
without third-party site-generator dependencies, embeds the portfolio author
link on every page, and verifies every generated HTML file under ``--strict``.
"""

from __future__ import annotations

import ast
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
PACKAGE_DIR = ROOT / "pain001_mockbank"
PROJECT = "pain001-mockbank"
AUTHOR_FOOTER = (
    '© 2026 <a href="https://sebastienrousseau.com/" '
    'rel="author">Sebastien Rousseau</a>'
)
LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
CODE_SPAN_RE = re.compile(r"`([^`]+)`")
SKIP_MD = {ROOT / "docs" / "readme-template.md"}


def _inline(text: str) -> str:
    """Render inline Markdown links and code spans into escaped HTML."""
    escaped = html.escape(text, quote=False)
    with_code = CODE_SPAN_RE.sub(r"<code>\1</code>", escaped)
    return LINK_RE.sub(
        lambda m: (
            f'<a href="{html.escape(_html_href(m[2]), quote=True)}">{m[1]}</a>'
        ),
        with_code,
    )


def _html_href(target: str) -> str:
    """Rewrite local Markdown links to their rendered HTML counterparts."""
    if "://" in target or target.startswith(("#", "mailto:")):
        return target
    path_part, sep, frag = target.partition("#")
    if path_part.endswith(".md"):
        stem = Path(path_part).stem
        mapped = "index.html" if stem == "README" else f"{stem.lower()}.html"
        return f"{mapped}{sep}{frag}"
    return target


HEADING_TAGS = {"# ": "h1", "## ": "h2", "### ": "h3"}


def _format_block_line(raw: str) -> str:
    """Format one non-code Markdown line into an HTML block element."""
    if raw.startswith("<!--") or not raw.strip():
        return ""
    for prefix, tag in HEADING_TAGS.items():
        if raw.startswith(prefix):
            return f"<{tag}>{_inline(raw[len(prefix) :].strip())}</{tag}>"
    if raw.startswith(("- ", "* ")):
        return f"<p>&bull; {_inline(raw[2:].strip())}</p>"
    return f"<p>{_inline(raw.strip())}</p>"


def _render_markdown(source: str) -> str:
    """Convert basic Markdown headings, lists and code blocks to HTML5."""
    out: list[str] = []
    in_code = False
    for raw in source.splitlines():
        if raw.startswith("```"):
            out.append("</code></pre>" if in_code else "<pre><code>")
            in_code = not in_code
        elif in_code:
            out.append(html.escape(raw))
        else:
            rendered = _format_block_line(raw)
            if rendered:
                out.append(rendered)
    if in_code:
        out.append("</code></pre>")
    return "\n".join(out)


def _page(title: str, body: str, nav: list[tuple[str, str]]) -> str:
    """Wrap page content in a uniform HTML5 layout with the author link."""
    links = " | ".join(
        f'<a href="{html.escape(href, quote=True)}">{html.escape(label)}</a>'
        for label, href in nav
    )
    safe_title = html.escape(f"{title} - {PROJECT}")
    return (
        "<!DOCTYPE html>\n"
        '<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" '
        'content="width=device-width, initial-scale=1">\n'
        f"<title>{safe_title}</title>\n"
        "<style>body{max-width:52rem;margin:2rem auto;padding:0 1rem;"
        "font-family:system-ui,sans-serif;line-height:1.55}"
        "pre{background:#f5f5f5;padding:0.8rem;overflow-x:auto}"
        "footer{margin-top:3rem;padding-top:1rem;border-top:1px solid #ddd}"
        "</style>\n</head>\n<body>\n"
        f"<nav>{links}</nav>\n<main>\n{body}\n</main>\n"
        f"<footer>{AUTHOR_FOOTER} &middot; {PROJECT}</footer>\n"
        "</body>\n</html>\n"
    )


def _api_entries(warnings: list[str]) -> str:
    """Extract public API docstrings via AST and record missing docstrings."""
    sections: list[str] = ["<h1>API Reference</h1>"]
    for path in sorted(PACKAGE_DIR.rglob("*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        mod = (
            path.relative_to(ROOT).with_suffix("").as_posix().replace("/", ".")
        )
        doc = ast.get_docstring(tree)
        if not doc:
            warnings.append(f"{mod}: missing module docstring")
        sections.append(f"<h2><code>{html.escape(mod)}</code></h2>")
        sections.append(f"<p>{html.escape(doc or '')}</p>")
        _collect_defs(tree, mod, sections, warnings)
    return "\n".join(sections)


def _collect_defs(
    node: ast.AST,
    prefix: str,
    sections: list[str],
    warnings: list[str],
) -> None:
    """Append HTML descriptions for public classes and functions in node."""
    for child in ast.iter_child_nodes(node):
        if isinstance(
            child, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)
        ) and not child.name.startswith("_"):
            qual = f"{prefix}.{child.name}"
            doc = ast.get_docstring(child)
            if not doc:
                warnings.append(f"{qual}: missing public docstring")
            sections.append(f"<h3><code>{html.escape(qual)}</code></h3>")
            sections.append(f"<p>{html.escape(doc or '')}</p>")
            if isinstance(child, ast.ClassDef):
                _collect_defs(child, qual, sections, warnings)


def _doc_sources() -> list[tuple[str, str, Path]]:
    """Return (label, output_filename, source_path) for manual chapters."""
    items: list[tuple[str, str, Path]] = [
        ("Overview", "index.html", ROOT / "README.md")
    ]
    md_paths = sorted((ROOT / "docs").glob("*.md")) + sorted(
        (ROOT / "docs" / "adr").glob("*.md")
    )
    for path in md_paths:
        if path not in SKIP_MD:
            items.append((path.stem, f"{path.stem.lower()}.html", path))
    return items


def verify_author_links(site_dir: Path) -> list[str]:
    """Return HTML files under site_dir missing the required author footer."""
    html_files = sorted(site_dir.rglob("*.html"))
    if not html_files:
        return ["no HTML files generated"]
    return [
        path.relative_to(site_dir).as_posix()
        for path in html_files
        if AUTHOR_FOOTER not in path.read_text(encoding="utf-8")
    ]


def build(*, strict: bool = False) -> int:
    """Render the manual and API docs into site/ and enforce strict checks."""
    SITE.mkdir(parents=True, exist_ok=True)
    sources = _doc_sources()
    nav = [(label, out_name) for label, out_name, _ in sources] + [
        ("API", "api.html")
    ]
    warnings: list[str] = []
    for label, out_name, src_path in sources:
        body = _render_markdown(src_path.read_text(encoding="utf-8"))
        (SITE / out_name).write_text(_page(label, body, nav), encoding="utf-8")
    api_body = _api_entries(warnings)
    (SITE / "api.html").write_text(
        _page("API", api_body, nav), encoding="utf-8"
    )
    for missing in verify_author_links(SITE):
        warnings.append(f"missing author link: {missing}")
    for item in warnings:
        print(f"WARNING: {item}", file=sys.stderr)
    if strict and warnings:
        return 1
    print(f"Built {len(nav)} HTML manual pages in {SITE}")
    return 0


def main(argv: list[str] | None = None) -> int:
    """CLI entry point for building the HTML manual."""
    args = sys.argv[1:] if argv is None else argv
    return build(strict="--strict" in args)


if __name__ == "__main__":
    raise SystemExit(main())

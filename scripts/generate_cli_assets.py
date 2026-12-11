#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Generate the roff manpage and shell completions from the CLI parser.

Extracts option definitions directly from ``pain001_mockbank/server.py`` so
the CLI remains the single source of truth without requiring external manpage
or completion dependencies.
"""

from __future__ import annotations

import ast
import tomllib
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SERVER = ROOT / "pain001_mockbank" / "server.py"
PROG = "pain001-mockbank"


@dataclass(frozen=True)
class CliOption:
    """One CLI flag parsed from ``_parser()`` in ``server.py``."""

    flag: str
    help_text: str
    required: bool


def _const_str(node: ast.AST | None) -> str:
    """Return string constant value from an AST node or empty string."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    return ""


def extract_options(source_path: Path = SERVER) -> list[CliOption]:
    """Parse ``option('--flag', ...)`` calls inside ``_parser()`` via AST."""
    tree = ast.parse(source_path.read_text(encoding="utf-8"))
    found: list[CliOption] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == "_parser":
            found.extend(_options_in_func(node))
    return found


def _options_in_func(func: ast.FunctionDef) -> list[CliOption]:
    """Collect CliOption records from option(...) calls inside _parser."""
    items: list[CliOption] = []
    for call in ast.walk(func):
        if not isinstance(call, ast.Call) or not call.args:
            continue
        flag = _const_str(call.args[0])
        if not flag.startswith("--"):
            continue
        kw = {k.arg: k.value for k in call.keywords if k.arg}
        help_text = _const_str(kw.get("help")).replace(
            "%(default)s", "default"
        )
        req = isinstance(kw.get("required"), ast.Constant) and bool(
            kw["required"].value  # type: ignore[attr-defined]
        )
        items.append(CliOption(flag=flag, help_text=help_text, required=req))
    return items


def render_manpage(options: list[CliOption], version: str) -> str:
    """Render a Section 1 roff manual page from extracted CLI options."""
    lines = [
        f'.TH PAIN001-MOCKBANK 1 "2026-12-11" '
        f'"{PROG} {version}" "User Commands"',
        ".SH NAME",
        f"{PROG} \\- synthetic SFTP bank acknowledgement service",
        ".SH SYNOPSIS",
        f".B {PROG}",
        r"\fB\-\-host\-key\fR \fIPATH\fR "
        r"\fB\-\-username\fR \fIUSER\fR [\fIOPTIONS\fR]",
        ".SH DESCRIPTION",
        "Authenticated, bounded SFTP test fixture for synthetic pain.001",
        "and pain.008 uploads and configurable pain.002 replies.",
        ".SH OPTIONS",
    ]
    for opt in options:
        escaped = opt.flag.replace("-", r"\-")
        req = " (required)" if opt.required else ""
        lines.append(".TP")
        lines.append(rf"\fB{escaped}\fR{req}")
        lines.append(opt.help_text or "Option.")
    return "\n".join(lines) + "\n"


def render_completions(options: list[CliOption]) -> dict[str, str]:
    """Render bash, zsh and fish completion scripts for the extracted flags."""
    flags = ["--help", *[o.flag for o in options]]
    joined = " ".join(flags)
    bash = (
        f"_pain001_mockbank() {{\n"
        f'  local cur="${{COMP_WORDS[COMP_CWORD]}}"\n'
        f'  COMPREPLY=( $(compgen -W "{joined}" -- "$cur") )\n'
        f"}}\ncomplete -F _pain001_mockbank {PROG}\n"
    )
    zsh_args = " \\\n  ".join(f'"{o.flag}[{o.help_text}]"' for o in options)
    zsh = (
        f"#compdef {PROG}\n_arguments \\\n"
        f'  "--help[show help]" \\\n  {zsh_args}\n'
    )
    fish = "\n".join(
        f"complete -c {PROG} -l {o.flag.removeprefix('--')} "
        f"-d '{o.help_text.replace(chr(39), '')}'"
        for o in options
    )
    return {
        f"{PROG}.bash": bash,
        f"{PROG}.zsh": zsh,
        f"{PROG}.fish": fish + "\n",
    }


def main() -> int:
    """Write build/man/pain001-mockbank.1 and build/completions/*."""
    version = tomllib.loads((ROOT / "pyproject.toml").read_text())["tool"][
        "poetry"
    ]["version"]
    options = extract_options(SERVER)
    man_dir = ROOT / "build" / "man"
    comp_dir = ROOT / "build" / "completions"
    man_dir.mkdir(parents=True, exist_ok=True)
    comp_dir.mkdir(parents=True, exist_ok=True)
    (man_dir / f"{PROG}.1").write_text(
        render_manpage(options, version), encoding="utf-8"
    )
    for filename, content in render_completions(options).items():
        (comp_dir / filename).write_text(content, encoding="utf-8")
    print(f"Generated manpage and 3 completion files ({len(options)} flags)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

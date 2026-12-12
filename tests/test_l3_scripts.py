# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for the Tier L3 verification and packaging scripts."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from types import ModuleType

ROOT = Path(__file__).resolve().parents[1]


def _load(name: str) -> ModuleType:
    spec = importlib.util.spec_from_file_location(
        name, ROOT / "scripts" / f"{name}.py"
    )
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def test_build_docs_strict_and_author_links(
    tmp_path: Path, monkeypatch
) -> None:
    mod = _load("build_docs")
    monkeypatch.setattr(mod, "SITE", tmp_path / "site")
    assert mod.main(["--strict"]) == 0
    assert mod.verify_author_links(tmp_path / "site") == []


def test_check_links_passes_on_repository() -> None:
    mod = _load("check_links")
    assert mod.check_repository(ROOT) == []


def test_generate_cli_assets_extracts_server_flags() -> None:
    mod = _load("generate_cli_assets")
    opts = mod.extract_options()
    flags = {o.flag for o in opts}
    assert {"--host-key", "--username", "--rules", "--rest-port"} <= flags
    man = mod.render_manpage(opts, "0.0.98")
    assert ".TH PAIN001-MOCKBANK 1" in man
    comps = mod.render_completions(opts)
    assert set(comps) == {
        "pain001-mockbank.bash",
        "pain001-mockbank.zsh",
        "pain001-mockbank.fish",
    }


def test_generate_sbom_structure() -> None:
    mod = _load("generate_sbom")
    sbom = mod.build_sbom(ROOT)
    assert sbom["bomFormat"] == "CycloneDX"
    assert sbom["specVersion"] == "1.5"
    assert sbom["components"]


def test_check_api_and_dependencies_pass() -> None:
    api = _load("check_api")
    assert api.main([]) == 0
    deps = _load("check_dependencies")
    assert deps.main([]) == 0

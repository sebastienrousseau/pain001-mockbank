#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Generate a deterministic CycloneDX 1.5 JSON SBOM from poetry.lock."""

from __future__ import annotations

import json
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def build_sbom(root: Path = ROOT) -> dict[str, object]:
    """Construct a CycloneDX 1.5 BOM dictionary from pyproject and lockfile."""
    pyproject = tomllib.loads((root / "pyproject.toml").read_text())
    version = pyproject["tool"]["poetry"]["version"]
    lock = tomllib.loads((root / "poetry.lock").read_text())
    components = [
        {
            "type": "library",
            "name": pkg["name"],
            "version": pkg["version"],
            "purl": f"pkg:pypi/{pkg['name']}@{pkg['version']}",
            "scope": "optional" if pkg.get("optional") else "required",
        }
        for pkg in sorted(lock.get("package", []), key=lambda p: p["name"])
    ]
    return {
        "bomFormat": "CycloneDX",
        "specVersion": "1.5",
        "version": 1,
        "metadata": {
            "component": {
                "type": "application",
                "name": "pain001-mockbank",
                "version": version,
                "purl": f"pkg:pypi/pain001-mockbank@{version}",
                "licenses": [{"expression": "Apache-2.0 OR MIT"}],
            }
        },
        "components": components,
    }


def main() -> int:
    """Write dist/pain001-mockbank.cdx.json."""
    dist = ROOT / "dist"
    dist.mkdir(parents=True, exist_ok=True)
    out = dist / "pain001-mockbank.cdx.json"
    bom = build_sbom(ROOT)
    out.write_text(json.dumps(bom, indent=2, sort_keys=True) + "\n")
    print(f"Wrote CycloneDX SBOM to {out.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

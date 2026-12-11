<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Dependency Inventory

Direct dependencies declared in [`pyproject.toml`](../pyproject.toml) and held
to [`dependency-baseline.json`](../dependency-baseline.json) (`AGENTS.md`
section 11). Adding any new package, GitHub Action, container base image or CI
tool requires explicit maintainer approval.

## Runtime dependencies

| Package | Scope | Rationale |
| :--- | :--- | :--- |
| `pain001` | Required | Core ISO 20022 validation and `pain.002` XML serialization |
| `asyncssh` | Required | Audited SSHv2 and SFTP protocol stack (cryptography/protocol exception) |
| `pyyaml` | Required | Safe YAML parsing for declarative `--rules` policies |
| `defusedxml` | Required | Entity- and DTD-refusing XML parser for incoming SFTP payloads |
| `fastapi` | Optional (`rest`) | Read-only `/replies` local inspection endpoint |
| `uvicorn` | Optional (`rest`) | Local ASGI listener when `--rest-port` is enabled |
| `opentelemetry-api` | Optional (`rest`) | Explicit floor pinning transitive `fastapi` dependency past CVE-2026-126360 |

## Development and verification dependencies

| Package | Scope | Rationale |
| :--- | :--- | :--- |
| `pytest` | Dev | Test runner |
| `pytest-cov` | Dev | 100% line and branch coverage enforcement |
| `ruff` | Dev | Linter, formatter and Google-convention docstring checks |
| `mypy` | Dev | Strict static type checker |
| `types-pyyaml` | Dev | Type stubs for `pyyaml` |
| `types-defusedxml` | Dev | Type stubs for `defusedxml` |
| `httpx` | Dev | ASGI test client for `rest_app` tests |
| `bandit` | Dev | Static Python security linter |
| `radon` | Dev | Cyclomatic and Halstead complexity measurements |
| `complexipy` | Dev | Cognitive complexity measurement |
| `pip-audit` | Dev | Python advisory audit gate |
| `filelock` | Dev | Explicit floor pinning transitive `pip-audit` dependency past advisories |
| `certifi` | Dev | Explicit floor pinning CA bundle past PYSEC-2026-4320 |
| `msgpack` | Dev | Explicit floor pinning transitive `cachecontrol` dependency past CVE-2026-114613 |

<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

<p align="center">
  <img src="https://cloudcdn.pro/pain001-mockbank/v1/logos/pain001-mockbank.svg" alt="pain001-mockbank logo" width="128" />
</p>

<h1 align="center">pain001-mockbank</h1>

<p align="center">
  Accept synthetic pain.001 uploads over SFTP and return configurable pain.002 acknowledgements.
</p>

<p align="center">
  <a href="https://github.com/sebastienrousseau/pain001-mockbank/actions"><img src="https://img.shields.io/github/actions/workflow/status/sebastienrousseau/pain001-mockbank/ci.yml?style=for-the-badge&logo=github" alt="Build" height="28" /></a>
  <a href="https://github.com/sebastienrousseau/pain001-mockbank/pkgs/container/pain001-mockbank"><img src="https://img.shields.io/badge/distribution-GHCR-fc8d62?style=for-the-badge&color=fc8d62&logo=python" alt="Registry" height="28" /></a>
  <a href="https://sebastienrousseau.com/pain001-mockbank/"><img src="https://img.shields.io/badge/docs-manual-blue?style=for-the-badge&labelColor=555555&logo=readthedocs" alt="Docs" height="28" /></a>
  <a href="https://scorecard.dev/viewer/?uri=github.com/sebastienrousseau/pain001-mockbank"><img src="https://img.shields.io/ossf-scorecard/github.com/sebastienrousseau/pain001-mockbank?style=for-the-badge&label=OpenSSF%20Scorecard&logo=openssf" alt="OpenSSF Scorecard" height="28" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache--2.0%20OR%20MIT-blue.svg?style=for-the-badge" alt="License: Apache-2.0 OR MIT" height="28" /></a>
  <a href="https://github.com/sebastienrousseau/pain001-mockbank/blob/main/docs/POLICIES.md"><img src="https://img.shields.io/badge/Python-3.11%2B-93450a.svg?style=for-the-badge&logo=python" alt="Python 3.11 or newer" height="28" /></a>
</p>

<p align="center">
  <img src="https://cloudcdn.pro/pain001-mockbank/v1/images/demo-0.0.98.gif" alt="pain001-mockbank --help, then examples/upload_and_collect.py uploading two synthetic payments over SFTP and printing ACCP and RJCT" width="100%" />
</p>

---

## Contents

**Getting started**

- [Install](#install): source checkout and locked dependencies
- [Requirements](#requirements): toolchain floor, platforms
- [Quick Start](#quick-start): start a local synthetic bank

**The pain001-mockbank ecosystem**

- [The pain001-mockbank ecosystem](#the-pain001-mockbank-ecosystem): the fourteen pain001 suite repositories and what each is for

**Library reference**

- [Capabilities at a glance](#capabilities-at-a-glance): the current surface by theme
- [Ecosystem comparison](#ecosystem-comparison): short matrix; full table at [`docs/COMPARISON.md`](docs/COMPARISON.md)
- [Benchmarks](#benchmarks): headline numbers; full table at [`docs/BENCHMARKS.md`](docs/BENCHMARKS.md)
- [Features](#features): module-level capability list
- [Configuration](#configuration): core options
- [Examples](#examples): runnable example index

**Operational**

- [When not to use pain001-mockbank](#when-not-to-use-pain001-mockbank): limitations
- [Development](#development): make targets, fuzzing, CI
- [Security](#security): guarantees and compliance
- [Documentation](#documentation): all reference docs
- [Stability guarantees](#stability-guarantees): SemVer axis, output stability, minimum toolchain discipline
- [License](#license)

---

## Install

### As a Python library

```sh
git clone https://github.com/sebastienrousseau/pain001-mockbank.git
cd pain001-mockbank
poetry install --all-extras
```

Each pain001 suite release, from 0.0.81, publishes a versioned image for
linux/amd64 and linux/arm64, signed with cosign and never moved:

```sh
docker pull ghcr.io/sebastienrousseau/pain001-mockbank:0.0.98
```

The release's `image.txt` names it by digest. Development images are
also published: `edge` moves on main/feature pushes after checks, and
`sha-<full-commit-id>` addresses one commit. See [container configuration](docs/usage.md); explicit host keys,
test credentials and mailbox storage are still required.

From a source checkout, `make -f GNUmakefile DESTDIR=/tmp/stage install` stages the CLI wrapper, build-time generated manpage and shell completions. Because `pain001-mockbank` is pure Python rather than compiled native code, `musl` static binaries do not apply; distro recipes (`pkg/`) and Repology tracking status (not yet tracked in two or more distributions) are documented in [`docs/packaging.md`](docs/packaging.md).

---

## Requirements

Python 3.11 or newer and Poetry. CI checks Python 3.11 to 3.15 on Linux and 3.12 on macOS. See [toolchain policy](docs/POLICIES.md).

| Axis | Minimum toolchain | CI coverage | Policy |
| :--- | :--- | :--- | :--- |
| Python | 3.11 | Python 3.11 to 3.15 on Linux and 3.12 on macOS | Raised only by documented maintainer decision |
| Poetry | 2.0 | 2.5.2 (hash-pinned) | Locked in `poetry.lock` and `requirements/poetry.txt` |

---

## Quick Start

```sh
ssh-keygen -t ed25519 -N '' -f ./mock_host_key
# Set MOCKBANK_PASSWORD in your shell to a test-only secret first.
poetry run pain001-mockbank --host-key ./mock_host_key --username synthetic
```

The server listens on 127.0.0.1:2222. Upload synthetic XML into /inbox; read acknowledgements from /outbox. Compare the host key with the locally generated public key before connecting.

---

## The pain001-mockbank ecosystem

Every repository in the pain001 family shares one lockstep suite version. This companion provides a synthetic SFTP bank-response test service without bundling a second payment engine.

| Component | Purpose | Use case |
| :--- | :--- | :--- |
| [pain001](https://github.com/sebastienrousseau/pain001) | Generation, validation, CLI and REST | Payment-file pipelines |
| [pain001-mcp](https://github.com/sebastienrousseau/pain001-mcp) | Model Context Protocol server | Agent tools for payment data |
| [pain001-lsp](https://github.com/sebastienrousseau/pain001-lsp) | Language Server Protocol server | Editor diagnostics for payment data |
| [pain001-loader-mt101](https://github.com/sebastienrousseau/pain001-loader-mt101) | SWIFT MT101 loader plugin | Convert supported MT101 inputs |
| [pain001-loader-xlsx](https://github.com/sebastienrousseau/pain001-loader-xlsx) | Excel loader plugin | Read .xlsx and .xlsm payment inputs |
| **[pain001-mockbank](https://github.com/sebastienrousseau/pain001-mockbank)** | **Synthetic SFTP bank-response test service** | **Generate pain.002 replies in integration tests** |
| [pain001-plugin-template](https://github.com/sebastienrousseau/pain001-plugin-template) | Cookiecutter plugin scaffold | Develop an external loader or validator |
| [pain001-fast](https://github.com/sebastienrousseau/pain001-fast) | Experimental native validation extension | Optional IBAN, BIC and character-set helpers |
| [pain001.com](https://github.com/sebastienrousseau/pain001.github.io) | Website and browser demo | Browse documentation and try the library |
| [pain001-sdk-go](https://github.com/sebastienrousseau/pain001-sdk-go) | Go client for the REST API, tested with the conformance kit | Call the REST API from Go services |
| [pain001-sdk-java](https://github.com/sebastienrousseau/pain001-sdk-java) | Java client for the REST API, tested with the conformance kit | Call the REST API from JVM applications |
| [pain001-sdk-rust](https://github.com/sebastienrousseau/pain001-sdk-rust) | Rust client for the REST API, tested with the conformance kit | Call the REST API from Rust programs |
| [pain001-sdk-dotnet](https://github.com/sebastienrousseau/pain001-sdk-dotnet) | .NET client for the REST API, tested with the conformance kit | Call the REST API from .NET applications |
| [pain001-sdk-cpp](https://github.com/sebastienrousseau/pain001-sdk-cpp) | C++ client for the REST API, tested with the conformance kit | Call the REST API from C++ programs |

---

## Capabilities at a glance

| Area | Capability | Status |
| :--- | :--- | :--- |
| SFTP transport | Authenticated SFTP-only listener with explicit host keys, constant-time password checks and SHA-1 disabled | Implemented; test-gated |
| Mailbox confinement | Flat `/inbox`, `/outbox` and `/archive` paths, exclusive file creation, 8 MiB upload cap and 100-file quotas | Implemented; test-gated |
| Inbound parsing | Hardened `defusedxml` structural extraction of pain.001 and pain.008 identifiers and single-currency totals | Implemented; test-gated |
| Rule evaluation | Closed YAML policy (`total_amount` comparisons and `any_iban_country == "XX"`, up to 64 rules and 64 KiB) | Implemented; test-gated |
| pain.002 generation | Deterministic `ACCP`, `RJCT` and `PDNG` acknowledgements delegated to `pain001` core without XML post-processing | Implemented; test-gated |
| Reply inspection | Optional read-only FastAPI endpoint (`GET /replies`) over the 100 most recent in-memory replies (`rest` extra) | Implemented; test-gated |

---

## Ecosystem comparison

This is a focused companion, not an alternative payment engine.

| Project | Payment engine | Standalone bank | Synthetic tests |
| :--- | :---: | :---: | :---: |
| **pain001-mockbank** | Delegates to core | No | Yes |

See [`docs/COMPARISON.md`](docs/COMPARISON.md) for the evidence and complete matrix.

---

## Benchmarks

No throughput benchmark is claimed for this initial iteration.

| Scenario | Result | Environment |
| :--- | ---: | :--- |
| Throughput | Not measured | Not applicable |

See [`docs/BENCHMARKS.md`](docs/BENCHMARKS.md) for methodology and full results.

---

## Features

- **SFTP-only listener**: Runs on `asyncssh` (`127.0.0.1:2222` by default) with SCP, shell access and port forwarding disabled, SHA-1 algorithms removed and explicit host-key and account configuration required.
- **Confined mailbox lifecycle**: Restricts writes to flat `.xml` or staged `.tmp` files in `/inbox`, writes `/outbox/<upload>.pain002.xml` exclusively without overwriting, and permits `/outbox` to `/archive` moves after collection.
- **Hardened XML extraction**: Parses pain.001 credit transfers and pain.008 direct debits with `defusedxml` (DTDs and entities refused), sums instructed transaction amounts directly and rejects mixed-currency files.
- **Closed YAML rule engine**: Evaluates `total_amount` decimal comparisons (`>`, `>=`, `<`, `<=`, `==`) and `any_iban_country == "XX"` matches in order (`reject` -> `RJCT`, `pending` -> `PDNG`, default `ACCP`) with YAML anchors, aliases and tags refused.
- **Core-delegated `pain.002` serialization**: Passes status rows and `reason_code` values directly to `pain001`'s `build_pain002_report` builder without editing rendered XML.
- **Bounded resource quotas and optional REST history**: Enforces 8 MiB per upload, 64 KiB and 64 rules per policy, and 100 files per mailbox, plus an optional loopback `GET /replies?limit=N` view via `--rest-port`.

---

## Configuration

Use `--rules` for a YAML policy, `--root` for mailbox storage, `--inbox`/`--outbox`/`--archive` for simple directory names, and `--rest-port` to enable optional local reply history. Run `--help` for the generated option reference.

---

## Examples

[upload_and_collect.py](examples/upload_and_collect.py) starts the bank in process, uploads a payment under the example rules' limit and one over it, and prints ACCP and RJCT. Run it with `poetry run python examples/upload_and_collect.py`. [rules.yaml](examples/rules.yaml) is the rules file it uses; the [container guide](docs/usage.md) runs the image.

---

## When not to use pain001-mockbank

- Do not use for real payment traffic, live banking connectivity, ledger accounting or settlement simulation; this service is a synthetic integration-test fixture.
- Do not treat `ACCP` replies as XSD schema validation or bank rulebook certification; inbound parsing checks message structure, identifiers and amounts only.
- Do not upload mixed-currency payment batches expecting automatic FX conversion; mixed currencies in one file are rejected by design.
- Do not expose the SFTP listener or the unauthenticated `--rest-port` reply-history endpoint on untrusted networks; bind to loopback inside isolated test environments.

---

## Development

```bash
poetry install --all-extras
poetry run make check
poetry run make sec
```

Coverage is gated at 100% line and branch, and the tests run the Quick Start and every example. Tests use synthetic records. README changes come from docs/readme-values.json and scripts/render_readme.py; CI rejects drift and any departure from the portfolio template. [DEVELOPMENT.md](DEVELOPMENT.md) reproduces every CI gate.

---

## Security

Use only synthetic data. Credentials and host keys are explicit; bind to loopback and do not expose the optional unauthenticated REST view publicly. YAML has no executable expressions, XML DTDs are refused, and uploads are limited to 8 MiB. The project holds the [OpenSSF Best Practices passing badge](https://www.bestpractices.dev/projects/16559).

Report vulnerabilities according to [`SECURITY.md`](SECURITY.md).

---

## Documentation

| Document | Scope |
| :--- | :--- |
| [Live manual](https://sebastienrousseau.com/pain001-mockbank/) | Rendered HTML manual and AST API reference |
| [Operator guide](docs/usage.md) | SFTP listener, YAML rules, limits, REST view and container setup |
| [Architecture](docs/ARCHITECTURE.md) | Module boundaries, request flow and security invariants |
| [Migration guide](docs/MIGRATION.md) | Adopting the synthetic SFTP test service |
| [Packaging guide](docs/packaging.md) | Staged `GNUmakefile` install, distro recipes and container tags |
| [ADR-0001](docs/adr/0001-synthetic-sftp-boundary.md) | Synthetic SFTP boundary decision record |
| [Developer guide](DEVELOPMENT.md) | Toolchain setup and local reproduction of every CI gate |
| [Implementation plan](https://github.com/sebastienrousseau/pain001/blob/main/docs/IMPLEMENTATION-PLAN.md) | Family-wide roadmap and scorecards |

---

## Stability guarantees

Version 0.0.98, in lockstep with the pain001 suite. Maintainers open each next iteration explicitly, one 0.0.1 step at a time. Output changes and contract changes require review; no stable public API or deprecation window is promised yet. Toolchain-floor changes require a documented maintainer decision.

---

## License

Dual-licensed under [Apache-2.0](LICENSE-APACHE) OR [MIT](LICENSE-MIT), at your option. See [LICENSE](LICENSE). Dependencies retain their own licences.

Copyright &copy; 2026 <a href="https://sebastienrousseau.com/" rel="author">Sebastien Rousseau</a>.

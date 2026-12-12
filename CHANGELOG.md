<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Changelog

## [Unreleased]

## [0.0.98] - 2026-12-11

### Changed

- Release 0.0.98 in lockstep with the pain001 suite. The SFTP listener, rule evaluator, `pain.002` reply delegation and optional REST history view are unchanged.
- Upgrade `README.md` (`docs/readme-values.json` and `scripts/render_readme.py`) to project-specific `cloudcdn.pro/pain001-mockbank` logo and `demo-0.0.98.gif` assets, live manual badge and documentation table (`https://sebastienrousseau.com/pain001-mockbank/`), full 14-repository ecosystem matrix, six concrete capability rows, structured feature and limitation lists, explicit CI matrix coverage (`Python 3.11 to 3.15 on Linux and 3.12 on macOS`) and author copyright link.

## [0.0.97] - 2026-12-11

### Added

- Tier L3 portfolio compliance declaration (`.compliance.yml`), rendered HTML manual and AST API reference (`scripts/build_docs.py --strict`) deployed via GitHub Pages workflow (`.github/workflows/docs.yml`), link checking (`scripts/check_links.py`), architecture decision record (`docs/adr/0001-synthetic-sftp-boundary.md`), migration guide (`docs/MIGRATION.md`) and packager guide (`docs/packaging.md`).
- Build-time roff manpage and bash/zsh/fish completions derived from the CLI parser (`scripts/generate_cli_assets.py`), `GNUmakefile` `PREFIX`/`DESTDIR` staged install contract, `pkg/` packaging recipes, CycloneDX 1.5 SBOM generator (`scripts/generate_sbom.py`) and reproducible build check (`scripts/check_reproducible.py`).
- Public API breakage check (`scripts/check_api.py` and `api-baseline.json`), dependency baseline ratchet (`scripts/check_dependencies.py`, `dependency-baseline.json` and `docs/DEPENDENCIES.md`), ClusterFuzzLite integration (`.clusterfuzzlite/` and `.github/workflows/cflite-pr.yml`) and digest-pinned `.devcontainer/Dockerfile` CI smoke build.

### Changed

- Release 0.0.97 in lockstep with the pain001 suite. README logo and demo GIF load from `cloudcdn.pro`, with a minimum-toolchain policy table and link to the family implementation plan.
- Fold Dependabot updates: `fastapi` 0.165.2 (#76), `uvicorn` 0.56.0 (#74), `opentelemetry-api` 1.46.1 (#77), `filelock` 4.3.3 (#75), `types-pyyaml` 6.0.12.20261206 (#78) and `actions/setup-node` 7.2.0 (#79).

## [0.0.96] - 2026-12-07

### Changed

- Release 0.0.96 in lockstep with the pain001 suite. The SFTP
  listener, the replies it writes and the REST view are unchanged.
- Require core pain001 0.0.96; the lock resolves its published
  artifacts. The core's library code is unchanged, so no other
  package moves.
- Suite Consistency pins the core's ecosystem check at `54a865e`, the
  pain001 0.0.96 release commit (was `0926936`, 0.0.95), identical to
  the output of pain001's `scripts/render_ecosystem_workflows.py`.

## [0.0.95] - 2026-12-06

### Changed

- Release 0.0.95 in lockstep with the pain001 suite. The SFTP
  listener, the replies it writes and the REST view are unchanged.
- Require core pain001 0.0.95; the lock resolves its published
  artifacts. The core changes nothing beyond its version, so no other
  package moves.
- Suite Consistency pins the core's ecosystem check at `0926936`, the
  pain001 0.0.95 release commit (was `ab0d84c`, 0.0.94), regenerated
  from pain001's `scripts/render_ecosystem_workflows.py`.

### Security

- `requirements/poetry.txt`, the hash-pinned Poetry set for the image
  build and the fuzz job, moves filelock 4.2.9 to 4.3.3, and
  `requirements/poetry.in` requires `filelock>=4.3.0`, so none of the
  30 advisories published against older filelock releases (5 medium,
  25 low, GHSA-22wc-j8c9-7gxg among them) can resolve. Supersedes
  Dependabot #71.

## [0.0.94] - 2026-12-05

### Changed

- Release 0.0.94 in lockstep with the pain001 suite. The SFTP
  listener, the replies it writes and the REST view are unchanged.
- Require core pain001 0.0.94; the lock resolves its published
  artifacts. The core changes nothing beyond its version, so no other
  package moves.
- Suite Consistency pins the core's ecosystem check at `ab0d84c`, the
  pain001 0.0.94 release commit (was `8d2058a`, 0.0.93), regenerated
  from pain001's `scripts/render_ecosystem_workflows.py`.

## [0.0.93] - 2026-12-04

### Fixed

- Five SFTP tests and the upload example failed on a machine whose
  `~/.ssh/config` sets `PasswordAuthentication no` under `Host *`:
  `asyncssh.connect` loads that file by default, so the client refused
  the mock bank's password login. Every client connection to the mock
  bank in the tests and the example now passes `config=None`, so the
  user's SSH client configuration cannot break them.

### Changed

- Release 0.0.93 in lockstep with the pain001 suite. The SFTP
  listener, the replies it writes and the REST view are unchanged.
- Require core pain001 0.0.93; the lock resolves its published
  artifacts. Its dependency floors are unchanged from 0.0.92, so no
  other package moves.
- SPDX headers, `CITATION.cff` and the package authors field name the
  GitHub noreply address instead of a personal one, as the core does.
  Signing identities are unchanged: `KEYS.asc` still names the address
  the keys were issued for, so existing signed tags verify.
- Suite Consistency pins the core's ecosystem check at `8d2058a`, the
  pain001 0.0.93 release commit (was `d1fa880`, 0.0.92), regenerated
  from pain001's `scripts/render_ecosystem_workflows.py`.
- Dependencies, in place of Dependabot `#62` to `#67`:

  | Package | From | To | Where |
  | :--- | :--- | :--- | :--- |
  | softprops/action-gh-release | 3.0.4 | 3.0.5 | Release workflow |
  | sigstore/cosign-installer | 4.1.3 | 4.1.4 | Release workflow |
  | filelock | 4.3.1 | 4.3.2 | dev group, poetry.lock |
  | asyncssh | 2.24.1 | 2.24.2 | dependencies, poetry.lock |
  | httpx | 0.28.1 | 0.29.0 | dev group, poetry.lock |
  | uvicorn | 0.54.0 | 0.55.0 | rest extra, poetry.lock |

## [0.0.92] - 2026-12-03

### Fixed

- A rules file with a double-quoted `\U` escape past U+10FFFF, such as
  `"\Ueeeeeeee"`, escaped `load_rules` as `OverflowError` or a bare
  `ValueError` from PyYAML's scanner instead of `Invalid rules YAML`.
  The scheduled fuzz run of 2026-11-30 found it. The scanner's error
  now becomes a YAML error, and the input joins the fuzz corpus as
  `fuzz/corpus/rules-escape-overflow.yaml`.

### Changed

- `KEYS.asc` trusts a third maintainer signing key,
  `SHA256:YW6A305mrqvkDIkp1SY4E3K3kUlgnQx3vm3pSoYfu/0`
  (ECDSA P-256, held in Secretive on rousseau-mb-neo), which signs
  this release's commits and tag, so `git verify-tag` against
  `KEYS.asc` succeeds for them.
- Release 0.0.92 in lockstep with the pain001 suite. Apart from the
  rules-file error above, the SFTP listener, the replies it writes
  and the REST view are unchanged.
- Require core pain001 0.0.92; the lock resolves its published
  artifacts. The lock already meets the core's raised floors (pyyaml
  6.0.4, fastapi 0.165.0), so no other package moves.
- Suite Consistency pins the core's ecosystem check at `d1fa880`, the
  pain001 0.0.92 release commit (was `83de54e`, 0.0.91), regenerated
  from pain001's `scripts/render_ecosystem_workflows.py`. The check
  now retries a registry rate limit or timeout instead of failing.
- Dependencies, in place of Dependabot `#54` to `#59`:

  | Package | From | To | Where |
  | :--- | :--- | :--- | :--- |
  | ossf/scorecard-action | 2.5.0 | 2.6.0 | Scorecard workflow |
  | github/codeql-action/upload-sarif | 4.39.3 | 4.39.5 | Scorecard workflow |
  | ruff | 0.17.5 | 0.17.6 | dev group, poetry.lock |
  | certifi | 2026.10.23 | 2026.11.20 | dev group, poetry.lock |
  | pyyaml | 6.0.3 | 6.0.4 | dependencies, poetry.lock |
  | poetry | 2.5.1 | 2.5.2 | requirements/poetry.txt, CI, devcontainer |

  upload-sarif takes 4.39.5, one release past Dependabot's 4.39.4.

## [0.0.91] - 2026-11-25

### Changed

- Release 0.0.91 in lockstep with the pain001 suite. The SFTP
  listener, the replies it writes and the REST view are unchanged.
- Require core pain001 0.0.91; the lock resolves its published
  artifacts. Its dependency floors are unchanged from 0.0.90, so no
  other package moves.
- Dependencies, in place of Dependabot `#48` to `#52`:

  | Package | From | To | Where |
  | :--- | :--- | :--- | :--- |
  | pain001 check-ecosystem action | 0.0.88 (`404ebb9`) | 0.0.91 (`83de54e`) | Suite Consistency workflow |
  | fastapi | 0.162.7 | 0.165.0 | rest extra, poetry.lock |
  | filelock | 4.2.10 | 4.3.1 | dev group, poetry.lock |
  | types-pyyaml | 6.0.12.20261103 | 6.0.12.20261122 | dev group, poetry.lock |
  | complexipy | 8.3.0 | 9.0.0 | dev group, poetry.lock |

  The Suite Consistency workflow is regenerated from pain001's
  `scripts/render_ecosystem_workflows.py`. complexipy 9 scores
  cognitive complexity differently: `compare` in
  `scripts/check_complexity.py` rose to 18, so it splits into
  `_regressions` and `_stale` instead of entering the baseline, which
  stays empty.

## [0.0.90] - 2026-11-16

### Changed

- Release 0.0.90 in lockstep with the pain001 suite. The SFTP
  listener, the replies it writes and the REST view are unchanged.
- Require core pain001 0.0.90; the lock resolves its published
  artifacts. Its dependency floors are unchanged from 0.0.89, so no
  other package moves.

## [0.0.89] - 2026-11-16

### Changed

- Release 0.0.89 in lockstep with the pain001 suite and require core
  pain001 0.0.89; the lock resolves its published artifacts, and click
  moves to 8.5.1, the core's new floor. The SFTP listener, the replies
  it writes and the REST view are unchanged.

## [0.0.88] - 2026-11-14

### Security

- The `rest` extra requires opentelemetry-api 1.45.2 or newer.
  fastapi pulls it in, and releases before 1.45.2 have
  CVE-2026-126360; the lock had 1.45.1.

### Changed

- Release 0.0.88 in lockstep with the pain001 suite and require core
  pain001 0.0.88; the lock resolves its published artifacts.
- Suite Consistency pins the core's ecosystem check at `404ebb9`, the
  pain001 0.0.88 release commit. Regenerated from pain001's
  `scripts/render_ecosystem_workflows.py`.
- Dependency updates folded in from Dependabot (#37 to #43): the lock
  moves to fastapi 0.162.7, filelock 4.2.10 and ruff 0.17.5, the
  hash-pinned Poetry to 2.5.1 (also in CI) and codespell to 2.4.3, and
  the release workflow to sigstore/cosign-installer 4.1.3 and
  softprops/action-gh-release 3.0.4. pydantic moves to 2.14.3, whose
  pydantic-core 2.50.4 ships Python 3.15 wheels.
- The container image runs on python:3.15-slim (#36), and CI tests
  Python 3.15 alongside 3.11 to 3.14. PyYAML 6.0.3 has no 3.15 wheel,
  so the image installs it from source without its C extension; the
  pure-Python loader behaves the same, a little slower.

### Fixed

- DEVELOPMENT.md and the devcontainer named Poetry 2.4.1 after CI and
  the lock moved to 2.5.1; both now name 2.5.1.
- The codespell pre-commit hook ran 2.4.1 although its comment says it
  matches the docs-lint job, which runs 2.4.3. It now pins 2.4.3 by
  commit, as the other suite members do.

## [0.0.87] - 2026-11-12

### Added

- The README's Security section names the project's
  [OpenSSF Best Practices passing badge](https://www.bestpractices.dev/projects/16559),
  meeting the OpenSSF Best Practices silver criterion
  `documentation_achievements`.

### Changed

- Release 0.0.87 in lockstep with the pain001 suite and require core
  pain001 0.0.87; the lock resolves its published artifacts.
- Suite Consistency no longer runs on another workflow's completion
  (`workflow_run`). It audits the family daily and on dispatch, as the
  core's does, since that trigger runs with the default branch's trust
  whatever started it. Regenerated from pain001's
  `scripts/render_ecosystem_workflows.py`.
- The SFTP listener no longer negotiates SHA-1: SHA-1 key exchange
  (diffie-hellman-group14-sha1 and its GSS form), SHA-1 MACs and ssh-rsa
  signatures, for the host key and for client keys, are removed from
  asyncssh's defaults. A client that offers only those is refused;
  OpenSSH, paramiko and asyncssh clients negotiate SHA-2 as before.

### Fixed

- Suite Consistency pins the core's ecosystem check at `febcd0a`, which
  accepts the five pain001 SDK repositories as known members not yet
  released. From the 0.0.86 release until this change every scheduled
  run failed on them as undeclared repositories.

## [0.0.86] - 2026-11-11

### Added

- Run the README Quick Start in the test suite (generate the host key,
  start the server, upload over SFTP, read the pain.002) and add
  `examples/upload_and_collect.py`, an in-process SFTP walkthrough
  that the suite runs and `make lint` checks.
- `make versions` also checks the `version` in `CITATION.cff`.
- Complete the repository layout: `GOVERNANCE.md`, `SUPPORT.md`,
  `KEYS.asc` (the SSH allowed-signers file that verifies commits and
  tags), `docs/ARCHITECTURE.md`, `.editorconfig`,
  `.pre-commit-config.yaml` and a dev container that runs `make check`.
  `DEVELOPMENT.md` now reproduces every CI gate locally and describes
  the test layout and release model.
- Spell-check the tree with codespell 2.4.1 (hash-pinned in
  `requirements/docs-lint.txt`) in the docs-lint workflow.
- Add issue forms, a pull request template, CITATION.cff and a
  markdownlint CI job (`docs-lint.yml`, configured in
  `.markdownlint-cli2.jsonc`).

### Changed

- Release 0.0.86 in lockstep with the pain001 suite and require core
  pain001 0.0.86; the locks resolve its published artifacts.
- `pain001-mockbank --help` describes every option and its default; a
  test fails on an option without help text. `make lint` holds the
  package and examples to ruff's pydocstyle rules (Google convention),
  which added the three missing `__init__` docstrings. The demo is
  re-rendered with the new help.
- The README follows the portfolio template exactly: a demo
  (`.github/demo.gif`, rendered from `.github/demo.tape` by `make demo`)
  under the badges, the template's Build badge, an Examples section
  naming the runnable example, and the Documentation links pointing at
  the architecture page. `render_readme.py --check` (in `make docs`)
  now also fails on a heading out of the template's order or an
  unresolved `{{...}}` token.
- `SECURITY.md` follows the suite's layout: reporting channels, the
  suite's response goals, threat model and hardening. The code of
  conduct is the suite's shared Contributor Covenant text.
- `load_rules` validates each rule through one small function per
  check, so it is within every complexity ceiling and
  `complexity-baseline.json` is empty. The checks, their order and
  their messages are unchanged; `tests/test_rules.py` pins them.
- The README logo and demo are absolute
  `raw.githubusercontent.com` URLs on `main`, as the portfolio template
  now requires, so they render where relative paths do not resolve
  (PyPI and other registries). `render_readme.py` builds the logo URL
  from the project name, and a test fails on any relative README image.
- `make sec` (run by the CI check job) also audits each hash-pinned
  `requirements/*.txt` with pip-audit, not only the `poetry.lock`
  environment: the Poetry, Atheris and codespell pins the image build
  and the fuzz and docs-lint jobs install were never audited.

### Fixed

- Answer each payment block with one `OrgnlPmtInfAndSts` holding all of
  its transactions. 0.0.85 wrote one block per transaction, each
  repeating the block's id. Needs core pain001 0.0.86, whose pain.002
  builder takes a `transactions` list, and the floor is now 0.0.86.

## [0.0.85] - 2026-11-10

### Added

- Answer pain.008 direct debits with a pain.002, as pain.001 credit
  transfers are answered.
- Add an `/archive` mailbox (`--archive`): a collected reply can be
  renamed from `/outbox` into it, for example by
  `pain001 download --after-fetch move:/archive`. No other rename across
  mailboxes is allowed, and nothing is overwritten.

### Changed

- Release 0.0.85 in lockstep with the pain001 suite and require core
  pain001 0.0.85; the locks resolve its published artifacts.
- `make_reply` is split into parsing, amount and row helpers, which takes
  it under the complexity ceilings and out of the baseline.

## [0.0.84] - 2026-11-09

### Added

- Audit all nine suite repositories and their publication channels daily and after publishing workflows, using the shared checker pinned to a core commit.

### Changed

- Release 0.0.84 with the suite and require core pain001 0.0.84. Regenerate dependency locks from the published core artifacts.


### Fixed

- Include the declared licence files and README in the container build context before package installation.

- Include the generated README as the wheel and source distribution description, with its Markdown content type.

- Emit the existing Apache-2.0 OR MIT licence as a PEP 639 expression. Remove the erroneous proprietary classifier produced by legacy Poetry metadata.

## [0.0.83] - 2026-11-09

- Require `pain001 >= 0.0.83, < 1`, the suite's lockstep floor;
  `poetry.lock` moves pain001 from 0.0.82 to 0.0.83. The pain.002
  builder the mock bank calls is unchanged in the core; its 0.0.83
  changes are to XML signing and signature verification.

## [0.0.82] - 2026-11-09

- Include the README, documentation sources, changelog and release notes in
  the source distribution.
- Require `pain001 >= 0.0.82, < 1`, the suite's lockstep floor;
  `poetry.lock` moves pain001 from 0.0.81 to 0.0.82. The pain.002
  builder the mock bank calls is unchanged in the core.
- Point the README's Build badge at this repository's CI workflow;
  shields.io answered "repo or workflow not found" because the badge
  named a domain-and-path instead of `owner/repo`.
- Show the README logo on GitHub's dark theme, and restyle the logo
  and badge row.

## [0.0.81] - 2026-11-08

- Install the image build's Poetry from a hash-pinned tree
  (`requirements/poetry.txt`), as OpenSSF Scorecard's
  Pinned-Dependencies check requires.
- Fuzz the upload and rules parsers with Atheris (`fuzz/`, a Fuzz
  workflow: two minutes on every change, thirty weekly), and replay the
  seed corpus through the harness in the test suite.
- Link the private advisory form and the suite security policy from
  `SECURITY.md`.
- Release in lockstep with the suite: a `v*.*.*` tag builds, attests and
  signs the sdist and wheel, pushes
  `ghcr.io/sebastienrousseau/pain001-mockbank:<version>` (amd64 and arm64,
  provenance and SBOM, signed by digest, never overwritten) and writes the
  release page in the suite's shape with the vendored
  `scripts/release_notes.py`.
- Document the public development image and distinguish it from a release.

- Add authenticated SFTP with configurable inbox and outbox paths.
- Build matching ACCP, RJCT and PDNG pain.002 replies using core pain001.
- Apply bounded YAML rejection rules without evaluating Python.
- Offer optional REST history and a locally verified container image.
- Publish amd64 and arm64 development images to GHCR after CI gates pass,
  with explicit maintainer authorization for recurring publication.
- Floor the dev group's `certifi` at 2026.10.19 (PYSEC-2026-4320) and
  `filelock` at 4.2.1 (GHSA-9vhv-jxww-xfm5, GHSA-567q-5qvw-pf92,
  GHSA-v4x8-3wr5-3wq8).
- Require `pain001 >= 0.0.81, < 1`, the suite's lockstep floor;
  `poetry.lock` moves pain001 from 0.0.74 to 0.0.81. Dependabot no
  longer proposes pain001 bumps: the floor moves with each release.
- Check that every restatement of the version (pyproject, `__version__`,
  CHANGELOG, README) and the pain001 floor agree: `make versions`, run
  by `make check` and by a `Version sources agree` workflow.
- Check daily that the published pain001 suite agrees on one version
  (`scripts/check_suite_consistency.py`, the family's script, and a
  `Suite Consistency` workflow).
- Score the supply chain with OpenSSF Scorecard weekly and on pushes to
  main, publishing results for the badge and uploading SARIF to code
  scanning, with every action pinned by commit SHA.
- Check that every pull-request commit carries a `Signed-off-by` trailer
  (DCO workflow, with the certificate text in `DCO.txt`).
- Hold every function to the suite's complexity ceilings (cyclomatic
  10, cognitive 15, Halstead difficulty 30, 60 lines; 500 per file)
  with `make complexity`, against a committed baseline that may only
  shrink. Two existing offenders are recorded: `make_reply` and
  `load_rules`.
- Require Python 3.11 or newer, as the rest of the pain001 suite does;
  CI runs 3.11, 3.12, 3.13 and 3.14, and `make sec` runs pip-audit on
  every one of them.

pain001-mockbank was never tagged at 0.0.1, so, as a member of the
pain001 suite, its first release ships at the family's version, 0.0.81.

<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Packaging Guide for Distribution Maintainers

This document provides downstream packagers with the metadata, build contract,
verification steps and policy guarantees for `pain001-mockbank`.

## License grant

`pain001-mockbank` is dual-licensed under `Apache-2.0 OR MIT`, at the
recipient's option. See [`LICENSE`](../LICENSE),
[`LICENSE-APACHE`](../LICENSE-APACHE) and [`LICENSE-MIT`](../LICENSE-MIT).

## Minimum-toolchain policy

| Dependency | Floor | CI matrix | Policy |
| :--- | :--- | :--- | :--- |
| Python | 3.11 | 3.11 to 3.15 (Linux, macOS) | Raised only by documented maintainer decision in [`docs/POLICIES.md`](POLICIES.md) |
| Poetry / PEP 517 (`poetry-core`) | 2.0 | 2.5.2 | Standard PEP 517 wheel/sdist build supported offline |

## Static binaries (`musl`) and Repology status

* **Static binaries (`musl`)**: Not applicable. `pain001-mockbank` is a pure
  Python package and SFTP daemon entry point with zero compiled C or Rust
  extensions in this repository; multi-architecture container images
  (`linux/amd64`, `linux/arm64`) are published to GHCR from digest-pinned base
  images.
* **Repology tracking**: `pain001-mockbank` is currently distributed via
  GitHub Releases and GHCR (`ghcr.io/sebastienrousseau/pain001-mockbank`) and
  is not yet tracked in two or more Linux distributions on Repology. Reference
  packaging recipes are maintained under [`pkg/`](../pkg/) (`debian`, `rpm`,
  `homebrew`, `nix`).

## Staged Unix installation (`GNUmakefile`)

Downstream build scripts can stage the CLI wrapper, generated roff manpage
(`pain001-mockbank.1`) and shell completions (`bash`, `zsh`, `fish`) using
standard `PREFIX` and `DESTDIR` variables:

```sh
make -f GNUmakefile man completions
make -f GNUmakefile PREFIX=/usr DESTDIR=/tmp/stage install
```

## Offline and reproducible builds

Verify deterministic source-archive generation with `SOURCE_DATE_EPOCH`:

```sh
make reproducible
```

Generate the CycloneDX 1.5 software bill of materials from `poetry.lock`:

```sh
make sbom
```

## Cryptographic verification

Release tags are SSH/GPG-signed (`KEYS.asc`), container images and source
distributions carry keyless Sigstore (`cosign`) signatures, and GitHub Releases
attach SLSA build provenance attestations (`gh attestation verify`). See
[`pkg/VERIFY.md`](../pkg/VERIFY.md) for exact commands.

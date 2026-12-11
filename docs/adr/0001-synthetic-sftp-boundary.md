<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# ADR 0001: Flat Chrooted SFTP Mailboxes and Declarative Rule Evaluation

* **Status**: Accepted
* **Date**: 2026-12-11
* **Deciders**: Sebastien Rousseau

## Context

End-to-end payment integration suites need to test ISO 20022 `pain.001` and
`pain.008` SFTP submission and `pain.002` status acknowledgement handling
without connecting to a commercial bank sandbox, bundling real OpenSSH daemons,
or duplicating XML generation logic already owned by `pain001` core.

Unconstrained SFTP test containers introduce avoidable risk in CI: traversal
outside temporary directories, silent overwrite of prior replies, arbitrary
Python evaluation in mock rule configurations, and divergence between mock
`pain.002` XML and core schemas.

## Decision

1. **Flat chrooted mailbox topology**: `PaymentSFTP` confines every session to
   three distinct flat identifier directories (`inbox`, `outbox`, `archive`)
   under `--root`. Directory creation, symlinks, hardlinks, metadata mutation
   and overwrites are denied (`os.O_CREAT | os.O_EXCL`), and each mailbox is
   capped at 100 files and 8 MiB per upload.
2. **Declarative-only YAML rules**: `load_rules` parses `--rules` using safe
   YAML loading while refusing YAML anchors, aliases and custom tags, bounded
   to 64 KiB and 64 rules, matching only explicit regular-expression predicates
   rather than `eval`.
3. **Core-delegated XML serialization**: `pain001-mockbank` parses incoming
   uploads via `defusedxml` (refusing DTDs and entities) and delegates all
   `pain.002` acknowledgement serialization to `pain001` core so schemas and
   output contracts remain single-sourced.
4. **Explicit pre-authentication trust**: Host private keys and account
   credentials are mandatory explicit inputs (`--host-key`, `--username`,
   `MOCKBANK_PASSWORD`) compared with `hmac.compare_digest`, with SHA-1 SSH
   algorithms disabled.

## Consequences

* **Positive**: Deterministic, hermetic integration testing in-process or in a
  digest-pinned container with zero shell access and bounded memory/disk use.
* **Negative**: Hierarchical remote folder trees and multi-user bank routing
  topologies are intentionally unsupported; callers needing multi-tenant bank
  directory layouts must run one `Bank` instance per tenant.

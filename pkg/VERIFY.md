<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Verifying Release Artifacts

Every `pain001-mockbank` release publishes SLSA build provenance attestations,
keyless Sigstore signatures, a CycloneDX 1.5 SBOM and a signed container image.

## 1. Verify GitHub SLSA build provenance

```sh
gh attestation verify pain001_mockbank-0.0.97-py3-none-any.whl \
  --repo sebastienrousseau/pain001-mockbank
```

## 2. Verify Sigstore blob signatures

```sh
cosign verify-blob \
  --signature pain001_mockbank-0.0.97-py3-none-any.whl.sig \
  --certificate pain001_mockbank-0.0.97-py3-none-any.whl.pem \
  --certificate-identity-regexp 'https://github.com/sebastienrousseau/pain001-mockbank/' \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  pain001_mockbank-0.0.97-py3-none-any.whl
```

## 3. Verify the signed container image

```sh
cosign verify "$(cat image.txt)" \
  --certificate-identity-regexp 'https://github.com/sebastienrousseau/pain001-mockbank/' \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com
```

## 4. Verify signed git tags

Import [`KEYS.asc`](../KEYS.asc) and verify the annotated release tag:

```sh
git tag -v v0.0.97
```

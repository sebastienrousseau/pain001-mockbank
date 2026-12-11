#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Verify reproducible source builds across two isolated directories.

Builds the project source archive twice under ``SOURCE_DATE_EPOCH`` in
independent temporary directories and asserts identical SHA-256 digests.
"""

from __future__ import annotations

import gzip
import hashlib
import io
import os
import subprocess
import tarfile
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _tracked_files(root: Path) -> list[Path]:
    """Return sorted git-tracked files that exist on disk."""
    out = subprocess.check_output(
        ["git", "-C", str(root), "ls-files"], text=True
    )
    return [
        root / rel
        for rel in sorted(filter(None, out.splitlines()))
        if (root / rel).is_file()
    ]


def _normalize_info(
    rel: str, data: bytes, epoch: int, mode: int
) -> tarfile.TarInfo:
    """Create a deterministic TarInfo header stripped of host metadata."""
    info = tarfile.TarInfo(name=f"pain001-mockbank/{rel}")
    info.size = len(data)
    info.mtime = epoch
    info.uid = 0
    info.gid = 0
    info.uname = ""
    info.gname = ""
    info.mode = 0o755 if (mode & 0o111) else 0o644
    return info


def build_archive(root: Path, destination: Path, epoch: int) -> str:
    """Write a deterministic .tar.gz archive and return its SHA-256."""
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w", format=tarfile.PAX_FORMAT) as tar:
        for path in _tracked_files(root):
            rel = path.relative_to(root).as_posix()
            data = path.read_bytes()
            info = _normalize_info(rel, data, epoch, path.stat().st_mode)
            tar.addfile(info, io.BytesIO(data))
    with destination.open("wb") as raw:
        with gzip.GzipFile(
            filename="", mode="wb", fileobj=raw, mtime=epoch
        ) as gz:
            gz.write(buf.getvalue())
    return hashlib.sha256(destination.read_bytes()).hexdigest()


def main() -> int:
    """Run two independent builds and require identical SHA-256 digests."""
    epoch = int(os.environ.get("SOURCE_DATE_EPOCH", "1700000000"))
    with (
        tempfile.TemporaryDirectory() as d1,
        tempfile.TemporaryDirectory() as d2,
    ):
        sha1 = build_archive(ROOT, Path(d1) / "out.tar.gz", epoch)
        sha2 = build_archive(ROOT, Path(d2) / "out.tar.gz", epoch)
    if sha1 != sha2:
        raise SystemExit(f"Non-reproducible build: {sha1} != {sha2}")
    print(f"OK: reproducible build verified (sha256={sha1})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

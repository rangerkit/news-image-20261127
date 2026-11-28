#!/usr/bin/env python3
"""Deliver the bundled front page as this entry's output image.

The artwork for the make.fun news-image-20261127 competition is
rendered ahead of time by draw.py and committed to this repository
as frontpage.png.  At grading time only this file runs, and its
whole job is delivery: find the PNG that sits beside it, make sure
it really is a PNG and that it respects the competition's size
limit, then place a byte-for-byte copy at entry.png inside the
output directory.

Design notes:

* Standard library only -- no third-party imports, no network.
* The output directory comes from the MAKEFUN_OUTPUT_DIR
  environment variable and falls back to /output.
* The copy is streamed in fixed-size chunks so memory use stays
  flat no matter how large the asset grows, and the finished copy
  is re-measured against the source before success is reported.
* Output is deterministic: the same asset always yields the same
  entry.png, byte for byte.
"""
import os
import sys
from pathlib import Path

ASSET_FILENAME = "frontpage.png"
OUTPUT_FILENAME = "entry.png"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_DIR_ENV_VAR = "MAKEFUN_OUTPUT_DIR"

# Every PNG file opens with this fixed eight-byte signature.
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"

# The competition rejects entry images larger than 1 MiB.
SIZE_LIMIT_BYTES = 1_048_576

# Streaming block size used when copying the asset to the output.
COPY_CHUNK_BYTES = 65_536


def locate_asset() -> Path:
    """Return the path of the PNG bundled next to this script."""
    folder = Path(__file__).resolve().parent
    candidate = folder / ASSET_FILENAME
    if not candidate.is_file():
        raise FileNotFoundError(f"missing bundled asset: {candidate}")
    return candidate


def destination() -> Path:
    """Return where entry.png belongs, creating the folder first."""
    folder = Path(os.environ.get(OUTPUT_DIR_ENV_VAR, DEFAULT_OUTPUT_DIR))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / OUTPUT_FILENAME


def check_asset(source: Path) -> int:
    """Validate the asset's signature and size; return its length."""
    with source.open("rb") as handle:
        header = handle.read(len(PNG_SIGNATURE))
    if header != PNG_SIGNATURE:
        raise ValueError(f"{source.name} does not start with a PNG signature")
    length = source.stat().st_size
    if length > SIZE_LIMIT_BYTES:
        raise ValueError(
            f"{source.name} is {length} bytes, over the "
            f"{SIZE_LIMIT_BYTES} byte limit"
        )
    return length


def stream_copy(source: Path, target: Path) -> int:
    """Copy source to target in chunks; return the bytes moved."""
    moved = 0
    with source.open("rb") as src, target.open("wb") as dst:
        while True:
            block = src.read(COPY_CHUNK_BYTES)
            if not block:
                break
            dst.write(block)
            moved += len(block)
    return moved


def main() -> int:
    source = locate_asset()
    try:
        expected = check_asset(source)
    except ValueError as problem:
        print(problem, file=sys.stderr)
        return 1

    target = destination()
    moved = stream_copy(source, target)

    # Sanity check: the delivered file must match the asset exactly,
    # both in the count we streamed and in what landed on disk.
    on_disk = target.stat().st_size
    if moved != expected or on_disk != expected:
        print(
            f"copy mismatch: asset {expected} bytes, "
            f"streamed {moved}, on disk {on_disk}",
            file=sys.stderr,
        )
        return 1

    print(f"copied {source.name} -> {target} ({expected} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

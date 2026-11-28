#!/usr/bin/env python3
"""Entry program for the make.fun news-image-20261127 competition.

The front page for Friday 27 November 2026 ships in this repository
as frontpage.png. This program checks that asset (PNG signature and
the 1 MiB cap) and copies it, byte for byte, to entry.png in the
output directory named by MAKEFUN_OUTPUT_DIR (default /output).
Python standard library only, no network access, and every run
writes exactly the same bytes.
"""
import os
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576  # the competition's 1 MiB cap on entry.png


def run() -> int:
    here = Path(__file__).resolve().parent
    payload = (here / "frontpage.png").read_bytes()

    if not payload.startswith(PNG_MAGIC):
        print("frontpage.png: not a PNG file", file=sys.stderr)
        return 1
    if len(payload) > MAX_BYTES:
        print(f"frontpage.png: {len(payload)} bytes is over the 1 MiB cap",
              file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    dest.write_bytes(payload)
    print(f"entry.png written: {len(payload)} bytes -> {dest}")
    return 0


if __name__ == "__main__":
    sys.exit(run())

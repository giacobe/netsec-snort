#!/usr/bin/env python3
"""Print a Linux kernel configuration embedded in a bzImage."""

from __future__ import annotations

import gzip
import pathlib
import sys


START = b"IKCFG_ST"
END = b"IKCFG_ED"


def main() -> int:
    if len(sys.argv) != 2:
        print(f"usage: {pathlib.Path(sys.argv[0]).name} BZIMAGE", file=sys.stderr)
        return 2

    image = pathlib.Path(sys.argv[1]).read_bytes()
    start = image.find(START)
    end = image.find(END, start + len(START))
    if start < 0 or end < 0:
        print("embedded kernel configuration not found", file=sys.stderr)
        return 1

    compressed = image[start + len(START) : end]
    sys.stdout.write(gzip.decompress(compressed).decode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

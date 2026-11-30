#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy - make.fun program/v1 entry.

Writes one line (a cat's hotel review of its human) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Pure Python stdlib. No network, no files read.
"""

import os
import sys

LINE = (
    "Five stars: sunbeam suite, warm-lap bed, a chef who begs for my "
    "leftovers \u2014 housekeeping vacuumed around me. Would shed again."
)
MAX_CHARS = 159


def main():
    line = LINE.strip()
    if not line:
        sys.exit("entry line is empty")
    if "\n" in line or "\r" in line:
        sys.exit("entry line must be a single line")
    if len(line) > MAX_CHARS:
        sys.exit("entry line is %d chars, over the %d-char gate" % (len(line), MAX_CHARS))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print("wrote %d chars to %s" % (len(line), path))


if __name__ == "__main__":
    main()

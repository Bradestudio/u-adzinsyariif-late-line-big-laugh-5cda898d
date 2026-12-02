#!/usr/bin/env python3
"""Late Line, Big Laugh - make.fun entry.

Writes one excuse line to entry.txt inside MAKEFUN_OUTPUT_DIR
(fallback /output). Python 3.13 stdlib only, no network, no clock,
fully deterministic: the same bytes on every run.
"""

import os
import sys

LINE = "Sorry I'm late \u2014 I got stuck behind a hearse, and it felt rude to overtake the dead."


def main() -> int:
    # Exact-length gate: the entry is one fixed line of 84 characters.
    if len(LINE) != 84:
        raise SystemExit("line must be exactly 84 characters")
    if not 1 <= len(LINE) <= 140:
        raise SystemExit("line must be 1-140 characters")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("line must be a single line")
    if LINE != LINE.strip():
        raise SystemExit("line must not have leading/trailing whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())

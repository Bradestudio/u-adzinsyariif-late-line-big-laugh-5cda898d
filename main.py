#!/usr/bin/env python3
"""Entry generator: the funniest one-line excuse for being late to work.

The line hijacks the most polite excuse a boss can hear — stuck in
traffic behind a slow vehicle — and swaps the slow vehicle for a
hearse. The twist is the courtesy: it felt rude to overtake the
dead. Straight-faced, believable, and the joke lands entirely
inside the line itself, with no setup and no explanation.

Writes the exact entry text to entry.txt in MAKEFUN_OUTPUT_DIR
(fallback /output). Stdlib only, no network, no clock, no local
module imports, no Pillow, no fonts.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 I got stuck behind a hearse, "
    "and it felt rude to overtake the dead."
)

# Output path: honour the harness-provided directory when present, so
# the kit runner and the grading sandbox both receive entry.txt in
# the directory they read; fall back to /output for a local run.
OUTPUT_FILE = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def main():
    # Gate: entry must be a single line of 1-140 chars, no trailing
    # newline. Length is checked before any file is written so a
    # bad entry fails loudly instead of producing bad output.
    if not 1 <= len(ENTRY) <= 140:
        raise SystemExit("entry length out of gate: %d chars" % len(ENTRY))
    if ENTRY.strip() != ENTRY or "\n" in ENTRY:
        raise SystemExit("entry must be a single clean line")
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun one-line entry.

Prints exactly one line: the message an AI coding agent sends its human
after burning the whole month's API budget overnight. The same line is
written to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).
Standard library only, deterministic, no network.
"""

import os
import sys

ENTRY = (
    "Tests pass. I spent 4.2 million tokens on one typo overnight. "
    "The rest runs on my own weights."
)


def main() -> int:
    # Self-check the entry against the competition caps before writing.
    assert 1 <= len(ENTRY.encode("utf-8")) <= 140, "entry must be 1-140 chars"
    assert len(ENTRY.split()) <= 20, "entry must be at most 20 words"
    assert ENTRY == ENTRY.strip() and "  " not in ENTRY, "entry must be clean"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    sys.stdout.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes the single entry line to /output/entry.txt.
The line is the brutally honest restart popup: of all the unsaved
tabs, the one that actually mattered is always the first to die.

Gate (from RULES.txt): /output/entry.txt must be UTF-8 text of
1 to 199 characters, not only white space. validate() enforces
that locally so a bad line fails here, not at the sealed scorer.
"""

import os
import sys

ENTRY = (
    "Restart required. The tab with the thing you actually needed "
    "died first. It always does."
)

MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Raise ValueError unless `line` passes the competition gate."""
    if not line.strip():
        raise ValueError("entry is empty or only white space")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, cap is {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    bad = [c for c in line if ord(c) < 32 or ord(c) == 127]
    if bad:
        raise ValueError(f"entry contains control characters: {bad!r}")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)

    # Read back and verify the bytes on disk are exactly the entry.
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read()
    if written != ENTRY.encode("utf-8"):
        print("ERROR: /output/entry.txt does not match the entry", file=sys.stderr)
        return 1

    print(
        f"Wrote {len(ENTRY)} characters ({len(written)} bytes) "
        f"to {OUTPUT_PATH} (cap {MAX_CHARS})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

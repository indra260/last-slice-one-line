#!/usr/bin/env python3
"""Last Slice, One Line -- a make.fun entry.

Writes one line, in the voice of the last slice of pizza left in
the box that nobody took, to /output/entry.txt.

The program is deterministic: it writes the same line, byte for
byte, on every run. Python 3 standard library only; no network,
no environment reads, no randomness.
"""

import os

LINE = "He opened the fridge at 2 a.m., looked straight at me, and took the leftover chicken. The chicken."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the winning line to the output path."""
    # The bounty caps the entry at 140 characters; refuse to emit
    # anything outside the gate rather than submit an invalid line.
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"entry is {len(LINE)} chars, outside the 1-140 gate")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()

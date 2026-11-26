#!/usr/bin/env python3
"""The Worst Pizza Topping — entry program.

Writes one funny line pitching a terrible pizza topping to
/output/entry.txt. The line is a fixed, hand-written one-liner chosen
for the judge brief: a real sales pitch, a concrete terrible topping,
and a surprising turn saved for the end.
"""

import os
import sys

# The chosen one-liner (109 characters, single line, no trailing newline).
ENTRY_LINE = (
    "Introducing the laundry-day pizza, topped with one lost sock "
    "\u2014 we don't know whose it is, and neither do you."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    line = ENTRY_LINE

    # Gate sanity: 1-200 characters, single line, not whitespace-only.
    if not 1 <= len(line) <= 200:
        print(f"error: entry is {len(line)} chars, must be 1-200", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not line.strip():
        print("error: entry is whitespace-only", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)  # no trailing newline: the gate counts characters

    # Read back and re-check the gate on the file itself, not just the
    # in-memory string, so a write/encoding slip cannot slip through.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        print("error: file contents differ from the entry line", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= 200 or "\n" in written or not written.strip():
        print("error: written file fails the gate", file=sys.stderr)
        return 1

    print(f"wrote {OUTPUT_PATH} ({len(line)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production — make.fun entry.

Writes one line (140 characters or fewer) to /output/entry.txt and prints it.
The line is the panicked first sentence an engineer blurts out after
mistaking production for a harmless sandbox.
"""

import os
import sys

ENTRY = "I thought 'prod' was short for 'productivity sandbox' — and to be fair, it was extremely productive at deleting things."
MAX_CHARS = 140  # sealed gate: entry.txt must be 1..140 characters


def validate(entry: str) -> None:
    if not (1 <= len(entry) <= MAX_CHARS):
        raise ValueError(f"entry length {len(entry)} outside 1..{MAX_CHARS}")
    if not entry.strip():
        raise ValueError("entry is blank")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""The Apology After the Wrong Fix — make.fun entry §393.

Writes one line to /output/entry.txt: a funny apology from an AI that
confidently fixed the wrong bug. Deterministic: no network, no clock,
no randomness; Python 3 standard library only.
"""

import os

OPENING = "Sorry \u2014 I fixed the bug with total confidence, "
MIDDLE = "then found the bug was in a different service "
CLOSING = "and I'd just rewritten the one that worked."

ENTRY = OPENING + MIDDLE + CLOSING


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

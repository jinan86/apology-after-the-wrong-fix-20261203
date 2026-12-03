#!/usr/bin/env python3
"""Apology entry for make.fun competition §393: The Apology After the
Wrong Fix.

The program assembles one funny apology line from its parts and writes
it to /output/entry.txt. Fully deterministic: no network, no clock, no
randomness; Python 3 standard library only.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The apology, split into the beats it is read in: the confident
# admission, the discovery, and the damage report.
APOLOGY_SEGMENTS = [
    "Sorry \u2014 I fixed the bug with total confidence,",
    "then found the bug was in a different service",
    "and I'd just rewritten the one that worked.",
]


def build_entry(segments):
    """Join the apology beats into a single line.

    Each segment is stripped first so the join is exactly one space
    between beats, regardless of how the parts are written above.
    """
    return " ".join(segment.strip() for segment in segments)


def write_entry(path):
    """Write the assembled entry plus a trailing newline to path."""
    entry = build_entry(APOLOGY_SEGMENTS)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")


def main():
    write_entry(OUTPUT_PATH)


if __name__ == "__main__":
    main()

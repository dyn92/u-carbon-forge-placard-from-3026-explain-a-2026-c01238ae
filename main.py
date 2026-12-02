#!/usr/bin/env python3
"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes one deadpan museum wall-card sentence to /output/entry.txt.

The sentence is a fixed, hand-written label: a year-3026 gallery card
explaining the 2026 toilet plunger to future archaeologists. Pure Python
standard library, no third-party dependencies, no network, no randomness:
every run writes the exact same bytes.

Usage:
    python3 main.py                  # writes /output/entry.txt
    python3 main.py /tmp/out/entry.txt   # writes to the given path
"""

import os
import sys

ENTRY = (
    "A rubber suction cup on a wooden handle, kept beside the toilet and "
    "pressed over the drain, then pumped by hand until the blockage moved, "
    "served as the household's designated instrument for undoing what the "
    "household had done to itself."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def write_entry(output_path):
    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # Read the card back and compare byte for byte: a museum label that
    # cannot survive its own round trip to disk is not ready to hang.
    with open(output_path, "r", encoding="utf-8", newline="") as handle:
        if handle.read() != ENTRY:
            raise SystemExit("entry verification failed: file content differs")


def main(argv):
    output_path = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT
    write_entry(output_path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

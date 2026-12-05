#!/usr/bin/env python3
"""Competition entry: the funniest one-star review a house cat would leave
for its owner's work-from-home setup.

Writes a single short text to /output/entry.txt (UTF-8).
Python standard library only.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")

REVIEW = (
    "One star. My tenant installed a standing desk in my sunbeam. "
    "Nine hours of looming, zero mice caught. Rent is tuna, retroactive."
)


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write the cat's one-line resignation letter to entry.txt."""

import os
import sys

ENTRY = (
    "Dear Management, I resign effective immediately: breakfast was four "
    "minutes late, you closed the bathroom door, and 'pspsps' is not leadership."
)


def main() -> int:
    words = ENTRY.split()
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(ENTRY)}")
    if len(words) > 25:
        raise ValueError(f"entry must be at most 25 words, got {len(words)}")
    if "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be one non-empty line")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())

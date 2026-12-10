#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line (at most 140 characters) in the voice of the Moon,
reviewing Earth after watching it for four billion years, to entry.txt.
The entry must be a single line of at most MAX_CHARS characters, and the
guard in main() enforces that contract before anything is written.
"""

import os

MAX_CHARS = 140

ENTRY = (
    "Four billion years I have pulled your tides; your thanks was "
    "footprints, a flag, and a telescope aimed at my face."
)


def main():
    if "\n" in ENTRY or len(ENTRY) > MAX_CHARS:
        raise ValueError("entry must be a single line of at most 140 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

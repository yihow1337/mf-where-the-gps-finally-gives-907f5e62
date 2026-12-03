#!/usr/bin/env python3
"""Write this entry's one-liner to the competition output directory.

The artifact is one short line spoken by a GPS at the moment it finally gives
up on you. Stdlib only and deterministic: the text lives in entry.txt beside
this script, and every run writes the same bytes to <output>/entry.txt.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")


def load_line():
    """Return the entry text as a single line of UTF-8, no surrounding space."""
    with open(SOURCE, encoding="utf-8") as handle:
        return handle.read().strip()


def main():
    line = load_line()
    # The gate wants 1 to 200 UTF-8 characters that are not only white space.
    if not line or len(line) > 200 or "\n" in line:
        sys.exit("entry.txt must hold one line of 1 to 200 characters")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the artifact is exactly the spoken line.
    with open(target, "wb") as handle:
        handle.write(line.encode("utf-8"))

    print("wrote %s (%d characters)" % (target, len(line)))


if __name__ == "__main__":
    main()

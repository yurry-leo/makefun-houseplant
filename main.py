#!/usr/bin/env python3
"""The Houseplant's Long Memory: write the plant's one-line note.

The note stays polite on the surface and keeps its record underneath:
the plant has dated the neglect in its own leaves.
"""

import os

NOTE = (
    "Please don't apologise — I keep the record myself: one curled leaf "
    "for your holiday, one for the new job, and this newest, opening "
    "dry, for whatever has kept you since."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(NOTE + "\n")


if __name__ == "__main__":
    main()

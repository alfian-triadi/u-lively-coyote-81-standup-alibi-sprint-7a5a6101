#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Writes a single-sentence, funny excuse for missing the morning
standup to /output/entry.txt.
"""

import os

ENTRY = (
    "Sorry I missed standup \u2014 my Roomba escaped, herded the cat into "
    "the pantry, and I spent the whole morning negotiating a hostage "
    "exchange with a vacuum cleaner."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

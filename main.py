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
    # Gate self-check (RULES.txt): UTF-8 text of 1 to 180 characters,
    # one sentence, not only white space.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry length {len(text)} outside 1-180"
    assert "\n" not in text, "entry must be a single line"
    assert text.endswith("."), "entry must be one sentence ending in '.'"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

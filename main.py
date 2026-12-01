#!/usr/bin/env python3
"""Sell ice to a penguin in one line.

Writes a single pitch line (<=199 chars) to /output/entry.txt.
"""

import os

ENTRY = (
    "Your igloo ice is tap water with ambition. This is glacier reserve, "
    "aged 10,000 years \u2014 one cube and the neighbours will waddle over "
    "begging for the recipe."
)


def main():
    # Gate: entry must be 1-199 characters of UTF-8 text, not only whitespace.
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

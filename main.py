#!/usr/bin/env python3
"""Entry program for make.fun bounty u-shino-name-the-final-boss-bba81f6d.

Writes one original final-boss name to /output/entry.txt.
No external dependencies; standard library only.
"""

import os

BOSS_NAME = "The Hollow Choir"

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    text = BOSS_NAME
    # Enforce the bounty gate before writing: 1-60 UTF-8 characters,
    # not only whitespace, exactly the boss name and nothing else.
    assert 1 <= len(text) <= 60, "entry must be 1-60 characters"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

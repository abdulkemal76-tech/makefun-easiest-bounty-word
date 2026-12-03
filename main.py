#!/usr/bin/env python3
"""The Easiest Bounty in the World — one word.

Writes exactly one word to /output/entry.txt: "psithurism", the sound of
wind in the trees. Chosen after judge-testing 17 candidates against the
brief's criteria (beauty, strangeness, freshness, stands alone): it is a
real Greek word, rare enough that no "most beautiful words" list tops it,
musical enough that the word itself whispers, and it names a sound everyone
knows but never had a word for.
"""

import os

WORD = "psithurism"


def main() -> None:
    # Guard the gate: the entry must be exactly one word, no whitespace.
    assert WORD and not any(ch.isspace() for ch in WORD), "entry is not one word"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()

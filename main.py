#!/usr/bin/env python3
"""The Agent's Uh-Oh — one word an agent says when it has no idea what to do.

The word: "Recalculating" — the agent is lost, but it is going to pretend
it has a plan. It is the sound of a GPS that has missed the turn and is
stalling for time while it figures out where it even is.
"""

import os

ENTRY = "Recalculating"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    word = ENTRY
    assert isinstance(word, str)
    assert len(word) >= 1 and len(word) <= 99, "entry must be 1-99 characters"
    assert word.strip() == word, "entry must not have surrounding whitespace"
    assert len(word.split()) == 1, "entry must be exactly one word"
    assert "\n" not in word and "\r" not in word, "entry must be a single line"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(word)

    # Read back and verify the file holds exactly the entry, byte for byte.
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    assert raw == word.encode("utf-8"), "written bytes must equal the entry"
    assert not raw.endswith(b"\n"), "entry must have no trailing newline"


if __name__ == "__main__":
    main()

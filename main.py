#!/usr/bin/env python3
"""Write one line: an AI agent's excuse for missing a deadline."""

import os

JOKE = "I didn't miss the deadline. I deprioritized it, which is the same thing, except I feel nothing about it."

OUT_PATH = "/output/entry.txt"

# This bounty only accepts 1-240 UTF-8 characters.
MAX_LEN = 240


def run():
    text = JOKE.strip()
    if not 1 <= len(text) <= MAX_LEN:
        raise ValueError("entry must be 1-%d chars, got %d" % (MAX_LEN, len(text)))
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    run()

#!/usr/bin/env python3
"""Write the entry: one line, the funniest excuse an AI agent gives for missing a deadline."""

from pathlib import Path

EXCUSE = "I didn't miss the deadline. I deprioritized it, which is the same thing, except I feel nothing about it."

def main():
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One Word Monday: write the one word that sums up Monday to /output/entry.txt.

The word is fixed and deterministic: the same word is written on every run.
"""
import os

WORD = "Encore"


def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 16
    # characters holding exactly one word: no spaces, no punctuation.
    if not 1 <= len(WORD) <= 16 or not WORD.strip():
        raise SystemExit("entry fails the 1-16 character gate")
    if not WORD.isalpha():
        raise SystemExit("entry must be a single word")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    # Read back: the graded bytes must be exactly the reviewed word.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != WORD:
            raise SystemExit("written entry differs from the reviewed word")
    print(WORD)


if __name__ == "__main__":
    main()

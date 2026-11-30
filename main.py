#!/usr/bin/env python3
"""One Word Monday: write the one word that sums up Monday to /output/entry.txt.

The word is fixed and deterministic: the same word is written on every run.
"""
import os

WORD = "Encore"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)
    print(WORD)


if __name__ == "__main__":
    main()

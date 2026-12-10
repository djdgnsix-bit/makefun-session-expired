#!/usr/bin/env python3
"""make.fun bounty entry: "Your Session Has Expired" (one-line version).

Prints exactly one humorous line (138 characters, under the 199-character
limit) about "session expired" and writes the same line to
/output/entry.txt, where the sealed scorer reads it.
Run with:  python3 main.py
"""

import os

LINE = (
    "Your session expired. Your 47 open tabs have been reincarnated "
    "as a blank page. Please log in again to continue exactly where "
    "you gave up."
)

# The scorer reads /output/entry.txt; ENTRY_OUTPUT only exists so the
# program can be tested locally without a writable /output.
OUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")

if __name__ == "__main__":
    print(LINE)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

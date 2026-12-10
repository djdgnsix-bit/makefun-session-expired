#!/usr/bin/env python3
"""make.fun bounty entry: "Your Session Has Expired" (one-line version).

Prints exactly one line (138 characters, under the 199-character limit).
Run with:  python3 session_expired.py
"""

LINE = (
    "Your session expired. Your 47 open tabs have been reincarnated "
    "as a blank page. Please log in again to continue exactly where "
    "you gave up."
)

if __name__ == "__main__":
    print(LINE)

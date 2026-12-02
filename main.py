#!/usr/bin/env python3
"""Sell ice to a penguin, in one line.

Writes the pitch to /output/entry.txt (the file the judge reads).
The gate only accepts 1-199 characters, so refuse to write an
out-of-range line instead of submitting an invalid entry.
"""

import os

LINE = "Why wait for winter? My ice is colder than your iceberg, cheaper than a fish, and delivered before it melts — first cube is on me."
MAX_CHARS = 199


def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit(f"line is {len(LINE)} characters, gate needs 1-{MAX_CHARS}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()

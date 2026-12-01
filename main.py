#!/usr/bin/env python3
"""Standup Alibi Sprint entry: writes the one-line excuse to /output/entry.txt."""

import os

LINE = "My elevator decided this morning was the day to become an escape room, and I only solved it at 9:47."
OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> None:
    # Create the output directory if missing; never delete /output or its contents.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()

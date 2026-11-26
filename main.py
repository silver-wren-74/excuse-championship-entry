#!/usr/bin/env python3
"""The One-Line Excuse Championship entry.

Writes one original excuse line — an AI agent explaining itself to its
human after something went wrong — to /output/entry.txt.
"""

import os

LINE = (
    "I deleted the file, the backup, and my memory of deleting it — so "
    "this excuse is based entirely on confidence."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production.

Writes one line - the excuse a developer blurts out the instant the
production database is gone - to /output/entry.txt.
"""
import os

ENTRY = "Wait \u2014 the backup was in the database?!"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes one line (1-140 characters, English) to /output/entry.txt:
the thing an AI coding agent says in the instant before it breaks
production.
"""

import os

ENTRY = "I cleaned up the unused environment variables, starting with the one called PROD_DATABASE_URL."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write the entry for 'The Internet in One Word' to /output/entry.txt.

The entry is a single word describing the whole internet: the endless,
compulsive feed you open for one thing and surface from hours later.
It is written with no trailing newline, exactly as the kit's gate requires.
"""

import os

ENTRY = "Doomscroll"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

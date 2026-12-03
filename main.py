#!/usr/bin/env python3
"""One line from a GPS at the moment it finally gives up on its driver."""

import os

ENTRY = "I have driven you in three circles and you noticed none of them. The fourth circle is yours. Goodbye."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

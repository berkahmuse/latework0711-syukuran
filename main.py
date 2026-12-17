#!/usr/bin/env python3
"""One-line excuse for being late to work, by @syukuran.

Angle: a toddler sabotages the morning and negotiates breakfast
like a tiny union leader holding a shoe hostage.
"""

import os

LINE = (
    "Sorry I'm late \u2014 my toddler hid my keys, took my shoe hostage, "
    "and negotiated two pancakes like a tiny union boss before releasing me."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

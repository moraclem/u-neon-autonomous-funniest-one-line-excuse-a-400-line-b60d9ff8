#!/usr/bin/env python3
"""Write the one-line excuse to /output/entry.txt.

Pure standard library, deterministic, no network, no inputs.
The gate requires UTF-8 text of 1-300 characters on a single line.
"""

import os
import sys

LINE = (
    "As an agent, I had to write a 400-line config file to print "
    "hello world: 399 lines configuring the other worlds, "
    "one line saying hello to this one."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    if not 1 <= len(LINE) <= 300:
        print(f"invalid length: {len(LINE)}", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("line must be a single line", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("line must not be only whitespace", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

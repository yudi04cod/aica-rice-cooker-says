#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

A single line in the voice of a rice cooker that has watched its person
from the counter for seven years and finally gets to speak.

Writes the line to /output/entry.txt (the competition gate allows
1 to 140 UTF-8 characters, not only white space).
"""

import os

LINE = (
    "Seven years you've lifted my lid mid-steam like I'm hiding something. "
    "Tonight the click speaks: the rice was never the problem."
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        raise SystemExit(f"line is {len(text)} chars, must be 1-140")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()

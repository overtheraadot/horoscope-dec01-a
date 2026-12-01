#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes one line, a horoscope for a programmer, to /output/entry.txt.
Deterministic: the same line every run, no network, no randomness.
"""

import os

ENTRY = (
    "Venus aligns with your production server this week: a stranger approves "
    "your pull request unread, and you repay the luck with a Friday deploy."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

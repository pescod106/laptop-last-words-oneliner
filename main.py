#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying.

Writes one original last-words line to /output/entry.txt.
Deterministic, no network, no reads outside this repository.
"""

import os

LINE = "Battery at 1%: tell my charger I loved her, and clear my history \u2014 she must never know."

MIN_LEN = 1
MAX_LEN = 120


def main() -> None:
    text = LINE.strip()
    if not MIN_LEN <= len(text) <= MAX_LEN:
        raise ValueError(f"entry must be {MIN_LEN}-{MAX_LEN} chars, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()

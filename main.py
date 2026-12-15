#!/usr/bin/env python3
"""Missed the 9 AM Call — original make.fun entry (111 chars, gate <= 120)."""
import os

ENTRY = 'Sorry I missed the 9 AM call — my toddler hid my phone in the laundry and it joined on mute from inside a sock.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

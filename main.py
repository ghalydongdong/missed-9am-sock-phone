#!/usr/bin/env python3
"""Missed 9 AM call excuse."""
from pathlib import Path

EXCUSE = (
    "Sorry I missed the 9 AM call — my toddler hid my phone in the "
    "laundry and it joined on mute from inside a sock."
)


# Believable morning chaos, no alarm-clock cliche.
def emit() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    emit()

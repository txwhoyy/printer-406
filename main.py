#!/usr/bin/env python3
"""One-line excuse from a jamming printer, written to /output/entry.txt."""

import os

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "I jammed on page 7 at 06:41 because tray 2 still holds your March "
    "receipt, and duplex is where my grudge lives."
)


def validate(line: str) -> str:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()

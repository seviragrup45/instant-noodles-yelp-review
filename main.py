#!/usr/bin/env python3
"""Write a one-line Yelp-style review from an instant noodle packet."""

import os
import sys

ENTRY = (
    "Two stars, would not be boiled again: third packet this week, 2 a.m., "
    "unwashed mug, assignment due at nine - I'm not a meal, I'm your "
    "life choices with a seasoning sachet."
)


def validate(text: str) -> None:
    if text != text.strip() or not text:
        raise ValueError("entry must be non-empty without surrounding whitespace")
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # gate requires UTF-8


def main() -> int:
    validate(ENTRY)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""The Honest Excuse: write one honest excuse line to entry.txt."""

import os

ENTRY = (
    "Sorry it's late \u2014 I kept it at the top of my to-do list all week, "
    "felt guilty every time I looked at it, then did everything underneath "
    "it first, including reorganizing the list twice."
)


def validate(text: str) -> None:
    """Enforce the competition gate: one non-blank line, 1-280 characters."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} characters; gate is 1-280")


def main() -> None:
    validate(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

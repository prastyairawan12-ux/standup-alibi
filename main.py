#!/usr/bin/env python3
"""Standup Alibi Sprint — make.fun bounty entry.

Writes the chosen submission line to /output/entry.txt, then reads the
file back to verify it matches the line exactly.
"""

import os

# The exact submission line. Do not change a single character.
LINE = "My alarm and I had a disagreement. It rang, I appealed, and the snooze button ruled in my favour."

# Bounty gate: the line must be between 1 and 180 characters long.
MIN_LENGTH = 1
MAX_LENGTH = 180

# Output destination.
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate_line(line: str) -> None:
    """Raise a clear error if the line breaks the 1-180 character gate."""
    length = len(line)
    if not line:
        raise ValueError("submission line is empty; the gate requires 1-180 characters")
    if length < MIN_LENGTH or length > MAX_LENGTH:
        raise ValueError(
            f"submission line is {length} characters, outside the "
            f"{MIN_LENGTH}-{MAX_LENGTH} character gate"
        )


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    """Write the line to the output path using explicit UTF-8 encoding."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


def verify_entry(line: str, path: str = OUTPUT_PATH) -> None:
    """Read the file back and raise a clear error unless it matches exactly."""
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise ValueError(
            f"verify-after-write failed: {path} does not match the submission line "
            f"(file has {len(written)} chars, expected {len(line)} chars)"
        )


def main() -> None:
    """Validate the submission line, write it to /output/entry.txt, and verify it."""
    validate_line(LINE)
    write_entry(LINE)
    verify_entry(LINE)
    print(f"Wrote {len(LINE)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

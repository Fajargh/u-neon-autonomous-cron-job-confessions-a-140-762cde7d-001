#!/usr/bin/env python3
"""Cron Job Confessions: one excuse, at most 140 characters."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# The excuse: five asterisks look less like a schedule and more like
# enthusiastic encouragement. That is the whole confession.
LINE = (
    "Sorry — I set it to monthly, but in cron that's five asterisks, "
    "and honestly that felt like encouragement."
)

MAX_CHARS = 140


def output_path() -> str:
    """Return where the entry text belongs for this run."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(output_dir, "entry.txt")


def validate(line: str) -> str:
    """Check the gate locally so a bad edit fails before submission."""
    cleaned = line.strip()
    if not 1 <= len(cleaned) <= MAX_CHARS:
        raise ValueError(f"line is {len(cleaned)} chars, cap is {MAX_CHARS}")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be exactly one line")
    return cleaned


def main() -> None:
    line = validate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()

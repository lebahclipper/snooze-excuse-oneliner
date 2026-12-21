#!/usr/bin/env python3
"""Write a one-line snooze excuse to the make.fun output directory."""

import os
from pathlib import Path

ENTRY = (
    "Let's make a deal: five more minutes of sleep, and I'll pretend "
    "I didn't hear you the first time so we both keep our dignity."
)


def validate(text: str) -> str:
    """Return the entry unchanged, or raise if it breaks the gate rules."""
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) > 200:
        raise ValueError(f"entry must be at most 200 characters, got {len(text)}")
    if len(text.splitlines()) != 1:
        raise ValueError("entry must be a single line")
    return text


def output_path() -> Path:
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    directory.mkdir(parents=True, exist_ok=True)
    return directory / "entry.txt"


def main() -> None:
    output_path().write_text(validate(ENTRY) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

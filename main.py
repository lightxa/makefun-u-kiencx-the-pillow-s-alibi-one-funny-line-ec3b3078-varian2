#!/usr/bin/env python3
"""Write the pillow accomplice's one line alibi to entry.txt."""

from pathlib import Path

ENTRY = (
    "I flipped to my cool side at 6:40 and held his alarm hostage under "
    "my corner. He negotiates nightly in drool, so punctuality was never "
    "part of our deal."
)


def validate(text: str) -> None:
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1 to 160 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be blank or padded")


def main() -> None:
    validate(ENTRY)
    primary = Path("/output/entry.txt")
    fallback = Path(__file__).resolve().parent / "entry.txt"
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        fallback.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

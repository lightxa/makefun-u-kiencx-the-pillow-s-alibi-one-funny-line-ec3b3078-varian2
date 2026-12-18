"""Pillow alibi entry, assembled from two beats."""

from pathlib import Path

BEATS = (
    "I flipped to my cool side at 6:40 and held his alarm hostage under my corner.",
    "He negotiates nightly in drool, so punctuality was never part of our deal.",
)


def render(beats=BEATS):
    return " ".join(beats) + "\n"


def destination():
    return Path("/output/entry.txt")


def main():
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()

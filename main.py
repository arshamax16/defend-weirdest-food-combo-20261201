#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes the winning one-line defense to /output/entry.txt.
Gate: UTF-8 text of 1 to 199 characters, not only white space.
The line is written with no trailing newline so the file holds exactly
the 159 characters of the defense.
"""

import os

LINE = (
    "A spoonful of soy sauce on vanilla ice cream is salted caramel "
    "with a passport: the umami makes the sweet taste sweeter, and "
    "suddenly dessert has a plot twist."
)


def main() -> None:
    text = LINE.strip()
    # One line only: no newline inside, and the gate counts characters.
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(text) <= 199 or not text.strip():
        raise SystemExit("entry fails the 1-199 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()

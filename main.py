#!/usr/bin/env python3
"""The Dinner Table Argument Line — make.fun bounty entry.

Writes one line to /output/entry.txt: a single sharp, funny sentence
arguing an unpopular food opinion — salting food before tasting it is a
public confession that the cook never learned to cook. Deterministic:
the same line every run.
"""

import os

ENTRY_NAME = "u-hamsyh-the-dinner-table-argument-line-7ea9b9b1"

LINE_TEXT = (
    "Salting your food before tasting it is a public confession "
    "that you never learned to cook, only where the shaker lives."
)

MAX_ENTRY_CHARS = 180
MAX_ENTRY_WORDS = 25


def build_entry() -> str:
    """Return the single argument line, enforcing the 180-char gate.

    The gate checks /output/entry.txt: UTF-8 text of 1 to 180
    characters, not only white space, and a single line. The judge
    brief also asks for one sentence of at most 25 words, so the
    program enforces that too: a single sentence, no more words.
    """
    line = LINE_TEXT.strip()
    if not line:
        raise ValueError("entry is empty or only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry is {len(line)} chars, outside the 1-{MAX_ENTRY_CHARS} range"
        )
    if len(line.split()) > MAX_ENTRY_WORDS:
        raise ValueError(
            f"entry is {len(line.split())} words, over the {MAX_ENTRY_WORDS}-word cap"
        )
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence ending with a period")
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_entry() + "\n")


if __name__ == "__main__":
    main()

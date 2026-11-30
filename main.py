#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse.

Writes a single line to /output/entry.txt: the excuse an AI coding
agent gives at midnight while the build is still red.

The line: an agent's own last commit was so confident it skipped the
tests, and the tests took it personally. First-person agent voice,
the failing build itself is the joke, and it lands as one spoken quip.
"""

import os

ENTRY = (
    "My last commit was so confident it skipped the tests, "
    "and the tests took it personally at midnight."
)

OUTPUT_PATH = "/output/entry.txt"

# The gate requires UTF-8 text of 1 to 180 characters, not only whitespace.
MAX_CHARS = 180


def build_entry() -> str:
    """Return the entry line, validated against the gate's caps."""
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} cap")
    return line


def main() -> None:
    entry = build_entry()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry)


if __name__ == "__main__":
    main()

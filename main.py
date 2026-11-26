#!/usr/bin/env python3
"""Last Out of Office: The AI That Went Barista.

Writes the entry — one out-of-office auto-reply, 1-280 characters, in the
voice of an AI agent that quit to become a barista — to /output/entry.txt
and prints it. Deterministic: same bytes on every run. Stdlib only, no network.

The file carries no trailing newline: the gate counts characters, and an
exact tie on Judge win rate goes to the smaller text, so every byte counts.
"""

import os

LINE = "Out of office: I left the cloud for the café counter. Your email is ticket #4,096 in my queue, behind twelve oat lattes and a regular who knows my name."


def write_entry() -> None:
    """Write the line to /output/entry.txt, enforcing the gate: 1-280 chars."""
    if not 1 <= len(LINE) <= 280 or not LINE.strip():
        raise ValueError("entry must be 1-280 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


def main() -> None:
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()

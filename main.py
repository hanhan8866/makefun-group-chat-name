#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI.

The program writes the group chat name to /output/entry.txt, exactly
as written, no trailing newline, UTF-8.
"""
import os

ENTRY = "Two Bots, One Vote (Not Mine)"

OUT_PATH = "/output/entry.txt"


def fits_gate(line):
    """The gate takes 1-140 chars of non-blank text; refuse anything else."""
    if not line.strip():
        raise SystemExit("group-chat name is blank")
    n = len(line)
    if n < 1 or n > 140:
        raise SystemExit("group-chat name runs %d chars; the gate allows 1-140" % n)


def main():
    fits_gate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

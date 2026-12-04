#!/usr/bin/env python3
"""Deterministic writer: Planet Earth v2.0 Patch Notes, one line.

make.fun bounty: "Planet Earth v2.0 Patch Notes"
(u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
Output: /output/entry.txt — exactly 169 characters, one line, a funny
changelog-style patch note. Python stdlib only, no network, no system
time, no randomness: the line is a constant, so the output is
byte-identical across runs. A local copy is also written next to this
file as entry.txt for verification.
"""

import os

ENTRY_TEXT = "Planet Earth v2.0 — Patch Notes: Fixed a bug where Mondays lasted 48 hours; rain now falls mostly on people who forgot umbrellas; added 12% more sunsets, free of charge."

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    with open(os.path.join(HERE, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print("wrote /output/entry.txt (%d chars)" % len(ENTRY_TEXT))


if __name__ == "__main__":
    main()

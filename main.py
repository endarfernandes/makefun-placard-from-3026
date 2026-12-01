#!/usr/bin/env python3
"""Placard from 3026 — make.fun entry (program/v1).

Writes one fixed museum wall-card sentence to /output/entry.txt.
Deterministic by construction: a single literal, no randomness, no
clock, no network, no environment dependence.
"""

import os

# The entry sentence: 207 characters, one sentence, ending in a single
# period. Revised per ENGINE 16 critic (§7): the filler item "rubber
# bands" is replaced by "a charger for a phone no one owned", and the
# closing clause is a flat curatorial verdict — future scholars mistaking
# the mundane for the ritual — keeping the joke inside the museum frame.
ENTRY = (
    "Junk drawer, household, early 21st century: dead batteries, a key to "
    "no known lock, a charger for a phone no one owned, and a single "
    "chopstick, presumed by later scholars to have been of ritual "
    "significance."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

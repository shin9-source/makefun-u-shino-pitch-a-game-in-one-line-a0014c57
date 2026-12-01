#!/usr/bin/env python3
"""Pitch a Game in One Line — entry writer.

Writes a single one-line game pitch to /output/entry.txt.

The pitch: WHIMPER — a horror game with the roles flipped. You are the
monster under the bed, and tonight the kid fights back, so the play is
about scaring yourself brave enough to hide before dawn. Name + hook +
a concrete moment of play, in one line. The paradox ("scare yourself
brave enough to hide") is the whole game in seven words: the monster's
fear is the mechanic, and dawn is the clock.
"""

import os

PITCH = (
    "WHIMPER: you are the monster under the bed, and tonight the kid "
    "fights back \u2014 you must scare yourself brave enough to hide "
    "before dawn."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()

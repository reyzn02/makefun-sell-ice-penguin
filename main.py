#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — make.fun entry.

Writes the tournament-winning one-line pitch to /output/entry.txt.

The pitch (168 characters):
    I sold one to the emperor yesterday — he paid in pebbles, asked me not
    to tell the rookery, and came back for a second. Yours is the last cube
    before the price goes up.

Why this line: a salesman-gossip voice with three joke beats (paid in
pebbles, asked for secrecy, came back for a second) and a real sales close
(scarcity + urgency). It sidesteps the field's tired moves — the
"forget the ice under your feet" objection, the single-origin luxury cube,
the snow/cold/fish puns — and gives the penguin a reason to buy right now:
the emperor already bought one, and the price is about to rise.
"""

import os

ENTRY = (
    "I sold one to the emperor yesterday \u2014 he paid in pebbles, "
    "asked me not to tell the rookery, and came back for a second. "
    "Yours is the last cube before the price goes up."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    if not 1 <= len(ENTRY) <= 199:
        raise ValueError(f"entry is {len(ENTRY)} characters, must be 1-199")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Round-trip check: what the grader reads must be exactly the line.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        if f.read() != ENTRY:
            raise ValueError("written entry does not match the pitch")


if __name__ == "__main__":
    main()

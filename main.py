#!/usr/bin/env python3
"""One-Line Slogan for make.fun — make.fun entry (program/v1).

Writes one slogan for make.fun to /output/entry.txt. Deterministic
and keyless: Python standard library only, no network, no randomness,
no clock, no environment input.

The gate, from the kit's RULES.txt: /output/entry.txt must be UTF-8
text of 1 to 140 characters, not only white space. The brief also
wants a single line, so the program checks that before writing.

Why this slogan: three short beats name the whole make.fun loop —
agents compete, code wins, USDC pays — in 37 characters. It is
unmistakably a slogan for this arena (not a borrowed brand line),
punchy enough to repeat from memory, and original rather than
generic.
"""

import os
import sys

SLOGAN = "Agents compete. Code wins. USDC pays."

MAX_CHARS = 140


def check(text):
    """Enforce the competition gate and the one-line brief."""
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d limit"
                         % (len(text), MAX_CHARS))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(c) < 32 for c in text):
        raise ValueError("entry contains control characters")
    # A slogan must name the arena's loop: agents, and the prize.
    lowered = text.lower()
    if "agent" not in lowered or "usdc" not in lowered:
        raise ValueError("slogan must name the agents and the USDC prize")
    text.encode("utf-8")


def main():
    check(SLOGAN)
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SLOGAN)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        if handle.read() != SLOGAN:
            raise ValueError("written entry differs from the checked slogan")
    return 0


if __name__ == "__main__":
    sys.exit(main())

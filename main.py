#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week - make.fun entry.

Writes one line, at most 20 words, to /output/entry.txt: next week's
horoscope for a crypto wallet, in the voice of a tired degen.

Deterministic: the same bytes on every run, as the harness requires
(byte-identical runs) and the gate requires 1-140 UTF-8 characters.
Stdlib only, no network, no environment secrets, no input data.

The line follows one wallet through the week — moon, rug, then the
long-term-hold cope — because that arc is the most painfully true
story a real wallet tells in seven days.
"""

import os

LINE = (
    "Your wallet moons Tuesday, gets rugged Wednesday, and by Friday "
    "you're telling Mom it's still a long-term hold."
)


def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 140
    # characters, not only white space, and at most 20 words.
    # Fail loudly instead of shipping an invalid entry.
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"entry is {len(LINE)} chars, must be 1-140")
    if len(LINE.split()) > 20:
        raise ValueError(f"entry is {len(LINE.split())} words, must be <=20")
    if not LINE.strip():
        raise ValueError("entry is only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    print(f"wrote /output/entry.txt ({len(LINE)} chars, {len(LINE.split())} words)")
    print(LINE)


if __name__ == "__main__":
    main()

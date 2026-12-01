#!/usr/bin/env python3
"""The Useless Invention Pitch Tank entry.

Writes one line (<= 200 chars) selling the SockSorter 9000 to
/output/entry.txt. Python standard library only; fully deterministic.
"""

import os

PITCH = (
    "Investors, the SockSorter 9000 pairs your socks perfectly, "
    "then eats one of each pair for quality control. It has never made "
    "a matching pair \u2014 and frankly, neither have you."
)


def main() -> None:
    assert "\n" not in PITCH, "pitch must be a single line"
    assert 1 <= len(PITCH) <= 200, f"pitch is {len(PITCH)} chars, must be 1-200"
    assert PITCH.strip(), "pitch must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write the Solana One-Liner Open entry to /output/entry.txt.

The entry is a single line of copy pitching Solana to a first-time
reader: money that moves like a text message — anywhere on Earth in
under a second, for less than a penny.
"""

import os

ENTRY = (
    "Solana moves money like a text: it lands anywhere on Earth in under "
    "a second, for less than a penny — before your bank app even opens."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# The competition gate: UTF-8 text of 1 to 200 characters, not only
# white space, on a single line.
GATE_MIN = 1
GATE_MAX = 200


def check_gate(text: str) -> None:
    """Refuse to write an entry the sealed gate would mark invalid."""
    if not (GATE_MIN <= len(text) <= GATE_MAX):
        raise ValueError(f"entry is {len(text)} characters, gate is 1-200")
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    check_gate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    with open(path, "rb") as fh:
        written = fh.read()
    if written != ENTRY.encode("utf-8"):
        raise ValueError("written bytes differ from the entry text")


if __name__ == "__main__":
    main()

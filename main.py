#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — Make.fun bounty entry.

One line, the sentence mom repeats at every dinner: put the phone down,
eat, the rice is getting cold — she fried that chicken twice. Writes the
line to /output/entry.txt.

Deterministic: the same text on every run. Gate: 1-200 chars, one line.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200

# The line, in Indonesian — the language mom actually says it in.
# One exact recurring moment (dinner table, phone in hand, rice going
# cold) plus one detail only this mom could say (she fried the chicken
# twice). Authenticity + specificity, per the judge's brief.
LINE = (
    "Taruh HP-nya, nak \u2014 makan dulu, nasinya sudah dingin, "
    "ayam gorengnya ibu goreng dua kali."
)


def build_line() -> str:
    """Return the line, enforcing the gate before anything is written."""
    text = LINE
    if not text.strip():
        raise ValueError("line must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"line must be 1-200 characters, got {len(text)}")
    return text


def main() -> None:
    try:
        line = build_line()
    except ValueError as exc:
        print(f"invalid line: {exc}", file=sys.stderr)
        raise SystemExit(1)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()

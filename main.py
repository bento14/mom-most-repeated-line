#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — v2 entry for Make.fun.

Mom's dinner-table sentence, word for word the way she says it: phone
down, eat, the rice is going cold — she fried the chicken twice and he
still hasn't touched it. One line, written to /output/entry.txt.

Deterministic: identical bytes on every run. Gate: 1-200 chars, one line.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200

# The line, in Indonesian — the language mom actually says it in.
# Same dinner-table moment as v1, tightened to one spoken breath:
# "keburu dingin" and "nggak disentuh" replace v1's written-sounding
# phrasing, and the closing punchline (still untouched) is the joke.
LINE = (
    "Taruh HP-nya, makan dulu \u2014 nasinya keburu dingin, "
    "ayamnya ibu goreng dua kali, masih juga nggak disentuh."
)


def validate(text: str) -> str:
    """Gate the line before anything is written: single, non-blank, 1-200 chars."""
    if not text.strip():
        raise ValueError("line must not be blank")
    if "\n" in text or "\r" in text or len(text.splitlines()) != 1:
        raise ValueError("line must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"line must be 1-200 characters, got {len(text)}")
    if not text.endswith("."):
        raise ValueError("line must end with a full stop, like a spoken sentence")
    return text


def main() -> None:
    try:
        line = validate(LINE)
    except ValueError as exc:
        print(f"invalid line: {exc}", file=sys.stderr)
        raise SystemExit(1)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()

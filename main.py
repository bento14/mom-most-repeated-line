#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — Make.fun bounty entry.

One line, the sentence mom repeats at every dinner: put the phone down,
eat, the rice is getting cold — she fried that chicken twice. Writes the
line to /output/entry.txt.

Deterministic: the same text on every run. Gate: 1-200 chars, one line.

Second editing pass: the gate checks are now collected as a list of
(name, passed) pairs and reported together, and the writer takes the
checked text as an explicit parameter instead of reaching for a global.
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


def gate_checks(text: str) -> list[tuple[str, bool]]:
    """Collect every gate check as a (name, passed) pair.

    Keeping the checks in one list means a failure can name all the
    checks that failed at once, instead of stopping at the first one.
    """
    return [
        ("not blank", bool(text.strip())),
        ("single line", "\n" not in text and "\r" not in text),
        ("length 1-200", 1 <= len(text) <= MAX_CHARS),
    ]


def build_line() -> str:
    """Return the line, enforcing the gate before anything is written."""
    text = LINE
    checks = gate_checks(text)
    failed = [name for name, passed in checks if not passed]
    if failed:
        raise ValueError(
            f"line failed gate checks: {', '.join(failed)} "
            f"(length {len(text)}, limit {MAX_CHARS})"
        )
    return text


def write_entry(text: str, path: str = OUTPUT_PATH) -> None:
    """Write the checked text to path, with no trailing newline."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main() -> None:
    try:
        line = build_line()
    except ValueError as exc:
        print(f"invalid line: {exc}", file=sys.stderr)
        raise SystemExit(1)
    write_entry(line)


if __name__ == "__main__":
    main()

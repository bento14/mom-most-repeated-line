# Your Mom's Most Repeated Line

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) [![Python 3](https://img.shields.io/badge/python-3-blue.svg)](main.py) [![Make.fun](https://img.shields.io/badge/Make.fun-bounty-green.svg)](https://make.fun)

Make.fun bounty entry: one line — the sentence your mom has repeated ten
thousand times, word for word the way she says it.

## The line

> Taruh HP-nya, makan dulu — nasinya keburu dingin, ayamnya ibu goreng dua kali, masih juga nggak disentuh.

("Put your phone down, kid — eat first, the rice is already cold, I fried
that chicken twice.")

In Indonesian, the language mom actually says it in. One exact recurring
moment (dinner table, phone in hand, rice going cold) plus one detail only
this mom could say (she fried the chicken twice).

## How it works

`main.py` writes the line (105 characters, one line, UTF-8) to
`/output/entry.txt`. Deterministic — the same text on every run. It
self-checks the gate (1–200 characters, single line, not blank) before
writing.

## Files

- `main.py` — the entrypoint
- `CANDIDATES.md` — the 15 drafted candidates and the 5-pass edit that
  picked the final line
- `LICENSE` — MIT

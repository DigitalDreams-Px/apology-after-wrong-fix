#!/usr/bin/env python3
"""The Apology After the Wrong Fix - make.fun entry.

Writes one apology line to /output/entry.txt. Python stdlib only.
The line is an apology from an AI agent that confidently fixed the
wrong bug: the joke lands on the agent's own misplaced confidence,
proved by a test that passed against the wrong file too.
"""

import os

ENTRY = (
    "I'm sorry \u2014 I fixed the bug, wrote a test to prove it, and the test "
    "passed. The bug was in the other file. So was the test \u2014 and I would "
    "do it all again tomorrow."
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"entry is {len(text)} characters, must be 1-200")
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)
    print(f"({len(text)} characters)")


if __name__ == "__main__":
    main()

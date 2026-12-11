#!/usr/bin/env python3
"""The most honest excuse for being late: being early first.

Entry for make.fun's "The Funniest One-Line Excuse for Being
Late". Writes a single line (at most 120 characters) to
/output/entry.txt. Pure Python 3.13 standard library, no network,
and every run writes byte-identical output.
"""

import os

# The arc is the joke: he did everything right, arrived early,
# closed his eyes for one minute in the car, and the minute won.
# Dry, specific, and painfully human -- no traffic, no alarm clock,
# just a man defeated by his own punctuality. Revised after the
# first local run: "forty minutes" spelled out reads slower and
# sadder than "40 minutes", which is exactly the confession.
EXCUSE = (
    "Sorry I'm late \u2014 I arrived early, closed my eyes in the "
    "car for one minute, and woke up forty minutes later."
)

MAX_CHARS = 120
OUTPUT_PATH = "/output/entry.txt"


def check_gate(text):
    """Refuse to write anything the bounty gate would reject."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-%d characters" % MAX_CHARS)
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    text.encode("utf-8")  # gate requires UTF-8 text
    return text


def main():
    line = check_gate(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()

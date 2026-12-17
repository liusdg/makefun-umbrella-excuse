#!/usr/bin/env python3
"""Entry: The Funniest One-Line Excuse Your Umbrella Gave (make.fun bounty).

Writes one short excuse (under 280 characters) to /output/entry.txt.
The excuse is kept in one constant for a readable deliverable.
"""
import os

EXCUSE = "I didn't vanish; I just refused to be seen associating with that outfit, and the puddles were getting far too familiar with my ribs."

OUTPUT_FILE = "entry.txt"


def compose_excuse():
    """Return the trimmed excuse as one clean line."""
    return EXCUSE.strip()


def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, OUTPUT_FILE), "w", encoding="utf-8") as handle:
        handle.write(compose_excuse())


if __name__ == "__main__":
    main()

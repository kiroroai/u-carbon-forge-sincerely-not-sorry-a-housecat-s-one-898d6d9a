#!/usr/bin/env python3
"""Write the housecat's one-line apology to /output/entry.txt.

v3 (juri simulasi): single-reason setup. The cup picked the worst parking
spot on the cat's warm keyboard, so the cat walked across the things you
love. One sentence, UTF-8, 1-200 characters, no trailing newline — the
judge reads the file as-is.
"""
import os

LINE = "Sorry, but the cup chose the worst parking spot on my warm keyboard, so I walked across the things you love."


def main():
    # Enforce the competition's 1-200 char gate before writing, so an
    # accidental edit to LINE can never ship an invalid entry. v3 keeps a
    # single reason (the cup's parking spot) so the payoff lands in one
    # breath instead of trailing a three-clause setup.
    assert 1 <= len(LINE) <= 200, "gate: entry must be 1-200 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

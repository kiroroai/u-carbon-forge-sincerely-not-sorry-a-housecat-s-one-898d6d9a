#!/usr/bin/env python3
"""Write the housecat's one-line apology to /output/entry.txt.

Output contract: exactly one sentence, UTF-8, 1-200 characters, no trailing
newline — the judge reads the file as-is.
"""
import os

LINE = "Sorry, but the cup was on the edge of the desk, the keyboard was warm, and I was only doing my job, which is walking across the things you love."


def main():
    # Enforce the competition's 1-200 char gate before writing, so an
    # accidental edit to LINE can never ship an invalid entry.
    assert 1 <= len(LINE) <= 200, "gate: entry must be 1-200 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

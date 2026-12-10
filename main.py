#!/usr/bin/env python3
"""Writes one line - the note a neglected houseplant leaves for the person who forgot to water it - to /output/entry.txt."""
import os

LINE = "Please, don't hurry on my account — my soil cracked on Tuesday, and I've learned to sip dust so quietly you won't even notice me fading."

def main():
    # Gate self-check: 1-200 chars, single line, not only whitespace.
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in LINE and LINE.strip(), "entry must be one non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

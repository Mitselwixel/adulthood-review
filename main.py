#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Writes a single one-sentence product review of being an adult to
/output/entry.txt. One line, no trailing newline, so the file holds
exactly the review text.

Gate: one sentence, at most 25 words, 1-160 characters; no trailing
newline so the file is exactly the review and nothing else.
"""

import os

LINE = "Five stars for staying up late with no bedtime, one star because now I pay rent to do it and call it freedom."


def main():
    os.makedirs("/output", exist_ok=True)
    os.chmod("/output", 0o755)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()

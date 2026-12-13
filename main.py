#!/usr/bin/env python3
"""One-line product review of being human (variant 7).

Angle: star arithmetic. The review awards five stars for the good
parts, deducts four for one specific malfunction, and the closing
one-star rating is the sum, so the rating itself is the punchline.
Deterministic, standard library only, no network access.
"""

import os
import sys

REVIEW = (
    "Being human gets five stars for sunsets, soup, and dogs, "
    "minus four because my brain rehearses calls, then panics "
    "when one rings \u2605\u2606\u2606\u2606\u2606"
)

MAX_CHARS = 180
MAX_WORDS = 25
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Raise ValueError if the review breaks any competition gate."""
    if not text or text != text.strip() or "\n" in text:
        raise ValueError("review must be one trimmed line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("character count out of gate: %d" % len(text))
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError("word count over limit: %d" % len(words))
    if any(mark in text for mark in ".!?"):
        raise ValueError("review must stay a single sentence")
    stars = text.rsplit(" ", 1)[-1]
    if len(stars) != 5 or set(stars) - {"\u2605", "\u2606"}:
        raise ValueError("review must close with a five-slot star rating")
    filled = stars.count("\u2605")
    if not 1 <= filled <= 5:
        raise ValueError("rating must be one to five stars")
    return len(text), len(words), filled


def main():
    chars, words, filled = validate(REVIEW)
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")
    print("wrote %s (%d chars, %d words, %d star)"
          % (OUTPUT_PATH, chars, words, filled))
    return 0


if __name__ == "__main__":
    sys.exit(main())

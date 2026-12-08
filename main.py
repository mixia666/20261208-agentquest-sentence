#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea -- one sentence -- to /output/entry.txt.
Standard library only. Deterministic, no network, no randomness.
"""

import os

SENTENCE = (
    "Put a live streak counter on every profile and let a 7-day check-in "
    "streak mint a free 'Week Warrior' badge that can only be earned that "
    "way, turning each daily check-in into visible progress toward a badge "
    "worth showing off."
)


def main() -> None:
    # Self-check against the competition gate: 1 to 240 UTF-8 characters,
    # not only white space.
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 240, "sentence outside the 1-240 character gate"
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")
    print(SENTENCE)


if __name__ == "__main__":
    main()

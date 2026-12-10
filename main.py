#!/usr/bin/env python3
"""The Coffee Machine Decides When I've Earned Coffee.

Writes one single-line joke about robots quietly taking over everyday
life to /output/entry.txt. Standard library only, fully deterministic:
the same joke, byte for byte, on every run.
"""

import os

JOKE = "The coffee machine now decides when I've earned coffee, and today I have not."


def main() -> None:
    # Gate: the entry must be UTF-8 text of 1 to 240 characters, not only
    # whitespace, on a single line. Enforce it here so a bad joke can never
    # ship silently.
    assert 1 <= len(JOKE) <= 240, "joke outside the 1-240 character gate"
    assert JOKE.strip() == JOKE and "\n" not in JOKE, "joke must be one line"
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8",
              newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()

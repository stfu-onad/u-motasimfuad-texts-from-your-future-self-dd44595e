#!/usr/bin/env python3
"""Texts from Your Future Self.

Writes a single text message that the writer's future self sends back
— exactly one line, 1-200 characters — to /output/entry.txt, for the
make.fun bounty u-motasimfuad-texts-from-your-future-self-dd44595e.

The joke: future self warns against saving the good mug for guests,
because ten years on you are still washing it for people you do not
even like. A small, specific regret only a future self could send.
It reads as a text arriving now, no setup outside the message itself.
"""

import os

LINE = (
    "Future me here: stop saving the good mug for guests — in ten "
    "years you're still washing it for people you don't even like."
)


def main():
    # Gate the sealed scorer enforces: 1-200 chars, a single line, not blank.
    line = LINE.strip()
    if not 1 <= len(line) <= 200:
        raise ValueError("line must be 1-200 chars, got %d" % len(line))
    if "\n" in line:
        raise ValueError("line must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()

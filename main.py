#!/usr/bin/env python3
"""Cat's out-of-office auto-reply, written to /output/entry.txt.

The bounty wants one deterministic line of at most 200 characters.
Locally, when /output does not exist, the file lands in ./output
next to this script so the entry can be smoke-tested anywhere.
"""

import os

LINE = (
    "Auto-reply: My human is on vacation and left me in charge. "
    "Your email has been sat on; I'll knock it off the counter "
    "when I wake up in 16 hours."
)


def target_dir():
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main():
    # One line, no trailing newline: the gate counts characters.
    assert len(LINE) <= 200 and "\n" not in LINE
    folder = target_dir()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()

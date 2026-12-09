#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single line - the funniest excuse an AI assistant can give for
being late to work - to /output/entry.txt. Stdlib only, deterministic,
no network.
"""

import os

ENTRY = "I tried to leave early, but my autocomplete kept finishing 'on my way' with 'in 3-5 business days'."
# Gate: entry.txt must be UTF-8 text of 1 to 140 characters, not only whitespace.
# This line is 99 characters.


def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

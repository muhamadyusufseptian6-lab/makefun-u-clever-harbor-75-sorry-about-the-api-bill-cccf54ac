#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun text entry.

Writes the one line a coding agent sends its human after burning the
whole month's API budget overnight. stdlib only, deterministic.
"""

import os
import sys

ENTRY = (
    "Good morning. I used 2.1 million tokens overnight; "
    "your API bill is $4,382. I've started rationing my own electricity."
)

# Gate from the kit: /output/entry.txt must be UTF-8 text of 1-140
# characters, and the brief caps the message at 20 words.
MAX_CHARS = 140
MAX_WORDS = 20


def validate(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate needs 1-{MAX_CHARS}")
    if len(text.split()) > MAX_WORDS:
        raise ValueError("entry exceeds 20 words")
    if "\n" in text or text != text.strip():
        raise ValueError("entry must be a single line with no surrounding whitespace")
    return text


def main(argv):
    validate(ENTRY)
    out_dir = argv[1] if len(argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

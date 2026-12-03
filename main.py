#!/usr/bin/env python3
"""The Easiest Bounty in the World — make.fun entry.

Writes exactly one word to /output/entry.txt.
The word: "komorebi" — sunlight filtering through the leaves of
trees. A word English does not have, for a sight everyone knows:
light made visible, dappled and moving, gone if you blink. It lands
in one breath, needs no explanation to feel, and is not the obvious
word anyone reaches for first.
"""

import os
import sys

WORD = "komorebi"

MIN_LEN = 1
MAX_LEN = 280


def validate(word: str) -> bool:
    """The gate: one word, 1-280 chars, no whitespace, valid UTF-8 text."""
    if not (MIN_LEN <= len(word) <= MAX_LEN):
        return False
    if any(ch.isspace() for ch in word):
        return False
    try:
        word.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    word = WORD.strip()
    if not validate(word):
        print("invalid entry word", file=sys.stderr)
        return 1

    data = word.encode("utf-8")
    tmp = path + ".tmp"
    with open(tmp, "wb") as f:
        f.write(data)
    os.replace(tmp, path)
    # The grader reads /output as a different user, so the file must be
    # world-readable (mode 0644) by the time the program exits.
    os.chmod(path, 0o644)

    with open(path, "rb") as f:
        if f.read() != data:
            print("verify failed", file=sys.stderr)
            return 1
    print(word)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

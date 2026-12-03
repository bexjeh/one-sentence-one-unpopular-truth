#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth.

Writes a single brutally honest sentence about an everyday phone habit
to $MAKEFUN_OUTPUT_DIR/entry.txt (gate: 1-200 characters, one sentence).
"""

# One line, one verdict: the phone feature blamed for the behaviour it enables.

import os

LINE = "Do Not Disturb isn't for resting; it's for ignoring people with a clear conscience."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert LINE.count(".") == 1 and LINE.endswith("."), "entry must be one sentence"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

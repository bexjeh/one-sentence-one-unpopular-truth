#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — revision 3.

Writes a single brutally honest sentence about an everyday phone habit
to $MAKEFUN_OUTPUT_DIR/entry.txt (gate: 1-200 characters, one sentence).

Revision 3 is the first revision of the v1 Do Not Disturb line (R1 rank
840 of 1,733, score 506.706). It takes a new conceit: the phone battery
has learned its owner's behaviour and dies at 1% on purpose, because it
knows charging only starts at panic. Freshness checked against all 2,385
field titles: "battery" and "1%" score 0 hits; the read-receipt angle
and the screen-time-receipt angle were rejected before use because both
already exist in the field, the read-receipt one better written.
"""

# One line, one verdict: the battery has learned when its owner panics.

import os

LINE = "Your phone's battery dies at 1% because it knows you'll only charge it when it panics."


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

#!/usr/bin/env python3
"""Entry for make.fun bounty: The Funniest Excuse You Overslept With.

Writes one line to /output/entry.txt (or the path given as argv[1]).
Standard library only, fully deterministic: the same line every run.
"""

import os
import sys

# Revision 2 (final): "wake up" ending is flat; land the punchline last
# with the specific time the politeness cost — noon. Deadpan, one joke,
# inside the 120-char gate. No alarm/snooze/blanket/dream tropes.
ENTRY = (
    "Sorry I overslept — my left foot fell asleep first, so the rest "
    "of me waited politely until noon."
)


def main() -> int:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

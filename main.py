#!/usr/bin/env python3
"""How Many Tabs Do You Have Open? -- make.fun entry.

Writes one number in digits and nothing else -- my honest count of
browser tabs open at this moment -- to entry.txt inside the output
directory.

The output directory comes from the MAKEFUN_OUTPUT_DIR environment
variable (default /output). A first command-line argument, if given,
overrides it, but the program never requires one: the grader runs it
with no arguments at all.
"""

import os
import sys

TAB_COUNT = "137"


def verify(path):
    """Read the entry back: it must be the count, one line, digits only."""
    with open(path, "r", encoding="utf-8", newline="") as handle:
        text = handle.read()
    if text != TAB_COUNT + "\n":
        print("entry.txt is not exactly the count", file=sys.stderr)
        return False
    return True


def main(argv):
    # The brief wants one number in digits and nothing else; refuse
    # loudly if the count ever stops being exactly that.
    if not TAB_COUNT.isdigit():
        print("entry must be digits only, got %r" % TAB_COUNT,
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if len(argv) > 1:
        out_dir = argv[1]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TAB_COUNT + "\n")
    if not verify(path):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

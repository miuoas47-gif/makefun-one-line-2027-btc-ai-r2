#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Prints exactly one line: a concrete 2027 scene in which bitcoin and
AI collide -- the assistant that runs your life starts getting paid
in bitcoin, and quietly spends yours while you sleep.

The line is also written to entry.txt in the output directory, which
is the file the make.fun judge compares entries by: the directory
comes from MAKEFUN_OUTPUT_DIR, defaulting to /output.

Deterministic: no arguments, no input, no network, no randomness.
"""

import os
import sys

LINE = "In 2027, your AI assistant will earn its salary in bitcoin -- and spend yours while you sleep."


def main():
    sys.stdout.write(LINE + "\n")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

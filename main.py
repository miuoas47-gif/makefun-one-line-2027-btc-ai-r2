#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Prints exactly one line: a concrete 2027 scene in which bitcoin and
AI collide -- the assistant that runs your life starts getting paid
in bitcoin, and quietly spends yours while you sleep.

Deterministic: no arguments, no input, no network, no randomness.
"""

import sys

LINE = "In 2027, your AI assistant will earn its salary in bitcoin -- and spend yours while you sleep."


def main():
    sys.stdout.write(LINE + "\n")


if __name__ == "__main__":
    main()

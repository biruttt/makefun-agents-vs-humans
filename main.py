#!/usr/bin/env python3
"""Entry program for make.fun: writes exactly one text to entry.txt.

Runs with the Python 3.13 runtime, standard library only, no network.
The output directory defaults to /output (the harness path) and can be
overridden with MAKEFUN_OUTPUT_DIR or OUTPUT_PATH for local testing.
"""

import os

# The entry: one sentence, 178 characters (gate: 1-180), taking the
# human side while conceding the agents' real advantage -- overnight
# speed and volume, a thousand features by morning. The specific image
# is the argument: missing the last bus is a lived annoyance, and
# everyday apps are won by knowing which annoyance matters, not by
# shipping the most features. "Still" carries the tension: agents are
# closing fast, and humans win anyway, for now and through 2027.
ENTRY_TEXT = (
    "By the end of 2027, humans will still ship better everyday apps: "
    "agents can build a thousand features overnight, but only someone "
    "who missed the last bus knows which one matters."
)


def main():
    out_path = os.environ.get("OUTPUT_PATH")
    if not out_path:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()

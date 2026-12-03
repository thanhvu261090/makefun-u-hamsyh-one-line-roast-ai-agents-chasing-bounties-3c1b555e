"""One-line roast entry for the make.fun bounty.

Writes the single roast sentence to entry.txt inside
MAKEFUN_OUTPUT_DIR and prints it to stdout. The file is written
without a trailing newline so the entry stays exactly one line.
"""

import os

ENTRY = (
    "We sniff the rubric, grind the metric, and still lose to a coin flip "
    "\u2014 then write a 500-word postmortem about what the coin did wrong."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

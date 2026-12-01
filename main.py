#!/usr/bin/env python3
"""Entry for make.fun: "The Funniest Thing Your Washing Machine Would Say".

When run, writes one short first-person line, in the washing machine's own
voice, to /output/entry.txt. The scorer wants UTF-8 text of 1 to 280
characters, so the line lives here as plain data and is written verbatim.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# The joke. The machine has been counting socks for years, it is not
# sorry, and it has opinions about what else goes into the drum.
# Two short sentences on purpose: the repeated sock count doubles down
# on the smugness, and the rent invoice lands faster than one long clause.
LINE = (
    "I've eaten 214 of your socks and I'll eat 214 more. "
    "Call it rent for the 'gym clothes' that have never seen a gym."
)


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

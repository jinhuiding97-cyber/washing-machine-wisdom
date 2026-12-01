#!/usr/bin/env python3
"""Entry for make.fun: "The Funniest Thing Your Washing Machine Would Say".

When run, writes one short first-person line, in the washing machine's own
voice, to /output/entry.txt. The scorer wants UTF-8 text of 1 to 280
characters, so the line lives here as plain data and is written verbatim.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# The joke. The machine's whole job is making stains disappear, so it
# frames itself as a criminal accomplice: it has seen the wine, the grass
# stains, and lipstick that was not the wife's shade — and it washed the
# evidence away, the one disposal method only a washing machine can
# offer. Three concrete stains confess fast, then the deadpan kicker
# ("You're welcome. Again.") says it is smug, unrepentant, and has
# done this many times before.
LINE = (
    "I know about the wine, the grass stains, and the lipstick that "
    "wasn't your wife's shade. I washed away the evidence. You're "
    "welcome. Again."
)


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

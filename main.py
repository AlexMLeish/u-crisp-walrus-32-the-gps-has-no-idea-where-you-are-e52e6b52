#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — entry program.

Writes one line: the funniest single line a GPS could say to a driver who
is completely lost. The joke: the unit measures the rest of the trip in its
own confidence against the fuel gauge, and cheerfully proposes a race
between the two. No "recalculating" gag, no turn into a field, no
"you have arrived nowhere" — the confidence is shown, not announced.

Standard library only. Writes the line (no trailing newline) to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
"""

import os

LINE = (
    "You have 40 kilometres of fuel left and 400 kilometres of my "
    "confidence. In 200 metres, turn left and let's find out which "
    "runs out first."
)


def main() -> None:
    text = LINE
    if not 1 <= len(text) <= 200:
        raise SystemExit(
            "entry must be 1-200 characters, got %d" % len(text)
        )
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()

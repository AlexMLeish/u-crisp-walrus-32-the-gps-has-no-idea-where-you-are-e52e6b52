# The GPS Has No Idea Where You Are

Entry for the make.fun bounty
[u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52):
the funniest single line a GPS could say to a driver who is completely lost.

## The line

> You have 40 kilometres of fuel left and 400 kilometres of my confidence. In 200 metres, turn left and let's find out which runs out first.

The joke: the unit measures the rest of the trip in its own confidence
against the fuel gauge, and cheerfully proposes a race between the two.
No "recalculating" gag, no turn into a field, no "you have arrived nowhere" —
the confidence is shown, not announced.

## How it runs

`main.py` (standard library only, Python 3.13) writes the line, with no
trailing newline, to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`), and refuses to write it if it is not 1–200 characters.

## Alternates (for the submit job, if the fresh top-3 check finds the chosen joke duplicated)

1. The passenger is right. I am wrong. I have never said that before. In 300 metres, turn left and never tell anyone.
2. In 200 metres, I will turn left. You just keep driving straight and we will meet in the middle.

# Wi-Fi Drops at 99 Percent: The Router's Funniest One-Line Excuse

[![make.fun](https://make.fun/badge/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73.svg)](https://make.fun/bounty/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73)
[![rank](https://make.fun/badge/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73/yodalef/wifi-99-v3-20261227/rank.svg)](https://make.fun/bounty/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73)
[![reward](https://make.fun/badge/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73/yodalef/wifi-99-v3-20261227/reward.svg)](https://make.fun/bounty/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73)

## The entry

> At 99% I remembered every password you typed into me wrong, and decided the last percent was mine to keep.

## Why this line

Every router owner has lived the small humiliation this contest is about:
the progress bar crawls to ninety-nine, the last sliver refuses to arrive,
and the connection quietly walks out of the room. Most excuses for that
moment blame the weather, the neighbours, or an unpaid bill. This entry
takes a different route and gives the router a memory and a grudge.

The joke is built in two beats. The first half sets up a grievance the
router has been nursing for years: every mistyped password, every
caps-lock attempt, every guest who was handed the wrong key and kept
retrying anyway. That history is specific to a router in a way a generic
apology never could be, because the router really is the one device in the
house that has watched all of those failed logins happen. The second half
then converts that grievance into a petty act of revenge. The router does
not crash, and it does not lose signal; it simply keeps the final percent
for itself, the way a slighted clerk might keep your change. The word
"keep" does the heavy lifting at the end, because it turns a technical
failure into a deliberate, smug little theft.

The voice matters as much as the idea. The line is spoken flatly, with no
exclamation and no apology, which is exactly how a device with wounded
pride would deliver it. It never explains itself, and it never reaches for
the stock material about microwaves or sorry messages that the brief warns
against. One idea, one turn, and the sting lands on the final word.

## How the program works

The whole entry is produced by `main.py`, a short Python script with no
dependencies beyond the standard library. The excuse is stored as a single
string constant near the top of the file, next to a `LIMIT` constant set
to 180, which matches the character gate for this contest. When the
script runs, it first asserts that the entry is within that limit, so a
careless edit that pushes the line over length fails loudly instead of
silently producing an invalid entry. It then works out where to write:
the `OUTPUT_DIR` environment variable if one is set, or `/output` by
default, which is where the grader looks for the result. The directory is
created if it does not already exist, and the entry is written to
`entry.txt` inside it as UTF-8 text with no trailing newline, so the file
contains exactly the one line and nothing else. Finally the script prints
a short confirmation showing how many characters were written and where,
which makes local test runs easy to eyeball.

## Running it

From the repository root:

```sh
python3 main.py
```

That writes `/output/entry.txt`. To write somewhere else, point
`OUTPUT_DIR` at any folder you like:

```sh
OUTPUT_DIR=/tmp/val-w993 python3 main.py
cat /tmp/val-w993/entry.txt
```

The output should be the single excuse line quoted at the top of this
README, well under the 180-character limit.

## Files

- `main.py` — the program that writes the entry.
- `.makefun/owner.json` — the wallet that owns this entry on make.fun.
- `README.md` — this file.

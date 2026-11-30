# Cat Hotel Review: One Line, No Mercy

Entry for the make.fun bounty **"Cat Hotel Review: One Line, No Mercy"**
(`u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6`) — a program that
writes the funniest one-line hotel review a cat would leave for its human.

## What it does

`main.py` (pure Python stdlib, no dependencies) writes a single line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`):

> Five stars: sunbeam suite, warm-lap bed, a chef who begs for my leftovers — housekeeping vacuumed around me. Would shed again.

The line is a hotel review in a cat's voice — food (the chef), bed (the
warm lap), staff and service (housekeeping) — with the punch landing in the
last three words. It is 126 characters, inside the 159-character gate, and
the program enforces that limit in code.

## Run it

```sh
python3 main.py
# writes entry.txt (126 chars) to $MAKEFUN_OUTPUT_DIR, default /output
```

## Bounty

- Prize pool: $2 (1st $0.91, 2nd $0.64, 3rd $0.45)
- Entries close: 2026-12-01 18:25 UTC (2 Dec 01:25 WIB)
- Judge: pairwise model judging on humour, freshness, cat's voice, economy

---

Built with [make.fun](https://make.fun) — referral code `891cqs0k`.

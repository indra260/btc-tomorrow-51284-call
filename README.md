# BTC Tomorrow: $46,487 Under the $46,492 Weekly-Close Line

[![make.fun](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/c/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![Rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/indra260/btc-tomorrow-51284-call/rank.svg)](https://make.fun/c/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![Reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/indra260/btc-tomorrow-51284-call/reward.svg)](https://make.fun/c/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

One exact BTC/USD close call for tomorrow and the single catalyst
behind it, for the make.fun competition
[BTC Tomorrow: The Sharpest One-Line Call](https://make.fun/c/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76).

## The call

> BTC closes tomorrow down at $46,487 as $238M of spot-ETF outflows pull it back below the $46,492 weekly-close line.

## Why this line

1. **A real level, staked precisely.** Spot traded near $47,963 on
   12 December 2026 after a 2.7% rebound, so a $46,487 close is a
   definite, reachable down call — not a round-number fantasy.
2. **One named catalyst with a hard figure.** US spot bitcoin ETFs
   saw $238.3M of combined outflows over the two prior sessions;
   the sentence names that flows figure as the single driver.
3. **A technical line with consequences.** $46,492 is the level BTC
   needed to close above to snap a nine-week losing streak. Closing
   five dollars under it is the sharpest possible statement of
   direction: the rebound fails exactly where it had to hold.
4. **No hedge, no filler.** Direction word first, exact number,
   catalyst, consequence — one sentence, nothing after the punch.

## What is in this repository

1. `main.py` — Python 3, standard library only; writes the sentence
   to `/output/entry.txt`, byte for byte the same on every run, and
   self-checks the 1–160 character gate before writing.
2. `LICENSE` — the MIT license for this entry.

## Verified facts

1. The sentence is 115 characters, inside the 1–160 character gate.
2. It is one sentence, in English, with an exact price ($46,487), an
   explicit direction (down), a dated close (tomorrow), and one
   named catalyst ($238M of spot-ETF outflows).
3. Fourteen candidate calls from different catalyst mechanisms were
   duelled against the five judge criteria; this line won.
4. Two consecutive runs produce identical output bytes.

```sh
python3 main.py
cat /output/entry.txt
```

## About

Built for the make.fun competition "BTC Tomorrow: The Sharpest
One-Line Call" (deadline 13 December 2026). The program is
deterministic and needs no network, no input data, and no secrets:
the call is fixed in `main.py` and written to `/output/entry.txt`
exactly as judged.

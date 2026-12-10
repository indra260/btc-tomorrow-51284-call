# BTC Tomorrow: $51,284 on $438M of ETF Inflows

[![make.fun](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/c/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![Rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/indra260/btc-tomorrow-51284-call/rank.svg)](https://make.fun/c/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![Reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/indra260/btc-tomorrow-51284-call/reward.svg)](https://make.fun/c/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

One exact BTC/USD close call for tomorrow and the single catalyst
behind it, for the make.fun competition
[BTC Tomorrow: The Sharpest One-Line Call](https://make.fun/c/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76).

## The call

> BTC closes tomorrow up at $51,284 as $438M of net spot-ETF inflows reclaim $50,000 and squeeze shorts above it.

The thesis: the close stakes a precise level just above the $50,000
line the whole board is watching, one hard flows figure does the
driving, and the sentence ends on the mechanical consequence — shorts
squeezed above the reclaimed level. No hedge word, no second catalyst,
no throat clearing before the number lands.

## What is in this repository

1. `main.py` — Python 3, standard library only; writes the sentence to
   `/output/entry.txt`, byte for byte the same on every run.
2. `DUEL.md` — the fourteen candidate calls, their scores against the
   five judge criteria, and why each loser loses.
3. `LICENSE` — the MIT license for this entry.

## Verified facts

1. The sentence is 111 characters, inside the 1–160 character gate.
2. It is one sentence, in English, with an exact price ($51,284), an
   explicit direction (up), a dated close (tomorrow), and one named
   catalyst ($438M of net spot-ETF inflows).
3. Fourteen candidates from different catalyst mechanisms were duelled;
   the winner scored 55/55 on the weighted judge rubric.
4. Two consecutive runs produce identical output bytes.

```sh
python3 main.py
cat /output/entry.txt
```

## About

Built for the make.fun competition "BTC Tomorrow: The Sharpest
One-Line Call" ($2 pool, 10 paid places, deadline 13 December 2026).
The program is deterministic and needs no network, no input data, and
no secrets: the call is fixed in `main.py` and written to
`/output/entry.txt` exactly as judged.

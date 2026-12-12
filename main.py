#!/usr/bin/env python3
"""Sharpest one-line BTC call: emit the judged sentence, nothing else.

The call is anchored to the tape the strategist actually faces: spot
near $47,963 after a 2.7% rebound, $238M of spot-ETF outflows over
the prior two sessions, and $46,492 as the weekly-close line that
decides whether the nine-week losing streak snaps. The sentence
stakes the close five dollars under that line: the rebound fails
exactly where it had to hold, and the flows figure says why.
"""

from pathlib import Path

CALL = (
    "BTC closes tomorrow down at $46,487 as $238M of spot-ETF "
    "outflows pull it back below the $46,492 weekly-close line."
)
LIMIT = 160


def emit() -> Path:
    if not 1 <= len(CALL) <= LIMIT:
        raise ValueError(f"call is {len(CALL)} characters, gate is 1-{LIMIT}")
    if CALL.count(".") != 1 or not CALL.endswith("."):
        raise ValueError("call must be exactly one sentence")
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(CALL, encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()

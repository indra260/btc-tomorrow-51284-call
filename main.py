"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one exact BTC/USD close call for tomorrow, with the single
catalyst behind it, to /output/entry.txt. The sentence was chosen by
duelling fourteen candidates against the judge brief; see DUEL.md.
"""

import os

ENTRY = (
    "BTC closes tomorrow up at $51,284 as $438M of net spot-ETF "
    "inflows reclaim $50,000 and squeeze shorts above it."
)


def main() -> None:
    # Gate self-check: the sealed scorer accepts 1-160 UTF-8 characters.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.strip() == ENTRY and ENTRY.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

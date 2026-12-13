#!/usr/bin/env python3
"""Write the single-line Bitcoin Friday entry."""

from pathlib import Path

ENTRY = (
    "Bitcoin will be $46,874 on Friday 18 December 2026, because spot ETF "
    "flows flipped to $238.3m of outflows after Wednesday's Fed rate hike."
)
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Guard the one-line contract before touching the output path.
    encoded = ENTRY.encode("utf-8")
    if not 1 <= len(ENTRY) <= 160 or b"\n" in encoded:
        raise ValueError("entry must be one line of 1-160 characters")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

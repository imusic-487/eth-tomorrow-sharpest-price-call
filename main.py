#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3.

Writes one short ETH forecast for tomorrow to output/entry.txt.
Python 3.13 stdlib only, no network, fully deterministic.
"""

import os

ENTRY = (
    "ETH closes tomorrow near $1,450, up from ~$1,355 now. Saturday's plunge "
    "to $1,243 was a liquidation cascade, not orderly distribution: a 26% "
    "intraday range on $58B of turnover, with price closing $112 above the "
    "low, shows forced sellers exhausted and dip buyers absorbing the wick. "
    "Weekend liquidity is thin, so the dominant flow is short-covering, and "
    "shorts have a deadline: Tuesday's Dec 8 post-quantum devnet directly "
    "answers the quantum scare that triggered the crash, so shorts cover "
    "before it lands. Invalidation: a daily close below $1,243."
)


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 600) or not text.strip():
        raise SystemExit("entry fails the 1-600 character gate")
    if "\n" in text:
        raise SystemExit("entry must be a single line of text")
    script_dir = os.path.dirname(os.path.abspath(__file__))
    targets = [os.path.join(script_dir, "output", "entry.txt")]
    if os.path.isdir("/output"):
        targets.append("/output/entry.txt")
    for path in targets:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()

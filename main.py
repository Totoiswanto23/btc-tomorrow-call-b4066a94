#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins — make.fun bounty entry.

Writes the (hardcoded, deterministic) one-call Bitcoin price prediction for
9 December 2026 to /output/entry.txt. Standard library only, no network,
no clock — the sandbox re-runs this program and the output must be identical.
"""

import os

ENTRY = (
    "Bitcoin extends its oversold rebound into tomorrow, reclaiming $48,000 "
    "and pushing toward $49,000 as traders front-run Wednesday's Fed rate "
    "decision. The call is dead on a daily close below $46,800."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

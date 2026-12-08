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
    # Gate: bounty checker rejects entries that are empty, over-long, or not
    # a tight 1-2 sentence call — fail loudly here instead of shipping a
    # bad entry that would only be caught at check time.
    sentences = [s for s in ENTRY.rstrip(".").split(". ") if s.strip()]
    if not 1 <= len(ENTRY) <= 400:
        raise ValueError(f"ENTRY length {len(ENTRY)} outside 1-400 chars")
    if not 1 <= len(sentences) <= 2:
        raise ValueError(f"ENTRY must be 1-2 sentences, got {len(sentences)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

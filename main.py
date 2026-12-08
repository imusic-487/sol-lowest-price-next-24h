#!/usr/bin/env python3
"""Prediction: Solana's lowest price in the next 24 hours.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (falls back to a
relative output/entry.txt only on OSError). The predicted low is a
constant baked into this file: no network access, no environment
secrets and no git history are read at runtime.
"""

import os
from pathlib import Path

ENTRY = "$57.90 \u2014 SOL breaks its 58.59 low into the FOMC decision, no bid above 58 steps in."


def main() -> None:
    try:
        out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    except KeyError:
        out_dir = Path(__file__).resolve().parent / "output"
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "output"
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

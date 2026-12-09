"""Prediction: Solana's lowest price in the next 24 hours.

Writes a single-line prediction to entry.txt in MAKEFUN_OUTPUT_DIR
(or ./output next to this file when the variable is unset).
The thesis: after three defences of the $58.58 low inside a -31%
monthly downtrend, the fourth test is expected to break, triggering
a stop cascade before bids reload — target low $57.42.
"""

import os
from pathlib import Path

LINE = "$57.42 — three straight sessions defended the $58.58 low; in a -31% monthly downtrend the fourth test breaks it, and the stop cascade beneath runs before bids reload."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out = Path(output_dir)
    else:
        out = Path(__file__).resolve().parent / "output"
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Solana lowest-price call for the next 24 hours.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD plus a short reason. No network access; the call is fixed at build
time from the market read on 8 Dec 2026 ~21:15 WIB (SOL $59.85, -1.97% 24h,
24h low $58.98, 24h high $61.37).
"""

import os

ENTRY = "$58.40 \u2014 SOL breaks the $59 handle after a -2% day and sweeps today's $58.98 low into the $58.50 shelf."

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    line = ENTRY.strip()
    if not line or len(line) > 180:
        raise ValueError("entry line must be 1-180 characters")
    # The call itself names exactly one predicted low ($58.40, first token);
    # the other figures are the concrete levels the reason points at.
    # Reject hedges so the line stays one bold, checkable call.
    if any(token in line.lower() for token in ("maybe", "could", " or ")):
        raise ValueError("entry line must not hedge")
    if "\n" in line:
        raise ValueError("entry line must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun bounty entry.

Writes one price call (180 chars) to entry.txt in
MAKEFUN_OUTPUT_DIR (fallback /output). Stdlib only, no network,
deterministic: the same bytes on every run.

The call: $44,812 for the Binance BTC/USDT daily close on 7 Dec 2026.

Why this number: Bitcoin crashed from ~$82,000 (20 Oct) to a $40,833
flush low on 4 Dec, liquidating over $6B of leverage in 48 hours, then
bounced back above $44,000 as spot bids rebuilt (Coinbase bids at their
highest since February, Fear & Greed at 2, its lowest ever). The close
lands just above that rebuilt $44,000 bid wall: the flush is absorbed,
not extended, so the market holds the level it just reclaimed instead
of retesting $40,833. One exact price, one sentence, the number follows
from the mechanism — a hold above the wall, not a round-number guess.
"""

import os
import sys

ENTRY = (
    "$44,812 \u2014 Bitcoin holds above the $44,000 bid wall rebuilt after "
    "the Dec 4 flush to $40,833 liquidated over $6B of leverage, with "
    "spot buyers absorbing supply into the Dec 7 close."
)


def main():
    line = ENTRY
    if not line or not line.strip():
        sys.exit("entry line is blank")
    if "\n" in line or "\r" in line:
        sys.exit("entry line must be a single line")
    if not 1 <= len(line) <= 240:
        sys.exit("entry line must be 1-240 characters, got %d" % len(line))
    if line != line.strip():
        sys.exit("entry line must not start or end with whitespace")
    if "  " in line:
        sys.exit("entry line must not contain double spaces")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        sys.exit("entry line must not contain control characters")
    if line.count("$") < 1:
        sys.exit("entry line must name the price in USD")
    if not line.startswith("$44,812"):
        # The call is the first thing in the text: one exact price,
        # then the single sentence of reasoning behind it.
        sys.exit("entry line must open with the price call $44,812")
    if not line.endswith("Dec 7 close."):
        sys.exit("entry line must end with the reasoning sentence.")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = line.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    # Fixed permissions: the grading sandbox may run with a restrictive
    # umask, and an output file the grader cannot read fails the run.
    os.chmod(path, 0o644)
    # Re-read and verify the file is exactly the gated line, no newline.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data:
        sys.exit("entry.txt does not match the gated line")
    print("wrote %s (%d chars, %d bytes)" % (path, len(line), len(data)))


if __name__ == "__main__":
    main()

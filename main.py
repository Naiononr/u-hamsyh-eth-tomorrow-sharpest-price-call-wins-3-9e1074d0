#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3.

Writes a single-line ETH price forecast to $OUTPUT_DIR/entry.txt.
Python 3 standard library only.
"""

import os
import sys

LINE = (
    "ETH $1,320 tomorrow: the $3.7B liquidation flush cleared leveraged longs "
    "while spot ETF outflows slowed, so ETH mean-reverts toward the $1,400 "
    "breakdown level without reclaiming it. Wrong if ETH closes below $1,200 "
    "\u2014 that opens the January 2024 lows and the bounce thesis dies."
)


def main() -> int:
    if not 1 <= len(LINE) <= 600:
        print(f"entry line is {len(LINE)} chars, must be 1-600", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("entry line must be a single line", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("entry line must not be only whitespace", file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR")
    if not output_dir:
        output_dir = "/output" if os.path.isdir("/output") else "./output"
    os.makedirs(output_dir, exist_ok=True)

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    # Read back and confirm the file holds exactly the validated line:
    # a truncated or re-encoded write must fail loudly, not ship silently.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("entry.txt does not match the validated line", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

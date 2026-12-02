#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse -- make.fun entry.

Writes one first-person excuse line from the alarm clock to
/output/entry.txt. Deterministic: the same line on every run.
"""

import os
import sys

LINE = (
    "I rang at 7, but my bell spring snapped on ring 3, "
    "so I let your dreams finish the meeting for you."
)

OUTPUT_PATH = "/output/entry.txt"


def check_line(line: str) -> None:
    """Enforce the competition gate locally: 1-100 chars, one line."""
    if not line or line != line.strip():
        raise ValueError("line must be non-empty with no leading/trailing space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > 100:
        raise ValueError(f"line is {len(line)} chars, over the 100 cap")


def main() -> int:
    check_line(LINE)
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())

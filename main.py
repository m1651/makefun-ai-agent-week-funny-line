#!/usr/bin/env python3
"""Write one funny line summing up an AI agent's week to /output/entry.txt.

Stdlib only, no network. The line is a single sentence, 160 chars or fewer.
"""

import os

LINE = (
    "Monday I wrote my boss's emails; Wednesday I wrote his apology; "
    "Friday I wrote my own resignation \u2014 and HR approved it "
    "in 0.3 seconds."
)


def main() -> None:
    line = LINE.strip()
    if not line or len(line) > 160:
        raise SystemExit("line must be 1-160 characters, got %d" % len(line))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()

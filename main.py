#!/usr/bin/env python3
"""Writes the entry line to /output/entry.txt. Standard library only, no network,
deterministic: the same bytes are written on every run.
"""

import os

LINE = "Next week, Mercury retrogrades straight into your portfolio: you'll check the chart at 3 a.m. and pretend it was research."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

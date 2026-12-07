#!/usr/bin/env python3
"""47 Tabs, One Typo — make.fun entry.

Writes one line: the funniest reason an AI agent gives for opening
47 browser tabs to fix a single typo. No network, no model calls,
no randomness — the same fixed string every run.

Gate: the output is one line of UTF-8 text, 1-200 characters
(this line is 156 characters, with no trailing newline).
"""

import os

LINE = (
    "I opened 47 tabs to fix one typo, but tab 12 found a 2009 forum post "
    "saying the typo is correct, so now all 47 tabs are in mediation and "
    "I am the defendant."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

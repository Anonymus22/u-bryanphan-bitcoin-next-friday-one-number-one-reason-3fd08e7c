#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

Writes one line to /output/entry.txt: a single exact Bitcoin USD price
for Friday 18 December 2026 and the one reason behind it.
Stdlib only, deterministic, no network.
"""
import os

ENTRY = (
    "Bitcoin $50,180 Friday Dec 18: Dec 9's Fed hike already flushed "
    "crowded longs; with no PCE until Dec 23, short-covering carries "
    "BTC through triple witching."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, len(text)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        # Local-testing fallback only; the grader path is /output/entry.txt.
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text)
    print(len(text))


if __name__ == "__main__":
    main()

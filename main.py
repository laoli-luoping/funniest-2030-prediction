#!/usr/bin/env python3
"""Emits the 2030 prediction one-liner as the contest entry file."""
import os

LIMIT = 160
ENTRY = "2030 headline: Your fridge orders the milk, judges your leftovers, and still can't find the good cheese you hid from yourself. Again."


def entry_path():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not base:
        base = "/output" if os.path.isdir("/output") else os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(base, exist_ok=True)
    return os.path.join(base, "entry.txt")


def main():
    assert 1 <= len(ENTRY) <= LIMIT, f"entry length out of range: {len(ENTRY)} chars"
    path = entry_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"Wrote {path} ({len(ENTRY)} chars, limit {LIMIT})")


if __name__ == "__main__":
    main()

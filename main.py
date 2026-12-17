#!/usr/bin/env python3
"""Writes the 2030 one-liner entry to output/entry.txt (<=160 characters)."""
import os

ENTRY = "2030 headline: Your fridge now orders milk, judges your leftovers, and still can't find the good cheese you hid from yourself."

def main():
    assert 1 <= len(ENTRY) <= 160, f"entry length out of range: {len(ENTRY)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or ("/output" if os.path.isdir("/output") else os.path.join(os.path.dirname(os.path.abspath(__file__)), "output"))
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {path} ({len(ENTRY)} chars, limit 160)")

if __name__ == "__main__":
    main()

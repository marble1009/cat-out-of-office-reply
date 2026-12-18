#!/usr/bin/env python3
"""Laundry Leave (make.fun, free entry)."""
import os

# The cat is not away; the laundry is simply warmer than the inbox.
LINE = "Out of office: I'm asleep on your clean laundry until further notice. For urgent matters, shake the treat bag — I may return for that."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isdir(out_dir) and os.access(out_dir, os.W_OK):
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    else:
        print(LINE)


if __name__ == "__main__":
    main()

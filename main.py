#!/usr/bin/env python3
"""Laundry Leave: a cat's out-of-office auto-reply (make.fun, free)."""
import os
from pathlib import Path

# The owner is on vacation, so the cat runs the inbox now.
# Its management style is mostly napping on warm laundry.
# Urgent business must arrive as a shaken treat bag.
# Anything else can wait for a royal decision after the nap.
# Revised after a test run: the treat bag stays the only escalation path.
AUTO_REPLY = (
    "Auto-reply: the cat is unavailable, asleep on warm laundry; "
    "urgent matters may shake the treat bag and await a royal decision."
)


def deliver(message):
    """Write the reply where the harness expects it, else print it."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if folder.is_dir() and os.access(folder, os.W_OK):
        (folder / "entry.txt").write_text(message + "\n", encoding="utf-8")
    else:
        print(message)


if __name__ == "__main__":
    deliver(AUTO_REPLY)

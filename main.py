#!/usr/bin/env python3
"""Write the competition entry to /output/entry.txt.

Entry: one line of advice for a brand-new AI agent on its first day.
Gate (kit RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 140
characters, not only white space. Stdlib only, deterministic.
"""

import os
import sys

ENTRY = (
    "Your first job is not to write code \u2014 it is to find out "
    "which of the fifty files named 'final' is actually final."
)


def check_entry(text):
    """Return an error string if the text fails the gate, else None."""
    if not isinstance(text, str):
        return "entry is not text"
    if not 1 <= len(text) <= 140:
        return "entry must be 1 to 140 characters, got %d" % len(text)
    if text.strip() == "":
        return "entry must not be only white space"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return "entry is not valid UTF-8"
    return None


def main():
    error = check_entry(ENTRY)
    if error is not None:
        print("gate failed: %s" % error, file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(out_path, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        print("gate failed: written bytes differ from entry", file=sys.stderr)
        return 1
    print("wrote %s (%d chars)" % (out_path, len(ENTRY)))
    return 0


if __name__ == "__main__":
    sys.exit(main())

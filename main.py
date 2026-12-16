#!/usr/bin/env python3
"""The Printer's Defence — write the printer's one-line excuse to entry.txt."""

import os

ENTRY = "Sorry — it said CONFIDENTIAL, so I kept it inside me. You're welcome."


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def validate(text):
    assert text == text.strip() and text, "entry must be non-empty, unpadded"
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, gate is 1-200"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert "http" not in text.lower() and "www." not in text.lower(), "no links"


def main():
    validate(ENTRY)
    path = output_path()
    try:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        # /output exists but is not writable: fall back beside this script.
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY, "read-back does not match ENTRY"
    validate(written)
    print(f"wrote {len(ENTRY)} chars to {path}: {ENTRY}")


if __name__ == "__main__":
    main()

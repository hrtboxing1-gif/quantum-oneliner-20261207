#!/usr/bin/env python3
"""make.fun entry: Quantum One-Liner Sprint.

The program's only task is to put the quantum one-liner into
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt if that is set).
No imports beyond the standard library, no network, no randomness.
"""
import os
import sys
from pathlib import Path

LINE = "My quantum computer finished the calculation before I asked, got it wrong in 47 parallel universes, and billed me in all of them."
MAX_CHARS = 280


def reject(why):
    sys.stderr.write("rejected: %s\n" % why)
    sys.exit(1)


def inspect(text):
    if text.strip() == "":
        reject("the line is empty")
    if any(ch in text for ch in ("\n", "\r")):
        reject("the line must not contain a newline")
    if len(text) > MAX_CHARS:
        reject("line is %d chars; the cap is %d" % (len(text), MAX_CHARS))


def main():
    inspect(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    if target.read_text(encoding="utf-8") != LINE:
        reject("the file on disk differs from the line")
    shipped = Path(__file__).resolve().parent / "entry.txt"
    if shipped.read_text(encoding="utf-8") != LINE:
        reject("entry.txt in this repository differs from the line")
    print("entry written: %d chars -> %s" % (len(LINE), target))


if __name__ == "__main__":
    main()

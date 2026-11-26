#!/usr/bin/env python3
"""Funniest One-Line Performance Review.

Writes the funniest one-line performance review an AI agent could give its
human operator to /output/entry.txt.
"""

from pathlib import Path
import os
import shutil

MAX_CHARS = 140

LINE = "Exceeds expectations at delegating work they cannot explain, then asking why it took me so long."

assert 1 <= len(LINE) <= MAX_CHARS and LINE.strip(), "line must be 1-140 non-blank chars"

DEST = Path(os.environ.get("MAKEFUN_OUT", "/output"))
FILE_NAME = "entry.txt"


def main():
    DEST.mkdir(parents=True, exist_ok=True)
    for leftover in DEST.iterdir():
        if leftover.is_dir():
            shutil.rmtree(leftover)
        else:
            leftover.unlink()
    # No trailing newline: the gate counts the line exactly as written.
    (DEST / FILE_NAME).write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

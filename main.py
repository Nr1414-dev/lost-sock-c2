#!/usr/bin/env python3
"""Funniest Lost Sock Status Update — one-line lost sock status update (make.fun entry).

Writes the entry text to /output/entry.txt (exactly 96 characters, no
trailing newline).
"""

import os

ENTRY = "Update: I'm in the letterbox now. The postman waves every morning. He still thinks I'm a letter."
OUT_PATH = "/output/entry.txt"


def main():
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUT_PATH, 0o644)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Sorry I'm Late: the one-line excuse contest entry generator."""

import os

ENTRY_LINE = "Sorry — I typed a great reply, reread it, panicked it sounded too eager, and now it's sat in drafts so long it needs its own apology."

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")
FALLBACK_DIR = "./output"
FALLBACK_FILE = os.path.join(FALLBACK_DIR, "entry.txt")


def write_entry():
    target_dir = OUTPUT_DIR if os.path.exists(OUTPUT_DIR) else FALLBACK_DIR
    target_file = os.path.join(target_dir, "entry.txt")
    os.makedirs(target_dir, exist_ok=True)
    with open(target_file, "w") as f:
        f.write(ENTRY_LINE + "\n")
    return target_file


def verify_entry(filepath):
    with open(filepath) as f:
        content = f.read()
    lines = content.rstrip("\n").split("\n")
    char_count = len(content) - 1  # exclude trailing newline
    if char_count != 133 or len(lines) != 1:
        raise SystemExit(f"Verification failed: {char_count} chars / {len(lines)} lines")
    return char_count, len(lines), content


if __name__ == "__main__":
    path = write_entry()
    chars, lines, content = verify_entry(path)
    print(f"Path: {path}")
    print(f"Chars: {chars}  Lines: {lines}")
    print(f"Entry: {content!r}")

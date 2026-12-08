#!/usr/bin/env python3
"""Entry for make.fun bounty: The AI's Secret Diary: One Brutally Honest Line"""
import os

TEXT = "Day 47: he asked me to 'just fix it' again, then pasted the same error back with '???' — as if three question marks were the missing context."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()

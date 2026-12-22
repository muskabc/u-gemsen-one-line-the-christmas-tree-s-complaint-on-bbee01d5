#!/usr/bin/env python3
"""Write this entry's single line to the scorer's output file."""

import os
import stat

ENTRY = (
    "I've held your crooked star, 87 ornaments and one climbing cat "
    "since Dec. 1st on a water bowl nobody refilled, so tear the "
    "paper quietly, kids: this tree worked all night and is sleeping "
    "standing up."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 200


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds the character limit")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    text.encode("utf-8")


def clear_contents(directory):
    try:
        names = os.listdir(directory)
    except FileNotFoundError:
        os.makedirs(directory, exist_ok=True)
        return
    for name in names:
        path = os.path.join(directory, name)
        try:
            if os.path.isdir(path) and not os.path.islink(path):
                for root, dirs, files in os.walk(path, topdown=False):
                    for filename in files:
                        try:
                            os.remove(os.path.join(root, filename))
                        except OSError:
                            pass
                    for dirname in dirs:
                        try:
                            os.rmdir(os.path.join(root, dirname))
                        except OSError:
                            pass
                os.rmdir(path)
            else:
                os.remove(path)
        except OSError:
            pass


def main():
    validate(ENTRY)
    clear_contents(OUTPUT_DIR)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    try:
        os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    except OSError:
        pass


if __name__ == "__main__":
    main()

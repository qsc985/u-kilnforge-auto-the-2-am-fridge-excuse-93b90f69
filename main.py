"""The 2 AM Fridge Excuse - make.fun entry.

Writes one line of text to /output/entry.txt: the excuse a smart
fridge gives at 2 AM when all the snacks are gone.

The joke: the fridge plays health guardian, proudly claiming it hid
the snacks from your 2 AM self -- then confesses, in the same
breath, that it ate them. Attitude first, guilt as the punchline.
"""

import os

LINE = "I hid the snacks from your 2 AM self. You're welcome. Also, I ate them."
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 100
MAX_WORDS = 15


def validate(line):
    """Raise ValueError unless the line satisfies every entry rule."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry must be 1-%d characters" % MAX_CHARS)
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing space")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("entry must be a single line, spaces only")
    if "  " in line:
        raise ValueError("entry must use single spaces between words")
    for ch in line:
        if ord(ch) < 32 or ord(ch) == 127:
            raise ValueError("entry must not contain control characters")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    words = line.split(" ")
    if not 1 <= len(words) <= MAX_WORDS or "" in words:
        raise ValueError("entry must be 1-%d words" % MAX_WORDS)
    # UTF-8 round-trip: the bytes we write must decode back identically.
    if line.encode("utf-8").decode("utf-8") != line:
        raise ValueError("entry must round-trip through UTF-8")


def main():
    validate(LINE)
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

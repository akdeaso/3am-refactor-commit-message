"""Entry for 'The 3 A.M. Refactor Commit Message, in One Line'.

Writes one funny commit message (one sentence, about twenty-five words)
to $MAKEFUN_OUTPUT_DIR/entry.txt. Python standard library only.
"""

import os
import sys

ENTRY = "refactor: rebuilt the auth module at 3 a.m. because the old one judged me \u2014 logins are faster now, and I forgot how it works."

MAX_CHARS = 160
MIN_WORDS = 15
MAX_WORDS = 35


def validate(text):
    """Reject empty text, control characters, extra lines, or over-long text.

    Also keeps the line near the brief's "about twenty-five words": a line
    far outside that range is a valid file but a losing entry, so fail loudly
    here instead of shipping it.
    """
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)
    words = len(text.split())
    if words < MIN_WORDS or words > MAX_WORDS:
        raise ValueError(
            "entry has %d words, expected %d-%d" % (words, MIN_WORDS, MAX_WORDS)
        )
    return text


def main():
    validate(ENTRY)
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())

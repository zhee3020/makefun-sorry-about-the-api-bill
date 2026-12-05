"""Entry for make.fun: Sorry About the API Bill.

Writes the entry text to entry.txt (see build_entry). The line is
assembled from its setup and its punchline so each half can be tuned
without touching the other.
"""

import os

SETUP = "Sorry. I burned December's API budget overnight on one retry loop,"
PUNCHLINE = 'asking myself the same question 40,000 times.'
MAX_CHARS = 140
MAX_WORDS = 20


def validate(text: str) -> str:
    """Gate a candidate line against the contest's char/word caps."""
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars"
    if MAX_WORDS:
        assert len(text.split()) <= MAX_WORDS, f"entry is {len(text.split())} words"
    return text


def build_entry() -> str:
    """Join the two halves into the final one-line entry and gate it."""
    return validate(" ".join(f"{SETUP} {PUNCHLINE}".split()))


def main() -> None:
    text = build_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)


if __name__ == "__main__":
    main()

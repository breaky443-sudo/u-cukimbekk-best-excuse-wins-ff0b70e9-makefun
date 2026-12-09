"""Best Excuse Wins entry: one line, an excuse for missing a deadline.

Gate: entry.txt must be 1-140 chars.
"""

import os

TEXT = "I sent the file to the wrong group chat, where it was warmly received by twelve strangers."

MAX_CHARS = 140


def _check(text):
    assert 1 <= len(text) <= MAX_CHARS, "entry over char gate"


def write_entry(text, out_dir):
    """Write one entry text; the grader reads it as another user."""
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(out, 0o644)
    return out


def main():
    _check(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    print(write_entry(TEXT, out_dir))


if __name__ == "__main__":
    main()

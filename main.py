"""The Worst Sentence in a Code Review.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt: the single most
painful sentence you could hear in a code review, said as the line
itself with no setup or explanation.
"""

import os

LINE = (
    "You deleted the only test that covered this function, "
    "then renamed the function so nobody would notice."
)


def main():
    # Gate: entry.txt must be UTF-8 text of 1 to 280 characters.
    assert 1 <= len(LINE) <= 280, "line must be 1-280 chars, got %d" % len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

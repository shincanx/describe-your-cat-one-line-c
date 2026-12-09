"""Describe Your Cat in One Line — make.fun entry.

Writes a single line describing Milo the cat to
$MAKEFUN_OUTPUT_DIR/entry.txt (one line, at most 200 characters).
"""

import os

LINE = "Milo audits the houseplant at 4 a.m., knocks it off the shelf, then naps in the wreckage like a CEO who just closed the deal."


def main():
    assert 1 <= len(LINE) <= 200, "entry line must be 1-200 characters"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

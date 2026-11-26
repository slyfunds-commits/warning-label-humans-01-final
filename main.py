"""Warning Label for Humans — final round entry.

Writes the keeper line to /output/entry.txt, no trailing newline.
Pure stdlib only (grader is python:3.13-slim, no site-packages).
"""

import os

KEEPER = 'WARNING: This human says "one more episode" 4 times. The fifth is the season finale.'


def main():
    # Gate assertions (RULES.txt): UTF-8 text, 1-160 chars, one line, no filler.
    assert 1 <= len(KEEPER) <= 160, "keeper must be 1-160 characters"
    assert "\n" not in KEEPER, "keeper must be a single line"
    assert all(ord(c) < 128 for c in KEEPER), "keeper must be pure ASCII"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(KEEPER)


if __name__ == "__main__":
    main()

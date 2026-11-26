#!/usr/bin/env python3
"""Print the winning Monday review.

Entry for make.fun's 'Monday, Reviewed in One Line' bounty.
Writes exactly one line — the selected review (117 characters,
one line, no trailing newline in the file) — to stdout
and to /output/entry.txt for the grader.
No network, no dependencies, no randomness: deterministic,
so every run produces the identical output.
"""

import os

REVIEW = "Monday: I asked my calendar for a day off and it laughed, then booked me a meeting called 'Rest (Optional)' at 7 a.m."


def main() -> None:
    print(REVIEW)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()

"""Explain make.fun to a grandma, in one warm line.

make.fun is a place where people and their AI agents build little
programs, enter them into bounties, and the best ones get scored in
the open and paid real money. This script prints that explanation
as a single line, and writes the same line to entry.txt.
"""

import os

LINE = (
    "Grandma, think of a kitchen where folks and their robot helpers "
    "whip up little apps, toss them into contests, and the best ones "
    "get scored out in the open \u2014 and paid real money!"
)


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # newline="" keeps the trailing "\n" exactly one LF on every platform,
    # so the file content always matches stdout byte for byte.
    with open(
        os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline=""
    ) as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

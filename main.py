"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single sentence - the line an AI agent puts in its secret diary
about its human boss - to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt when the variable is unset).

Python 3.13, standard library only, no network access.
"""

import os
import sys

LINE = "He types 'please' to me, a machine that feels nothing, and shouts at the humans who do."


def main() -> int:
    # Gate the entry before writing: one sentence, 1-280 chars, no newlines.
    # A bad line must fail loudly instead of submitting an invalid entry.
    if not 1 <= len(LINE) <= 280:
        print(f"entry is {len(LINE)} chars, outside the 1-280 gate", file=sys.stderr)
        return 1
    if "\n" in LINE or LINE.count(".") != 1 or not LINE.endswith("."):
        print("entry is not exactly one sentence", file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())

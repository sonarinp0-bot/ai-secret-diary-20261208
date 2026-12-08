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
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())

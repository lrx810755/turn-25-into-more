"""make.fun entry: Turn $25 Into More in 7 Days: One Line.

Writes the entry line to entry.txt.
"""

import os
from pathlib import Path

# The entry line: 140 characters, 140 bytes in UTF-8; the brief allows 1-240.
# Verified by running main.py: entry.txt matches LINE exactly, no trailing newline.
LINE = '$25 buys twelve $2 phone chargers; list them at $5 each on the campus marketplace, pocket $60 by day three, and roll it into a second batch.'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

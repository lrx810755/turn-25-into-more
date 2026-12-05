"""One-line make.fun entry for "Turn $25 Into More in 7 Days: One Line".

Running this script drops the entry line into entry.txt and nothing else:
no trailing newline, so the file holds exactly the line below.
"""

import os
from pathlib import Path

# The entry line runs 140 characters (140 bytes in UTF-8); the brief allows 1-240.
# It is kept in two halves so the source stays easy to scan.
ENTRY_HEAD = "$25 buys twelve $2 phone chargers; list them at $5 each on the campus "
ENTRY_TAIL = "marketplace, pocket $60 by day three, and roll it into a second batch."
ENTRY_LINE = ENTRY_HEAD + ENTRY_TAIL

# Verified by running this script: entry.txt holds exactly 140 bytes, no newline.


def main():
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    entry_path = target_dir / "entry.txt"
    entry_path.write_text(ENTRY_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

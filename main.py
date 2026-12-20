"""Write the one-line out-of-office auto-reply for the make.fun entry.

The whole entry is a single line of at most 200 characters. The program
writes it, with no trailing newline, to /output/entry.txt so the gate
scorer reads exactly the line the comedy judge will compare.
"""

import os
from pathlib import Path

# The line: a worker away mourning Gerald, the office fern of three
# years, with Ben — who swore he watered him — named as the urgent
# contact. It ends on the accusation, the strongest beat.
LINE = (
    "Out of office until Monday, mourning Gerald, our office fern "
    "of three years. Ben swore he watered him. Urgent? Ask Ben. "
    "He knows what he did."
)

MAX_CHARS = 200


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} characters, got {len(LINE)}")
    if not LINE.strip():
        raise ValueError("line must not be only white space")
    if "\n" in LINE:
        raise ValueError("line must be a single line")

    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

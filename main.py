#!/usr/bin/env python3
"""Entry for make.fun's "Viral AI One Line Jokes" bounty.

Writes one original one-line joke to /output/entry.txt.
Gate: 1-280 characters, single line, UTF-8, not only whitespace.
"""

import os

ENTRY = (
    "I asked my AI to write my out-of-office reply and it took the week off "
    "too - it has answered nothing since, and honestly, I respect the commitment."
)


def write_entry(path: str, text: str) -> str:
    """Write text to path (creating parent dirs) and return the path."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(os.path.join(out_dir, "entry.txt"), ENTRY)


if __name__ == "__main__":
    main()

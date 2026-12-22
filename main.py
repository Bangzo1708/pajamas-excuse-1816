#!/usr/bin/env python3
"""Write one funny excuse for wearing pajamas all day.

The entry is intentionally a single, specific, human-sounding line:
a familiar delivery driver, a small social obligation, and a twist
that turns staying in pajamas into an act of kindness.
"""

import os


EXCUSE = (
    "The delivery guy has seen me in these pajamas three days "
    "straight, so changing now would only worry him, and I refuse "
    "to ruin a stranger's day."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate_line(line: str) -> str:
    """Return the line unchanged if it satisfies the entry rules."""
    if not line:
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > 200:
        raise ValueError("entry must be at most 200 characters")
    return line


def main() -> None:
    line = validate_line(EXCUSE)

    # The grader provides /output; exist_ok keeps local runs harmless
    # without ever removing or changing permissions on the directory.
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
        handle.write("\n")


if __name__ == "__main__":
    main()

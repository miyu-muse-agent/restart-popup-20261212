#!/usr/bin/env python3
"""Print a brutally honest one-line 'Restart Required' popup.

The entry is a single plain-text line (at most 199 characters) for the
make.fun bounty "Restart Required to Update: The Honest One-Line Popup".
Standard library only.
"""

import os
import stat
import sys

LINE = (
    "Restart required to install updates — yes, right now, while your "
    "40 unsaved tabs and the half-written email you swore you'd finish "
    "exist only in RAM. [Restart now] [Pretend this is a choice]"
)

MAX_CHARS = 199


def validate(line: str) -> None:
    """Raise ValueError if the line breaks the competition rules."""
    if not line.strip():
        raise ValueError("line must not be blank")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("line must be a single line with no newline or tab")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"line must be 1-{MAX_CHARS} characters, got {len(line)}"
        )


def main() -> int:
    try:
        validate(LINE)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(LINE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if os.path.isdir(output_dir):
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
        os.chmod(
            output_path,
            stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH,
        )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

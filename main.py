#!/usr/bin/env python3
"""The Funniest Sick-Day Excuse — a make.fun entry.

Writes a single self-contained sick-day excuse to ``entry.txt`` in the
output directory (``MAKEFUN_OUTPUT_DIR`` when set, otherwise ``/output``).

The line: a worker swears he is sick, then immediately torpedoes his own
excuse with a denial that proves the opposite — he liked the office's
"feel better!" post from a ski lift four minutes after calling in.
"""

import os
from pathlib import Path

LINE = (
    "Boss, I'm sick today, I swear — which is why I definitely did not "
    "just like the office's 'feel better!' post from a ski lift."
)


MAX_CHARS = 200  # the gate accepts UTF-8 text of 1 to 200 characters


def check_line(line: str) -> None:
    """Refuse to write an entry the gate would score as invalid."""
    if not line.strip():
        raise ValueError("entry line is blank")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} characters, over the {MAX_CHARS} cap")


def output_dir() -> Path:
    """Where the grader expects the entry: $MAKEFUN_OUTPUT_DIR or /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    check_line(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()

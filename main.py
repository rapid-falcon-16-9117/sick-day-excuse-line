#!/usr/bin/env python3
"""One-liner entry: "The Funniest Sick-Day Excuse".

Writes the competition entry to ``entry.txt`` inside the output directory
the grader points at (``MAKEFUN_OUTPUT_DIR`` when it is set, otherwise
``/output``).

Why the joke lands: the speaker opens with the classic sick-day claim —
"Boss, I'm sick today, I swear" — and then immediately volunteers a denial
nobody asked for. The denial is so specific (liking the office's
"feel better!" post from a ski lift) that it proves the exact opposite of
what the speaker meant to prove: he is not bedridden, he is on a mountain
having a great time, and he just publicly liked a post about it. The humour
is the gap between the words ("I am definitely ill") and the behaviour
(the like, the lift), and the line lets the reader close that gap alone.
"""

import os
from pathlib import Path

LINE = (
    "Boss, I'm sick today, I swear — which is why I definitely did not "
    "just like the office's 'feel better!' post from a ski lift."
)

MAX_CHARS = 200  # the competition gate accepts 1 to 200 characters
UTF8_CAP = 2000  # generous safety ceiling for the encoded byte length


def validate_line(line: str) -> int:
    """Check the entry line against every gate rule; fail loudly if it
    breaks one, and return its character count when it passes."""
    if not isinstance(line, str):
        raise TypeError("entry line must be a string")
    if not line.strip():
        raise ValueError("entry line is blank")
    if line != line.strip():
        raise ValueError("entry line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    count = len(line)
    if count > MAX_CHARS:
        raise ValueError(
            f"entry line is {count} characters, over the {MAX_CHARS} cap"
        )
    if len(line.encode("utf-8")) > UTF8_CAP:
        raise ValueError("entry line is unexpectedly large when UTF-8 encoded")
    return count


def resolve_output_dir() -> Path:
    """Return the directory the entry must land in."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if raw.strip():
        return Path(raw)
    return Path("/output")


def write_entry(target: Path, line: str) -> None:
    """Write ``line`` to ``target`` as UTF-8 text with no trailing newline,
    creating parent directories as needed, then read the file back and
    compare it byte-for-byte so a silent write failure cannot pass."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line, encoding="utf-8")
    if target.read_text(encoding="utf-8") != line:
        raise ValueError(f"round-trip check failed for {target}")


def main() -> None:
    count = validate_line(LINE)
    out = resolve_output_dir()
    target = out / "entry.txt"
    write_entry(target, LINE)
    print(f"wrote {target} ({count} characters)")


if __name__ == "__main__":
    main()

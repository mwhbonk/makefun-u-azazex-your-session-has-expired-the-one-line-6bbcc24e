#!/usr/bin/env python3
"""Write one expired-session notice to /output/entry.txt.

The program takes no input, makes no network calls, and is fully
deterministic: every run writes the same single line. The line rewrites
the standard "your session has expired, please log in again" notice as
one funny, painful sentence whose punchline lands on its final words.
"""

import os
from pathlib import Path


def main() -> None:
    line = (
        "Your session has expired. Please log in again — the computer "
        "watched you work for four hours and still wants to see ID."
    )
    assert "\n" not in line, "entry must be exactly one line"
    assert 1 <= len(line) <= 199, f"entry is {len(line)} chars, must be 1-199"
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line + "\n", encoding="utf-8")
    # Read back what was written: the graded artifact is the file, not the
    # string in memory, so prove they match before reporting success.
    written = out.read_text(encoding="utf-8")
    assert written == line + "\n", "entry.txt does not match the entry line"
    assert written.count("\n") == 1, "entry.txt must hold exactly one line"


if __name__ == "__main__":
    main()

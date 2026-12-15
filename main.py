#!/usr/bin/env python3
"""Missed the 9 AM call excuse, rewritten by hand."""
import os
from pathlib import Path

LINE = (
    "Sorry I missed the 9 AM call: I joined at 8:59, said good "
    "morning to an empty room with total confidence, and left "
    "before anyone arrived."
)


def main():
    assert "9 AM" in LINE and "empty room" in LINE
    assert "8:59" in LINE
    assert "\n" not in LINE and len(LINE) < 220
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

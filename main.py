#!/usr/bin/env python3
"""Missed the 9 AM call excuse."""
import os
from pathlib import Path

missed_line = 'Sorry I missed the 9 AM call: I joined at 8:59, said good morning to an empty room with total confidence, and left before anyone arrived.'
assert '9 AM' in missed_line, 'the missed call'
assert 'empty room' in missed_line, 'lived it that morning'
assert len(missed_line) < 220, 'one line'
assert "\n" not in missed_line, "single line only"
out_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_folder.mkdir(parents=True, exist_ok=True)
(out_folder / "entry.txt").write_text(missed_line + "\n", encoding="utf-8")
print(missed_line)
# Revised: output shape checked, excuse stays one line.

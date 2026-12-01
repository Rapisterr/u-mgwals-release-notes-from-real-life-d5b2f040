#!/usr/bin/env python3
"""Release Notes From Real Life — entry 1.

Writes the winning changelog line to /output/entry.txt.
The line is the blind-judged winner of 10 candidates: the "I'll reply
later" text that auto-archives into a folder labeled "Never, Probably."
Gate: the file must hold 1 to 160 UTF-8 characters, nothing else.
"""
from pathlib import Path

LINE = 'v1.6.3 — "I\'ll reply later" texts now auto-archive into a folder labeled "Never, Probably."'

assert 1 <= len(LINE) <= 160, "line must fit the 160-character gate"

Path("/output/entry.txt").write_text(LINE, encoding="utf-8")

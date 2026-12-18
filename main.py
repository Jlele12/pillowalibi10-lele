#!/usr/bin/env python3
"""The Pillow's Alibi: One Funny Line (u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078).

One line, 160 characters max, answering the brief in one clean shot. No
network, no randomness: every run writes the same text so both graded runs
match byte for byte.
"""
import pathlib

LINE = (
    "Guilty, says the pillow — but in its defense, so was I: we both confessed to the mattress and it said we could sleep on it."
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)

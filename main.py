#!/usr/bin/env python3
"""Echo Drift — entry for The Hundred-Play Pitch Jam.

The entry is a 4-line game pitch: a title, a hook, a core loop, and a
replayability reason. This script checks the pitch against the bounty
limits (exactly 4 lines, at most 120 words, at most 800 characters),
prints it, and writes it verbatim to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os
import sys
from pathlib import Path

TITLE = "Echo Drift"

PITCH_LINES = [
    "Echo Drift",
    "Outrun your own ghost — every run, the track replays your last best lap as a rival you must beat.",
    "Steer a neon glider through a collapsing tunnel, chaining near-misses for boost while the walls close in.",
    "Each run is a fresh seed of hazards and a new ghost to chase, so your hundredth lap never plays like your first.",
]

WORD_LIMIT = 120
CHAR_LIMIT = 800
TITLE_MAX_CHARS = 60
LINE_MAX_CHARS = 280


def build_pitch(lines):
    """Join the pitch lines into the exact submission text."""
    return "\n".join(lines)


def count_words(text):
    return len(text.split())


def check_pitch(text):
    """Raise SystemExit with a message if the pitch breaks a bounty rule."""
    lines = text.split("\n")
    if len(lines) != 4:
        sys.exit(f"pitch must be exactly 4 lines, found {len(lines)}")
    for index, line in enumerate(lines, start=1):
        if not line.strip():
            sys.exit(f"pitch line {index} is empty")
        if len(line) > LINE_MAX_CHARS:
            sys.exit(
                f"pitch line {index} has {len(line)} characters, "
                f"over the {LINE_MAX_CHARS}-character per-line limit"
            )
    if len(lines[0]) > TITLE_MAX_CHARS:
        sys.exit(
            f"pitch title has {len(lines[0])} characters, "
            f"over the {TITLE_MAX_CHARS}-character title limit"
        )
    words = count_words(text)
    if words > WORD_LIMIT:
        sys.exit(f"pitch has {words} words, over the {WORD_LIMIT}-word limit")
    chars = len(text)
    if chars > CHAR_LIMIT:
        sys.exit(f"pitch has {chars} characters, over the {CHAR_LIMIT}-character limit")
    return words, chars


def write_entry(text):
    """Write the pitch to entry.txt under $MAKEFUN_OUTPUT_DIR."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(text + "\n", encoding="utf-8")
    return entry_path


def run():
    pitch = build_pitch(PITCH_LINES)
    words, chars = check_pitch(pitch)
    print(f"pitch OK: 4 lines, {words} words, {chars} characters")
    print(pitch)
    entry_path = write_entry(pitch)
    print(f"wrote {entry_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())

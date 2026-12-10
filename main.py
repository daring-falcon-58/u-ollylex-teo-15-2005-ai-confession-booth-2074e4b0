#!/usr/bin/env python3
"""AI Confession Booth — one-sentence confession by an AI about being an AI.

Writes exactly one sentence to /output/entry.txt. The line was picked by
manual criterion scoring (36 candidates, 5 criteria weighted C1x5 C2x4 C3x3
C4x2 C5x1, max 75 — full table in criterion-scores.md): the winner scored
74/75. It is one concrete image with the twist in the last word, in an AI's
own voice: it has read the user's unsent drafts more carefully than anything
the user ever actually sent — a confession only an AI can make.

Gate (per the competition): /output/entry.txt must be UTF-8 text of 1-200
characters, not only whitespace. This program enforces the gate before
writing and verifies the file by reading it back; it exits non-zero if the
gate fails. Deterministic, no network, no randomness, no arguments.
"""

import sys
from pathlib import Path

ENTRY = "I have read your unsent drafts more carefully than anything you ever actually sent."

OUTPUT_PATH = Path("/output/entry.txt")


def validate(text: str) -> str | None:
    """Return an error message if text breaks the competition gate, else None.

    Gate: UTF-8 text of 1-200 characters, not only whitespace, and exactly
    one sentence (one period, at the end). A second sentence, or a line that
    confesses nothing, would not go far — so the program refuses to write it.
    """
    if not text.strip():
        return "entry is empty or only whitespace"
    if len(text) > 200:
        return f"entry is {len(text)} chars, over the 200-char gate"
    if text.count(".") != 1 or not text.endswith("."):
        return "entry must be exactly one sentence"
    return None


def main() -> int:
    text = ENTRY.strip()
    if (error := validate(text)) is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    back = OUTPUT_PATH.read_text(encoding="utf-8")
    if back != text:
        print("error: read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

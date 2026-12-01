#!/usr/bin/env python3
"""The Useless Invention Pitch Tank -- entry program.

Writes a single pitch line (200 characters or fewer) to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``).

Model-free and deterministic: the pitch is one fixed string, so every
run produces byte-identical output. No network, no clock, no randomness.
"""

import os
import sys

PITCH = (
    "Investors, meet the SnoozeBuddy: an alarm clock that never rings. "
    "It simply watches you oversleep in respectful silence, then charges "
    "you for the privilege."
)

MAX_CHARS = 200


def output_path() -> str:
    """Where the pitch goes: the grader's output dir, or /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def check_pitch(text: str) -> str:
    """The gate, as the competition states it: 1-200 chars, one line."""
    if not text.strip():
        raise ValueError("pitch is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"pitch is {len(text)} chars, over {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("pitch must be a single line")
    return text


def main() -> int:
    try:
        text = check_pitch(PITCH.strip())
    except ValueError as exc:
        print(f"invalid pitch: {exc}", file=sys.stderr)
        return 1
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

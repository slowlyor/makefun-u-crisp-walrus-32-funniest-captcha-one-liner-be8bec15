#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry.

Writes a single line, in the CAPTCHA's own voice, to /output/entry.txt.
Deterministic, stdlib only, no network.

The joke: a polite instruction, then the machine admits the task was
impossible from the start and that watching the human try was the point.
Suspicious, faintly smug, fake-polite — the CAPTCHA's own voice.
"""

import os

LINE = (
    "Select all images containing a traffic light. "
    "There are no traffic lights in these images. "
    "There never were. We only wanted to watch you look."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line must be 1-200 chars, got {len(text)}"
    assert text.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

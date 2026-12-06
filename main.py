#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — entry program.

Writes a single forecast line (at most 140 characters) to /output/entry.txt.
Deterministic: the same line is written on every run.
"""

import os

FORECAST = (
    "In 2027 the checkout line stretches past the empty shelves, "
    "your card declines, and the cashier whispers the national motto: 'Cash only.'"
)


def main() -> None:
    text = FORECAST.strip()
    assert 1 <= len(text) <= 140, f"forecast must be 1-140 chars, got {len(text)}"
    assert "\n" not in text and "\r" not in text, "forecast must be a single line"
    assert text.strip(), "forecast must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

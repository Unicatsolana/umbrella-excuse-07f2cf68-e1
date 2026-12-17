#!/usr/bin/env python3
"""Write the umbrella's excuse to entry.txt.

The bounty asks for one funny line, at most 280 characters: the excuse
an umbrella gives for vanishing in the rain, in its own voice. The line
below is one sentence, 128 characters. It opens with the denial, gives
the concrete damage only an umbrella can suffer -- flipped inside out
by the wind, two snapped ribs -- and lands on the shameful new life
that shape forces on it: a satellite dish. Standard library only.
"""

import sys
from pathlib import Path

ENTRY = (
    "I didn't abandon you in the rain; the wind flipped me inside out, "
    "snapped two ribs, and I now live in shame as a satellite dish."
)

MAX_CHARACTERS = 280


def validate_entry(entry: str) -> None:
    if not 1 <= len(entry) <= MAX_CHARACTERS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARACTERS} characters, got {len(entry)}"
        )
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line, with no line breaks")
    entry.encode("utf-8")  # raises if not encodable as UTF-8
    for char in entry:
        if ord(char) < 32 or ord(char) == 127:
            raise ValueError(f"entry contains control character U+{ord(char):04X}")


def main() -> None:
    validate_entry(ENTRY)

    if len(sys.argv) > 2:
        raise SystemExit(f"usage: {sys.argv[0]} [output_dir]")
    output_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

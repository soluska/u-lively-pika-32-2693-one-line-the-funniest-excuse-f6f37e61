#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

The joke: every cat owner knows the unwritten house law — once a cat
sits on something, that thing is hers until she says otherwise. Here
she sat on the keys, which legally demoted the narrator to furniture.
Deadpan, visual, and instantly relatable to anyone who has ever been
held hostage by a pet.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late — my cat sat on my keys, and under house law "
    "that made me legally furniture until she decided to move."
)


def validate(line: str) -> None:
    """Assert the entry obeys the bounty rules: one line, 1-160 chars."""
    assert line.strip(), "excuse must not be blank"
    assert "\n" not in line and "\r" not in line, "excuse must be a single line"
    assert 1 <= len(line) <= 160, f"excuse must be 1-160 chars, got {len(line)}"


def output_path() -> Path:
    """Resolve where to write: OUTPUT_PATH, else MAKEFUN_OUTPUT_DIR, else default."""
    explicit = os.environ.get("OUTPUT_PATH")
    if explicit:
        return Path(explicit)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    validate(EXCUSE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

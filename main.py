#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Why the joke lands, beat by beat:

1. "Sorry I'm late" opens with the plain, expected apology, so the
   reader braces for an ordinary excuse.
2. "my cat sat on my keys" swaps that expectation for a small,
   visual, instantly familiar scene — the keys are right there,
   yet completely out of reach.
3. "under house law" escalates a pet's whim into a binding legal
   system, as if the household had statutes and the cat enforced
   them. That deadpan formality is the main comic turn.
4. "that made me legally furniture" pushes the logic one absurd
   step further: the narrator is not merely delayed, but formally
   reclassified as an object in his own home.
5. "until she decided to move" hands all authority to the cat.
   The narrator had no appeal, no vote, and no timeline — release
   depended entirely on her decision.

The humor is the contrast between bureaucratic language ("house
law", "legally") and a trivial domestic standoff, plus the truth
every cat owner recognizes: once the cat settles, you wait.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late — my cat sat on my keys, and under house law "
    "that made me legally furniture until she decided to move."
)


def validate(line: str) -> None:
    """Assert the entry obeys the bounty rules.

    Rules checked, in order: the line is not blank, it contains no
    line breaks (exactly one line), its length is within the
    1-160 character limit, and it ends with a period so the excuse
    reads as a complete sentence.
    """
    assert line.strip(), "excuse must not be blank or only whitespace"
    assert "\n" not in line and "\r" not in line, (
        "excuse must be a single line with no line breaks"
    )
    assert 1 <= len(line) <= 160, (
        f"excuse must be between 1 and 160 characters, got {len(line)}"
    )
    assert line.endswith("."), "excuse must end with a period"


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

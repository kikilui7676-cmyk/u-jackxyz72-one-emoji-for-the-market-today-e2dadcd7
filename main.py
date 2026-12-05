#!/usr/bin/env python3
"""One Emoji for the Market Today.

Writes the entry — exactly one emoji, the sharpest read on the market
today — to $MAKEFUN_OUTPUT_DIR/entry.txt.

The pick: a kitchen knife. Today (6 Dec 2026) Bitcoin fell roughly 15% in
24 hours, about 25% in a week, after a record $3.76 billion of positions
were liquidated on 4 Dec, nearly all of them longs. Anyone who bought the
dip got cut: the market did not just fall, it punished everyone who tried
to catch it. The old trader's joke for exactly that day is "catching a
falling knife" — and the knife is the whole joke in a single glyph.
"""

import os
import sys
from pathlib import Path

ENTRY = "\U0001f52a"


def validate_entry(emoji: str) -> None:
    """The bounty takes exactly one emoji and nothing else."""
    if len(emoji) != 1:
        raise ValueError(f"entry must be exactly one emoji: {emoji!r}")
    if emoji.isspace():
        raise ValueError("entry must not be whitespace")
    # A single code point in the emoji presentation ranges, not a letter,
    # digit, or punctuation mark pretending to be the entry.
    code = ord(emoji)
    if not (0x1F000 <= code <= 0x1FAFF or 0x2600 <= code <= 0x27BF):
        raise ValueError(f"entry must be an emoji code point: {emoji!r}")


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    validate_entry(ENTRY)
    target = Path(output_dir) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")
    # Read it back: the graded file must be byte-for-byte the single emoji,
    # with no trailing newline and no stray whitespace.
    written = target.read_text(encoding="utf-8")
    if written != ENTRY:
        print(f"entry.txt does not round-trip: {written!r}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

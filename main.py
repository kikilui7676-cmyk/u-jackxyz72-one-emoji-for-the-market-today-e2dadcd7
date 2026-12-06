#!/usr/bin/env python3
"""One emoji for the market today (make.fun one-liner).

Market, 5-6 Dec 2026: BTC flash-crashed to ~$40,833 (lowest since Jan 2024,
Fear & Greed index 2-9, billions in long liquidations) then snapped back
toward $45,000. The day is the whole ride: a sickening plunge, then a
sharp bounce. One emoji has to carry both legs of that arc.

Winner: U+1F3A2 ROLLER COASTER.

Candidate tournament (14 drafted, pairwise elimination):
- Crowded generic crash picks, out first: chart decreasing, red triangle
  down, screaming face, collision, blood drop. All say only "down", and
  every other entry reaches for them.
- Kitchen knife: v1's theme (catching a falling knife). Excluded, and a
  duplicate-adjacent idea.
- Slang puns needing insider decoding: black cat (dead-cat bounce),
  toilet (the leverage flush), broom (liquidity sweep). Clever, but a
  pairwise judge has to know the idiom to score them.
- One-legged: melting face (crash only), adhesive bandage (bounce only),
  ice cube (frozen fear only), atom symbol (the quantum scare is the
  cause of the move, not the market itself).
- Roller coaster beats them all: the only candidate showing the full arc,
  plunge plus snap-back, in one instantly readable image, and it is not
  one of the crowded crash glyphs.
"""

import os
from pathlib import Path

EMOJI = "\U0001F3A2"  # ROLLER COASTER


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    # Exact bytes: one emoji (U+1F3A2, 4 bytes UTF-8) + "\n". No locale
    # dependence, so repeated runs are byte-identical by construction.
    out_path.write_bytes((EMOJI + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()

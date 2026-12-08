#!/usr/bin/env python3
"""Write the AI Shorts formula to /output/entry.txt.

The formula is a compressed checklist for one 30-second faceless Short,
"I Let My AI Farm a Testnet While I Slept". It is assembled from five
named parts, one per lock of the bounty:

  HOOK    -- the first two seconds: opening frame, first spoken line,
             and the open loop it plants.
  CAPS    -- the caption system: pacing, font, placement, and which
             words get highlighted and why.
  BEATS   -- the retention map: second-by-second beats with the re-hook
             points and the payoff at the end.
  CHAIN   -- the tool chain and exact settings to rerun it tomorrow.
  SERIES  -- how the three locks carry from one Short to the next.

One mechanism ties the three locks together: every beat re-opens the
loop the hook planted -- the balance question, "did it win while I
slept?" The hook asks it, the captions keep it on screen in yellow,
and each beat answers a slice of it until the final balance pays it off
and plants tomorrow's question in its place.
"""

import os

HOOK = (
    "0-2s alarm 06:00, $412>$438, 'I slept. My AI farmed.' "
    "Loop: did it win?"
)

CAPS = "CAPS word-by-word bold 64pt bottom, yellow=$/time."

BEATS = (
    "3-12s 02:00/03:30/05:00 1 line ea; 13-20s the fail; "
    "21-26s payoff; 27-30s balance+next Q."
)

CHAIN = "CHAIN GPT+ElevenLabs v3+CapCut 9:16."

SERIES = "SERIES same loop, new balance."

# The formula's five parts, in the order they appear in the entry.
PARTS = (HOOK, CAPS, BEATS, CHAIN, SERIES)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

MAX_CHARS = 280


def build_entry() -> str:
    """Join the five parts into the single formula text."""
    return " ".join(part.strip() for part in PARTS)


def validate_entry(text: str) -> None:
    """The sealed scorer's gate: 1-280 chars of UTF-8, not only space."""
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    text.encode("utf-8")  # raises if the text is not valid UTF-8


def main() -> None:
    os.umask(0o022)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    text = build_entry()
    validate_entry(text)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()

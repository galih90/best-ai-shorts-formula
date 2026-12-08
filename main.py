#!/usr/bin/env python3
"""Best AI Shorts Formula — make.fun bounty entry.

Writes a rerunnable AI Shorts formula to ``<output_dir>/entry.txt``.
The output directory is taken from the ``MAKEFUN_OUTPUT_DIR``
environment variable and defaults to ``/output``.

The program is fully deterministic: it writes one fixed literal
with no randomness, clock, or input files, so two runs always
produce byte-identical files.

The formula (279 characters, inside the bounty gate of 1-280):

    0-2s alarm 6:00, wallet up; My AI farmed overnight: which trade
    broke it? word-by-word Montserrat lower-third; $ yellow-pops.
    2-8 buy 02, 8-14 stake 3:30 RH, 14-20 sell 05, 20-24 fail RH,
    24-30 balance 'Fix it?' Runway 9:16/ElevenLabs Adam/CapCut/1.5s.
    same alarm/new fail/Q next

How it maps to the bounty spec (for the example Short "I Let My AI
Farm a Testnet While I Slept", 30 s, faceless):

- HOOK (first 2 s): opening frame = phone alarm at 06:00 filling the
  9:16 frame with the wallet balance ticking up overnight; first
  spoken line = "My AI farmed overnight: which trade broke it?";
  the question plants the open loop (which trade broke?).
- CAPTIONS: word-by-word, Montserrat, lower-third; dollar amounts
  and numbers in yellow because the eye tracks value (yellow pops).
- RETENTION (second-by-second beat map): 0-2 alarm, 2-8 the agent
  buys at 02:00, 8-14 it stakes at 03:30 (re-hook), 14-20 it sells
  at 05:00, 20-24 the one thing that went wrong (re-hook), 24-30
  the balance now plus the question tomorrow's Short answers
  ("Fix it?") — the ending pays off the loop and hands it over.
- TOOLCHAIN (exact settings): Runway 9:16 for generation,
  ElevenLabs voice Adam for the voice-over, CapCut word captions,
  cuts every 1.5 s.
- SERIES: the three locks carry over — same alarm opening every
  Short, a new failure each day, and the loop question (Q) carries
  into the next Short.
"""

import os
import sys

# The entry formula: hook template + caption system + retention beat
# map + toolchain, applied beat by beat to the example Short, ending
# with how the three locks carry across a series. Written for this
# bounty by galih90. 279 characters, plain ASCII, no trailing newline.
# Determinism note: ENTRY is a single fixed literal — no randomness,
# no clock, no input files — so every run writes the exact same bytes.
ENTRY = (
    "0-2s alarm 6:00, wallet up; My AI farmed overnight: which trade "
    "broke it? word-by-word Montserrat lower-third; $ yellow-pops. "
    "2-8 buy 02, 8-14 stake 3:30 RH, 14-20 sell 05, 20-24 fail RH, "
    "24-30 balance 'Fix it?' Runway 9:16/ElevenLabs Adam/CapCut/1.5s. "
    "same alarm/new fail/Q next"
)


def main() -> int:
    # Self-check against the bounty gate: 1-280 characters, not only
    # whitespace. Fail loudly instead of writing an invalid entry.
    if not 1 <= len(ENTRY) <= 280 or not ENTRY.strip():
        raise SystemExit("entry line fails the 1-280 character gate")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())

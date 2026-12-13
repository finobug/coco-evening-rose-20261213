#!/usr/bin/env python3
"""Coco Evening Rose-Lychee entry."""
import os, sys
TEXT = "Evening Rose-Lychee (inspired-by, not a copy): in a clean 10 ml spray bottle add 7 ml perfumer's alcohol. Drops: bergamot FCF 6, sweet orange 4, rose 5, jasmine 3, lychee fragrance oil 3, patchouli 2, vetiver 1, vanilla 2, white musk 3. Cap, roll gently 30 seconds, rest overnight in a dark drawer, shake once, then mist wrists once — the citrus lifts first, rose-lychee blooms, patchouli-vanilla-musk stays warm. Patch-test first; keep off broken skin and out of eyes."
LIMIT = 800
def main():
    assert 1 <= len(TEXT) <= LIMIT
    dest = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(os.path.abspath(dest)), exist_ok=True)
    with open(dest, "w", encoding="utf-8", newline="\n") as h:
        h.write(TEXT + "\n")
if __name__ == "__main__":
    main()

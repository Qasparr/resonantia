#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "The method of science, the aim of religion." — a
# claim about the paper trail is only as good as the search that
# backs it; this tool makes the search itself a filed artifact,
# so "the record does not say" is a measured statement, not a
# memory.
#
# paper_trail_search.py — the paper-trail digger of the
# 2026-12-07 forensic pass on two Gemini strikes ("Matches and
# Gold", Album I Track 1; "The Weight of the Water", Album II
# Track 1).
#
# THE QUESTION THIS TOOL ANSWERS: at which seats of the house
# record does a text ASSIGN a voice on either strike — who is
# said to carry the lead, the verses, the hook, the hum — and
# where do two seats part? It searches the seats the house
# keeps, in the order the house keeps them: the cycle docs
# (the senior formation law), the prompt packs (what the
# engine was actually handed), the intake papers (what the
# desk recorded at the door), the shop page (what the public
# credit says), and the voice registry (what the audit left
# open). Every hit is printed with its seat and line, so a
# parting between seats is visible at its coordinate.
#
# Date: VII day of December, Dies Lunae, Sol in Sagittarius,
#       Anno V:xii e.n. (2026 e.v.)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# Method of Science, Aim of Religion — Scientific Illuminism.
#
# MECHANISM (what the machine does, step by step):
#   1. Take a track key (matches | water) selecting a term set:
#      the persona names and seat-words of that coordinate.
#   2. Walk the fixed seat list for that track; for each file,
#      print every line carrying a term, with line number.
#   3. A seat with no hit prints NO HIT — the silence is part
#      of the evidence and is never left implicit.
# Runtime: python3 alone. Read-only; nothing is conformed,
# nothing is rewritten — the digger reports, the desk weighs.
# =====================================================================

import os
import sys

WS = os.path.expanduser("~/workspace")

# DOCTRINE: the seat list is the house's order of authority for
# a strike's formation — cycle doc first (the formation law),
# prompt pack second (the operative brief), intake third (the
# desk's record of the render), shop fourth (the public word),
# registry last (the audit's open coordinate).
SEATS = {
    "matches": [
        ("cycle doc", "resonance/docs/collabo-cycle/ALBUM-1.md"),
        ("prompt pack", "resonance/studio-runs/gemini-collabo-cycle/ALBUM-1-PROMPTS.md"),
        ("intake", "resonance/reference/gemini-matches-and-gold/INTAKE.md"),
        ("ear verdict", "resonance/reference/gemini-matches-and-gold/EAR-VERDICT.md"),
        ("manifest", "resonance/reference/gemini-matches-and-gold/manifest.json"),
        ("shop page", "bookshop/first-renders/index.html"),
        ("registry", "resonance/docs/VOICE-SIGNATURES.md"),
    ],
    "water": [
        ("cycle doc", "resonance/docs/collabo-cycle/ALBUM-2.md"),
        ("prompt pack", "resonance/studio-runs/gemini-collabo-cycle/ALBUM-2-PROMPTS.md"),
        ("intake", "resonance/reference/gemini-still-water/INTAKE.md"),
        ("ear verdict", "resonance/reference/gemini-still-water/EAR-VERDICT.md"),
        ("manifest", "resonance/reference/gemini-still-water/manifest.json"),
        ("shop page", "bookshop/first-renders/index.html"),
        ("registry", "resonance/docs/VOICE-SIGNATURES.md"),
    ],
}

# The seat-words of each coordinate: who could carry a part,
# and the verbs/nouns that assign a part to a carrier.
TERMS = {
    "matches": ["sol rey", "lead", "carries", "verse 1", "verse 2",
                "feature verse", "sage archer", "hook"],
    "water": ["noir", "lullaby", "hum", "carries", "hook",
              "verse 2", "verse 3", "whisper"],
}

# The track's own name, so a seat that speaks of OTHER tracks
# can be told from one that speaks of THIS one at read time.
TRACK_LINES = {
    "matches": ("season opener", "matches and gold", "track 1"),
    "water": ("still water", "weight of the water", "track 1"),
}


def dig(track):
    """MECHANISM: print every assigning line, seat by seat."""
    terms = TERMS[track]
    for seat_name, rel in SEATS[track]:
        path = os.path.join(WS, rel)
        print(f"=== SEAT: {seat_name} — {rel}")
        if not os.path.exists(path):
            print("    SEAT MISSING")
            continue
        hits = 0
        with open(path, encoding="utf-8", errors="replace") as fh:
            for lineno, line in enumerate(fh, 1):
                low = line.lower()
                if any(t in low for t in terms):
                    print(f"    L{lineno}: {line.rstrip()[:200]}")
                    hits += 1
        if hits == 0:
            print("    NO HIT — this seat assigns no voice here")


def main(argv):
    if len(argv) != 2 or argv[1] not in SEATS:
        print("usage: paper_trail_search.py matches|water", file=sys.stderr)
        return 2
    dig(argv[1])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

# 93 — Live, Love, and let Love, Live.

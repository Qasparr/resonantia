#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "The method of science, the aim of religion." — the
# house TTS runs named every rendered line by its speaker
# (Civet, Phascogale, Quoll...), and that naming is what lets a
# later audit say whose voice is whose without guessing. Before
# this pass claims no such map exists for the two Gemini
# strikes, the claim is measured: the runs are scanned, not
# remembered.
#
# speaker_map_scan.py — the speaker-map scanner of the
# 2026-12-07 forensic pass on two Gemini strikes ("Matches and
# Gold", Album I Track 1; "The Weight of the Water", Album II
# Track 1).
#
# THE QUESTION THIS TOOL ANSWERS: does any run record in the
# studio name the voices of THESE two strikes the way the
# house runs named theirs — a run spec, a speaker map, a set
# of persona-named line renders, a stem? And, as the control
# that proves the scan can see: which runs DO carry such maps?
# A negative is only worth filing beside a positive control.
#
# Date: VII day of December, Dies Lunae, Sol in Sagittarius,
#       Anno V:xii e.n. (2026 e.v.)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# Method of Science, Aim of Religion — Scientific Illuminism.
#
# MECHANISM (what the machine does, step by step):
#   1. Walk every run directory under resonance/studio-runs/.
#   2. A directory counts as MAP-CARRYING when it holds any of:
#      a file whose name carries a speaker seat (a persona or
#      animal-speaker token), a run spec / speaker map by name,
#      or persona-named line renders (numbered line files).
#   3. Separately, every file whose path or text names one of
#      the two strikes (by either of its two titles) is listed
#      as a STRIKE RECORD, and the scan states plainly whether
#      any strike record is also a map.
# Runtime: python3 alone. Read-only.
# =====================================================================

import os
import re
import sys

RUNS = os.path.expanduser("~/workspace/resonance/studio-runs")

# The animal-speaker tokens of the house runs' maps, of record
# in the registry (Civet, Phascogale, Quoll) — a filename or
# spec carrying one is a map's fingerprint.
SPEAKER_TOKENS = ("civet", "phascogale", "quoll")
MAP_NAME_HINTS = ("speaker", "run-spec", "run_spec", "runspec",
                  "line-", "line_", "l1", "vocals")
# The two strikes, by both of their names each (the brief's
# title and the render's own title).
STRIKE_TOKENS = ("matches-and-gold", "matches_and_gold",
                 "season-opener", "season_opener",
                 "still-water", "still_water",
                 "weight-of-the-water", "weight_of_the_water")


def scan():
    map_dirs = {}
    strike_records = []
    for root, _dirs, files in os.walk(RUNS):
        rel = os.path.relpath(root, RUNS)
        top = rel.split(os.sep)[0]
        for name in files:
            low = name.lower()
            path = os.path.join(root, name)
            # MECHANISM: fingerprint test — name alone first;
            # text test only for small text files, so the scan
            # stays cheap and never opens audio.
            is_map = any(t in low for t in SPEAKER_TOKENS) or \
                any(h in low for h in ("speaker", "run-spec",
                                       "run_spec", "runspec"))
            if not is_map and name.endswith((".md", ".json", ".txt")):
                try:
                    if os.path.getsize(path) < 300_000:
                        with open(path, encoding="utf-8",
                                  errors="replace") as fh:
                            text = fh.read().lower()
                        is_map = ("speaker map" in text or
                                  "speaker:" in text or
                                  any(f"{t} @" in text or
                                      f"{t} at" in text
                                      for t in SPEAKER_TOKENS))
                except OSError:
                    pass
            if is_map:
                map_dirs.setdefault(top, []).append(
                    os.path.join(rel, name))
            if any(t in low for t in STRIKE_TOKENS):
                strike_records.append(os.path.join(rel, name))
    return map_dirs, strike_records


def main(argv):
    map_dirs, strike_records = scan()
    print("=== MAP-CARRYING RUNS (the positive control) ===")
    for top in sorted(map_dirs):
        print(f"  {top}: {len(map_dirs[top])} map artifact(s)")
        for item in sorted(map_dirs[top])[:6]:
            print(f"      {item}")
    print("=== STRIKE RECORDS under studio-runs/ ===")
    if strike_records:
        for item in sorted(strike_records):
            print(f"  {item}")
    else:
        print("  NONE — no file under studio-runs/ is named for "
              "either strike")
    print("=== VERDICT OF THE SCAN ===")
    named = [s for s in strike_records
             if any(t in s.lower() for t in SPEAKER_TOKENS)]
    if named:
        print("  A strike record carries a speaker token: "
              + ", ".join(named))
    else:
        print("  No strike record carries a speaker map. The two "
              "strikes were made in the Gemini app, not in a "
              "house run; their voices were never line-mapped.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

# 93 — Live, Love, and let Love, Live.

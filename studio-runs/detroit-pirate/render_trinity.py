#!/usr/bin/env python3
"""
93

    "Loot, Twerk, and Booty — Noun, Adverb, verb — seal as 77."

A DETROIT PIRATE [BOOTY TWERK MIX] — THE TRINITY CHANT SEAT
(2026-12-08): the founder's coinage of 17:51 EST struck as a
chant — LOOT · TWERK · BOOTY, one bar, Qasparr's chant seat
with Qveen Bee's alto harmony above it — and bloomed upward
to the Production Gate (IV-01) as the hook-architecture
candidate. Whether it carries the hook is the founder's ear
to judge on the strike; this script renders the candidate,
it does not seat it. The mix stage strikes two masters:
A (of record, the locked 93 bars) and B (the trinity variant,
the chant at the head of each hook) — the ear chooses.

    Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
    (Greek, -ARR, All Rights Reserved, Without Prejudice)
    VIII day of December, Dies Martis, Sol in Sagittarius,
    Anno V:xii e.n. (2026 e.v.)

    Classification: Enterprise • Educational • Research & Development
    Method of Science, Aim of Religion.

    Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
    All Rights Reserved, Without Prejudice. Right of claim hereby
    reserved and coined under the authority of the Living Man.
    Built under the TST Constitution, wearing -ARRMOOR.

93 — Live, Love, and let Love, Live.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from resonance.studio import diffsinger as ds  # noqa: E402

import lyrics  # noqa: E402

HERE = Path(__file__).resolve().parent
MORAE = [[["l", "uw", "t"]], [["t", "w", "er", "k"]],
         [["b", "uw"], ["t", "iy"]]]
FLAT = [m for word in MORAE for m in word]


def line(speaker, base, lid):
    durs = [lyrics.BEAT * 0.9, lyrics.BEAT * 0.9,
            lyrics.BEAT * 0.95, lyrics.BEAT * 0.95]
    notes = [{"midi": base + s, "dur": round(d, 4)}
             for s, d in zip([0, 0, 3, 3], durs)]
    return {"id": lid, "lang": "en", "speaker": speaker,
            "text": "loot twerk booty", "morae": FLAT,
            "notes": notes, "offset": 0.0}


def main():
    out = HERE / "lines" / "trinity"
    if (out / "line.wav").exists():
        print("trinity chant already standing")
        return
    spec = {"title": "THE 77 PIRATE TRINITY — chant seat — Bleats TTS",
            "lines": [line("Civet", 45, "trinity-lead")],
            "pitch_path": lyrics.PITCH_PATHS["QASPARR"],
            "assembly_file": "line.wav"}
    ds.render(spec, out, log=lambda *a: None)
    spec2 = {"title": "THE 77 PIRATE TRINITY — alto harmony — Bleats TTS",
             "lines": [line("Quoll", 57, "trinity-alto")],
             "pitch_path": lyrics.PITCH_PATHS["QVEEN"],
             "assembly_file": "line.wav"}
    ds.render(spec2, HERE / "lines" / "trinity-alto",
              log=lambda *a: None)
    print("trinity chant rendered (lead + alto)")


if __name__ == "__main__":
    main()

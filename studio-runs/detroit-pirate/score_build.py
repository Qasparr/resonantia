#!/usr/bin/env python3
"""
93

    "Detroit ninety-one — Liberty ninety-one — same lady."

A DETROIT PIRATE [BOOTY TWERK MIX] — THE SHEET (2026-12-08):
the third lock of the KRS Blueprint order — the vocal score
generated from the locked lyrics, BEFORE any voice is struck
(the house's score-first law). Outputs: the ABC sheet (the
embed road's text), the MIDI (the file-form sheet), and a
desk-rendered plate (piano-roll) for the embed — a plate of
the sheet, printed as one, NOT an engraving: LilyPond does
not stand on this host, so the Lex Stellarrvm Familia
engraving seat prints its limitation here, per the Sheets
Rule, rather than a substitution being smuggled in.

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

import json
from pathlib import Path

import mido

import lyrics

HERE = Path(__file__).resolve().parent
NAMES = ["C", "^C", "D", "^D", "E", "F", "^F", "G", "^G", "A", "^A", "B"]


def abc_name(midi):
    name = NAMES[midi % 12]
    octv = midi // 12 - 1  # ABC: C4 = C (middle C = MIDI 60 -> "C")
    if octv >= 5:
        return name.lower() + "'" * (octv - 5)
    if octv == 4:
        return name
    if octv == 3:
        return name + ","
    return name + "," * (4 - octv)


def main():
    specs = [lyrics.bar_spec(b) for b in lyrics.BARS]
    # ---- ABC sheet
    lines = ["X:1", "T:A Detroit Pirate [Booty Twerk Mix] — vocal score",
             "C:Ghost bars by Lilith for Qasparr (GHOST)",
             "M:4/4", "L:1/32", f"Q:1/4={int(lyrics.BPM)}", "K:Dmin",
             "%% — 93 bars — tongues dance within the verse — -ARRMOOR —"]
    for bar, spec in zip(lyrics.BARS, specs):
        cells = []
        for n in spec["notes"]:
            units = int(round(n["dur"] / lyrics.BEAT / 0.125))
            cells.append(f"{abc_name(n['midi'])}{units}")
        lines.append(" ".join(cells) + " |")
    abc = "\n".join(lines) + "\n"
    (HERE / "detroit-pirate-vocal-score.abc").write_text(abc)
    # ---- MIDI sheet (one track per voice seat)
    mid = mido.MidiFile(ticks_per_beat=480)
    mid.tracks.append(mido.MidiTrack())
    mid.tracks[0].append(mido.MetaMessage(
        "set_tempo", tempo=mido.bpm2tempo(lyrics.BPM), time=0))
    tracks = {}
    for bar, spec in zip(lyrics.BARS, specs):
        voice = bar[2]
        if voice not in tracks:
            tr = mido.MidiTrack()
            tr.append(mido.MetaMessage("track_name", name=voice, time=0))
            mid.tracks.append(tr)
            tracks[voice] = [tr, 0.0]  # track, cursor seconds
        tr, cursor = tracks[voice]
        start = (bar[0] - 1) * lyrics.BAR_S
        delta = int(round((start - cursor) * 480 / lyrics.BEAT))
        first = True
        for n in spec["notes"]:
            d = delta if first else 0
            tr.append(mido.Message("note_on", note=n["midi"],
                                   velocity=88, time=d))
            tr.append(mido.Message(
                "note_off", note=n["midi"], velocity=0,
                time=int(round(n["dur"] * 480 / lyrics.BEAT))))
            first = False
        tracks[voice][1] = start + sum(n["dur"] for n in spec["notes"])
    mid.save(str(HERE / "detroit-pirate-vocal-score.mid"))
    # ---- desk plate (piano-roll) via PIL
    from PIL import Image, ImageDraw
    W, H = 2480, 350
    img = Image.new("RGB", (W, H), (10, 8, 16))
    dr = ImageDraw.Draw(img)
    lo, hi = 40, 76
    for bar, spec in zip(lyrics.BARS, specs):
        x0 = (bar[0] - 1) / 93 * W
        t = (bar[0] - 1) * lyrics.BAR_S
        for n in spec["notes"]:
            x = (t / (93 * lyrics.BAR_S)) * W
            wdt = max(2, n["dur"] / (93 * lyrics.BAR_S) * W)
            y = H - (n["midi"] - lo) / (hi - lo) * (H - 30) - 15
            col = {"QASPARR": (212, 175, 55), "QVEEN": (155, 89, 182),
                   "ARCHER": (80, 200, 120),
                   "WHISPER": (140, 140, 160)}[bar[2]]
            dr.rectangle([x, y - 3, x + wdt, y + 3], fill=col)
            t += n["dur"]
        dr.line([x0, 0, x0, H], fill=(40, 36, 52))
    dr.text((18, 10), "A DETROIT PIRATE — VOCAL SCORE PLATE "
            "(desk-rendered piano roll; engraving seat: LilyPond "
            "not on host — printed limitation)", fill=(230, 220, 200))
    img.save(str(HERE / "score-plate.png"))
    meta = {"bars": len(specs),
            "notes": sum(len(s["notes"]) for s in specs),
            "abc_sha_note": "sheet of record: .abc + .mid in this folder"}
    (HERE / "score.json").write_text(json.dumps(meta, indent=1))
    print(json.dumps(meta))


if __name__ == "__main__":
    main()

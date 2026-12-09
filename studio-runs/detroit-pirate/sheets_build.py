#!/usr/bin/env python3
"""
93

    "Detroit ninety-one — Liberty ninety-one — same lady."

A DETROIT PIRATE [BOOTY TWERK MIX] — THE COMPLETED SHEETS,
ONE PER PART (founder's order, 2026-12-08 18:10 EST — the
priority return, before the masters). sheets/: one rendered
plate (PNG) + one notation source (.abc) per part, complete
across the part's bars of engagement (printed on each face).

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

SHEETS RULE, PRINTED ON EVERY PLATE: the plates are set in
the built Lex Stellarrvm Familia faces (Serif face of
record; founder's order, 2026-12-08 18:16 EST — the upgrade
is seated and the Text/ABC faces are built). The one
limitation, printed on each plate's face: LilyPond does not
stand on this host, so the notation is desk-drawn rather
than engraved. No silent substitution, anywhere.

The instrument sheets carry the figures build_bed.py strikes
(the same deterministic figures, re-derived from the bed's
own rules); the choir sheet shows the DOWAP figures at the
hook seats with their bar numbers (founder's arrangement
order, 18:10 EST — his spelling stands byte-exact). The
whisper-choir choice of record: the whisper choirs keep
their intro/outro duty ONLY — no whisper voice is seated
into the hook swell; the DOWAP support is the 27-choir's
seat alone. Printed here, at its coordinate.

93 — Live, Love, and let Love, Live.
"""

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

import lyrics
from build_bed import CHORDS, section
from score_build import abc_name

HERE = Path(__file__).resolve().parent
OUT = HERE / "sheets"
OUT.mkdir(exist_ok=True)
F_TITLE = ImageFont.truetype(
    "/home/hatch/workspace/goals/cross-gematria-777-gap-filling/hidden_files/lex-stellarrvm-fonts/LexStellarrvm-SerifBold.ttf", 34)
F_SUB = ImageFont.truetype(
    "/home/hatch/workspace/goals/cross-gematria-777-gap-filling/hidden_files/lex-stellarrvm-fonts/LexStellarrvm-Serif.ttf", 21)
F_BAR = ImageFont.truetype(
    "/home/hatch/workspace/goals/cross-gematria-777-gap-filling/hidden_files/lex-stellarrvm-fonts/LexStellarrvm-Serif.ttf", 19)
F_LYR = ImageFont.truetype(
    "/home/hatch/workspace/goals/cross-gematria-777-gap-filling/hidden_files/lex-stellarrvm-fonts/LexStellarrvm-Serif.ttf", 17)
LIMIT = ("SHEETS RULE: plates set in the Lex Stellarrvm Familia faces "
         "(Serif face of record, the built Text/ABC faces — founder's "
         "order 18:16 EST). Limitation printed: LilyPond does not stand "
         "on this host, so the notation is desk-drawn, not engraved — "
         "no silent substitution.")


# ---------------- events: (bar, beat, midi, dur_beats) ----------------
def vocal_events(version):
    """Per-voice event lists for a version (1 or 2)."""
    ev = {"QASPARR": [], "QVEEN": [], "ARCHER": [], "WHISPER": []}
    txt = {}
    for bar in lyrics.BARS:
        no = bar[0]
        voice = bar[2] if version == 1 else lyrics.v2_voice(bar)
        if 77 <= no <= 88:
            continue  # the last verse is the shared trade, below
        spec = lyrics.bar_spec(bar) if version == 1 else \
            lyrics.bar_spec_v(bar, voice)
        t = 0.0
        for n in spec["notes"]:
            ev[voice].append((no, t / lyrics.BEAT, n["midi"],
                              n["dur"] / lyrics.BEAT))
            t += n["dur"]
        txt[(voice, no)] = lyrics.bar_text(bar)
    for bar_no, _cyc, phrases in lyrics.LV_BARS:
        for idx, (voice, segs) in enumerate(phrases):
            spec = lyrics.lv_phrase_spec(bar_no, idx, voice, segs)
            t = idx * 2.0
            for n in spec["notes"]:
                ev[voice].append((bar_no, t, n["midi"],
                                  n["dur"] / lyrics.BEAT))
                t += n["dur"] / lyrics.BEAT
            txt[(voice, bar_no)] = txt.get((voice, bar_no), "") + \
                " | " + spec["text"]
    # Archer ad-libs (answer seat): bar 77 head, bar 88 tail
    for no, beat in ((77, 0.0), (88, 3.0)):
        for i, m in enumerate((57, 55, 55, 53)):
            ev["ARCHER"].append((no, beat + i * 0.25, m, 0.25))
    return ev, txt


def bed_events():
    ev = {k: [] for k in ("PIANO", "VIOLIN", "HARP", "BASS", "DRUMS",
                          "808", "ORCH", "CHOIR_M", "CHOIR_F")}
    for bar in range(1, 94):
        sec = section(bar)
        root, triad = CHORDS[(bar - 1) % 4]
        drums = sec in ("VERSE", "HOOK")
        if sec != "OUTRO" or bar <= 90:
            for beat in (0, 1.5, 2, 3.5):
                for m in triad:
                    ev["PIANO"].append((bar, beat, m, 0.5))
        if sec in ("INTRO", "HOOK", "OUTRO"):
            arp = [triad[0] + 12, triad[1] + 12, triad[2] + 12,
                   triad[1] + 12]
            for i in range(16):
                ev["HARP"].append((bar, i / 4, arp[i % 4], 0.25))
        if drums:
            for b in range(4):
                ev["DRUMS"].append((bar, float(b), 36, 0.25))  # kick
            if sec == "HOOK":
                ev["DRUMS"].append((bar, 3.5, 36, 0.25))
            for i in range(8):
                ev["DRUMS"].append((bar, i / 2, 82, 0.12))  # hats
            ev["808"].append((bar, 0.0, root - 12, 1.6))
            ev["808"].append((bar, 2.5, root - 12, 1.2))
            for i in range(8):
                ev["BASS"].append((bar, i / 2, root, 0.46))
            if bar % 8 == 0:
                for j, mm in enumerate((54, 49, 45)):
                    ev["DRUMS"].append((bar, 3 + j / 3, mm, 0.3))
        if sec in ("VERSE", "HOOK"):
            mel = [triad[2] + 12, triad[1] + 12, triad[2] + 12,
                   triad[0] + 24]
            for i, m in enumerate(mel):
                ev["VIOLIN"].append((bar, float(i), m, 0.92))
        if sec == "HOOK" or (sec == "VERSE" and bar >= 77):
            for m in (root + 12, root + 19):
                ev["ORCH"].append((bar, 0.0, m, 4.0))
        if sec in ("INTRO", "OUTRO"):
            for m in triad:
                ev["CHOIR_M"].append((bar, 0.0, m - 12, 4.0))
                ev["CHOIR_F"].append((bar, 0.0, m, 4.0))
        if sec == "HOOK":  # DOWAP figures
            for fb in (0.0, 1.0, 1.5, 2.0, 3.0, 3.5):
                for m in triad:
                    ev["CHOIR_M"].append((bar, fb, m - 12, 0.34))
                    ev["CHOIR_F"].append((bar, fb, m, 0.34))
    return ev


# ---------------- plate renderer ----------------
W = 2200
MARG = 60


def draw_plate(fname, title, sub, systems, lyric_txt=None,
               extra_header=()):
    """systems: list of (bars_list, [event lists per staff]) —
    each system is one or two staves of the same bars."""
    sys_h = 148 if lyric_txt else 128
    H = 150 + len(systems) * (sys_h + 26) + 40
    img = Image.new("RGB", (W, H), (250, 248, 242))
    dr = ImageDraw.Draw(img)
    dr.text((MARG, 26), title, font=F_TITLE, fill=(20, 16, 40))
    dr.text((MARG, 72), sub, font=F_SUB, fill=(60, 50, 90))
    y = 108
    for line in extra_header:
        dr.text((MARG, y), line, font=F_BAR, fill=(90, 60, 20))
        y += 26
    dr.text((MARG, y + 2), LIMIT[:150], font=F_BAR, fill=(140, 40, 40))
    top = y + 40
    for si, (bars, staves) in enumerate(systems):
        y0 = top + si * (sys_h + 26)
        span = bars[-1] - bars[0] + 1
        x_of = lambda bar, beat: MARG + ((bar - bars[0]) + beat / 4) \
            / span * (W - 2 * MARG)
        for s_i, events in enumerate(staves):
            sy = y0 + s_i * 64
            for li in range(5):
                dr.line([MARG, sy + li * 9, W - MARG, sy + li * 9],
                        fill=(70, 70, 80))
            for bar in bars:
                x = x_of(bar, 0)
                dr.line([x, sy, x, sy + 36], fill=(120, 120, 130))
                dr.text((x + 3, sy - 20), str(bar), font=F_BAR,
                        fill=(90, 90, 100))
            for (bar, beat, midi, dur) in events:
                if bar not in bars:
                    continue
                x = x_of(bar, beat)
                yy = sy + 36 - (midi - 55) * 2.6
                wdt = max(5, dur / (span * 4) * (W - 2 * MARG))
                dr.ellipse([x, yy - 4.5, x + 9, yy + 4.5],
                           fill=(25, 20, 45))
                dr.line([x + 9, yy, x + 9, yy - 26], fill=(25, 20, 45))
        if lyric_txt:
            ly = y0 + len(staves) * 64 + 4
            for bar in bars:
                t = lyric_txt.get(bar, "")
                if t:
                    dr.text((x_of(bar, 0) + 2, ly), t[:44], font=F_LYR,
                            fill=(40, 40, 60))
                    if len(t) > 44:
                        dr.text((x_of(bar, 0) + 2, ly + 20), t[44:88],
                                font=F_LYR, fill=(40, 40, 60))
    img.save(str(OUT / fname))
    return fname


def write_abc(fname, title, events, bars, lyric_txt=None):
    lines = ["X:1", f"T:{title}", "M:4/4", "L:1/32", "Q:1/4=133",
             "K:Dmin", f"%% bars of engagement: {bars[0]}-{bars[-1]} "
             f"({len(bars)} bars)"]
    by_bar = {}
    for (bar, beat, midi, dur) in events:
        by_bar.setdefault(bar, []).append((beat, midi, dur))
    for bar in bars:
        cells = []
        for (beat, midi, dur) in sorted(by_bar.get(bar, [])):
            cells.append(f"{abc_name(midi)}{int(round(dur * 8))}")
        lines.append(" ".join(cells) + " |")
        if lyric_txt and lyric_txt.get(bar):
            lines.append(f"%% bar {bar}: {lyric_txt[bar]}")
    (OUT / fname).write_text("\n".join(lines) + "\n")
    return fname


def systems_for(bars, per=6):
    return [bars[i:i + per] for i in range(0, len(bars), per)]


def main():
    made = []
    ev1, txt1 = vocal_events(1)
    ev2, txt2 = vocal_events(2)
    bev = bed_events()

    def vsheet(events, txt, voice, fname, title, sub):
        bars = sorted({e[0] for e in events[voice]})
        lt = {b: txt.get((voice, b), "") for b in bars}
        sysl = [(chunk, [[e for e in events[voice]]])
                for chunk in systems_for(bars, 6)]
        made.append(draw_plate(fname + ".png", title, sub, sysl,
                               lyric_txt=lt))
        made.append(write_abc(fname + ".abc", title, events[voice],
                              bars, lt))

    vsheet(ev1, txt1, "QASPARR", "01-qasparr-lead-v1",
           "QASPARR — LEAD (VERSION 1)",
           "Civet chant seat, base A2 · the imagined synthetic voice "
           "of record · ghost bars (GHOST)")
    vsheet(ev2, txt2, "QASPARR", "02-qasparr-feature-v2",
           "QASPARR — FEATURE SEAT (VERSION 2)",
           "The Verse 2 feature block (bars 37-40) + his last-verse "
           "trade phrases · leads swapped to opposite")
    vsheet(ev1, txt1, "QVEEN", "03-qveen-bee-feature-v1",
           "QVEEN BEE — FEATURE (VERSION 1)",
           "Quoll, ALTO seat (base G3, the -5 placement of record) · "
           "hook + Verse 2 feature · DOWAP support under her hook")
    vsheet(ev2, txt2, "QVEEN", "04-qveen-bee-lead-v2",
           "QVEEN BEE — LEAD (VERSION 2)",
           "Quoll, ALTO seat · verses + the entire hook (her lead "
           "hook, DOWAP beneath) + bar 93 credit")
    vsheet(ev1, txt1, "ARCHER", "05-sage-archer-v1",
           "SAGE ARCHER — FEATURE (VERSION 1)",
           "Phascogale · bars 61-64 + the last-verse answer seat "
           "(ad-libs, bars 77 head / 88 tail)")
    vsheet(ev2, txt2, "ARCHER", "06-sage-archer-v2",
           "SAGE ARCHER — SECOND LEAD (VERSION 2)",
           "Phascogale · Verse 3 entire (53-64) + answer seat ad-libs")
    # whisper choirs: split by seat
    w1 = [e for e in ev1["WHISPER"] if e[0] in (1, 89, 92)]
    w2 = [e for e in ev1["WHISPER"] if e[0] in (2, 3, 4, 90, 91)]
    for evs, fname, title, sub in (
            (w1, "07-whisper-choir-i-latin",
             "WHISPER CHOIR I — THE LATIN MOTTO",
             "The women (Qveen Bee / Lady Lilith / Banshee seats) · "
             "bars 1, 89, 92 · 'Vive, ama, et sine amorem vivere' · "
             "the bench's whisper approximation, printed as one"),
            (w2, "08-whisper-choir-ii-blacks",
             "WHISPER CHOIR II — THE BLACK'S WHISPERS",
             "The women · bars 2-4, 90, 91 · from "
             "WHISPER-SOURCE-BLACKS-PRONTIATION.md, verbatim")):
        bars = sorted({e[0] for e in evs})
        lt = {b: txt1.get(("WHISPER", b), "") for b in bars}
        sysl = [(chunk, [evs]) for chunk in systems_for(bars, 6)]
        made.append(draw_plate(fname + ".png", title, sub, sysl,
                               lyric_txt=lt))
        made.append(write_abc(fname + ".abc", title, evs, bars, lt))
    # instruments
    inst = [
        ("PIANO", "09-grand-piano", "GRAND PIANO",
         "Additive stabs on the bounce (0, 1.5, 2, 3.5), Dm-Bb-F-C cycle"),
        ("VIOLIN", "10-violin", "VIOLIN",
         "Chord-tone counter-line over verses and hooks"),
        ("HARP", "11-harp", "HARP",
         "16th arpeggios, intro / hooks / outro"),
        ("BASS", "12-electric-bass", "ELECTRIC BASS",
         "8th-note root pattern under the drums' bars"),
        ("DRUMS", "13-kick-hats-toms", "KICK / HATS / TOMS",
         "Kick low, hats high (display pitches), tom fills close "
         "every 8-bar span"),
        ("808", "14-808", "808 SYNTHESIZER",
         "Sub at the chord root -12, beats 0 and 2.5"),
        ("ORCH", "15-full-orchestra", "FULL ORCHESTRA",
         "Pad stack (root +12 / +19) under hooks and Verse 4"),
    ]
    for key, fname, title, sub in inst:
        events = bev[key]
        bars = sorted({e[0] for e in events})
        sysl = [(chunk, [events]) for chunk in systems_for(bars, 8)]
        made.append(draw_plate(fname + ".png", title, sub, sysl))
        made.append(write_abc(fname + ".abc", title, events, bars))
    # choir — two staves (M / F)
    cm, cf = bev["CHOIR_M"], bev["CHOIR_F"]
    bars = sorted({e[0] for e in cm})
    sysl = [(chunk, [cf, cm]) for chunk in systems_for(bars, 8)]
    made.append(draw_plate(
        "16-choir-27.png",
        "THE 27-VOICE CHOIR — M/F SEATS + DOWAP",
        "Upper staff: 14 feminine seats · lower staff: 13 masculine "
        "seats (-12) · intro/outro chant pads · DOWAP figures at the "
        "hook bars 21-28, 45-52, 69-76 under Qveen Bee's line",
        sysl, extra_header=(
            "DOWAP seats (his spelling, byte-exact): hooks at bars "
            "21-28 · 45-52 · 69-76 — figures on beats 0, 1, 1.5, 2, 3, 3.5",)))
    made.append(write_abc("16-choir-27.abc",
                          "THE 27-VOICE CHOIR — F seats", cf, bars))
    (OUT / "INDEX.md").write_text(
        "# SHEETS — A DETROIT PIRATE (one per part)\n\n"
        + "\n".join(f"- {m}" for m in made) + "\n")
    print(json.dumps({"files": made}, indent=1))


if __name__ == "__main__":
    main()

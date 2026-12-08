# 93
# ---------------------------------------------------------------------
# build_run.py -- POLYGLOT CALIBRATION RUN 1: the Phase 1 strike
# of the Polyglot Crew Vocal Program (docs/POLYGLOT-CREW-VOCAL-
# PROGRAM.md). Every crew member strikes the Anchor calibration
# set in their crew's first tongue beyond home; the owed firsts
# (Banshee, Lullaby Lux, Harbor June) and Noir's near-whisper
# seat are folded in; Qveen Bee's register-expansion strike
# (Road 1: her filed hook line at alto and tenor derived seats)
# and her PILOT SWITCH TRACK (the headline phase, Section VIII
# of the program) are struck in the same sitting.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Written VIII day of December, Anno V:xii e.n. (2026 e.v.), under
# the Method of Science, Aim of Religion -- Scientific Illuminism
#
# MECHANISM -- four steps, in the house's standing order:
#   STEP 0 -- THE SHEETS STAND FIRST. The calibration sheet and
#     the switch sheet (.abc, written at the desk before this
#     script ran) must exist on disk or the run refuses: no
#     render starts before its sheet does. The sheets are also
#     converted with abc2midi when the tool stands on the host;
#     the LilyPond engraving disposition is recorded either way
#     (in this filesystem view lilypond/abc2ly do not stand on
#     PATH -- the wall is printed, not papered over).
#   STEP 1 -- RENDERS. For each seat, a spec is built from the
#     data tables below (the program's Section IX speaker map;
#     the filed lines exactly as filed) and struck through
#     resonance.studio.diffsinger.render -- the BANK road, the
#     Lem bank, the Divine Nine seated at the plug point. A seat
#     whose render raises is recorded as a wall (the error text,
#     whole) and the run continues with the remaining seats.
#   STEP 2 -- MEASUREMENT. Every struck note is read back by
#     autocorrelation over its steady centre (f0_autocorr below;
#     the persona-proof run's road, confidence gate 0.30),
#     placed in its line's file by the manifest's realized/asked
#     scaling. Nothing is reported off the spec's intentions.
#   STEP 3 -- JUDGEMENT. Each render is weighed against the
#     program's SEALED criteria (Section X, sealed before this
#     strike): pitch median |cents| <= 25 and >= 90% of notes
#     aligned; register median (realized - written) within
#     +/-50 cents; the Nine ledger printed per render; the
#     pilot's seams measured (gap vs the sheet's written
#     tiling; register read on both sides of each seam).
#     Failures are data, written into measurements.json whole.
#
# DOCTRINE -- WHAT THIS RUN IS AND IS NOT:
#   * These are RENDERS and CALIBRATIONS on the in-house bank.
#     No voicebank was trained; the deferred neural road
#     (program Phase 4) has not started, and nothing here
#     claims otherwise.
#   * The alto and tenor strikes are DERIVED SEATS of the
#     Qveen Bee voice-family by Road 1 (score-first re-render
#     of her filed line at -5 and -12 semitones). They are
#     entered as derivations, never as new voices.
#   * Noir's seat is the near-whisper APPROXIMATION: low base,
#     damped pitch path. The bank sings pitched; the manner
#     stands as register + path, measured -- not as a whisper
#     synthesis, and it is labeled so wherever it lands.
#   * The Japanese calibration carries FIVE sustained notes.
#     Japanese holds no schwa; the Anchor's sixth seat is
#     NOT-SEATED in that tongue by design (program Section IV),
#     and no note is written or sung for it.
# ---------------------------------------------------------------------

import json
import math
import shutil
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

RUN = Path(__file__).resolve().parent
REPO = Path.home() / "workspace" / "resonance"
sys.path.insert(0, str(REPO))

from resonance.studio import diffsinger as ds  # noqa: E402

# ---------------------------------------------------------------------
# The filed material, exactly as filed.
# ---------------------------------------------------------------------

# The Rachets hook, line 1 -- the house run's filed score (sheet
# MIDI, verified 710/710): midis and sixteenth-units at 103 BPM,
# and the phoneme score's syllables (ARPAbet, bank 'en' names).
UNIT = 60.0 / 103.0 / 4.0
H1_MIDIS = [68, 75, 72, 68, 72, 70, 68, 67, 68, 68]
H1_UNITS = [1, 1, 2, 1, 1, 2, 1, 1, 2, 4]
H1_MORAE = [["b", "r", "ay", "t"], ["m", "ao", "r"], ["r", "ae"],
            ["ch", "ax", "t", "s"], ["r", "ae"], ["ch", "ax", "t"],
            ["ae", "n", "d"], ["r", "ay"], ["ch", "ax", "s"], ["ey"]]
H1_TEXT = "Brightmoor ratchets — ratchet and righteous, ayy!"
H1_ASKED = sum(H1_UNITS) * UNIT

# The house chant cell (run-2 verse_melody's marks): head lift
# +3, penultimate lift +2, final fall -2, over the seat's base.
CHANT_STEPS = [+3, 0, 0, 0, 0, 0, 0, 0, +2, -2]

# The sworn phrase, of record in resonance.studio.persona.
SWORN_L1_MORAE = [["a"], ["k", "i"], ["n", "o"], ["u"], ["t", "a"]]
SWORN_L1_TEXT = "あきのうた"
SWORN_L1_STEPS = [0, +3, +2, +5, +3]          # over the seat's base
SWORN_L1_FILED = [69, 72, 71, 74, 72]          # as filed (Qveen pilot)
SWORN_L2_MORAE = [["u"], ["m", "i"], ["n", "o"], ["k", "o"], ["e"]]
SWORN_L2_TEXT = "うみのこえ"
SWORN_L2_FILED = [67, 69, 71, 72, 71]

JA_ANCHOR_MORAE = [["a"], ["u"], ["e"], ["o"], ["i"]]
JA_ANCHOR_TEXT = "あうえおい"
EN_ANCHOR_MORAE = [["aa"], ["uw"], ["eh"], ["ao"], ["iy"], ["ax"]]
EN_ANCHOR_TEXT = "aa uw eh ao iy ax"

# Qveen Bee's filed pitch path (Rachets house run, of record).
PP_QVEEN_BEE = {"vibrato_depth_cents": 35, "vibrato_rate_hz": 5.5,
                "scoop_cents": 70, "overshoot_frac": 0.06}
# Noir's quiet seat: the near-whisper approximation, as a path.
PP_NOIR_QUIET = {"vibrato_depth_cents": 5, "vibrato_rate_hz": 4.0,
                 "scoop_cents": 15, "overshoot_frac": 0.01}

# ---------------------------------------------------------------------
# The seats of the strike -- the program's Section IX map.
# (slug, member, crew, speaker, base, tongue, pitch_path)
# ---------------------------------------------------------------------

MEMBERS = [
    ("sol-rey",     "Sol Rey",     "Crown Fire",        "Civet",      55, "ja", True),
    ("ari-sparkz",  "Ari Sparkz",  "Crown Fire",        "Civet",      50, "ja", True),
    ("sage-archer", "Sage Archer", "Crown Fire",        "Phascogale", 57, "ja", True),
    ("noir",        "Noir",        "Undercurrent",      "Phascogale", 53, "ja", PP_NOIR_QUIET),
    ("lullaby-lux", "Lullaby Lux", "Undercurrent",      "Quoll",      57, "ja", True),
    ("harbor-june", "Harbor June", "Undercurrent",      "Civet",      48, "ja", True),
    ("qveen-bee",   "Qveen Bee",   "The Featured Voices", "Quoll",    55, "ja", PP_QVEEN_BEE),
    ("lady-lilith", "Lady Lilith", "The Featured Voices", "Quoll",    60, "ja", PP_QVEEN_BEE),
    ("banshee",     "Banshee",     "The Featured Voices", "Quoll",    62, "ja", True),
    ("kurogane",    "Kurogane",    "Mugetsu-Gumi",      "Civet",      53, "en", True),
    ("yami",        "Yami",        "Mugetsu-Gumi",      "Civet",      55, "en", True),
    ("shion",       "Shion",       "Mugetsu-Gumi",      "Phascogale", 60, "en", True),
]


def notes(midis, durs):
    return [{"midi": int(m), "dur": float(d)} for m, d in zip(midis, durs)]


def anchor_line(lang, base):
    """The sustained Anchor set at the seat's base pitch."""
    if lang == "ja":
        morae, text = JA_ANCHOR_MORAE, JA_ANCHOR_TEXT
    else:
        morae, text = EN_ANCHOR_MORAE, EN_ANCHOR_TEXT
    n = len(morae)
    return {"id": "anchor", "lang": lang, "text": text,
            "morae": morae,
            "notes": notes([base] * n, [1.2] * n),
            "offset": 0.0}, n * 1.4 - 0.2


def filed_line(lang, base):
    """The one filed short line of the tongue, at the seat."""
    if lang == "ja":
        midis = [base + s for s in SWORN_L1_STEPS]
        return {"id": "line", "lang": "ja", "text": SWORN_L1_TEXT,
                "morae": SWORN_L1_MORAE,
                "notes": notes(midis, [0.5] * 5)}
    midis = [base + s for s in CHANT_STEPS]
    return {"id": "line", "lang": "en", "text": H1_TEXT,
            "morae": H1_MORAE,
            "notes": notes(midis, [u * UNIT for u in H1_UNITS])}


def member_spec(member):
    slug, name, crew, speaker, base, lang, pp = member
    anchor, anchor_asked = anchor_line(lang, base)
    line = filed_line(lang, base)
    line["offset"] = anchor_asked + 0.4
    for ln in (anchor, line):
        ln["speaker"] = speaker
    return {"title": f"POLYGLOT CALIBRATION — {name} ({crew}) — "
                     f"{lang} — BANK road — Bleats TTS",
            "lines": [anchor, line], "pitch_path": pp}


def h1_spec(midis, title):
    """The filed hook line as a one-line spec (Qveen Bee seats)."""
    return {"title": title,
            "lines": [{"id": "hook1", "lang": "en", "speaker": "Quoll",
                       "text": H1_TEXT, "morae": H1_MORAE,
                       "notes": notes(midis,
                                      [u * UNIT for u in H1_UNITS]),
                       "offset": 0.0}],
            "pitch_path": PP_QVEEN_BEE}


def pilot_spec():
    """The pilot switch track — the switch sheet, span by span.

    Offsets tile from the ASKED durations plus the sheet's
    written breaths (0.25 s at bar seams, 0.0 at the mid-line
    seam) — the tiling the seam judge reads against.
    """
    def h1(lid, offset):
        return {"id": lid, "lang": "en", "speaker": "Quoll",
                "text": H1_TEXT, "morae": H1_MORAE,
                "notes": notes(H1_MIDIS, [u * UNIT for u in H1_UNITS]),
                "offset": offset}
    def sworn(lid, morae, text, midis, offset):
        return {"id": lid, "lang": "ja", "speaker": "Quoll",
                "text": text, "morae": morae,
                "notes": notes(midis, [0.5] * 5), "offset": offset}
    o2 = H1_ASKED + 0.25
    o3 = o2 + 2.5 + 0.25
    o4 = o3 + H1_ASKED + 0.25
    o5a = o4 + 2.5 + 0.25
    o5b = o5a + sum(H1_UNITS[:5]) * UNIT      # contiguous: the seam
    lines = [h1("span1-en", 0.0),
             sworn("span2-ja", SWORN_L1_MORAE, SWORN_L1_TEXT,
                   SWORN_L1_FILED, o2),
             h1("span3-en", o3),
             sworn("span4-ja", SWORN_L2_MORAE, SWORN_L2_TEXT,
                   SWORN_L2_FILED, o4),
             {"id": "span5a-en", "lang": "en", "speaker": "Quoll",
              "text": H1_TEXT, "morae": H1_MORAE[:5],
              "notes": notes(H1_MIDIS[:5],
                             [u * UNIT for u in H1_UNITS[:5]]),
              "offset": o5a},
             sworn("span5b-ja", SWORN_L1_MORAE, SWORN_L1_TEXT,
                   SWORN_L1_FILED, o5b)]
    return {"title": "PILOT SWITCH TRACK — Qveen Bee — EN/JA — "
                     "filed material only — Bleats TTS",
            "lines": lines, "pitch_path": PP_QVEEN_BEE,
            "assembly_file": "pilot-switch-track.wav"}


# ---------------------------------------------------------------------
# The measurement road — autocorrelation, as proven in the
# persona-proof run (build_run.py there): the fundamental, not
# the strongest partial; confidence-gated at 0.30.
# ---------------------------------------------------------------------

def f0_autocorr(x, sr, fmin=50.0, fmax=1200.0):
    x = np.asarray(x, dtype=np.float64)
    x = x - x.mean()
    if len(x) < 512 or np.max(np.abs(x)) < 1e-4:
        return None, 0.0
    xw = x * np.hanning(len(x))
    n = 1
    while n < 2 * len(xw):
        n *= 2
    spec = np.fft.rfft(xw, n)
    r = np.fft.irfft(spec * np.conj(spec), n)[:len(xw)]
    if r[0] <= 0:
        return None, 0.0
    r = r / r[0]
    lo = max(1, int(sr / fmax))
    hi = min(len(r) - 1, int(sr / fmin))
    d = lo
    while d < hi and r[d] > r[d + 1]:
        d += 1
    lag = d + int(np.argmax(r[d:hi + 1]))
    conf = float(r[lag])
    if 0 < lag < len(r) - 1:
        a, b, c = r[lag - 1], r[lag], r[lag + 1]
        den = a - 2 * b + c
        shift = 0.5 * (a - c) / den if den != 0 else 0.0
    else:
        shift = 0.0
    return sr / (lag + shift), conf


def read_wav(path):
    with wave.open(str(path), "rb") as w:
        sr = w.getframerate()
        frames = w.readframes(w.getnframes())
    x = np.frombuffer(frames, dtype=np.int16).astype(np.float64) / 32768.0
    return x, sr


def measure_render(out_dir, spec):
    """Measure every note of a struck render; return its record.

    Note windows are placed inside each line's own file by the
    manifest's realized/asked scaling (the persona-proof road):
    a note's steady centre (middle 50% of its scaled span) is
    read, and the error is stated in cents against the WRITTEN
    midi — the sheet, not the intention.
    """
    manifest = json.loads((out_dir / "manifest.json").read_text(
        encoding="utf-8"))
    spec_lines = {ln["id"]: ln for ln in spec["lines"]}
    per_note, line_rows = [], []
    for row in manifest["lines"]:
        ln = spec_lines[row["id"]]
        x, sr = read_wav(out_dir / row["file"])
        scale = row["rendered_s"] / row["asked_s"]
        cum = 0.0
        for i, nt in enumerate(ln["notes"]):
            start = cum * scale
            dur = nt["dur"] * scale
            cum += nt["dur"]
            c0 = int((start + 0.25 * dur) * sr)
            c1 = int((start + 0.75 * dur) * sr)
            seg = x[c0:c1]
            hz, conf = f0_autocorr(seg, sr)
            target = 440.0 * 2.0 ** ((nt["midi"] - 69) / 12.0)
            rec = {"line": row["id"], "note": i, "midi": nt["midi"],
                   "aligned": bool(hz and conf >= 0.30),
                   "conf": round(conf, 3)}
            if rec["aligned"]:
                rec["cents"] = round(
                    1200.0 * math.log2(hz / target), 1)
            per_note.append(rec)
        line_rows.append({"id": row["id"], "lang": row["lang"],
                          "asked_s": row["asked_s"],
                          "rendered_s": row["rendered_s"],
                          "offset_s": row["offset_s"]})
    aligned = [r for r in per_note if r["aligned"]]
    abs_c = sorted(abs(r["cents"]) for r in aligned)
    sgn_c = sorted(r["cents"] for r in aligned)
    def med(v):
        return v[len(v) // 2] if v else None
    record = {
        "notes": len(per_note), "aligned": len(aligned),
        "aligned_frac": round(len(aligned) / max(1, len(per_note)), 3),
        "median_abs_cents": med(abs_c),
        "median_signed_cents": med(sgn_c),
        "per_note": per_note, "lines": line_rows,
        "nine_totals": manifest.get("seat_totals"),
        "walls": manifest.get("walls"),
    }
    # THE SEALED JUDGE (program Section X, criteria 1 and 2).
    record["judgement"] = {
        "pitch_pass": bool(record["median_abs_cents"] is not None
                           and record["median_abs_cents"] <= 25
                           and record["aligned_frac"] >= 0.90),
        "register_pass": bool(record["median_signed_cents"] is not None
                              and abs(record["median_signed_cents"]) <= 50),
    }
    return record


def seam_report(record):
    """The pilot's seams: gap vs the written tiling, and the
    register read on both sides of each seam (criterion 7)."""
    rows = record["lines"]
    by_id = {}
    for r in record["per_note"]:
        by_id.setdefault(r["line"], []).append(r)
    seams = []
    for a, b in zip(rows, rows[1:]):
        gap = b["offset_s"] - (a["offset_s"] + a["rendered_s"])
        def side(line_id, tail):
            vals = [r["cents"] for r in by_id.get(line_id, [])
                    if r["aligned"]]
            vals = vals[-2:] if tail else vals[:2]
            return round(sum(vals) / len(vals), 1) if vals else None
        seams.append({"from": a["id"], "to": b["id"],
                      "gap_s": round(gap, 4),
                      "register_before": side(a["id"], True),
                      "register_after": side(b["id"], False)})
    return seams


def main():
    log = []
    # STEP 0 -- the sheets stand first, or the run refuses.
    for sheet in ("calibration-sheet.abc", "switch-sheet.abc"):
        if not (RUN / sheet).exists():
            raise SystemExit(f"SHEETS FIRST: {sheet} missing — "
                             f"no render starts before its sheet")
    engraving = {"abc2midi": shutil.which("abc2midi"),
                 "lilypond": shutil.which("lilypond"),
                 "abc2ly": shutil.which("abc2ly")}
    if engraving["abc2midi"]:
        for sheet in ("calibration-sheet", "switch-sheet"):
            subprocess.run([engraving["abc2midi"],
                            str(RUN / f"{sheet}.abc"),
                            str(RUN / f"{sheet}.mid")],
                           capture_output=True)
    log.append(f"engraving tools: {engraving}")

    results = {"engraving": engraving, "renders": {}, "walls": []}

    def strike(key, spec, out_dir):
        try:
            ds.render(spec, out_dir, log=lambda *a: None)
            results["renders"][key] = measure_render(out_dir, spec)
            r = results["renders"][key]
            log.append(f"{key}: notes {r['aligned']}/{r['notes']} "
                       f"aligned, median |c| {r['median_abs_cents']}, "
                       f"register {r['median_signed_cents']} — "
                       f"{r['judgement']}")
        except Exception as exc:  # a wall is data; the run goes on
            results["walls"].append({"seat": key, "error": str(exc)})
            log.append(f"{key}: WALL — {exc}")

    # STEP 1+2+3 -- the members, in roster order.
    for member in MEMBERS:
        slug, name, crew, speaker, base, lang, pp = member
        strike(f"{slug}-{lang}", member_spec(member),
               RUN / "members" / f"{slug}-{lang}")

    # The register-expansion strike (Road 1) and the pilot.
    strike("qveen-bee-filed-en", h1_spec(H1_MIDIS,
           "QVEEN BEE — filed hook line, as written — Road 1 source"),
           RUN / "qveen-derived" / "filed")
    strike("qveen-bee-alto", h1_spec([m - 5 for m in H1_MIDIS],
           "QVEEN BEE — DERIVED SEAT alto (-5) — Road 1 re-render"),
           RUN / "qveen-derived" / "alto")
    strike("qveen-bee-tenor", h1_spec([m - 12 for m in H1_MIDIS],
           "QVEEN BEE — DERIVED SEAT tenor (-12) — Road 1 re-render"),
           RUN / "qveen-derived" / "tenor")
    strike("qveen-bee-pilot-switch", pilot_spec(), RUN / "pilot")
    if "qveen-bee-pilot-switch" in results["renders"]:
        results["renders"]["qveen-bee-pilot-switch"]["seams"] = \
            seam_report(results["renders"]["qveen-bee-pilot-switch"])

    (RUN / "measurements.json").write_text(
        json.dumps(results, indent=1, ensure_ascii=False),
        encoding="utf-8")
    for line in log:
        print(line)
    print("measurements.json written")


if __name__ == "__main__":
    main()

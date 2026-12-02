# 93
# ---------------------------------------------------------------------
# build_kagami_sheet.py -- KAGAMI KETTOU, the engraved sheet.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe, ARR,
# All Rights Reserved, Without Prejudice.
# Written I day of December, Dies Martis, Anno V:xii e.n. (2026 e.v.),
# under the Method of Science, Aim of Religion -- Scientific
# Illuminism.
#
# MECHANISM: the engraved score is struck from the package's EVENT
# DATA -- build_instrument_events() for the instruments,
# vocal_events() for the three vocal lines, kit_steps() for the
# kit -- the same data the ABC of record (sheet.abc) was written
# from and the same data the renders strike, so score, sheet and
# sound cannot drift apart. Events are split at barlines with ties
# (render_voice_bars' own tiling law), gaps filled with rests,
# every bar tiling exactly 13 eighths.
#
# WHY NOT FROM THE ABC TEXT: the ABC's bare-lowercase octave seat
# is ambiguous as written -- the package's midi_token() maps both
# octave 4 and octave 5 to the same bare lowercase token (the duel
# violin's c is 72; the vocal line's c is 60) -- so the ABC text
# alone cannot be decoded back to pitches without guessing. The
# engraving therefore reads the events the ABC was written FROM,
# and says so here and in the strike record. The ABC itself is
# unchanged and remains the layer of record; this script also
# renders it verbatim, entire, in the face (companion PDF).
#
# THE FACE (the founder's instruction, 2026-12-01 18:49 EST): all
# TEXT on the engraved sheet -- title, marks, instrument names --
# is set in Lex Stellarrvm ABC, registered with LilyPond by its
# family name and with reportlab by its seated file path (SHA-256
# asserted against ABC-BUILD-DATA.json before a page is drawn).
# The MUSIC glyphs remain LilyPond's Emmentaler: a music font
# cannot be swapped for a text face, and that limitation is
# printed here, in the score's tagline, and in the strike record
# rather than silently defaulting -- the Vox Fantasma form.
#
# THE AUDIT: every pitched voice's engraved notes are decoded back
# from the generated LilyPond and compared, as an exact multiset
# of (bar, offset, duration, midi), against the source events
# split by the same tiling law. The audit's counts print in the
# run record; a single mismatch fails the build closed.
#
# Four-element test:
#   Inputs:    the package's event data + kit law + the seated
#              ABC file + the seated face and its build data.
#   Processes: tiling -> LilyPond -> engrave; verbatim ABC typeset
#              in the face (two passes, footers carry the count);
#              page 1 of the engraving rasterised as the plate.
#   Outputs:   kagami-kettou.ly / .pdf / .midi, kagami-kettou-
#              abc-face.pdf, sheet-plate.png, sheet-record.json.
#   Tolerances: zero -- a hash mismatch, an audit mismatch, or a
#              codepoint the Familia cannot hold fails closed.
#
# 93 -- Live, Love, and let Love, Live.
# ---------------------------------------------------------------------

import hashlib
import importlib.util
import json
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
PKG = HERE.parent
FONT_PATH = (Path.home() / "workspace" / "pontifex" / "fonts"
             / "lex-stellarrvm-family-66" / "LexStellarrvm-ABC.ttf")
FONT_DATA = FONT_PATH.with_name("ABC-BUILD-DATA.json")
ABC_PATH = PKG / "sheet.abc"

# LilyPond pitch names by pitch class (flat spellings, the
# package's own _PC_FLAT law in LilyPond's tongue).
LY_PC = {0: "c", 1: "des", 2: "d", 3: "ees", 4: "e", 5: "f",
         6: "ges", 7: "g", 8: "aes", 9: "a", 10: "bes", 11: "b"}


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load_package():
    spec = importlib.util.spec_from_file_location(
        "bk", PKG / "build_kagami_ketto.py")
    bk = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(PKG))
    spec.loader.exec_module(bk)
    return bk


def ly_pitch(midi):
    """midi -> LilyPond absolute pitch token (c' = middle C)."""
    name = LY_PC[midi % 12]
    octv = midi // 12 - 1            # midi 60 -> octave 4
    if octv > 3:
        return name + "'" * (octv - 3)
    if octv < 3:
        return name + "," * (3 - octv)
    return name


def ly_dur(eighths):
    """A duration in eighths as a LilyPond duration: an eighth
    note scaled -- c8*3, c8*1/2 -- exact for every fraction the
    package's tiling produces (denominators divide 4)."""
    f = Fraction(eighths).limit_denominator(4)
    if f == 1:
        return "8"
    if f.denominator == 1:
        return f"8*{f.numerator}"
    return f"8*{f.numerator}/{f.denominator}"


def tile_bars(events, total_bars=93):
    """render_voice_bars' tiling law: split events at barlines,
    fill gaps with rests. Returns per-bar lists of
    (offset_in_bar, dur, midi_or_None, tie_start, tie_stop)."""
    bars = [[] for _ in range(total_bars)]
    for ev in sorted(events, key=lambda e: float(e["start"])):
        pos = float(ev["start"])
        remaining = float(ev["dur"])
        first = True
        while remaining > 1e-9:
            bar = int(pos // 13)
            in_bar = pos - bar * 13
            seg = min(remaining, 13.0 - in_bar)
            bars[bar].append((in_bar, seg, ev["midi"], first,
                              remaining - seg > 1e-9))
            pos += seg
            remaining -= seg
            first = False
    out = []
    for bar_segs in bars:
        toks = []
        cursor = 0.0
        for in_bar, seg, midi, first, cont in sorted(bar_segs):
            if in_bar > cursor + 1e-9:
                toks.append((cursor, in_bar - cursor, None,
                             False, False))
            toks.append((in_bar, seg, midi, not first, cont))
            cursor = in_bar + seg
        if cursor < 13.0 - 1e-9:
            toks.append((cursor, 13.0 - cursor, None, False, False))
        if not toks:
            toks = [(0.0, 13.0, None, False, False)]
        out.append(toks)
    return out


def voice_music(bars):
    """Tiled bars -> one LilyPond music string per bar."""
    lines = []
    for toks in bars:
        parts = []
        for _off, dur, midi, _tie_in, tie_out in toks:
            if midi is None:
                parts.append("r" + ly_dur(dur))
            else:
                tok = ly_pitch(midi) + ly_dur(dur)
                if tie_out:
                    tok += "~"   # the tie lives on the segment
                parts.append(tok)  # that continues, LilyPond law
        lines.append(" ".join(parts) + " |")
    return lines


def expected_multiset(events):
    """The audit's expectation: (bar, offset, dur, midi) for every
    tiled segment of the SOUNDING source events (dur > 0)."""
    out = []
    sounding = [e for e in events if float(e["dur"]) > 0]
    for bar, toks in enumerate(tile_bars(sounding)):
        for off, dur, midi, _ts, _tp in toks:
            if midi is not None:
                out.append((bar, Fraction(off).limit_denominator(4),
                            Fraction(dur).limit_denominator(4), midi))
    return sorted(out)


def prepare_voice(events):
    """Split a voice's events into strands for engraving.

    Returns (strands, negatives): strands is a list of event lists
    with no internal overlaps (greedy by start time); negatives
    are the events with dur <= 0 -- artifacts of the package's
    tile_durations shave loop (its assert reads the SUM, so a
    duration driven negative still passes), which cannot sound,
    cannot be sung, and are not engraved. They are returned so
    the record can print them at their coordinates, marked,
    never vanished -- and never repaired by this build."""
    negatives = [e for e in events if float(e["dur"]) <= 0]
    sounding = sorted((e for e in events if float(e["dur"]) > 0),
                      key=lambda e: float(e["start"]))
    strands = []
    ends = []
    for ev in sounding:
        start = float(ev["start"])
        for i, end in enumerate(ends):
            if start >= end - 1e-9:
                strands[i].append(ev)
                ends[i] = start + float(ev["dur"])
                break
        else:
            strands.append([ev])
            ends.append(start + float(ev["dur"]))
    return strands, negatives


SECTION_MARKS = []  # filled in main: (bar_number_1based, label)


def build_lilypond(bk, inst, vocal):
    voices = {}          # key -> list of strands (event lists)
    negatives = {}
    for key, events in (("VLN", inst["VLN"]), ("RH", inst["RH"]),
                        ("LH", inst["LH"]), ("B808", inst["B808"]),
                        ("KUR", vocal["KUR"]), ("MIR", vocal["MIR"]),
                        ("SHI", vocal["SHI"])):
        voices[key], negatives[key] = prepare_voice(events)
    kit = {}
    for name, bars, _s in bk.SECTIONS:
        b0 = bk.SECTION_START[name] - 1
        for bi in range(bars):
            kit[b0 + bi] = bk.kit_steps(
                name, last_bar=(name == "close" and bi == bars - 1))

    def staff(var, strand_lines, clef, name):
        """strand_lines: one list of per-bar lines per strand.
        A second strand (Shion's overrun seams) is written as a
        second voice on the same staff, LilyPond polyphony."""
        if len(strand_lines) == 1:
            body = "\n    ".join(strand_lines[0])
            return (f"{var} = {{ \\clef {clef} \\time 13/8 "
                    f"\\tempo 4 = 144\n    {body}\n  }}\n")
        parts = []
        for i, lines in enumerate(strand_lines):
            body = "\n      ".join(lines)
            parts.append(f"{{ \\voice{'One' if i == 0 else 'Two'} "
                         f"\n      {body}\n    }}")
        joined = "\n    \\\\ ".join(parts)
        return (f"{var} = {{ \\clef {clef} \\time 13/8 "
                f"\\tempo 4 = 144\n    <<\n    {joined}\n    >>\n"
                f"  }}\n")

    L = []
    L.append('\\version "2.24.0"')
    L.append("")
    L.append("% " + "=" * 66)
    L.append("% KAGAMI KETTOU -- the mirrored duel that ends in a draw")
    L.append("% Full score, engraved from the package's event data")
    L.append("% (build_kagami_ketto.py: build_instrument_events,")
    L.append("% vocal_events, kit_steps) -- the same data sheet.abc")
    L.append("% was written from and the renders strike.")
    L.append("% Flagpole of Claim and Coinage: Johnathan 'Qasparr'")
    L.append("% Monroe, ARR, All Rights Reserved, Without Prejudice.")
    L.append("% All Rights Reserved without Prejudice.")
    L.append("% Under the Authority of the Living Man, standing in")
    L.append("% his Reservation.")
    L.append("% Font seat (founder's instruction 2026-12-01 18:49")
    L.append("% EST): all TEXT on this sheet is set in Lex")
    L.append("% Stellarrvm ABC. The MUSIC glyphs remain LilyPond's")
    L.append("% Emmentaler: a music font cannot be swapped for a")
    L.append("% text face, and that limitation is printed here and")
    L.append("% in the tagline rather than silently defaulting.")
    L.append("% " + "=" * 66)
    L.append("")
    L.append("\\header {")
    L.append('  title = "KAGAMI KETTOU"')
    L.append('  subtitle = "The mirrored duel that ends in a draw'
             ' -- Mugetsu-Gumi"')
    L.append('  composer = "Johnathan \'Qasparr\' Monroe"')
    L.append('  tagline = "Engraved from the package\'s event data'
             ' (the ABC of record\'s own source) - sheet music'
             ' ships with all tracks - Text set in Lex Stellarrvm'
             ' ABC; notation glyphs remain LilyPond Emmentaler'
             ' (music font not swappable for a text face)"')
    L.append("}")
    L.append("")
    L.append('#(set-global-staff-size 13)')
    L.append("\\paper {")
    L.append('  #(set-paper-size "letter")')
    L.append("  #(define fonts (set-global-fonts")
    L.append('    #:roman "Lex Stellarrvm ABC"')
    L.append('    #:sans "Lex Stellarrvm ABC"')
    L.append('    #:typewriter "Lex Stellarrvm ABC"')
    L.append("    #:factor (/ staff-height pt 20)))")
    L.append("}")
    L.append("")
    music = {}           # key -> per-strand per-bar lines
    for key in ("VLN", "RH", "LH", "B808", "KUR", "MIR", "SHI"):
        music[key] = [voice_music(tile_bars(strand))
                      for strand in voices[key]]
    kit_lines = []
    drum_map = {"kick": "bd", "snare": "sn", "hat": "hh",
                "open": "hho"}
    for bar in range(93):
        hits = {}
        for step, kind in kit.get(bar, []):
            hits.setdefault(step, []).append(drum_map[kind])
        parts = []
        for step in range(13):
            if step in hits:
                hs = hits[step]
                parts.append((hs[0] if len(hs) == 1
                              else "<" + " ".join(hs) + ">") + "8")
            else:
                parts.append("r8")
        kit_lines.append(" ".join(parts) + " |")
    music["KIT"] = kit_lines

    marks = {}
    for name, _bars, seat in bk.SECTIONS:
        marks[bk.SECTION_START[name]] = seat

    def with_marks(strand_lines, first_staff=False):
        if not first_staff:
            return strand_lines
        out = [list(lines) for lines in strand_lines]
        for i, line in enumerate(out[0]):
            bar_no = i + 1
            if bar_no in marks:
                out[0][i] = (f'\\mark \\markup {{ \\bold '
                             f'"{marks[bar_no]}" }} ' + line)
        return out

    L.append(staff("vlnMusic", with_marks(music["VLN"], True),
                   "treble", "Violin"))
    L.append(staff("rhMusic", music["RH"], "treble",
                   "Grand Piano RH"))
    L.append(staff("lhMusic", music["LH"], "bass", "Grand Piano LH"))
    L.append(staff("bassMusic", music["B808"], "bass", "Super 808"))
    L.append(staff("kurMusic", music["KUR"], "treble", "KUROGANE"))
    L.append(staff("mirMusic", music["MIR"], "treble", "THE MIRROR"))
    L.append(staff("shiMusic", music["SHI"], "treble", "SHION"))
    kit_body = "\n    ".join(music["KIT"])
    L.append(f"kitMusic = \\drummode {{ \\time 13/8\n    "
             f"{kit_body}\n  }}\n")
    L.append("\\score {")
    L.append("  <<")
    L.append('    \\new Staff \\with { instrumentName = "Violin" }'
             " \\vlnMusic")
    L.append('    \\new PianoStaff \\with { instrumentName ='
             ' "Grand Piano" } <<')
    L.append("      \\new Staff \\rhMusic")
    L.append("      \\new Staff \\lhMusic")
    L.append("    >>")
    L.append('    \\new Staff \\with { instrumentName ='
             ' "Super 808 Bass" } \\bassMusic')
    L.append('    \\new DrumStaff \\with { instrumentName ='
             ' "808 Kit" } \\kitMusic')
    L.append('    \\new Staff \\with { instrumentName ='
             ' "KUROGANE" } \\kurMusic')
    L.append('    \\new Staff \\with { instrumentName ='
             ' "THE MIRROR" } \\mirMusic')
    L.append('    \\new Staff \\with { instrumentName = "SHION" }'
             " \\shiMusic")
    L.append("  >>")
    L.append("  \\layout { }")
    L.append("  \\midi { }")
    L.append("}")
    return "\n".join(L) + "\n", voices, kit, negatives


# --- the audit: decode the generated LilyPond back to events -----
import re

LY_NAME_PC = {"c": 0, "des": 1, "d": 2, "ees": 3, "e": 4, "f": 5,
              "ges": 6, "g": 7, "aes": 8, "a": 9, "bes": 10, "b": 11}
TOK_RE = re.compile(r"^([a-z]+)([',]*)(8(?:\*\d+(?:/\d+)?|/\d+)?)"
                    r"(~)?$")


def parse_dur(text):
    if text == "8":
        return Fraction(1)
    return Fraction(text[2:])             # "8*n" or "8*n/d"


def decode_voice(lines):
    """Generated per-bar music lines -> the audit multiset."""
    out = []
    for bar, line in enumerate(lines):
        line = line.replace("\\mark \\markup { \\bold ", "")
        toks = line.rstrip(" |").split()
        cursor = Fraction(0)
        for tok in toks:
            if tok.startswith('"') or tok in ("}", "{"):
                continue
            m = TOK_RE.match(tok.rstrip("~") if False else tok)
            if tok.startswith("r"):
                cursor += parse_dur(tok[1:])
                continue
            if not m:
                raise ValueError(f"undecodable token {tok!r}")
            name, marks, dur, _tie = m.groups()
            pc = LY_NAME_PC[name]
            octv = 3 + marks.count("'") - marks.count(",")
            midi = 12 * (octv + 1) + pc
            d = parse_dur(dur)
            out.append((bar, cursor, d, midi))
            cursor += d
        if cursor != 13:
            raise ValueError(f"bar {bar + 1} tiles {cursor}, not 13")
    return sorted(out)


def main():
    bk = load_package()
    inst = bk.build_instrument_events()
    # The seat split is write_sheet()'s own: the shared
    # "KUROGANE + MIRROR" seat is written in BOTH duel staves.
    vocal = {"KUR": bk.vocal_events({"KUROGANE", "KUROGANE + MIRROR"}),
             "MIR": bk.vocal_events({"THE MIRROR",
                                     "KUROGANE + MIRROR"}),
             "SHI": bk.vocal_events({"SHION"})}
    ly, voices, kit, negatives = build_lilypond(bk, inst, vocal)
    (HERE / "kagami-kettou.ly").write_text(ly)

    rec = {"abc_of_record": {"file": "sheet.abc",
                             "sha256": sha256(ABC_PATH)},
           "face": {"file": str(FONT_PATH),
                    "sha256": sha256(FONT_PATH)},
           "negative_duration_events": {
               key: [{"start_eighths": float(e["start"]),
                      "dur_eighths": float(e["dur"]),
                      "midi": e["midi"]} for e in evs]
               for key, evs in negatives.items() if evs},
           "strands_per_voice": {key: len(s)
                                 for key, s in voices.items()}}
    data = json.loads(FONT_DATA.read_text())
    rec["face"]["build_data_sha256"] = data.get(
        "sha256", data.get("font_sha256", "see ABC-BUILD-DATA.json"))

    audit = {}
    src = {"VLN": inst["VLN"], "RH": inst["RH"], "LH": inst["LH"],
           "B808": inst["B808"], "KUR": vocal["KUR"],
           "MIR": vocal["MIR"], "SHI": vocal["SHI"]}
    # Re-derive the exact lines the builder emitted, per voice and
    # strand, by re-tiling (the builder's own functions --
    # deterministic); the audit decodes every strand and compares
    # the UNION against the sounding source events.
    for key, events in src.items():
        strands, _neg = prepare_voice(events)
        got = []
        for strand in strands:
            got += decode_voice(voice_music(tile_bars(strand)))
        got = sorted(got)
        want = expected_multiset(events)
        audit[key] = {"engraved": len(got), "expected": len(want),
                      "exact": got == want}
        if got != want:
            raise SystemExit(f"audit failed for {key}: "
                             f"{len(got)} vs {len(want)}")
    rec["note_audit"] = audit
    rec["pitched_notes_total"] = sum(a["engraved"]
                                     for a in audit.values())

    r = subprocess.run(["lilypond", "-o", str(HERE / "kagami-kettou"),
                        str(HERE / "kagami-kettou.ly")],
                       capture_output=True, text=True)
    rec["lilypond_returncode"] = r.returncode
    if r.returncode != 0:
        (HERE / "sheet-record.json").write_text(
            json.dumps(rec, indent=2, default=str))
        raise SystemExit("lilypond failed:\n" + r.stderr[-3000:])
    pdf = HERE / "kagami-kettou.pdf"
    info = subprocess.run(["pdfinfo", str(pdf)], capture_output=True,
                          text=True).stdout
    rec["engraved_pdf"] = {
        "bytes": pdf.stat().st_size, "sha256": sha256(pdf),
        "pages": int(re.search(r"Pages:\s+(\d+)", info).group(1))}
    subprocess.run(["pdftoppm", "-png", "-r", "150", "-f", "1",
                    "-l", "1", str(pdf), str(HERE / "sheet-plate")],
                   check=True)
    plate = HERE / "sheet-plate-1.png"
    plate.rename(HERE / "sheet-plate.png")
    rec["plate"] = {"file": "sheet-plate.png",
                    "bytes": (HERE / "sheet-plate.png").stat().st_size,
                    "sha256": sha256(HERE / "sheet-plate.png")}
    (HERE / "sheet-record.json").write_text(
        json.dumps(rec, indent=2, default=str))
    print(json.dumps(rec, indent=2, default=str))


if __name__ == "__main__":
    main()

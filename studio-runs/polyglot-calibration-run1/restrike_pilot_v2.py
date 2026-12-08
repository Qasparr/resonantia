# 93
# ---------------------------------------------------------------------
# restrike_pilot_v2.py -- THE PILOT SWITCH TRACK, CORRECTIVE
# RE-STRIKE (v2): the founder's ear verdict of 2026-12-08
# 15:35 EST on pilot v1 -- "Sounds like chipmunks kinda high?
# The file you presented but it was definitely sung." --
# confirmed the singing (SUNG, the final gate) and placed the
# fault: the pilot's written placement sits too high for her
# presentation. The sealed criteria measured accuracy against
# the sheet; the ear judges the sheet's seat itself. The
# correction is therefore SCORE-FIRST: the switch sheet is
# transposed DOWN and re-struck at two seats --
#   v2-minus3  (-3 semitones)
#   v2-minus5  (-5 semitones, her proven alto derived seat)
# -- same spans, same switch points, same breaths, same sealed
# criteria (program Section X, criteria 1-8) measured and
# printed per seat. Pilot v1 stands as struck, marked, never
# vanished; v2 does not replace it in the record, it answers
# the ear beside it.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Written VIII day of December, Anno V:xii e.n. (2026 e.v.), under
# the Method of Science, Aim of Religion -- Scientific Illuminism
#
# MECHANISM -- the house's standing order, unchanged:
#   STEP 0 -- THE SHEETS STAND FIRST. The transposed switch
#     sheets (switch-sheet-v2-minus3.abc, -minus5.abc) are
#     written from the filed material's own tables and must
#     exist on disk before any render starts.
#   STEP 1 -- RENDERS. Each seat's spec is build_run.pilot_spec()
#     with every written midi transposed by the seat's shift --
#     nothing else moves: morae, durations, offsets, breaths,
#     speaker, pitch path are v1's own. Struck through the same
#     BANK road (resonance.studio.diffsinger.render, Lem bank).
#   STEP 2 -- MEASUREMENT. build_run.measure_render and
#     build_run.seam_report, the run's own roads, unmodified:
#     autocorrelation over each note's steady centre, gate 0.30,
#     errors stated against the TRANSPOSED written line.
#   STEP 3 -- JUDGEMENT. Criteria 1-2 by the sealed judge;
#     criterion 6 read as in v1 (tiling parts only where the
#     realized gap departs from the written gap by more than
#     the departing span's measured duration-model shortfall;
#     a swallowed or doubled phoneme is a failure in any case);
#     criterion 7 by the seam register reads (both sides inside
#     the one +/-50-cent bar); criterion 8 by the per-line Nine
#     seat stations read against v1's manifest, line by line --
#     transposition moves pitch, it must not move a station.
#     The two assembly WAVs are delivered into the run folder
#     as pilot-switch-track-v2-minus3.wav / -minus5.wav.
#
# DOCTRINE -- WHAT THIS STRIKE IS AND IS NOT:
#   * Renders on the in-house bank. No voicebank was trained.
#   * The v2 seats are PLACEMENT VARIANTS of the one pilot,
#     entered as such -- not new voices, not a new pilot.
#   * The founder's ear remains the final gate: these figures
#     certify the seats sang where the transposed sheet seated
#     them; whether the seat is now RIGHT is his to name.
# ---------------------------------------------------------------------

import importlib.util
import json
import shutil
import subprocess
import sys
from pathlib import Path

RUN = Path(__file__).resolve().parent
REPO = Path.home() / "workspace" / "resonance"
sys.path.insert(0, str(REPO))

# The run's own build, imported whole: its filed tables, its
# pilot spec, its measurement and seam roads are the record's,
# and v2 is struck through them, not beside them.
_spec = importlib.util.spec_from_file_location(
    "build_run", RUN / "build_run.py")
br = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(br)

from resonance.studio import diffsinger as ds  # noqa: E402

SEATS = [(-3, "minus3"), (-5, "minus5")]

# ---------------------------------------------------------------------
# STEP 0 -- the transposed switch sheets, written from the filed
# tables. ABC pitch spelling: sharps, the v1 sheet's own law.
# ---------------------------------------------------------------------

_SHARP = ["C", "^C", "D", "^D", "E", "F",
          "^F", "G", "^G", "A", "^A", "B"]


def abc_note(midi):
    """One midi as an ABC pitch (no duration). Octaves: the
    v1 sheet's -- uppercase at C4 (midi 60), lowercase above,
    a comma below."""
    name = _SHARP[midi % 12]
    accidental, letter = ("^", name[1]) if name.startswith("^") \
        else ("", name)
    octave = midi // 12 - 1
    if octave <= 3:
        return accidental + letter + "," * (4 - octave)
    if octave == 4:
        return accidental + letter
    if octave == 5:
        return accidental + letter.lower()
    return accidental + letter.lower() + "'" * (octave - 5)


def abc_span(midis, units):
    return " ".join(f"{abc_note(m)}{u}"
                    for m, u in zip(midis, units))


def write_sheet(shift, tag):
    """The switch sheet at one transposed seat: v1's layout,
    v1's spans, every pitch moved by the seat's shift."""
    h1 = [m + shift for m in br.H1_MIDIS]
    l1 = [m + shift for m in br.SWORN_L1_FILED]
    l2 = [m + shift for m in br.SWORN_L2_FILED]
    en = abc_span(h1, br.H1_UNITS)
    en5 = abc_span(h1[:5], br.H1_UNITS[:5])
    ja1 = abc_span(l1, [2] * 5)
    ja2 = abc_span(l2, [2] * 5)
    text = f"""X:1
T:SWITCH SHEET v2 ({tag}) -- Qveen Bee pilot switch track, transposed {shift} semitones
C:Span labels are the score: a switch is written, never improvised
C:Corrective re-strike of the v1 switch sheet at the founder's ear verdict (2026-12-08): same spans, same switch points, placement lowered {abs(shift)} semitones
M:4/4
L:1/16
K:C
"^[EN]" {en}|
"^[JA]" {ja1}|
"^[EN]" {en}|
"^[JA]" {ja2}|
"^[EN]" {en5} "^[JA]" {ja1}|
w: Bright- moor ra- tchets ra- tchet a ki no u ta
%
% PILOT SWITCH TRACK v2 ({tag}) -- one continuous performance,
% one voice (Qveen Bee, Quoll, her filed pitch path), the v1
% switch sheet transposed {shift} semitones entire: span 1 [EN]
% hook line 1 - span 2 [JA] sworn line 1 - span 3 [EN] hook
% line 1 - span 4 [JA] sworn line 2 - span 5 [EN>JA] the
% mid-line switch, contiguous as written. Bar seams carry the
% written breath of 0.25 s, as v1. Filed material only.
"""
    path = RUN / f"switch-sheet-v2-{tag}.abc"
    path.write_text(text, encoding="utf-8")
    return path


# ---------------------------------------------------------------------
# The transposed pilot spec: build_run.pilot_spec() with every
# written midi moved by the seat's shift -- nothing else moves.
# ---------------------------------------------------------------------

def transposed_pilot_spec(shift, tag):
    spec = br.pilot_spec()
    for ln in spec["lines"]:
        for nt in ln["notes"]:
            nt["midi"] = int(nt["midi"]) + shift
    spec["title"] = (f"PILOT SWITCH TRACK v2 ({tag}) -- Qveen Bee "
                     f"-- EN/JA -- filed material only -- placement "
                     f"{shift} semitones -- Bleats TTS")
    spec["assembly_file"] = f"pilot-switch-track-v2-{tag}.wav"
    return spec


def written_gaps(spec):
    """The sheet's written seam gaps: next span's offset less
    the departing span's offset + ASKED duration (its notes'
    own sum) -- the tiling the seam judge reads against."""
    gaps = []
    lines = spec["lines"]
    for a, b in zip(lines, lines[1:]):
        asked = sum(nt["dur"] for nt in a["notes"])
        gaps.append(round(b["offset"] - (a["offset"] + asked), 4))
    return gaps


def judge_seat(record, spec, v1_manifest):
    """Criteria 6-8 for one seat, read as v1 read them."""
    seams = br.seam_report(record)
    wgaps = written_gaps(spec)
    by_id = {row["id"]: row for row in record["lines"]}
    v1_lines = {row["id"]: row for row in v1_manifest["lines"]}
    seam_rows = []
    crit6_clean = True
    crit7_pass = True
    for seam, wgap in zip(seams, wgaps):
        dep = by_id[seam["from"]]
        shortfall = round(dep["asked_s"] - dep["rendered_s"], 4)
        excess = round(seam["gap_s"] - wgap, 4)
        explained = abs(excess - shortfall) <= 0.01
        seam_rows.append({
            "from": seam["from"], "to": seam["to"],
            "written_gap_s": wgap, "realized_gap_s": seam["gap_s"],
            "departing_shortfall_s": shortfall,
            "excess_over_written_s": excess,
            "explained_by_shortfall": explained,
            "register_before": seam["register_before"],
            "register_after": seam["register_after"]})
        if not explained:
            crit6_clean = False
        for side in (seam["register_before"], seam["register_after"]):
            if side is None or abs(side) > 50:
                crit7_pass = False
    # Criterion 8: each line's Nine seat stations, this seat
    # against v1's manifest, line by line.
    manifest = json.loads(
        (RUN / record["_out_dir"] / "manifest.json").read_text(
            encoding="utf-8"))
    crit8_rows = {}
    crit8_pass = True
    for row in manifest["lines"]:
        stations = sorted(row["seats"].keys())
        v1_stations = sorted(v1_lines[row["id"]]["seats"].keys())
        same = stations == v1_stations
        crit8_rows[row["id"]] = {"stations": stations,
                                 "v1_stations": v1_stations,
                                 "same_as_v1": same}
        crit8_pass = crit8_pass and same
    return {"seams": seam_rows,
            "criterion6_no_swallow_no_double": crit6_clean,
            "criterion7_register_within_bar": crit7_pass,
            "criterion8_stations": crit8_rows,
            "criterion8_pass": crit8_pass}


def main():
    log = []
    # STEP 0 -- the sheets stand first, or the strike refuses.
    sheets = {}
    for shift, tag in SEATS:
        sheets[tag] = write_sheet(shift, tag)
        if not sheets[tag].exists():
            raise SystemExit(f"SHEETS FIRST: {sheets[tag]} missing")
    abc2midi = shutil.which("abc2midi")
    if abc2midi:
        for tag, path in sheets.items():
            subprocess.run([abc2midi, str(path),
                            str(RUN / f"switch-sheet-v2-{tag}.mid")],
                           capture_output=True)
    log.append(f"sheets: {[str(sheets[t]) for _, t in SEATS]}; "
               f"abc2midi: {abc2midi}")

    v1_manifest = json.loads(
        (RUN / "pilot" / "manifest.json").read_text(encoding="utf-8"))

    results = {"strike": "pilot switch track v2 -- corrective "
                         "re-strike at the founder's ear verdict",
               "verdict_of_record": "Sounds like chipmunks kinda "
                                    "high? The file you presented "
                                    "but it was definitely sung.",
               "seats": {}}
    for shift, tag in SEATS:
        spec = transposed_pilot_spec(shift, tag)
        out_dir = RUN / f"pilot-v2-{tag}"
        ds.render(spec, out_dir, log=lambda *a: None)
        record = br.measure_render(out_dir, spec)
        record["_out_dir"] = f"pilot-v2-{tag}"
        judged = judge_seat(record, spec, v1_manifest)
        record.update(judged)
        delivered = RUN / f"pilot-switch-track-v2-{tag}.wav"
        shutil.copyfile(out_dir / f"pilot-switch-track-v2-{tag}.wav",
                        delivered)
        record["delivered_file"] = str(delivered)
        record["shift_semitones"] = shift
        results["seats"][tag] = record
        log.append(
            f"v2-{tag} ({shift:+d}): notes "
            f"{record['aligned']}/{record['notes']} aligned, "
            f"median |c| {record['median_abs_cents']}, register "
            f"{record['median_signed_cents']} -- "
            f"{record['judgement']}; crit6 clean: "
            f"{judged['criterion6_no_swallow_no_double']}; crit7: "
            f"{judged['criterion7_register_within_bar']}; crit8: "
            f"{judged['criterion8_pass']}; delivered {delivered}")

    (RUN / "measurements-v2.json").write_text(
        json.dumps(results, indent=1, ensure_ascii=False),
        encoding="utf-8")
    for line in log:
        print(line)
    print("measurements-v2.json written")


if __name__ == "__main__":
    main()

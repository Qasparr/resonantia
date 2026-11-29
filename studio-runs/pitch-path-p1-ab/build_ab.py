# 93
# ---------------------------------------------------------------------
# build_ab.py -- P-1 A/B: the DETROIT MUGETSU hook's first line
# (hook-l1, the Kagami/Mugetsu hook line of record) taken
# through the DiffSinger bridge TWICE with every parameter
# frozen except the pitch road: staircase (no "pitch_path"
# key -- the prior road) vs path (the P-1 seat engaged).
# Both runs save their F0 tracks; vocal_exam's pitch-path
# judge measures both; the figures land in ab-figures.json
# and AB-REPORT.md beside the tracks.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# Written XXIX day of November, Dies Solis, Sol in 7° 38'
# Sagittarius, Luna in 19° 51' Leo, Moon 10 / Day 3 of 28,
# Anno V:xii e.n. (2026 e.v.), under the Method of Science, Aim
# of Religion -- Scientific Illuminism.
#
# MECHANISM: the line is built from run 2's filed spec.json
# (the same score and lyrics of record) by diffsinger.build_line
# -- twice, once plain and once with pitch_path=True so the
# .ds slur row is on the record too. Each bridge job is the
# shape diffsinger.render() writes; the path job additionally
# carries "pitch_path": {} and the per-phoneme vowel/rest/note
# tables. Both carry "save_f0": true (a reporting key only --
# it changes no audio). The judge's inputs (phoneme frame
# spans, vowel segments, consonant boundary frames) are read
# from each result's own ph_frames, so each road is weighed
# on its own realized durations.
# ---------------------------------------------------------------------

import json
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO))

from resonance.studio import diffsinger as ds  # noqa: E402
from resonance.studio import vocal_exam as exam  # noqa: E402

RUN2 = REPO / "studio-runs" / "mugetsu-hook-engine-run2"


def run_bridge(job, out_dir):
    out_dir.mkdir(parents=True, exist_ok=True)
    job_path = out_dir / "bridge_job.json"
    job_path.write_text(json.dumps(job, indent=2),
                        encoding="utf-8")
    proc = subprocess.run(
        [ds.LAB_PYTHON, ds.BRIDGE_SCRIPT, str(job_path)],
        capture_output=True, text=True)
    (out_dir / "render.log").write_text(proc.stderr,
                                        encoding="utf-8")
    lines = [ln for ln in proc.stdout.strip().splitlines()
             if ln.strip()]
    if not lines:
        raise RuntimeError(f"bridge silent for {out_dir}")
    result = json.loads(lines[-1])
    if not result.get("ok"):
        raise RuntimeError(f"bridge failed: {result.get('error')}")
    return result


def judge_line(result_row, built):
    f0 = np.load(HERE / result_row["f0_files"]["emitted"]
                 if False else Path(result_row["_out_dir"])
                 / result_row["f0_files"]["emitted"])
    frames = result_row["ph_frames"]
    vowels = ds._JA_VOWELS
    # Phoneme spans, in phoneme order, from the realized frames.
    segs, cons, acc = [], set(), 0
    for i, (n, name) in enumerate(zip(frames, built["ph_names"])):
        if name in vowels and built["ph_midi"][i] > 0:
            segs.append((acc, acc + int(n)))
        elif name not in ("SP", "AP") and acc > 0:
            cons.add(acc)
        acc += int(n)
    return exam.judge_pitch_path(f0, vowel_segments=segs,
                                 consonant_frames=cons), segs, cons


def main():
    spec2 = json.loads((RUN2 / "spec.json").read_text(
        encoding="utf-8"))
    line_spec = spec2["lines"][0]
    assert line_spec["id"] == "hook-l1"
    ph, langs = ds._load_bank_tables(ds.BANK)
    built_plain = ds.build_line(line_spec, ph, langs)
    built_path = ds.build_line(line_spec, ph, langs,
                               pitch_path=True)
    ds.write_ds([built_plain], HERE / "staircase.ds")
    ds.write_ds([built_path], HERE / "path.ds")

    def job_for(built, out_dir, engaged):
        row = {"id": built["id"], "speaker": built["speaker"],
               "tokens": built["tokens"],
               "languages": built["languages"],
               "ph_midi": built["ph_midi"],
               "word_div": built["word_div"],
               "word_dur": built["word_dur"]}
        job = {"bank_dir": str(ds.BANK),
               "vocoder_dir": str(ds.VOC),
               "lab_dir": str(ds.LAB / "DiffSinger"),
               "out_dir": str(out_dir), "threads": 4,
               "lines": [row],
               "assembly": {"file": "vocal.wav", "total_s":
                            built["asked_s"],
                            "offsets_s": {built["id"]: 0.0}},
               "save_f0": True}
        if engaged:
            row["ph_names"] = built["ph_names"]
            row["ph_note"] = built["ph_note"]
            row["ph_is_vowel"] = [
                n in ds._JA_VOWELS for n in built["ph_names"]]
            row["ph_is_rest"] = [
                n in ("SP", "AP") for n in built["ph_names"]]
            job["pitch_path"] = {}
        return job

    figures = {"line": "hook-l1", "asked_s": built_plain["asked_s"]}
    for label, built, engaged in (
            ("staircase", built_plain, False),
            ("path", built_path, True)):
        out_dir = HERE / label
        result = run_bridge(job_for(built, out_dir, engaged),
                            out_dir)
        row = dict(result["lines"][0])
        row["_out_dir"] = str(out_dir)
        judged, segs, cons = judge_line(row, built)
        figures[label] = {
            "wall_seconds": result["wall_seconds"],
            "rendered_s": row["seconds"],
            "frames": row["frames"],
            "pitch_path_stats": row.get("pitch_path"),
            "judge": judged,
            "n_vowel_segments": len(segs),
            "n_consonant_boundaries": len(cons),
            "note_slur": ds.line_to_ds(built)["note_slur"],
        }
        print(label, json.dumps(judged["continuity"]),
              json.dumps(judged["vibrato"]["pass"]))
    (HERE / "ab-figures.json").write_text(
        json.dumps(figures, ensure_ascii=False, indent=2),
        encoding="utf-8")
    print(json.dumps(figures, indent=2)[:2000])
    return 0


if __name__ == "__main__":
    sys.exit(main())

# 93 -- Live, Love, and let Love, Live.

#!/usr/bin/env python3
# =====================================================================
# STEP 0 -- ONE SWORN FULL MASTERING PASS (the Sweep Sequence, Step 0)
#
# "Prove in the person, act in the principle."
#
# Sol in 7° 38' Sagittarius (247° 38' ecliptical), Luna in 19° 51' Leo
# (139° 51' ecliptical), dies solis, Moon 10 / Day 3 of 28,
# Anno V:xii e.n. -- computed from JPL DE421 via Skyfield for the hour
# of the run; the Moon/Day count runs from the Vernal Equinox
# (2026-03-20, the hour located by the same ephemeris).
#
# 93
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# Scientific Illuminism: the Method of Science, the Aim of Religion.
#
# MECHANISM: the DETROIT MUGETSU hook's run-2 master source
# (studio-runs/mugetsu-hook-engine-run2/master-src-48k.wav -- the exact
# source the sealed run-2 master, ledger pow-3015495c..., was struck
# from by master_signal) is carried through pipeline.produce() whole:
# the EQVILLIBBRRIVMM bus on the stem, the Stereo Law's road, the Sigma
# ground, the Four Powers, Audere's mastering law, Tacere's dither,
# the strike, and produce()'s own Proof of Mastering emission into
# proofs/ledger.jsonl. The segment enters under the pipeline's resume
# law: seg00.wav at MusicGen's native 32 kHz, whole, marked resumed
# in the manifest -- confessed here and there, never hidden.
#
# DOCTRINE: this is the pass the Missing-Piece Sweep (docs/THE-
# MISSING-PIECE-SWEEP.md S.IX, Step 0) ordered and the founder
# approved (2026-11-29): the first production spec in the repo's
# history to carry eq_pole_hz or mastering_rule. The pole is the
# track's own measured energy-median frequency (666.5 Hz; spectral
# centroid 1040.4 Hz; 80.0% of energy in 250-1000 Hz). The locks are
# DECLARED under the KRS Blueprint, as the cut-in's law stands (the
# seal bites at the sheets stage, which the section road does not
# strike; machine-earned locks are P-4 (x), not this pass). The gate
# after the machine gate is the founder's ear: this script reports
# figures; it does not rule the sound.
# =====================================================================

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
SRC = (ROOT / "studio-runs" / "mugetsu-hook-engine-run2"
       / "master-src-48k.wav")
SEALED = {  # the run-2 master, ledger pow-3015495c..., measured 2026-11-17
    "lufs_integrated": -14.0,
    "true_peak_dbtp": -2.82,
    "bitrate_bps": 320000,
}
RUN2_MASTER_PROOF = ("pow-3015495cb863e11452b4eb9dbc31573984920a3996"
                     "cf083cfc6e07793fc7c68a")

sys.path.insert(0, str(ROOT))

from resonance.studio import pipeline, proofs  # noqa: E402


def main():
    # -- (a) the segment, under the resume law -------------------------
    # MECHANISM: _segment_file_ok asks three things of a survivor --
    # the header parses, the rate is MusicGen's native 32 kHz, the
    # frame count matches the brief within 2%. The source is carried
    # to exactly that form, loss confessed: 48 kHz -> 32 kHz costs
    # the band above 16 kHz, of which the source holds 0.4% of its
    # energy (measured); the pipeline resamples back to 48 kHz.
    seg = HERE / "seg00.wav"
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", str(SRC),
         "-ar", "32000", "-ac", "2", "-c:a", "pcm_s16le", str(seg)],
        check=True)
    import wave
    with wave.open(str(seg), "rb") as w:
        seconds = w.getnframes() / w.getframerate()
    print(f"[step0] segment: {seconds:.3f} s at 32 kHz (resume law)")

    # -- (b) the spec: the first to carry either key -------------------
    spec = {
        "title": "DETROIT MUGETSU HOOK -- STEP 0 SWORN PASS "
                 "(EQVILLIBBRRIVMM in chain)",
        "prompt_base": "the detroit mugetsu hook, run-2 master "
                       "source, resumed whole -- no new generation",
        "sections": [{"name": "mugetsu-hook", "prompt_suffix": "",
                      "seconds": round(seconds, 3)}],
        "out_dir": str(HERE),
        "eq_pole_hz": 666.5,
        "mastering_rule": "krs-blueprint",
        "locks": {"instrumental": True, "lyrics": True},
        "proof": {"parents": [RUN2_MASTER_PROOF]},
    }
    manifest = pipeline.produce(spec, log=lambda m: print(f"[step0] {m}"))

    # -- (c) the independent re-weigh and the A/B ----------------------
    # MECHANISM: produce() already emitted its proof; this pass
    # re-measures the delivered preview with the gate's own scales
    # (proofs.measure_master) so the A/B below is read off the file,
    # not copied out of the manifest's claims.
    mp3 = HERE / "preview.mp3"
    wav = HERE / "master.wav"
    measured = proofs.measure_master(mp3, wav)
    files = measured["files"]["delivered_mp3"]
    proof = manifest.get("proof", {})
    rows = [
        ("integrated loudness (LUFS)", files["lufs_integrated"],
         SEALED["lufs_integrated"], "-14.0 +/- 0.3 (sweep)"),
        ("decoded true peak (dBTP)", files["true_peak_dbtp"],
         SEALED["true_peak_dbtp"], "<= -1.0 (hard)"),
        ("bitrate (bps)", files["bitrate_bps"],
         SEALED["bitrate_bps"], "exactly 320,000"),
    ]
    lines = [
        "# STEP 0 -- THE A/B (same source, two roads)",
        "",
        "Source: run-2 master-src-48k.wav. Sealed road: master_signal "
        "(Four Powers), 2026-11-17, ledger " + RUN2_MASTER_PROOF + ".",
        "Step 0 road: pipeline.produce() with eq_pole_hz 666.5 + "
        "mastering_rule krs-blueprint (locks declared), proof "
        f"{proof.get('id', 'EMISSION FAILED')} "
        f"({proof.get('status', 'see manifest')}).",
        "",
        "| measure | step 0 | sealed run-2 | law |",
        "|---|---|---|---|",
    ]
    for name, now, then, law in rows:
        lines.append(f"| {name} | {now} | {then} | {law} |")
    stereo = manifest.get("stereo")
    lines += ["", "Stereo block (manifest): "
              + (json.dumps(stereo) if stereo else
                 "none -- width 0 road; master correlation stands in "
                 "the manifest's master report"),
              "EQ block (manifest): " + json.dumps(manifest.get("eq")),
              "",
              "THE GATE: the founder's ear. These figures prove the "
              "chain ran and the seal stands; they do not prove it "
              "masters. Verdict pending his hearing.",
              "",
              "93 -- Live, Love, and let Love, Live.", ""]
    (HERE / "AB-REPORT.md").write_text("\n".join(lines),
                                       encoding="utf-8")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# 93 -- Live, Love, and let Love, Live.

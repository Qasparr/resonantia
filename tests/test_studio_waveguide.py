#!/usr/bin/env python3
# =============================================================================
# RESONANTIA — tests/test_studio_waveguide.py — P-2, the
# waveguide string/body seat, judged analytically BEFORE any
# ear hears it (Sweep §VIII, entry P-2, its sworn test):
#   1. the struck fundamental within PITCH_BOUND_CENTS across
#      the seat's stated range (MIDI 40..76, E2..E5);
#   2. per-partial decay rates within the stated tolerance of
#      the loss filter's DESIGN values (the design table is
#      computed from the filter's own mathematics, so this
#      charges the sound against the design, not against
#      another measurement);
#   3. two-stage decay MEASURED present in the struck note's
#      envelope, ratio inside the stated band;
#   4. the pluck-position law: pluck at L/2 suppresses partial
#      2 by at least PLUCK_FLOOR_DB against pluck at L/4, per
#      sin(n*pi*x/L);
#   5. the lab's spectral reads against the SF2 sample road on
#      the same line (the transcription lab's tsf_render, SSO
#      violin, ~/workspace/lab/16bit-remedy/): partials count
#      and centroid stability across velocities. This is the
#      sweep's KILLING EVIDENCE seated as a test — if the seat
#      measured no richer than the sample road, the piece
#      would not have landed. If the SF2 road cannot run in
#      this environment, the test falls back to the arpeggio's
#      harmonic stack as the stated reference and PRINTS the
#      substitution plainly.
#
# 93.
# Date: 29 November 2026 — Dies Solis, Sol in 7° 38'
# Sagittarius, Luna in 19° 51' Leo, Moon 10 / Day 3 of 28,
# Anno V:xii e.n.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# Method of Science, Aim of Religion — Scientific Illuminism.
#
# All Rights Reserved, Without Prejudice.
# "Live, Love, and let Love, Live."
# =============================================================================

"""Tests for resonance/studio/waveguide.py (Sweep P-2)."""

import math
import struct
import subprocess
import sys
import tempfile
import unittest
import wave
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from resonance.studio import waveguide as wg  # noqa: E402

SR = wg.SR
LAB = Path.home() / "workspace" / "lab" / "16bit-remedy"
TSF = LAB / "bin" / "tsf_render"
SSO = (Path.home() / "workspace" / "lab" / "samples" / "sso-sf2"
       / "Sonatina_Symphonic_Orchestra.sf2")


class TestPitchAccuracy(unittest.TestCase):
    """Sworn test 1: the fundamental, across the stated range."""

    def test_fundamental_within_bound_across_range(self):
        for midi in (40, 45, 52, 57, 64, 69, 76):
            buf, report = wg.strike({"midi": midi, "duration_s": 1.2})
            err = report["measured"]["fundamental_cents_error"]
            self.assertLessEqual(
                abs(err), wg.PITCH_BOUND_CENTS,
                f"MIDI {midi}: {err} cents outside the stated "
                f"+/-{wg.PITCH_BOUND_CENTS} bound")


class TestPartialDecay(unittest.TestCase):
    """Sworn test 2: measured decays against the design table."""

    def test_partial_decays_within_tolerance_of_design(self):
        buf, report = wg.strike({"midi": 57, "duration_s": 2.5})
        measured = report["measured"]["partial_decay_measured_db_per_s"]
        design = report["measured"]["partial_decay_design_db_per_s"]
        self.assertEqual(len(measured), 6)
        for k, (m, d) in enumerate(zip(measured, design), start=1):
            tol = max(wg.DECAY_TOL_FRAC * abs(d), wg.DECAY_TOL_DB_S)
            self.assertLessEqual(
                abs(m - d), tol,
                f"partial {k}: measured {m} dB/s vs design {d} "
                f"dB/s, tolerance {tol}")


class TestTwoStageDecay(unittest.TestCase):
    """Sworn test 3: two distinct decay rates in the envelope."""

    def test_two_stage_decay_measured_present(self):
        buf, report = wg.strike({"midi": 57, "duration_s": 2.5})
        m = report["measured"]
        self.assertLess(m["envelope_early_db_per_s"],
                        m["envelope_late_db_per_s"],
                        "early envelope must fall faster than late")
        lo, hi = wg.TWO_STAGE_BAND
        self.assertGreaterEqual(m["two_stage_ratio"], lo)
        self.assertLessEqual(m["two_stage_ratio"], hi)


class TestPluckPositionLaw(unittest.TestCase):
    """Sworn test 4: sin(n*pi*x/L), charged at partial 2."""

    def test_pluck_at_half_suppresses_partial_2(self):
        f0 = wg.midi_to_freq(57)
        half, _ = wg.strike({"midi": 57, "duration_s": 1.2,
                             "pluck_position": 0.5})
        quarter, _ = wg.strike({"midi": 57, "duration_s": 1.2,
                                "pluck_position": 0.25})
        a_half = wg.partial_amplitudes(half, f0, kmax=2)
        a_quarter = wg.partial_amplitudes(quarter, f0, kmax=2)
        drop_db = 20.0 * math.log10(a_half[1] / a_quarter[1])
        self.assertLessEqual(
            drop_db, -wg.PLUCK_FLOOR_DB,
            f"partial 2 at L/2 is only {drop_db:.1f} dB below "
            f"L/4; the law requires at least "
            f"{wg.PLUCK_FLOOR_DB} dB")


def _write_midi(path, note=69, vel=92, dur_s=2.0, program=42):
    """A one-note SMF, hand-rolled (the lab road's own idiom)."""
    def varlen(n):
        parts = [n & 0x7F]
        n >>= 7
        while n:
            parts.append((n & 0x7F) | 0x80)
            n >>= 7
        return bytes(reversed(parts))

    tpq = 480
    ev = bytearray()
    ev += b"\x00\xff\x51\x03" + struct.pack(">I", 500000)[1:]
    ev += b"\x00\xc0" + bytes([program])
    ev += b"\x00\x90" + bytes([note, vel])
    ev += varlen(int(dur_s * tpq)) + b"\x80" + bytes([note, 0])
    ev += b"\x00\xff\x2f\x00"
    data = (b"MThd" + struct.pack(">IHHH", 6, 0, 1, tpq)
            + b"MTrk" + struct.pack(">I", len(ev)) + bytes(ev))
    Path(path).write_bytes(data)


def _read_wav_mono(path):
    with wave.open(str(path), "rb") as w:
        sr = w.getframerate()
        ch = w.getnchannels()
        raw = w.readframes(w.getnframes())
    a = np.frombuffer(raw, dtype=np.int16).astype(np.float64) / 32768.0
    return a.reshape(-1, ch).mean(axis=1), sr


def _sf2_reference_reads():
    """The sample road on the same line: A3, SSO violin solo
    (bank 0 program 42, the lab RECEIPT's preset), velocity 92
    (the lab render road's own fixed velocity). Returns its
    spectral reads, or None if the road cannot run here."""
    if not (TSF.exists() and SSO.exists()):
        return None
    try:
        with tempfile.TemporaryDirectory() as td:
            mid = Path(td) / "line.mid"
            out = Path(td) / "line.wav"
            _write_midi(mid)
            r = subprocess.run([str(TSF), str(SSO), str(mid), str(out)],
                               capture_output=True, text=True, timeout=120)
            if r.returncode != 0 or not out.exists():
                return None
            buf, sr = _read_wav_mono(out)
    except Exception:
        return None
    return wg.spectral_reads(buf, wg.midi_to_freq(57), sr=sr)


class TestSpectralReadsAgainstSampleRoad(unittest.TestCase):
    """Sworn test 5: richness and centroid stability."""

    def test_partials_and_centroid_across_velocities(self):
        f0 = wg.midi_to_freq(57)
        reads = {}
        for vel in (0.45, 0.72, 1.0):
            buf, _ = wg.strike({"midi": 57, "duration_s": 1.2,
                                "velocity": vel})
            reads[vel] = wg.spectral_reads(buf, f0)
        cents = np.array([reads[v]["centroid_hz"] for v in reads])
        median = float(np.median(cents))
        for v, r in reads.items():
            self.assertLessEqual(
                abs(r["centroid_hz"] - median),
                wg.CENTROID_STABILITY_FRAC * median,
                f"velocity {v}: centroid {r['centroid_hz']} Hz "
                f"drifts past +/-{wg.CENTROID_STABILITY_FRAC:.0%} "
                f"of the median {median:.1f} Hz")
        wg_count = reads[0.72]["partials_above_-50db"]
        ref = _sf2_reference_reads()
        if ref is None:
            # The stated substitution, printed plainly: the
            # arpeggio's harmonic stack (1/k^0.9, k = 1..10) is
            # the reference — ten partials by construction.
            print("\nSUBSTITUTION: the SF2/tsf_render road could "
                  "not run in this environment; the reference is "
                  "the arpeggio's harmonic stack (10 partials by "
                  "construction). The killing-evidence comparison "
                  "against the sample road stands UNPROVEN here.")
            ref_count = 10
            fraction = 1.0
        else:
            ref_count = ref["partials_above_-50db"]
            fraction = wg.RICHNESS_FRACTION_OF_SAMPLE_ROAD
        self.assertGreaterEqual(
            wg_count, fraction * ref_count,
            f"waveguide partials {wg_count} vs reference "
            f"{ref_count}: the seat measures no richer than the "
            f"road it was built to surpass (killing evidence)")


class TestSeatDiscipline(unittest.TestCase):
    """The engagement law and the spec's honesty."""

    def test_unknown_spec_key_refused_by_name(self):
        with self.assertRaises(ValueError):
            wg.strike({"midi": 57, "bogus_key": 1})

    def test_deterministic_restrike(self):
        a, _ = wg.strike({"midi": 57, "duration_s": 0.5})
        b, _ = wg.strike({"midi": 57, "duration_s": 0.5})
        self.assertTrue(np.array_equal(a, b))

    def test_note_name_door(self):
        self.assertEqual(wg.note_to_midi("A3"), 57)
        buf, report = wg.strike({"note": "A3", "duration_s": 0.5})
        self.assertEqual(report["design"]["f0_hz"], 220.0)


if __name__ == "__main__":
    unittest.main()

# 93 — Live, Love, and let Love, Live.

#!/usr/bin/env python3
# =============================================================================
# RESONANTIA — tests/test_studio_pitch_path.py — P-1, the
# continuous pitch-path seat, judged analytically: the path
# honours its stated cents-per-frame bound outside consonant
# boundaries where the staircase it replaces does not; vibrato
# is MEASURED present on vowels sustained past the stated
# floor; slur flags are written only under engagement; and the
# seat's stated bounds agree with the exam judge's, so neither
# side can loosen silently.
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

"""Tests for resonance/studio/pitch_path.py + the P-1 judge."""

import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from resonance.studio import diffsinger as ds  # noqa: E402
from resonance.studio import pitch_path as pp  # noqa: E402
from resonance.studio import vocal_exam as exam  # noqa: E402

FPS = ds.FPS


def _line_frames(ph_midi, ph_frames):
    return np.repeat(np.asarray(ph_midi, dtype=float),
                     np.asarray(ph_frames, dtype=int))


def _consonant_frames(ph_frames, is_vowel, is_rest):
    """Frame indices where a consonant phoneme begins."""
    out, acc = set(), 0
    for n, v, r in zip(ph_frames, is_vowel, is_rest):
        if not v and not r and acc > 0:
            out.add(acc)
        acc += int(n)
    return out


def _vowel_segments(ph_frames, is_vowel, ph_midi):
    segs, acc = [], 0
    for n, v, m in zip(ph_frames, is_vowel, ph_midi):
        if v and m > 0:
            segs.append((acc, acc + int(n)))
        acc += int(n)
    return segs


# A synthetic line with planted truth: consonant+vowel morae
# climbing 68 -> 71, then a VOWEL->VOWEL note change 71 -> 75
# (phonemes 3 -> 4: the transition the sworn test charges,
# since no consonant stands on that boundary), one long
# sustained vowel (0.60 s) on the 75, then a rest and a
# re-attack at 68 whose vowel (0.28 s) sits UNDER the
# vibrato sustain floor.
PH_MIDI = [68, 68, 71, 71, 75, 75, 0, 68, 68]
PH_FRAMES = [9, 18, 9, 18, 9, 52, 12, 9, 24]
IS_VOWEL = [False, True, False, True, True, True,
            False, False, True]
IS_REST = [False, False, False, False, False, False,
           True, False, False]


class TestBoundsAgree(unittest.TestCase):
    def test_seat_and_judge_state_the_same_law(self):
        self.assertEqual(pp.BOUND_CENTS_PER_FRAME,
                         exam.PITCH_PATH_BOUND_CENTS_PER_FRAME)
        self.assertEqual(pp.VIBRATO_DEPTH_CENTS
                         >= exam.VIBRATO_DEPTH_FLOOR_CENTS, True)
        self.assertEqual(pp.VIBRATO_MIN_SUSTAIN_S,
                         exam.VIBRATO_MIN_SUSTAIN_S)
        self.assertTrue(exam.VIBRATO_BAND_HZ[0] <= pp.VIBRATO_RATE_HZ
                        <= exam.VIBRATO_BAND_HZ[1])


class TestContinuity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.path = pp.build_pitch_path(
            PH_MIDI, PH_FRAMES, IS_VOWEL, IS_REST)
        cls.cons = _consonant_frames(PH_FRAMES, IS_VOWEL, IS_REST)
        cls.segs = _vowel_segments(PH_FRAMES, IS_VOWEL, PH_MIDI)

    def test_path_passes_the_judge(self):
        out = exam.judge_pitch_path(
            self.path["f0"], vowel_segments=self.segs,
            consonant_frames=self.cons)
        self.assertTrue(out["continuity"]["pass"], out)
        self.assertLessEqual(
            out["continuity"]["max_step_cents"],
            pp.BOUND_CENTS_PER_FRAME)

    def test_path_passes_even_with_no_exclusions(self):
        # Stronger than the sworn test: the seat's limiter
        # honours the bound at consonant boundaries too.
        out = exam.judge_pitch_path(self.path["f0"])
        self.assertTrue(out["continuity"]["pass"], out)

    def test_staircase_fails_the_judge(self):
        stair = pp.staircase_f0(PH_MIDI, PH_FRAMES)
        out = exam.judge_pitch_path(
            stair, vowel_segments=self.segs,
            consonant_frames=self.cons)
        self.assertFalse(out["continuity"]["pass"])
        # The 71 -> 75 vowel-boundary step is a major third.
        self.assertGreater(out["continuity"]["max_step_cents"],
                           300.0)

    def test_rests_stay_silent_and_frames_untouched(self):
        f0 = self.path["f0"]
        self.assertEqual(len(f0), sum(PH_FRAMES))
        rest0 = sum(PH_FRAMES[:6])
        self.assertTrue(np.all(f0[rest0:rest0 + 12] == 0.0))
        self.assertTrue(np.all(f0[:rest0] > 0))

    def test_targets_are_reached(self):
        # Mid-sustained-vowel frames sit on the note's pitch
        # (within vibrato + settling tolerance).
        midi = self.path["midi"]
        seg = slice(sum(PH_FRAMES[:5]) + 30, sum(PH_FRAMES[:6]) - 5)
        self.assertTrue(np.all(np.abs(midi[seg] - 75) < 0.6))

    def test_deterministic(self):
        again = pp.build_pitch_path(
            PH_MIDI, PH_FRAMES, IS_VOWEL, IS_REST)
        self.assertTrue(np.array_equal(self.path["f0"],
                                       again["f0"]))

    def test_unknown_param_refused_by_name(self):
        with self.assertRaises(ValueError):
            pp.build_pitch_path(PH_MIDI, PH_FRAMES, IS_VOWEL,
                                IS_REST, params={"warp": 9})


class TestVibratoMeasured(unittest.TestCase):
    def test_vibrato_present_on_the_sustained_vowel(self):
        path = pp.build_pitch_path(
            PH_MIDI, PH_FRAMES, IS_VOWEL, IS_REST)
        segs = _vowel_segments(PH_FRAMES, IS_VOWEL, PH_MIDI)
        out = exam.judge_pitch_path(path["f0"],
                                    vowel_segments=segs)
        measured = [s for s in out["vibrato"]["segments"]
                    if s["state"] == "MEASURED"]
        self.assertEqual(len(measured), 1)   # only the 0.60 s one
        self.assertTrue(measured[0]["present"], measured)
        self.assertGreaterEqual(measured[0]["depth_cents"],
                                exam.VIBRATO_DEPTH_FLOOR_CENTS)
        self.assertTrue(out["vibrato"]["pass"])

    def test_staircase_has_no_vibrato(self):
        stair = pp.staircase_f0(PH_MIDI, PH_FRAMES)
        segs = _vowel_segments(PH_FRAMES, IS_VOWEL, PH_MIDI)
        out = exam.judge_pitch_path(stair, vowel_segments=segs)
        self.assertFalse(out["vibrato"]["pass"])


class TestSlurEngagement(unittest.TestCase):
    def _built(self, pitch_path):
        import json
        import tempfile
        bank = Path(tempfile.mkdtemp())
        ph = {"SP": 0, "AP": 1, "ja/a": 2, "ja/k": 3}
        langs = {"ja": 2}
        (bank / "phonemes.json").write_text(json.dumps(ph))
        (bank / "languages.json").write_text(json.dumps(langs))
        line = {"id": "t", "lang": "ja", "speaker": "Civet",
                "text": "kaka",
                "morae": [["k", "a"], ["k", "a"], ["SP"],
                          ["k", "a"]],
                "notes": [{"midi": 68, "dur": 0.4},
                          {"midi": 68, "dur": 0.4},
                          {"midi": 68, "dur": 0.4},
                          {"midi": 71, "dur": 0.4}],
                "offset": 0.0}
        return ds.build_line(line, ph, langs,
                             pitch_path=pitch_path)

    def test_disengaged_writes_no_slur_key_and_zero_ds(self):
        b = self._built(False)
        self.assertNotIn("note_slur", b)
        seg = ds.line_to_ds(b)
        self.assertEqual(seg["note_slur"], "0 0 0 0")

    def test_engaged_slur_only_across_the_unrested_join(self):
        b = self._built(True)
        # Note 2 joins note 1 with no rest between -> slur.
        # Note 3 IS the rest note -> no slur. Note 4 follows
        # the rest -> no slur.
        self.assertEqual(b["note_slur"], [0, 1, 0, 0])
        seg = ds.line_to_ds(b)
        self.assertEqual(seg["note_slur"], "0 1 0 0")

    def test_engagement_changes_nothing_else_in_the_build(self):
        a, b = self._built(False), self._built(True)
        for key in ("tokens", "languages", "ph_midi", "word_div",
                    "word_dur", "ph_names", "asked_s"):
            self.assertEqual(a[key], b[key], key)


if __name__ == "__main__":
    unittest.main()

# 93 -- Live, Love, and let Love, Live.

#!/usr/bin/env python3
# =============================================================================
# RESONANTIA — tests/test_studio_tritone.py — the tritone seat
# judged by exhaustion: Z12 is small enough that every theorem
# the module states is checked over ALL of its cases, not sampled.
#
# 93.
# Date: Sol in 9° 23' Sagittarius (249° 23'), Luna in 13° 27'
#   Virgo (163° 27'), dies Martis, Moon 10 / Day 5 of 28,
#   Anno V:xii e.n.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe,
# ARR — All Rights Reserved, Without Prejudice.
# Method of Science, Aim of Religion — Scientific Illuminism.
#
# SCIENTIFIC ILLUMINISM: the module's four theorems are universal
# statements over a finite set (the twelve pitch classes, the
# twelve inversions, the twelve directed intervals) and over
# closed-form frequency ratios. These tests therefore run
# EXHAUSTIVELY where the domain is finite — every pitch class,
# every dyad type, every inversion index — and assert the
# frequency forms against values computed from 2^(6/12) by hand
# arithmetic, not from the module's own constant. Refusals are
# asserted by the module's own error name. No snapshots: a stored
# table could only prove the code agrees with itself.
#
# All Rights Reserved, Without Prejudice.
# "Live, Love, and let Love, Live."
# =============================================================================

"""Tests for resonance/studio/tritone.py, by exhaustion over Z12."""

import math
import unittest

from resonance.studio import tritone
from resonance.studio.tritone import TritoneError

ALL_PCS = range(12)
# Every dyad type, by its lower member 0 and its interval class.
DYAD_TYPES = [(0, k) for k in range(1, 7)]


class TestAntipode(unittest.TestCase):
    """Theorem 1: the antipode map — order two, fixed-point-free."""

    def test_antipode_is_plus_six(self):
        for pc in ALL_PCS:
            self.assertEqual(tritone.antipode(pc), (pc + 6) % 12)

    def test_antipode_is_involution(self):
        for pc in ALL_PCS:
            self.assertEqual(
                tritone.antipode(tritone.antipode(pc)), pc)

    def test_antipode_has_no_fixed_pitch_class(self):
        # The antipode is a half-turn: no note is its own partner.
        for pc in ALL_PCS:
            self.assertNotEqual(tritone.antipode(pc), pc)

    def test_antipode_is_the_unique_order_two_translation(self):
        # Among the twelve translations x -> x + k, only k = 0
        # (identity) and k = 6 have order dividing two.
        for k in range(12):
            order_two = all((pc + 2 * k) % 12 == pc for pc in ALL_PCS)
            self.assertEqual(order_two, k in (0, 6), f"k={k}")

    def test_is_antipodal(self):
        self.assertTrue(tritone.is_antipodal(0, 6))
        self.assertTrue(tritone.is_antipodal(11, 5))  # B and F
        self.assertFalse(tritone.is_antipodal(0, 5))
        self.assertFalse(tritone.is_antipodal(0, 0))


class TestIntervalClass(unittest.TestCase):

    def test_interval_class_symmetric_and_bounded(self):
        for a in ALL_PCS:
            for b in ALL_PCS:
                ic = tritone.interval_class(a, b)
                self.assertEqual(ic, tritone.interval_class(b, a))
                self.assertTrue(0 <= ic <= 6)

    def test_tritone_is_class_six(self):
        for pc in ALL_PCS:
            self.assertEqual(
                tritone.interval_class(pc, tritone.antipode(pc)), 6)

    def test_class_six_is_its_own_complement(self):
        # ic = 12 - ic has the one non-trivial solution ic = 6:
        # classes 1..5 pair off (1,5) (2,4) around the fixed 6 —
        # checked here as: no class 1..5 equals 12 minus itself
        # under the directed reading.
        for d in range(12):
            self.assertEqual(
                tritone.invert_directed_interval(d) == d,
                d in (0, 6), f"d={d}")


class TestInversionFixedPoint(unittest.TestCase):
    """Theorems 2 and 3: inversion's fixed points are the tritone's."""

    def test_self_inverse_directed_intervals(self):
        self.assertEqual(
            tritone.self_inverse_directed_intervals(), [0, 6])

    def test_inversion_fixed_pitch_classes(self):
        for n in range(12):
            fixed = tritone.inversion_fixed_pitch_classes(n)
            if n % 2 == 1:
                self.assertEqual(fixed, ())
            else:
                self.assertEqual(fixed, (n // 2, n // 2 + 6))
                # The held pair is always a tritone pair.
                self.assertTrue(tritone.is_antipodal(*fixed))

    def test_pointwise_fixing_only_for_tritones(self):
        # Exhaustive over dyad types: a dyad type admits an
        # inversion holding BOTH members pointwise iff it is
        # the tritone type (interval class 6).
        for a, b in DYAD_TYPES:
            indices = tritone.pointwise_fixing_indices({a, b})
            if tritone.interval_class(a, b) == 6:
                self.assertEqual(indices, [0])
            else:
                self.assertEqual(indices, [], f"dyad {(a, b)}")

    def test_pointwise_fixing_indices_of_transposed_tritones(self):
        # The one axis through both notes: index 2x (mod 12).
        for x in ALL_PCS:
            dyad = {x, tritone.antipode(x)}
            self.assertEqual(
                tritone.pointwise_fixing_indices(dyad),
                [(2 * x) % 12])

    def test_every_dyad_is_swapped_by_its_midpoint_inversion(self):
        # The honest boundary of the claim: setwise fixing by the
        # midpoint inversion (index = a + b) holds for ALL dyads,
        # so the seat claims the pointwise hold, not this.
        for a, b in DYAD_TYPES:
            image = tritone.invert_dyad({a, b}, (a + b) % 12)
            self.assertEqual(image, frozenset({a, b}))

    def test_invert_dyad_of_tritone_stays_tritone(self):
        # Under EVERY inversion, a tritone dyad maps to a
        # tritone dyad — the class is inversion-proof.
        for x in ALL_PCS:
            dyad = {x, tritone.antipode(x)}
            for n in range(12):
                self.assertTrue(
                    tritone.is_tritone_dyad(
                        tritone.invert_dyad(dyad, n)))


class TestScaleMembership(unittest.TestCase):
    """The plate's scale claim, as pair counts (audit claim T11)."""

    def test_whole_tone_collection(self):
        whole_tone = {0, 2, 4, 6, 8, 10}
        self.assertEqual(
            tritone.tritone_pairs(whole_tone),
            [(0, 6), (2, 8), (4, 10)])

    def test_octatonic_collection(self):
        octatonic = {0, 1, 3, 4, 6, 7, 9, 10}
        self.assertEqual(len(tritone.tritone_pairs(octatonic)), 4)

    def test_diminished_seventh_chord(self):
        self.assertEqual(
            tritone.tritone_pairs({0, 3, 6, 9}), [(0, 6), (3, 9)])

    def test_diatonic_collection_has_exactly_one(self):
        c_major = {0, 2, 4, 5, 7, 9, 11}
        self.assertEqual(tritone.tritone_pairs(c_major), [(5, 11)])

    def test_chromatic_has_six(self):
        self.assertEqual(
            len(tritone.tritone_pairs(set(ALL_PCS))), 6)


class TestFrequency(unittest.TestCase):
    """Theorem 4 and the field measurement, against hand values."""

    def test_ratio_is_sqrt_two(self):
        self.assertAlmostEqual(
            tritone.TRITONE_RATIO, math.sqrt(2.0), places=15)
        self.assertEqual(tritone.TRITONE_CENTS, 600.0)
        self.assertEqual(tritone.TRITONE_SEMITONES, 6)

    def test_equal_division_of_the_octave(self):
        # r = 2 / r: the interval f -> f·r and f·r -> 2f agree.
        r = tritone.TRITONE_RATIO
        self.assertAlmostEqual(r, 2.0 / r, places=15)

    def test_tritone_above_and_below(self):
        self.assertAlmostEqual(
            tritone.tritone_above_hz(100.0), 100.0 * math.sqrt(2.0))
        self.assertAlmostEqual(
            tritone.tritone_below_hz(100.0), 100.0 / math.sqrt(2.0))
        self.assertAlmostEqual(
            tritone.tritone_below_hz(tritone.tritone_above_hz(440.0)),
            440.0)

    def test_frequency_inversion_swaps_the_dyad(self):
        f = 220.0
        top = tritone.tritone_above_hz(f)
        center = f * 2.0 ** 0.25  # geometric mean of the dyad
        self.assertAlmostEqual(
            tritone.invert_frequency_hz(f, center), top)
        self.assertAlmostEqual(
            tritone.invert_frequency_hz(top, center), f)

    def test_house_field_measurement(self):
        report = tritone.house_field_tritone()
        self.assertEqual(report["field_hz"], 432.0)
        # 432 * sqrt(2) = 610.940258..., by hand arithmetic.
        self.assertAlmostEqual(report["above_hz"], 610.940, places=3)
        self.assertAlmostEqual(report["below_hz"], 305.470, places=3)
        self.assertAlmostEqual(report["cents"], 600.0)

    def test_just_intonation_seam_is_printed(self):
        # The module carries the JI pair as named constants:
        # 45/32 (590.22 cents) and 64/45 (609.78 cents) straddle
        # the equal-temperament 600 — neither equals sqrt(2).
        aug = 1200.0 * math.log2(tritone.JUST_AUGMENTED_FOURTH)
        dim = 1200.0 * math.log2(tritone.JUST_DIMINISHED_FIFTH)
        self.assertAlmostEqual(aug, 590.22, places=2)
        self.assertAlmostEqual(dim, 609.78, places=2)
        self.assertNotAlmostEqual(
            tritone.JUST_AUGMENTED_FOURTH, tritone.TRITONE_RATIO)


class TestRefusals(unittest.TestCase):
    """Every refusal by name, per house law."""

    def test_pitch_class_type_refusals(self):
        with self.assertRaises(TritoneError):
            tritone.antipode(2.5)
        with self.assertRaises(TritoneError):
            tritone.antipode(True)
        with self.assertRaises(TritoneError):
            tritone.antipode("C")

    def test_inversion_index_refusals(self):
        with self.assertRaises(TritoneError):
            tritone.invert_pitch_class(0, 12)
        with self.assertRaises(TritoneError):
            tritone.invert_pitch_class(0, -1)
        with self.assertRaises(TritoneError):
            tritone.invert_pitch_class(0, 1.5)

    def test_dyad_refusals(self):
        with self.assertRaises(TritoneError):
            tritone.pointwise_fixing_indices({0})       # one member
        with self.assertRaises(TritoneError):
            tritone.pointwise_fixing_indices({0, 4, 7})  # a triad
        with self.assertRaises(TritoneError):
            tritone.pointwise_fixing_indices({0, 12})   # same class

    def test_frequency_refusals(self):
        for bad in (0.0, -110.0, float("nan"), float("inf")):
            with self.assertRaises(TritoneError):
                tritone.tritone_above_hz(bad)
            with self.assertRaises(TritoneError):
                tritone.tritone_below_hz(bad)
            with self.assertRaises(TritoneError):
                tritone.invert_frequency_hz(440.0, bad)

    def test_directed_interval_refusals(self):
        with self.assertRaises(TritoneError):
            tritone.invert_directed_interval(12)
        with self.assertRaises(TritoneError):
            tritone.invert_directed_interval(-1)


if __name__ == "__main__":
    unittest.main()

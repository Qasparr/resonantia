#!/usr/bin/env python3
# =============================================================================
# RESONANTIA — tests/test_studio_phasor.py — the Euler seat judged
# where judgement can reach: the series road against the library
# road, the helix projections measured on dense traces, and the
# Fourier seat's bins rebuilt from their phasor split.
#
# 93.
# Date: Sol in 9° 45' Sagittarius (249° 45'), Luna in 18° 19'
#   Virgo (168° 19'), dies Martis, Moon 10 / Day 5 of 28,
#   Anno V:xii e.n.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe,
# ARR — All Rights Reserved, Without Prejudice.
# Method of Science, Aim of Religion — Scientific Illuminism.
#
# SCIENTIFIC ILLUMINISM: the assertions that are exact by
# construction (the side projections ARE the parametrized traces)
# are asserted to float precision; the assertions that carry
# content (the series road's convergence, the down-axis radius,
# the angle advance, the bin rebuild) are asserted against
# stated bounds with the measured figures in the module's
# header. The library road is asserted only as the consistency
# read its docstring declares — a bound of 1e-12, never zero,
# so the test cannot pretend two engines agreed when one
# engine read itself.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# "Live, Love, and let Love, Live."
# =============================================================================

"""Tests for resonance/studio/phasor.py."""

import cmath
import math
import unittest

import numpy as np

from resonance.studio import fourier, phasor
from resonance.studio.phasor import PhasorError


class TestPhasorSeat(unittest.TestCase):
    """The unit phasor as a named operation."""

    def test_modulus_is_one(self):
        for theta in (0.0, 0.7, -2.3, math.pi, 100.0, -1000.0):
            self.assertAlmostEqual(abs(phasor.phasor(theta)), 1.0,
                                   places=14)

    def test_cardinal_points(self):
        self.assertEqual(phasor.phasor(0.0), 1.0 + 0.0j)
        z = phasor.phasor(math.pi / 2.0)
        self.assertAlmostEqual(z.real, 0.0, places=15)
        self.assertAlmostEqual(z.imag, 1.0, places=15)
        z = phasor.phasor(math.pi)
        self.assertAlmostEqual(z.real, -1.0, places=15)
        self.assertAlmostEqual(z.imag, 0.0, places=15)

    def test_matches_cos_sin(self):
        rng = np.random.default_rng(93)
        for theta in rng.uniform(-50.0, 50.0, 500):
            z = phasor.phasor(float(theta))
            self.assertAlmostEqual(z.real, math.cos(theta),
                                   places=13)
            self.assertAlmostEqual(z.imag, math.sin(theta),
                                   places=13)

    def test_periodicity(self):
        for theta in (0.3, -1.7, 4.2):
            a = phasor.phasor(theta)
            b = phasor.phasor(theta + 2.0 * math.pi)
            self.assertLess(abs(a - b), 1e-14)

    def test_refusals_by_name(self):
        for bad in (float("nan"), float("inf"), "1.0", True, None):
            with self.assertRaises(PhasorError):
                phasor.phasor(bad)


class TestTwoRoads(unittest.TestCase):
    """Euler's formula witnessed by two engines that share none."""

    def test_library_road_is_a_consistency_read(self):
        # The bound is 1e-12, not 0: the docstring declares this
        # road a consistency read, and the test asserts no more.
        self.assertLess(phasor.euler_residual(), 1e-12)

    def test_series_road_converges(self):
        # The independent witness: partial sums approaching
        # cos + i sin, the error falling with the term count.
        xs = np.linspace(-math.pi, math.pi, 401)
        errors = []
        for terms in (10, 20, 30):
            worst = max(
                abs(phasor.euler_series(float(x), terms=terms)
                    - complex(math.cos(x), math.sin(x)))
                for x in xs)
            errors.append(worst)
        self.assertLess(errors[1], errors[0])
        self.assertLess(errors[2], errors[1])
        self.assertLess(errors[2], 1e-12)

    def test_series_matches_phasor(self):
        for theta in (0.0, 1.0, -2.5, math.pi):
            self.assertLess(
                abs(phasor.euler_series(theta, terms=40)
                    - phasor.phasor(theta)), 1e-13)

    def test_identity_residual_against_the_house_seat(self):
        # The house seated 1.22e-16 on 2026-11-26 (Synergy
        # audit). The seat re-strikes it: agreement to the
        # seat's own precision, not a fresh derivation.
        self.assertLess(phasor.euler_identity_residual(), 2e-16)
        self.assertGreater(phasor.euler_identity_residual(), 0.0)

    def test_series_refusals(self):
        with self.assertRaises(PhasorError):
            phasor.euler_series(1.0, terms=0)
        with self.assertRaises(PhasorError):
            phasor.euler_series(float("nan"))


class TestHelixProjections(unittest.TestCase):
    """The reel's geometry, measured on a dense trace."""

    def setUp(self):
        self.t = np.linspace(0.0, 8.0 * math.pi, 200_001)
        self.points = phasor.helix_points(self.t)

    def test_down_axis_is_the_unit_circle(self):
        report = phasor.projection_report(self.t)
        self.assertLess(report["radius_deviation_max"], 1e-12)

    def test_radius_stands_helix_not_spiral(self):
        report = phasor.projection_report(self.t)
        self.assertAlmostEqual(report["radial_min"], 1.0,
                               places=12)
        self.assertAlmostEqual(report["radial_max"], 1.0,
                               places=12)
        self.assertLess(report["radial_variance"], 1e-24)

    def test_angle_advances_with_the_parameter(self):
        report = phasor.projection_report(self.t)
        self.assertAlmostEqual(report["angle_advance"],
                               report["parameter_advance"],
                               places=9)

    def test_side_projections_are_the_school_waves(self):
        x_trace = phasor.project_side(self.points, "x")
        y_trace = phasor.project_side(self.points, "y")
        self.assertLess(
            float(np.max(np.abs(x_trace - np.cos(self.t)))), 1e-15)
        self.assertLess(
            float(np.max(np.abs(y_trace - np.sin(self.t)))), 1e-15)

    def test_down_axis_drops_the_axis(self):
        x, y = phasor.project_down_axis(self.points)
        self.assertTrue(np.array_equal(x, self.points[0]))
        self.assertTrue(np.array_equal(y, self.points[1]))

    def test_refusals_by_name(self):
        with self.assertRaises(PhasorError):
            phasor.project_side(self.points, "z")
        with self.assertRaises(PhasorError):
            phasor.helix_points(np.array([0.0, np.nan]))
        with self.assertRaises(PhasorError):
            phasor.helix_points(np.array([1.0]))


class TestBinPhasor(unittest.TestCase):
    """The Fourier seat's bins, read as the phasors they are."""

    def setUp(self):
        # A whole-cycle tone: its energy stands in one bin,
        # whose phasor the seat must rebuild exactly.
        self.rate = 48_000.0
        n = 4_800
        t = np.arange(n) / self.rate
        self.signal = 0.5 * np.sin(2.0 * np.pi * 1_000.0 * t)
        self.record = fourier.transform(self.signal, self.rate)

    def test_split_rebuilds_the_coefficient(self):
        rng = np.random.default_rng(7)
        for k in rng.integers(0, self.record.coefficients.size,
                              50):
            reading = phasor.bin_phasor(self.record, int(k))
            rebuilt = reading.magnitude * reading.unit
            self.assertLess(
                abs(rebuilt - self.record.coefficients[k]),
                1e-9 * max(1.0, reading.magnitude))

    def test_tone_bin_carries_the_tones_phase(self):
        # sin(θ) = cos(θ − π/2): the 1 kHz bin of a sine reads
        # phase −π/2 under the rFFT's cosine convention.
        k = int(round(1_000.0 * self.record.n_samples
                      / self.rate))
        reading = phasor.bin_phasor(self.record, k)
        self.assertAlmostEqual(reading.phase, -math.pi / 2.0,
                               places=9)
        self.assertAlmostEqual(abs(reading.unit), 1.0, places=14)

    def test_refusals_by_name(self):
        with self.assertRaises(PhasorError):
            phasor.bin_phasor(self.record,
                              self.record.coefficients.size)
        with self.assertRaises(PhasorError):
            phasor.bin_phasor("not a record", 0)
        silent = fourier.transform(np.zeros(64), self.rate)
        with self.assertRaises(PhasorError):
            phasor.bin_phasor(silent, 3)


if __name__ == "__main__":
    unittest.main()

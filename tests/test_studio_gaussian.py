#!/usr/bin/env python3
# =============================================================================
# RESONANTIA — tests/test_studio_gaussian.py — the Gaussian
# seat judged where judgement can reach: the area by the
# squaring trick's own two roads against π, erf against the
# library witness it owes nothing to, and the bell through the
# house Fourier seat against the fixed point.
#
# 93.
# Date: Sol in 9° 47' Sagittarius (249° 47'), Luna in 18° 44'
#   Virgo (168° 44'), dies Martis, Moon 10 / Day 5 of 28,
#   Anno V:xii e.n.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe,
# ARR — All Rights Reserved, Without Prejudice.
# Method of Science, Aim of Religion — Scientific Illuminism.
#
# SCIENTIFIC ILLUMINISM: the bounds asserted here sit at least
# two orders of magnitude above the module's measured figures
# (printed in its header), so the battery swears the LAW — the
# roads agree with π, √π, 1, and the library erf — and not a
# float accident of one machine's rounding. The tail bound is
# asserted as the inequality it is: the quadrature's deviation
# may be smaller than the bound, never required to equal it.
# math.erf appears ONLY here, as the independent witness;
# gaussian.erf_gauss is forbidden it by construction.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# "Live, Love, and let Love, Live."
# =============================================================================

"""Tests for resonance/studio/gaussian.py."""

import math
import unittest

import numpy as np

from resonance.studio import gaussian
from resonance.studio.gaussian import GaussianError


class TestBell(unittest.TestCase):
    """The curve itself."""

    def test_cardinal_values(self):
        self.assertEqual(float(gaussian.bell(0.0)), 1.0)
        self.assertAlmostEqual(float(gaussian.bell(1.0)),
                               math.exp(-1.0), places=15)
        self.assertAlmostEqual(float(gaussian.bell(2.0)),
                               math.exp(-4.0), places=15)

    def test_even_symmetry(self):
        x = np.linspace(0.0, 5.0, 51)
        np.testing.assert_array_equal(gaussian.bell(-x),
                                      gaussian.bell(x))

    def test_nonfinite_refused(self):
        with self.assertRaises(GaussianError):
            gaussian.bell(np.array([0.0, np.inf]))


class TestTailBound(unittest.TestCase):
    """The tail law: an inequality with a proof."""

    def test_value_at_six(self):
        self.assertAlmostEqual(gaussian.tail_bound(6.0),
                               math.exp(-36.0) / 12.0, places=30)
        self.assertLess(gaussian.tail_bound(6.0), 1e-16)

    def test_decreases_with_a(self):
        self.assertLess(gaussian.tail_bound(8.0),
                        gaussian.tail_bound(4.0))

    def test_nonpositive_refused(self):
        for bad in (0.0, -1.0):
            with self.assertRaises(GaussianError):
                gaussian.tail_bound(bad)


class TestIntegral(unittest.TestCase):
    """The area, computed — judged against √π."""

    def test_area_is_sqrt_pi(self):
        r = gaussian.integral()
        self.assertLess(r.deviation, 1e-13)
        self.assertAlmostEqual(r.value, gaussian.SQRT_PI,
                               places=13)

    def test_tail_bound_rides_beside(self):
        r = gaussian.integral()
        self.assertEqual(r.tail_bound,
                         2.0 * gaussian.tail_bound(r.half_width))
        self.assertLess(r.tail_bound, 1e-16)

    def test_half_area(self):
        r = gaussian.integral()
        self.assertAlmostEqual(0.5 * r.value,
                               math.sqrt(math.pi) / 2.0, places=13)

    def test_window_refusals(self):
        with self.assertRaises(GaussianError):
            gaussian.integral(half_width=0.0)
        with self.assertRaises(GaussianError):
            gaussian.integral(nodes=4)


class TestSquaringTrick(unittest.TestCase):
    """A² by both slicings of the hill — the reel's argument."""

    def test_cartesian_road(self):
        self.assertAlmostEqual(gaussian.squared_cartesian(),
                               math.pi, places=12)

    def test_polar_roads(self):
        sq = gaussian.squared_polar()
        self.assertAlmostEqual(sq.u_integral, 1.0, places=11)
        self.assertAlmostEqual(sq.polar_u, math.pi, places=11)
        self.assertAlmostEqual(sq.polar_ring, math.pi, places=11)

    def test_roads_agree_with_each_other(self):
        sq = gaussian.squared_polar()
        self.assertAlmostEqual(sq.cartesian, sq.polar_u, places=11)
        self.assertAlmostEqual(sq.cartesian, sq.polar_ring,
                               places=11)


class TestErf(unittest.TestCase):
    """erf by the bell's own road, against the library witness."""

    def test_zero_and_odd(self):
        self.assertEqual(gaussian.erf_gauss(0.0), 0.0)
        self.assertAlmostEqual(gaussian.erf_gauss(-1.0),
                               -gaussian.erf_gauss(1.0), places=15)

    def test_erf_one_against_library(self):
        self.assertAlmostEqual(gaussian.erf_gauss(1.0),
                               math.erf(1.0), places=12)
        self.assertAlmostEqual(gaussian.erf_gauss(1.0),
                               0.8427007929497149, places=12)

    def test_saturates(self):
        self.assertAlmostEqual(gaussian.erf_gauss(6.0), 1.0,
                               places=12)

    def test_nonfinite_refused(self):
        with self.assertRaises(GaussianError):
            gaussian.erf_gauss(float("nan"))


class TestFourierFixedPoint(unittest.TestCase):
    """The bell through the house's sworn frequency instrument."""

    @classmethod
    def setUpClass(cls):
        cls.result = gaussian.fourier_fixed_point()

    def test_fixed_point(self):
        self.assertLess(self.result.fixed_worst_deviation, 1e-12)

    def test_bell_transform(self):
        self.assertLess(self.result.bell_worst_deviation, 1e-12)

    def test_dc_bins(self):
        self.assertAlmostEqual(self.result.fixed_dc, 1.0,
                               places=12)
        # The reel's area, read off the transform's DC bin.
        self.assertAlmostEqual(self.result.bell_dc,
                               gaussian.SQRT_PI, places=12)

    def test_shape_refusals(self):
        with self.assertRaises(GaussianError):
            gaussian.fourier_fixed_point(n_samples=1001)  # odd
        with self.assertRaises(GaussianError):
            gaussian.fourier_fixed_point(n_samples=100)   # too few
        with self.assertRaises(GaussianError):
            gaussian.fourier_fixed_point(span=0.0)

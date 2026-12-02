#!/usr/bin/env python3
# =============================================================================
# RESONANTIA — tests/test_studio_vectorcalc.py — the battery for
# studio/vectorcalc.py: the found vector-calculus sheet's claims,
# asserted as measurements on the house nabla and Maxwell seat.
#
# 93.
# Date: Sol in 9° 47' Sagittarius (249° 47' ecliptical), Luna in
#   23° 11' Virgo (173° 11' ecliptical), dies Mercurii, Moon 10 /
#   Day 6 of 28, Anno V:xii e.n. — computed from DE421 (Skyfield).
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe,
# ARR — All Rights Reserved, Without Prejudice.
# Method of Science, Aim of Religion — Scientific Illuminism.
#
# Every threshold below is set from the scheme's own law before
# the run: fields inside the differencing scheme's exact class
# must land at rounding (< 1e-9); quadrature residuals at their
# trapezoid order; the cubic's errors must quarter as h halves.
# A failure here is a claim parting, printed — never tuned away.
#
# All Rights Reserved, Without Prejudice.
# "Live, Love, and let Love, Live."
# =============================================================================

import unittest

from resonance.studio import vectorcalc


class TestGradientAndLaplacian(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = vectorcalc.check_gradient_and_laplacian()

    def test_gradient_exact_on_sworn_field(self):
        self.assertLess(self.r["gradient_max_abs_error"], 1e-9)

    def test_laplacian_exact_on_sworn_field(self):
        self.assertLess(self.r["laplacian_max_abs_error"], 1e-9)

    def test_steepest_ascent_rate_is_the_gradient_rate(self):
        self.assertLess(self.r["steepest_rate_gap"], 1e-12)

    def test_no_direction_beats_the_gradient(self):
        self.assertLessEqual(
            self.r["steepest_worst_excess_over_gradient_rate"], 1e-12
        )


class TestMeanings(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = vectorcalc.check_divergence_and_curl_meanings()

    def test_rotation_diverges_nowhere(self):
        self.assertLess(self.r["rotation_divergence_max_abs"], 1e-9)

    def test_rotation_curls_to_twice_the_rate(self):
        self.assertLess(self.r["rotation_curl_z_error"], 1e-9)
        self.assertLess(self.r["rotation_curl_xy_max_abs"], 1e-9)

    def test_source_diverges_at_three(self):
        self.assertLess(self.r["source_divergence_error"], 1e-9)

    def test_source_curls_nowhere(self):
        self.assertLess(self.r["source_curl_max_abs"], 1e-9)

    def test_flux_per_volume_closes_on_the_divergence(self):
        # a = 0.05: ratio = 3x0² + a² = 0.75 + 0.0025.
        self.assertAlmostEqual(self.r["flux_per_volume_a=0.05"], 0.7525, places=9)
        self.assertEqual(self.r["flux_per_volume_target"], 0.75)

    def test_circulation_per_area_is_the_curl(self):
        self.assertAlmostEqual(self.r["circulation_per_area"], 2.0, places=9)


class TestZeroIdentities(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = vectorcalc.check_zero_identities()

    def test_curl_of_gradient_vanishes(self):
        self.assertLess(self.r["curl_of_gradient_max_abs"], 1e-9)

    def test_divergence_of_curl_vanishes(self):
        self.assertLess(self.r["divergence_of_curl_max_abs"], 1e-9)
        self.assertLess(self.r["divergence_of_curl_house_seat"], 1e-9)


class TestCurlOfCurl(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = vectorcalc.check_curl_of_curl()

    def test_identity_holds_on_the_bench(self):
        self.assertLess(self.r["lhs_vs_rhs_max_abs"], 1e-9)

    def test_both_sides_match_the_closed_form(self):
        self.assertLess(self.r["lhs_vs_analytic_max_abs"], 1e-9)
        self.assertLess(self.r["rhs_vs_analytic_max_abs"], 1e-9)


class TestPotentials(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = vectorcalc.check_potentials()

    def test_conservative_electric_field_is_curl_free(self):
        self.assertLess(self.r["electric_curl_max_abs"], 1e-9)

    def test_vector_potential_field_is_divergence_free(self):
        self.assertLess(self.r["magnetic_divergence_max_abs"], 1e-9)
        self.assertLess(self.r["magnetic_gauss_residual_max_abs"], 1e-9)


class TestIntegralTheorems(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = vectorcalc.check_integral_theorems()

    def test_gradient_theorem(self):
        self.assertLess(self.r["gradient_theorem_residual"], 1e-6)

    def test_stokes(self):
        self.assertLess(self.r["stokes_residual"], 1e-9)

    def test_divergence_theorem(self):
        # The volume side is trapezoid on a quadratic density:
        # its residual is the quadrature's own order, ~1e-3 at
        # n = 121 — asserted at that order, not at rounding.
        self.assertLess(self.r["divergence_theorem_residual"], 5e-3)
        self.assertAlmostEqual(
            self.r["divergence_theorem_flux"],
            self.r["divergence_theorem_closed_value"],
            places=9,
        )


class TestWaveEquation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = vectorcalc.check_wave_equation()

    def test_plane_wave_zeroes_all_four_residuals(self):
        for key in (
            "gauss_electric_residual_rel",
            "gauss_magnetic_residual_rel",
            "faraday_residual_rel",
            "ampere_maxwell_residual_rel",
        ):
            self.assertLess(self.r[key], 2e-3, key)

    def test_wave_speed_is_the_defined_c(self):
        self.assertAlmostEqual(
            self.r["wave_speed_computed"], self.r["wave_speed_defined"], delta=0.03
        )


class TestConvergence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = vectorcalc.check_convergence()

    def test_cubic_error_is_exactly_h_squared(self):
        for n in (17, 33, 65):
            self.assertAlmostEqual(
                self.r[f"cubic_gradient_error_n={n}"],
                self.r[f"cubic_h_n={n}"] ** 2,
                places=12,
            )

    def test_second_order_ratios(self):
        self.assertAlmostEqual(self.r["convergence_ratio_17_to_33"], 4.0, places=9)
        self.assertAlmostEqual(self.r["convergence_ratio_33_to_65"], 4.0, places=9)


if __name__ == "__main__":
    unittest.main()

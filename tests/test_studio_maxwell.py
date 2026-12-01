#!/usr/bin/env python3
# =============================================================================
# RESONANTIA — tests/test_studio_maxwell.py — the Ampère–Maxwell
# seat judged where judgement can reach: the capacitor paradox in
# closed form, the wave speed against the defined c, and the four
# equations as residual operators on fields whose ∇ is known
# before the code runs.
#
# 93.
# Date: Sol in 9° 41' Sagittarius (249° 41'), Luna in 17° 27'
#   Virgo (167° 27'), dies Martis, Moon 10 / Day 5 of 28,
#   Anno V:xii e.n.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe,
# ARR — All Rights Reserved, Without Prejudice.
# Method of Science, Aim of Religion — Scientific Illuminism.
#
# SCIENTIFIC ILLUMINISM: the paradox numbers are identities inside
# the model stated on studio/maxwell.py's face (uniform E between
# the plates, fringing neglected, quasi-static I) and are asserted
# to floating-point precision. The operator tests use the class
# studio/nabla.py is sworn to — linears and the compositions that
# stay exact under its differencing — so tight tolerances are
# honest there too. The one assertion that is NOT exact by
# construction, the wave speed, is asserted against a stated
# bound (1e-3 m/s) that the constants' own uncertainties allow,
# with the measured remainder printed by the module.
#
# All Rights Reserved, Without Prejudice.
# "Live, Love, and let Love, Live."
# =============================================================================

"""Tests for resonance/studio/maxwell.py."""

import math
import unittest

import numpy as np

from resonance.studio import maxwell
from resonance.studio.maxwell import MaxwellError

MU_0 = maxwell.MU_0
EPS_0 = maxwell.EPS_0


def grid(n=9, extent=1.0):
    ax = np.linspace(-extent, extent, n)
    h = float(ax[1] - ax[0])
    X, Y, Z = np.meshgrid(ax, ax, ax, indexing="ij")
    return (X, Y, Z), h


class CapacitorParadoxTest(unittest.TestCase):
    """The plate's central claim, computed both surfaces both ways."""

    def test_surfaces_agree_with_the_term(self):
        out = maxwell.capacitor_paradox()
        self.assertAlmostEqual(out["circulation_s1_conduction_T_m"],
                               MU_0 * 1.0, places=18)
        self.assertAlmostEqual(out["circulation_s2_displacement_T_m"],
                               out["circulation_s1_conduction_T_m"],
                               places=18)
        self.assertAlmostEqual(out["agreement_with_term_T_m"], 0.0,
                               places=18)

    def test_surfaces_disagree_without_the_term(self):
        out = maxwell.capacitor_paradox()
        self.assertEqual(out["circulation_s2_ampere_original_T_m"], 0.0)
        # The disagreement is the whole μ₀I — the contradiction
        # that forced the correction, at full size.
        self.assertAlmostEqual(out["disagreement_without_term_T_m"],
                               MU_0 * 1.0, places=18)

    def test_displacement_current_is_the_current(self):
        out = maxwell.capacitor_paradox(plate_radius_m=0.10,
                                        current_a=2.5)
        self.assertAlmostEqual(out["displacement_current_total_A"], 2.5,
                               places=12)
        # dE/dt from dQ/dt = I over the plate face.
        self.assertAlmostEqual(out["dE_dt_V_per_m_s"],
                               2.5 / (EPS_0 * math.pi * 0.01), delta=1.0)

    def test_field_on_the_loop(self):
        out = maxwell.capacitor_paradox()
        # μ₀I/(2πR) at I = 1, R = 0.1: the familiar 2×10⁻⁶ T,
        # standing +5.4e-10 relative off the old exact-μ₀ value
        # because μ₀ itself now does — printed, not rounded away.
        self.assertAlmostEqual(out["b_on_loop_T"], 2.0e-6, delta=2e-15)

    def test_midplane_disk_and_the_join_at_r_equals_R(self):
        out = maxwell.capacitor_paradox(loop_radius_m=0.05)
        self.assertAlmostEqual(out["midplane_displacement_current_A"],
                               0.25, places=15)
        self.assertAlmostEqual(out["b_midplane_T"], 1.0e-6, delta=2e-15)
        at_rim = maxwell.capacitor_paradox(loop_radius_m=0.10)
        # B between the plates joins the wire's field at r = R.
        self.assertAlmostEqual(at_rim["b_midplane_T"],
                               at_rim["b_on_loop_T"], places=18)

    def test_refusals_by_name(self):
        with self.assertRaises(MaxwellError):
            maxwell.capacitor_paradox(plate_radius_m=0.0)
        with self.assertRaises(MaxwellError):
            maxwell.capacitor_paradox(loop_radius_m=-1.0)
        with self.assertRaises(MaxwellError):
            maxwell.capacitor_paradox(current_a=0.0)


class WaveSpeedTest(unittest.TestCase):
    def test_c_from_the_constants(self):
        out = maxwell.wave_speed()
        self.assertEqual(out["c_defined_m_per_s"], 299792458.0)
        # Measured remainder +6.5e-6 m/s; the bound asserted is
        # the one the constants' uncertainties honestly allow.
        self.assertLess(abs(out["delta_m_per_s"]), 1e-3)
        self.assertLess(abs(out["relative_delta"]), 1e-11)


class ResidualOperatorsTest(unittest.TestCase):
    """The four equations judged on fields known in closed form."""

    def test_gauss_electric_holds_for_a_uniform_charge(self):
        (X, Y, Z), h = grid()
        rho0 = 3.0
        E = ((rho0 / EPS_0) * X, np.zeros_like(X), np.zeros_like(X))
        rho = np.full_like(X, rho0)
        res = maxwell.gauss_electric_residual(E, rho, spacing=h)
        self.assertLess(np.max(np.abs(res)), 1e-3)  # ρ/ε₀ scale ~3e11

    def test_gauss_magnetic_holds_for_a_rotation(self):
        (X, Y, Z), h = grid()
        B = (-Y, X, np.zeros_like(X))  # rigid rotation: div = 0
        res = maxwell.gauss_magnetic_residual(B, spacing=h)
        self.assertLess(np.max(np.abs(res)), 1e-9)

    def test_faraday_holds_for_an_irrotational_field(self):
        (X, Y, Z), h = grid()
        E = (X, -Y, np.zeros_like(X))  # curl = 0, static B
        zero = np.zeros_like(X)
        res = maxwell.faraday_residual(E, (zero, zero, zero), spacing=h)
        for comp in res:
            self.assertLess(np.max(np.abs(comp)), 1e-9)

    def test_ampere_maxwell_holds_where_the_original_fails(self):
        (X, Y, Z), h = grid()
        # B with constant curl_z = b0: B = (0, b0·x, 0).
        b0 = 2.0
        B = (np.zeros_like(X), b0 * X, np.zeros_like(X))
        # A changing E whose displacement term carries part of
        # the curl; J carries the rest. ∇·J ≠ 0 country — the
        # capacitor's country — where Ampère's original law has
        # no consistent reading.
        g = 4.0  # ∂E_z/∂t, constant over the grid
        dE_dt = (np.zeros_like(X), np.zeros_like(X),
                 np.full_like(X, g))
        jz = (b0 - MU_0 * EPS_0 * g) / MU_0
        J = (np.zeros_like(X), np.zeros_like(X),
             np.full_like(X, jz))
        res = maxwell.ampere_maxwell_residual(B, J, dE_dt, spacing=h)
        for comp in res:
            self.assertLess(np.max(np.abs(comp)), 1e-9)
        # The original law fails by exactly the term it lacks.
        res_old = maxwell.ampere_maxwell_residual(
            B, J, dE_dt, spacing=h, displacement=False)
        self.assertAlmostEqual(float(res_old[2].flat[0]),
                               -MU_0 * EPS_0 * g, places=15)
        self.assertLess(np.max(np.abs(res_old[0])), 1e-9)
        self.assertLess(np.max(np.abs(res_old[1])), 1e-9)

    def test_divergence_of_curl_vanishes(self):
        (X, Y, Z), h = grid()
        F = (X * Y, Y * Z, Z * X)  # curl = (−y, −z, −x); div = 0
        res = maxwell.divergence_of_curl(F, spacing=h)
        self.assertLess(np.max(np.abs(res)), 1e-9)

    def test_equations_register_is_complete(self):
        names = [e["name"] for e in maxwell.MAXWELL_EQUATIONS]
        self.assertEqual(len(names), 4)
        self.assertIn("Ampère–Maxwell", names)


if __name__ == "__main__":
    unittest.main()

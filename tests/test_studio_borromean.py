#!/usr/bin/env python3
# =============================================================================
# RESONANTIA — tests/test_studio_borromean.py — the Borromean
# instrument judged on configurations whose linking is known
# before the code runs: the Borromean rectangles themselves,
# the Hopf link, a trivial unlink, and the Twin Rails rings.
#
# 93.
# Date: II day of December, Dies Mercurii, Sol in 10° 18'
#   Sagittarius (250° 18' ecliptical), Luna in 25° 28' Virgo
#   (175° 28' ecliptical), Moon 10 / Day 6 of 28, Anno V:xii
#   e.n. (2026 e.v.).
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe,
# ARR — All Rights Reserved, Without Prejudice.
# Method of Science, Aim of Religion — Scientific Illuminism.
#
# SCIENTIFIC ILLUMINISM: the Borromean property is sworn in
# its two halves, never as a picture. PAIRWISE FREE: every
# pairwise Gauss linking reads |Lk| < 0.01 at TWO samplings
# (N = 360 and N = 720 — the convergence is part of the
# oath), and deleting any component leaves a pair that an
# explicit translation path separates with its minimum
# distance never falling to 0.05 (measured floor: 1.0, the
# design distance). TRIPLE BOUND: the same translation of C
# along +y with all three present is blocked, its path
# minimum below 0.05 (measured: 0.0 at s = 1). The instrument
# itself is judged by its controls: the Hopf link reads
# |Lk| within 0.01 of 1 with its printed sign, the trivial
# unlink reads ≈ 0, and the Twin Rails rings — imported
# read-only from studio/twinrails.py — read ≈ 0 with their
# radii constant to 1e-9. Milnor's μ̄(123) is asserted only
# as named: |μ̄| = 1, its sign DESCRIBED, never integrated.
# No snapshots: a stored linking number could only prove the
# code agrees with itself.
#
# All Rights Reserved, Without Prejudice.
# "Live, Love, and let Love, Live."
# =============================================================================

"""Tests for resonance/studio/borromean.py, against known links."""

import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from resonance.studio import borromean
from resonance.studio.borromean import BorromeanError

# The run summary is measured once for the whole battery: it
# carries every pairwise linking at both samplings, all three
# removal witnesses, the obstruction, and all three controls,
# and recomputing it per test would multiply the Gauss sums
# for no new information.
SUMMARY = None


def setUpModule():
    """Measure the instrument's full reading once, for all tests."""
    global SUMMARY
    SUMMARY = borromean.run_summary()


class TestConfiguration(unittest.TestCase):
    """The three rectangles: closed, in their planes, uniform."""

    def test_components_are_closed(self):
        # Closure by the shape law's own standard: the last
        # point IS the first, exactly, and there are N + 1 rows.
        for name in ("A", "B", "C"):
            curve = borromean.component(name, 72)
            self.assertEqual(curve.shape, (73, 3))
            np.testing.assert_array_equal(curve[0], curve[-1])

    def test_components_lie_in_their_planes(self):
        # A in z = 0, B in x = 0, C in y = 0 — the cyclic
        # construction of the header, read off the points.
        comps = borromean.borromean_components(72)
        self.assertTrue(np.all(comps["A"][:, 2] == 0.0))
        self.assertTrue(np.all(comps["B"][:, 0] == 0.0))
        self.assertTrue(np.all(comps["C"][:, 1] == 0.0))

    def test_components_reach_their_half_extents(self):
        # Each component attains ±p on its long axis and ±q on
        # its short axis: the rectangles are the size designed.
        comps = borromean.borromean_components(720)
        for curve, long_axis, short_axis in (
                (comps["A"], 0, 1), (comps["B"], 1, 2),
                (comps["C"], 2, 0)):
            self.assertAlmostEqual(
                np.max(np.abs(curve[:, long_axis])),
                borromean.P_HALF, places=12)
            self.assertAlmostEqual(
                np.max(np.abs(curve[:, short_axis])),
                borromean.Q_HALF, places=12)

    def test_sampling_is_uniform_by_arc_length(self):
        # Every segment of a component has the same length,
        # perimeter / N = 12 / N: uniform by arc length.
        curve = borromean.component("A", 120)
        lengths = np.linalg.norm(np.diff(curve, axis=0), axis=1)
        np.testing.assert_allclose(lengths, 12.0 / 120, atol=1e-12)

    def test_min_intercomponent_distance_is_the_design_value(self):
        # Design clearance p − q = 1: measured, held above the
        # brief's 0.5 floor and at 1.0 to sampling tolerance.
        overall = SUMMARY["configuration"]["min_distance_overall"]
        self.assertGreater(overall, 0.5)
        self.assertAlmostEqual(overall, 1.0, delta=1e-6)
        for pair, d in SUMMARY["configuration"][
                "min_distance_measured"].items():
            self.assertAlmostEqual(d, 1.0, delta=1e-6, msg=pair)


class TestPairwiseFree(unittest.TestCase):
    """Every Borromean pair reads linking ≈ 0, at two samplings."""

    def test_pairwise_linking_vanishes_at_both_samplings(self):
        # The convergence oath: coarse (N = 360) and fine
        # (N = 720) readings both under the sworn tolerance.
        for label in ("n360", "n720"):
            for pair, lk in SUMMARY["pairwise_linking"][label].items():
                self.assertLess(abs(lk), borromean.LINK_TOL,
                                msg=f"{label} {pair}: Lk = {lk}")

    def test_pairwise_readings_converge(self):
        # The fine reading is no worse than the coarse by more
        # than the tolerance's own slack: the discretization
        # is converging on 0, not wandering near the gate.
        coarse = SUMMARY["pairwise_linking"]["n360"]
        fine = SUMMARY["pairwise_linking"]["n720"]
        for pair in coarse:
            self.assertLess(abs(fine[pair]),
                            abs(coarse[pair]) + borromean.LINK_TOL)


class TestRemovals(unittest.TestCase):
    """Deleting any component leaves a separable, unlinked pair."""

    def test_every_removal_pair_is_unlinked(self):
        for removed, entry in SUMMARY["removals"].items():
            self.assertLess(abs(entry["linking"]), borromean.LINK_TOL,
                            msg=f"remove {removed}")

    def test_every_removal_translation_path_stays_clear(self):
        # The separability floor: the whole path's minimum
        # distance stays above 0.05 — measured at the design
        # distance 1.0 for all three removals.
        for removed, entry in SUMMARY["removals"].items():
            self.assertGreater(entry["path_min_distance"], 0.05,
                               msg=f"remove {removed}")
            self.assertAlmostEqual(entry["path_min_distance"], 1.0,
                                   delta=1e-6, msg=f"remove {removed}")

    def test_removal_table_covers_all_three_components(self):
        # One witness per deletion, each moving the component
        # the design argument names, along its named axis.
        self.assertEqual(set(SUMMARY["removals"]), {"A", "B", "C"})
        self.assertEqual(SUMMARY["removals"]["A"]["moved"], "C")
        self.assertEqual(SUMMARY["removals"]["A"]["axis"], "y")
        self.assertEqual(SUMMARY["removals"]["B"]["moved"], "A")
        self.assertEqual(SUMMARY["removals"]["B"]["axis"], "z")
        self.assertEqual(SUMMARY["removals"]["C"]["moved"], "B")
        self.assertEqual(SUMMARY["removals"]["C"]["axis"], "x")


class TestObstruction(unittest.TestCase):
    """With all three present, the same translation is blocked."""

    def test_obstructed_path_minimum_falls_to_zero(self):
        # Below the 0.05 gate — measured exactly 0.0, at s = 1,
        # where C's edge meets A's edge.
        entry = SUMMARY["obstruction"]
        self.assertLess(entry["path_min_distance"], 0.05)
        self.assertAlmostEqual(entry["path_min_distance"], 0.0,
                               delta=1e-9)
        self.assertAlmostEqual(entry["path_min_at_s"], 1.0, delta=1e-9)

    def test_milnor_invariant_is_named_not_integrated(self):
        # |μ̄(123)| = 1 as the invariant this witnesses; the
        # sign stands DESCRIBED and no integral is claimed.
        milnor = SUMMARY["milnor"]
        self.assertEqual(milnor["mu_bar_123_abs"], 1)
        self.assertIn("DESCRIBED", milnor["sign"])
        self.assertFalse(milnor["computed_by_integral"])


class TestControls(unittest.TestCase):
    """The instrument judged on links known beforehand."""

    def test_hopf_link_reads_one(self):
        # The positive control: |Lk| within LINK_TOL of 1, and
        # the printed sign is the reading's own sign.
        hopf = SUMMARY["controls"]["hopf"]
        self.assertLess(abs(abs(hopf["linking"]) - 1.0),
                        borromean.LINK_TOL)
        self.assertEqual(hopf["sign"],
                         -1 if hopf["linking"] < 0 else 1)
        self.assertEqual(hopf["sign"], -1)

    def test_trivial_unlink_reads_zero_and_separates(self):
        # Three far-apart unit circles: pairwise ≈ 0, and the
        # pairwise distances are the centre gaps less 1 + 1 of
        # radii: 3, 8, 3 for centre gaps 5, 10, 5.
        control = SUMMARY["controls"]["trivial_unlink"]
        for pair, lk in control["linking"].items():
            self.assertLess(abs(lk), borromean.LINK_TOL, msg=pair)
        expected = {"01": 3.0, "02": 8.0, "12": 3.0}
        for pair, d in control["min_distances"].items():
            self.assertAlmostEqual(d, expected[pair], delta=1e-6,
                                   msg=pair)

    def test_twin_rails_rings_read_the_unlink(self):
        # The house control: all pairwise linkings ≈ 0.
        control = SUMMARY["controls"]["twin_rails"]
        for pair, lk in control["linking"].items():
            self.assertLess(abs(lk), borromean.LINK_TOL, msg=pair)

    def test_twin_rails_radii_are_constant_and_distinct(self):
        # Radius constancy measured on the imported points,
        # and the three radii distinct and ordered — the
        # separating-sphere fact the unlink rests on.
        control = SUMMARY["controls"]["twin_rails"]
        for name, dev in control["radius_max_deviation"].items():
            self.assertLess(dev, 1e-9, msg=name)
        radii = control["radii"]
        self.assertLess(radii["equatorial"], radii["inner"])
        self.assertLess(radii["inner"], radii["outer"])
        self.assertAlmostEqual(radii["equatorial"], 1.08, delta=1e-12)
        self.assertAlmostEqual(radii["inner"], 1.16, delta=1e-12)


class TestGaussLinkingItself(unittest.TestCase):
    """The integral's own symmetries, on the Hopf control."""

    def test_reversing_one_curve_negates_the_linking(self):
        # Orientation reversal flips the sign of Lk: measured
        # on a coarse Hopf pair so the battery stays fast.
        first = borromean.circle_curve(180, (0.0, 0.0, 0.0), "xy")
        second = borromean.circle_curve(180, (1.0, 0.0, 0.0), "xz")
        forward = borromean.gauss_linking(first, second)
        reversed_ = borromean.gauss_linking(first, second[::-1])
        self.assertLess(abs(forward + reversed_), borromean.LINK_TOL)

    def test_linking_is_symmetric_in_its_arguments(self):
        # Lk(r, s) = Lk(s, r): the double sum's own symmetry.
        first = borromean.circle_curve(180, (0.0, 0.0, 0.0), "xy")
        second = borromean.circle_curve(180, (1.0, 0.0, 0.0), "xz")
        self.assertLess(
            abs(borromean.gauss_linking(first, second)
                - borromean.gauss_linking(second, first)),
            borromean.LINK_TOL)


class TestRefusals(unittest.TestCase):
    """The shape law, by the module's own error name."""

    def test_open_curve_refused(self):
        curve = borromean.component("A", 72)
        with self.assertRaises(BorromeanError):
            borromean.gauss_linking(curve[:-1], curve)

    def test_non_finite_curve_refused(self):
        curve = borromean.component("A", 72)
        curve[3, 0] = np.inf
        with self.assertRaises(BorromeanError):
            borromean.min_distance(curve, borromean.component("B", 72))

    def test_unknown_component_refused(self):
        with self.assertRaises(BorromeanError):
            borromean.component("D", 72)

    def test_too_coarse_sampling_refused(self):
        with self.assertRaises(BorromeanError):
            borromean.component("A", 4)


if __name__ == "__main__":
    unittest.main()
# 93 — Live, Love, and let Love, Live.

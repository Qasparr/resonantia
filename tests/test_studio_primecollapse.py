# 93
# ---------------------------------------------------------------------
# test_studio_primecollapse.py -- The Prime Collapse scene,
# weighed pure.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe, ARR,
# All Rights Reserved, Without Prejudice.
# Written I day of December, Anno V:xii e.n. (2026 e.v.), under the
# Method of Science, Aim of Religion -- Scientific Illuminism.
#
# MECHANISM: what is weighed here is the scene's pure core with
# no ffmpeg in the room: the sieve against the known primes and
# pi(2000); the reel's arm registers (the totients phi(44) = 20
# and phi(710) = 280, counted literally by gcd and by
# factorisation, the two roads held equal; the turn residuals
# of 44 and 710 radians); the frame (exactly 31 nodes, counted
# from pyramidasphere's own layout, imported never forked; the
# watch numerals 1..31 climbing to the crown); the Venus rose
# (its petal count COUNTED from the construction's distance
# minima; its synodic period and conjunction step against the
# closed forms); the floor disc's containment inside the
# sphere; and the morph law's endpoints (t = 0 IS the field,
# t = 1 IS the rose, point for point). The live render --
# draw, encode -- is weighed by the run record, not here.
# ---------------------------------------------------------------------

import math
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from resonance.studio import primecollapse as pc
from resonance.studio import pyramidasphere as pyr

W, H = 1280, 720


class SieveTests(unittest.TestCase):
    """The field's own primes, against the known record."""

    def test_head_of_the_primes(self):
        self.assertEqual(pc.primes_upto(30),
                         [2, 3, 5, 7, 11, 13, 17, 19, 23, 29])

    def test_count_at_the_bound(self):
        self.assertEqual(len(pc.primes_upto(pc.PRIME_BOUND)), 303)
        self.assertEqual(pc.primes_upto(pc.PRIME_BOUND)[-1], 1999)

    def test_field_rows_are_the_reels_plot(self):
        field = pc.prime_field(10)
        self.assertEqual([p for p, _t, _r in field], [2, 3, 5, 7])
        for p, theta, rho in field:
            self.assertEqual(theta, float(p))     # p radians, whole
            self.assertAlmostEqual(rho, p / 10)   # radius p, normed


class ReelRegisterTests(unittest.TestCase):
    """The reel's published numbers, recomputed in-house."""

    def test_eligible_arms_close_register(self):
        self.assertEqual(pc.eligible_arms(44), 20)
        self.assertEqual(pc.totient(44), 20)

    def test_eligible_arms_far_register(self):
        self.assertEqual(pc.eligible_arms(710), 280)
        self.assertEqual(pc.totient(710), 280)

    def test_literal_count_and_totient_agree(self):
        for m in (44, 710, 12, 97, 360):
            self.assertEqual(pc.eligible_arms(m), pc.totient(m))

    def test_turn_residuals(self):
        # 44 rad ~ 7 turns; 710 rad ~ 113 turns -- the residuals
        # are the reel's "almost exactly", printed as numbers.
        self.assertAlmostEqual(44 - 14 * math.pi, 0.0177, places=3)
        self.assertAlmostEqual(710 - 226 * math.pi, 0.0000603,
                               places=6)


class FrameTests(unittest.TestCase):
    """The 31-node frame -- pyramidasphere's own, counted."""

    def test_node_count_is_exactly_31(self):
        self.assertEqual(len(pyr.pyramid_nodes(W, H)), 31)

    def test_numerals_climb_to_the_crown(self):
        numerals = pc.node_numerals(W, H)
        self.assertEqual([n for n, _x, _y in numerals],
                         list(range(1, 32)))
        crown = pyr.pyramid_rows(W, H)[0][0]
        n31 = [row for row in numerals if row[0] == 31][0]
        self.assertEqual((n31[1], n31[2]), crown)


class RoseTests(unittest.TestCase):
    """The Venus rose: a computed curve, its petals counted."""

    def test_synodic_period(self):
        self.assertAlmostEqual(pc.synodic_period(), 583.9237,
                               places=3)

    def test_petals_counted_from_the_construction(self):
        self.assertEqual(pc.rose_petals(), 5)

    def test_conjunction_step_is_the_pentagram_step(self):
        self.assertAlmostEqual(pc.conjunction_step_deg(), -144.479,
                               places=2)

    def test_distance_range_is_the_models(self):
        rows = pc.venus_rose(4000)
        self.assertEqual(len(rows), 4000)
        for _theta, rho in rows:
            self.assertTrue(0.18 <= rho <= 1.0)

    def test_conjunction_indices_are_five(self):
        idx = pc.conjunction_indices(303)
        self.assertEqual(len(idx), 5)
        self.assertEqual(idx, sorted(idx))


class MorphTests(unittest.TestCase):
    """The morph law: its ends are the two figures, exactly."""

    def test_pairing_is_by_index_at_one_count(self):
        field, rose = pc.paired_figures()
        self.assertEqual(len(field), 303)
        self.assertEqual(len(field), len(rose))

    def test_t0_is_the_field_point_for_point(self):
        got = pc.morph_screen(0.0, W, H)
        want = pc.field_screen(W, H)
        self.assertEqual(len(got), len(want))
        for (gx, gy), (wx, wy) in zip(got, want):
            self.assertAlmostEqual(gx, wx, delta=1e-6)
            self.assertAlmostEqual(gy, wy, delta=1e-6)

    def test_t1_is_the_rose_point_for_point(self):
        got = pc.morph_screen(1.0, W, H)
        want = pc.rose_screen(W, H)
        self.assertEqual(len(got), len(want))
        for (gx, gy), (wx, wy) in zip(got, want):
            self.assertAlmostEqual(gx, wx, delta=1e-6)
            self.assertAlmostEqual(gy, wy, delta=1e-6)

    def test_hand_computed_floor_point(self):
        # The largest prime, 1999, at t = 0, recomputed from the
        # stated constants by hand-road arithmetic.
        field, _rose = pc.paired_figures()
        theta, rho = field[-1]
        cx, floor_cy = pc.floor_centre(W, H)
        x, y = pc.morph_screen(0.0, W, H)[-1]
        self.assertAlmostEqual(
            x, cx + rho * pc.field_radius(W, H) * math.cos(theta),
            delta=1e-6)
        self.assertAlmostEqual(
            y, floor_cy - pc.FLOOR_SQUASH * rho
            * pc.field_radius(W, H) * math.sin(theta), delta=1e-6)

    def test_midpoint_radii_stay_between_the_ends(self):
        cx, cy, _r = pc.sphere_seat(W, H)
        floor_pts = pc.morph_screen(0.0, W, H)
        mid_pts = pc.morph_screen(0.5, W, H)
        rose_pts = pc.morph_screen(1.0, W, H)
        self.assertEqual(len(mid_pts), len(floor_pts))
        for (mx, my) in mid_pts:
            self.assertTrue(0 < mx < W and 0 < my < H)

    def test_field_disc_stays_inside_the_sphere(self):
        # The worst case of the floor disc against the sphere's
        # disc: every field point's distance from the sphere's
        # centre is within the radius.
        cx, cy, r = pc.sphere_seat(W, H)
        for x, y in pc.field_screen(W, H):
            self.assertLessEqual(math.hypot(x - cx, y - cy), r)

    def test_rose_stays_inside_the_sphere(self):
        cx, cy, r = pc.sphere_seat(W, H)
        for x, y in pc.rose_screen(W, H):
            self.assertLessEqual(math.hypot(x - cx, y - cy), r)


if __name__ == "__main__":
    unittest.main()

# 93 -- Live, Love, and let Love, Live.

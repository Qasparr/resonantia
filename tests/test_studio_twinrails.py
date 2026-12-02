# 93
# ---------------------------------------------------------------------
# test_studio_twinrails.py -- The Twin Rails scene, weighed pure.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe, ARR,
# All Rights Reserved, Without Prejudice.
# Written I day of December, Anno V:xii e.n. (2026 e.v.), under the
# Method of Science, Aim of Religion -- Scientific Illuminism.
#
# MECHANISM: what is weighed here is the scene's pure core with
# no ffmpeg in the room: the filed fractions and their closures
# (the LCM grand cycle recomputed from the fractions themselves;
# the turns 40 / 42 / 39 forced, not chosen; the numerators the
# gem counts); the rings (closed -- the point at 2*pi IS the
# point at 0; every sampled point at its rail's radius; the
# plane normals equal to the specified tilts' own composition;
# the two rails' planes differing, as the exhibit shows); the
# key's slide law (endpoints exact at the two rails' radii,
# three arrivals at the inner rail per cycle, 39 circuits,
# never outside the rails); the frame (exactly 31 nodes,
# counted from pyramidasphere's own layout, every node inside
# the sphere's radius); the containment (every element of the
# scene inside the outer rail); and the grand cycle's closure
# (the whole moving figure at t = 1 stands where it stood at
# t = 0). The live render -- draw, encode -- is weighed by the
# run record, not here.
# ---------------------------------------------------------------------

import math
import sys
import unittest
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from resonance.studio import pyramidasphere as pyr
from resonance.studio import twinrails as tr

W, H = 1280, 720
TOL = 1e-9


def _dist(p):
    return math.sqrt(sum(c * c for c in p))


def _sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


class FractionLawTests(unittest.TestCase):
    """The filed fractions close to the sworn turn counts."""

    def test_fractions_are_the_diagrams(self):
        self.assertEqual(tr.FRACTION_OUTER, Fraction(10, 6))
        self.assertEqual(tr.FRACTION_INNER, Fraction(7, 4))
        self.assertEqual(tr.FRACTION_KEY, Fraction(13, 8))

    def test_grand_cycle_is_the_lcm(self):
        denoms = [Fraction(10, 6).denominator,
                  Fraction(7, 4).denominator,
                  Fraction(13, 8).denominator]
        self.assertEqual(denoms, [3, 4, 8])
        self.assertEqual(tr.GRAND_CYCLE_UNITS, math.lcm(*denoms))
        self.assertEqual(tr.GRAND_CYCLE_UNITS, 24)

    def test_turns_are_forced(self):
        self.assertEqual(tr.TURNS_OUTER,
                         int(Fraction(10, 6) * 24))
        self.assertEqual(tr.TURNS_INNER,
                         int(Fraction(7, 4) * 24))
        self.assertEqual(tr.TURNS_KEY,
                         int(Fraction(13, 8) * 24))
        self.assertEqual((tr.TURNS_OUTER, tr.TURNS_INNER,
                          tr.TURNS_KEY), (40, 42, 39))

    def test_numerators_are_the_gem_counts(self):
        self.assertEqual(tr.GEMS_OUTER, 10)
        self.assertEqual(tr.GEMS_INNER, 7)
        self.assertEqual(tr.KEY_CIRCUITS_PER_SLIDE, 13)
        self.assertEqual(tr.SLIDES_PER_CYCLE * 13, tr.TURNS_KEY)


class RingTests(unittest.TestCase):
    """The rings: closed, at their radii, at their tilts."""

    def test_rings_closed(self):
        _eq, r_in, r_out = tr.rail_radii(W, H)
        for radius, ty, tx in (
                (r_out, tr.TILT_OUTER_Y_DEG, tr.TILT_OUTER_X_DEG),
                (r_in, tr.TILT_INNER_Y_DEG, tr.TILT_INNER_X_DEG),
                (_eq, 0.0, 0.0)):
            p0 = tr.ring_point(radius, ty, tx, 0.0)
            p1 = tr.ring_point(radius, ty, tx, 2.0 * math.pi)
            for a, b in zip(p0, p1):
                self.assertAlmostEqual(a, b, delta=1e-9)

    def test_samples_at_radius(self):
        _eq, r_in, r_out = tr.rail_radii(W, H)
        for which, radius in (("outer", r_out), ("inner", r_in),
                              ("equatorial", _eq)):
            for p in tr.ring_samples(which, W, H, n=180):
                self.assertAlmostEqual(_dist(p), radius,
                                       delta=1e-7)

    def test_normals_are_the_specified_tilts(self):
        for ty, tx in ((tr.TILT_OUTER_Y_DEG, tr.TILT_OUTER_X_DEG),
                       (tr.TILT_INNER_Y_DEG, tr.TILT_INNER_X_DEG),
                       (0.0, 0.0)):
            _u, _v, n = tr.ring_basis(ty, tx)
            # The normal is the equatorial normal carried by the
            # same rotations -- recomputed here independently by
            # composing the rotation matrices in the other order
            # of application on basis vectors.
            expected = tr._rot_x(tr._rot_y((0.0, 1.0, 0.0), ty), tx)
            for a, b in zip(n, expected):
                self.assertAlmostEqual(a, b, delta=1e-12)
            self.assertAlmostEqual(_dist(n), 1.0, delta=1e-12)

    def test_the_two_planes_differ(self):
        _u1, _v1, n1 = tr.ring_basis(tr.TILT_OUTER_Y_DEG,
                                    tr.TILT_OUTER_X_DEG)
        _u2, _v2, n2 = tr.ring_basis(tr.TILT_INNER_Y_DEG,
                                    tr.TILT_INNER_X_DEG)
        dot = sum(a * b for a, b in zip(n1, n2))
        self.assertLess(abs(dot), 0.999)   # not the same plane
        _u3, _v3, n3 = tr.ring_basis(0.0, 0.0)
        self.assertEqual(n3, (0.0, 1.0, 0.0))  # equator level

    def test_radii_ordering_and_chrono_ratio(self):
        _cx, _cy, r = tr.sphere_seat(W, H)
        r_eq, r_in, r_out = tr.rail_radii(W, H)
        self.assertLess(r, r_eq)
        self.assertLess(r_eq, r_in)
        self.assertLess(r_in, r_out)
        self.assertAlmostEqual(r_out / r_in, 404.0 / 356.0,
                               delta=1e-12)


class GemAndKeyTests(unittest.TestCase):
    """The gems at their counts and rates; the key's slide law."""

    def test_gem_counts(self):
        self.assertEqual(len(tr.gem_positions(0.0, W, H, "outer")),
                         10)
        self.assertEqual(len(tr.gem_positions(0.0, W, H, "inner")),
                         7)

    def test_gems_ride_their_rings(self):
        _eq, r_in, r_out = tr.rail_radii(W, H)
        for t in (0.0, 0.13, 0.5, 0.87):
            for p in tr.gem_positions(t, W, H, "outer"):
                self.assertAlmostEqual(_dist(p), r_out, delta=1e-7)
            for p in tr.gem_positions(t, W, H, "inner"):
                self.assertAlmostEqual(_dist(p), r_in, delta=1e-7)

    def test_key_endpoints_exact(self):
        _eq, r_in, r_out = tr.rail_radii(W, H)
        self.assertAlmostEqual(tr.key_radius(0.0, r_in, r_out),
                               r_out, delta=TOL)
        self.assertAlmostEqual(tr.key_radius(1.0 / 6.0, r_in, r_out),
                               r_in, delta=TOL)
        self.assertAlmostEqual(tr.key_radius(1.0 / 3.0, r_in, r_out),
                               r_out, delta=TOL)
        self.assertAlmostEqual(tr.key_radius(0.5, r_in, r_out),
                               r_in, delta=TOL)
        self.assertAlmostEqual(tr.key_radius(5.0 / 6.0, r_in, r_out),
                               r_in, delta=TOL)
        self.assertAlmostEqual(tr.key_radius(1.0, r_in, r_out),
                               r_out, delta=TOL)

    def test_key_arrivals_and_bounds(self):
        _eq, r_in, r_out = tr.rail_radii(W, H)
        n = 7200
        arrivals = 0
        prev = tr.key_radius(0.0, r_in, r_out)
        for k in range(1, n + 1):
            rho = tr.key_radius(k / n, r_in, r_out)
            self.assertGreaterEqual(rho, r_in - TOL)
            self.assertLessEqual(rho, r_out + TOL)
            if prev > r_in + 1e-6 and rho <= r_in + 1e-6:
                arrivals += 1
            prev = rho
        self.assertEqual(arrivals, tr.SLIDES_PER_CYCLE)

    def test_key_circuits_39(self):
        p0 = tr.key_point(0.0, W, H)
        p1 = tr.key_point(1.0, W, H)
        for a, b in zip(p0, p1):
            self.assertAlmostEqual(a, b, delta=1e-7)
        # Half a circuit of phase: at t = 1/78 the key has made
        # exactly half a turn -- opposite side, same radius.
        ph = tr.key_point(1.0 / 78.0, W, H)
        _eq, r_in, r_out = tr.rail_radii(W, H)
        self.assertAlmostEqual(ph[0], -tr.key_radius(1.0 / 78.0,
                                                     r_in, r_out),
                               delta=1e-7)
        self.assertAlmostEqual(ph[2], 0.0, delta=1e-7)


class FrameAndContainmentTests(unittest.TestCase):
    """The frame: 31 nodes, the family's layout, inside all."""

    def test_frame_is_pyramidaspheres_layout(self):
        rows, nodes, _edges = tr.frame_inside(W, H)
        self.assertEqual(len(nodes), 31)
        self.assertEqual(len(nodes), len(pyr.pyramid_nodes(999, 999)))
        self.assertEqual([len(r) for r in rows], [1, 1, 4, 9, 16])

    def test_frame_inside_the_sphere(self):
        cx, cy, r = tr.sphere_seat(W, H)
        _rows, nodes, _edges = tr.frame_inside(W, H)
        for x, y in nodes:
            d = math.hypot(x - cx, y - cy)
            self.assertLess(d, r)

    def test_everything_inside_the_outer_rail(self):
        _eq, _r_in, r_out = tr.rail_radii(W, H)
        worst = 0.0
        for which in ("outer", "inner", "equatorial"):
            for p in tr.ring_samples(which, W, H, n=360):
                worst = max(worst, _dist(p))
        for t in (0.0, 0.21, 0.5, 0.79):
            for which in ("outer", "inner"):
                for p in tr.gem_positions(t, W, H, which):
                    worst = max(worst, _dist(p))
            worst = max(worst, _dist(tr.key_point(t, W, H)))
        self.assertAlmostEqual(worst, r_out, delta=1e-6)
        _cx, _cy, r = tr.sphere_seat(W, H)
        self.assertLess(r, r_out)


class CycleClosureTests(unittest.TestCase):
    """At t = 1 the moving figure stands as at t = 0."""

    def test_gems_close_the_cycle(self):
        for which in ("outer", "inner"):
            a = tr.gem_positions(0.0, W, H, which)
            b = tr.gem_positions(1.0, W, H, which)
            for p, q in zip(a, b):
                for x, y in zip(p, q):
                    self.assertAlmostEqual(x, y, delta=1e-7)

    def test_key_closes_the_cycle(self):
        a = tr.key_point(0.0, W, H)
        b = tr.key_point(1.0, W, H)
        for x, y in zip(a, b):
            self.assertAlmostEqual(x, y, delta=1e-7)


if __name__ == "__main__":
    unittest.main()
# 93 -- Live, Love, and let Love, Live.

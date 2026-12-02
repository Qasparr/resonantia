#!/usr/bin/env python3
# =============================================================================
# RESONANTIA — tests/test_studio_holonomy.py — the holonomy seat
# judged analytically: every loop below is chosen because its
# twist is known in closed form before the code runs.
#
# 93.
# Date: I day of December, Dies Martis, Anno V:xii e.n. (2026 e.v.).
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe,
# ARR — All Rights Reserved, Without Prejudice.
# Method of Science, Aim of Religion — Scientific Illuminism.
#
# SCIENTIFIC ILLUMINISM: the seat is sworn only to what geometry
# swears to first. On the unit sphere the holonomy around a loop
# is the enclosed solid angle (Gauss–Bonnet, K = 1): the latitude
# loop at colatitude θ must return 2π(1 − cos θ) modulo 2π, the
# octant triangle exactly π/2, and every flat loop exactly zero.
# The two roads of studio/holonomy.py share no engine — RK4 on
# differenced Christoffels against minimal rotations in R³ — so
# their agreement is a witness, not a consistency read. Tolerances
# are stated per road at their measured strength: Road A's RK4 /
# central-difference chain measured 3.7e-10 at the battery's
# settings and is sworn at 1e-8; Road B's latitude sampling
# converges O(1/N²), measured 1.1e-7 at N = 8000 and sworn at
# 1e-5, while its octant — rotations about fixed axes — is exact
# and sworn at 1e-12. No snapshots: a stored angle could only
# prove the code agrees with itself.
#
# All Rights Reserved, Without Prejudice.
# "Live, Love, and let Love, Live."
# =============================================================================

"""Tests for resonance/studio/holonomy.py, against Gauss–Bonnet."""

import unittest

import numpy as np

from resonance.studio import holonomy
from resonance.studio.holonomy import HolonomyError


def wrapped_diff(a: float, b: float) -> float:
    """Angles are modulo 2π: the equator's solid angle is 2π and
    its holonomy is 0, and only the wrapped difference says so."""
    return abs(holonomy.wrap_angle(a - b))


class TestRoadAFlat(unittest.TestCase):
    """The flat control on the metric road: identity, exactly."""

    def test_flat_christoffels_vanish(self):
        gamma = holonomy.christoffel_symbols(
            holonomy.flat_metric, (0.3, -0.7))
        np.testing.assert_allclose(gamma, 0.0, atol=1e-12)

    def test_flat_square_loop_returns_vector_unchanged(self):
        loop = [(0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0),
                (0.0, 0.0)]
        result = holonomy.holonomy_metric(
            holonomy.flat_metric, loop, (0.6, 0.8), substeps=4)
        self.assertAlmostEqual(result.angle_rad, 0.0, places=12)
        np.testing.assert_allclose(result.returned_vector,
                                   result.initial_vector, atol=1e-12)
        self.assertAlmostEqual(result.norm_ratio, 1.0, places=12)


class TestRoadASphere(unittest.TestCase):
    """Road A against the sphere's analytic Christoffels and the
    solid-angle anchor."""

    def test_sphere_christoffels_analytic(self):
        # At θ = π/4 on the unit sphere: Γ^θ_φφ = −sinθcosθ = −1/2,
        # Γ^φ_θφ = Γ^φ_φθ = cotθ = 1, all others zero.
        gamma = holonomy.christoffel_symbols(
            holonomy.sphere_metric(1.0), (np.pi / 4.0, 0.0))
        self.assertAlmostEqual(gamma[0, 1, 1], -0.5, places=6)
        self.assertAlmostEqual(gamma[1, 0, 1], 1.0, places=6)
        self.assertAlmostEqual(gamma[1, 1, 0], 1.0, places=6)
        rest = gamma.copy()
        rest[0, 1, 1] = rest[1, 0, 1] = rest[1, 1, 0] = 0.0
        np.testing.assert_allclose(rest, 0.0, atol=1e-6)

    def _latitude(self, theta, radius=1.0):
        return holonomy.holonomy_metric(
            holonomy.sphere_metric(radius),
            holonomy.latitude_loop(theta, segments=180),
            (1.0, 0.0), substeps=4, periods=(None, 2.0 * np.pi))

    def test_equator_is_geodesic_zero_holonomy(self):
        # θ = π/2: the enclosed cap is a hemisphere, Ω = 2π ≡ 0.
        result = self._latitude(np.pi / 2.0)
        self.assertLess(abs(result.angle_rad), 1e-9)

    def test_latitude_pi_over_3_gives_pi(self):
        # Ω = 2π(1 − cos π/3) = π exactly.
        result = self._latitude(np.pi / 3.0)
        self.assertLess(wrapped_diff(result.angle_rad, np.pi), 1e-8)

    def test_latitude_pi_over_4_gives_cap_solid_angle(self):
        result = self._latitude(np.pi / 4.0)
        anchor = holonomy.cap_solid_angle(np.pi / 4.0)
        self.assertLess(wrapped_diff(result.angle_rad, anchor), 1e-8)

    def test_latitude_small_cap(self):
        result = self._latitude(0.3)
        anchor = holonomy.cap_solid_angle(0.3)
        self.assertLess(wrapped_diff(result.angle_rad, anchor), 1e-8)

    def test_holonomy_is_scale_invariant(self):
        # Curvature falls as 1/R², area grows as R²: the twist
        # around the same latitude is the same on any sphere.
        small = self._latitude(np.pi / 4.0, radius=1.0)
        large = self._latitude(np.pi / 4.0, radius=2.0)
        self.assertLess(wrapped_diff(small.angle_rad,
                                     large.angle_rad), 1e-8)

    def test_reversed_loop_negates_the_twist(self):
        loop = holonomy.latitude_loop(np.pi / 4.0, segments=180)
        forward = holonomy.holonomy_metric(
            holonomy.sphere_metric(1.0), loop, (1.0, 0.0), substeps=4,
            periods=(None, 2.0 * np.pi))
        backward = holonomy.holonomy_metric(
            holonomy.sphere_metric(1.0), loop[::-1], (1.0, 0.0),
            substeps=4, periods=(None, 2.0 * np.pi))
        self.assertLess(wrapped_diff(forward.angle_rad,
                                     -backward.angle_rad), 1e-8)

    def test_norm_is_preserved(self):
        result = self._latitude(np.pi / 4.0)
        self.assertLess(abs(result.norm_ratio - 1.0), 1e-9)


class TestRoadB(unittest.TestCase):
    """Road B — minimal rotations in R³, no metric anywhere."""

    def test_plane_square_is_exactly_zero(self):
        pts, nrms = holonomy.plane_square_loop_embedded()
        result = holonomy.holonomy_embedded(pts, nrms, (1.0, 0.0, 0.0))
        self.assertAlmostEqual(result.angle_rad, 0.0, places=12)
        np.testing.assert_allclose(result.returned_vector,
                                   result.initial_vector, atol=1e-12)

    def test_octant_triangle_gives_pi_over_2_exactly(self):
        # The octant encloses 4π/8 = π/2 of solid angle; every
        # transport step composes rotations about fixed axes, so
        # this road is exact here, and is sworn at 1e-12.
        pts, nrms = holonomy.octant_loop_embedded(samples_per_arc=600)
        result = holonomy.holonomy_embedded(pts, nrms, (1.0, 0.0, 0.0))
        self.assertLess(abs(result.angle_rad - np.pi / 2.0), 1e-12)
        self.assertLess(abs(result.norm_ratio - 1.0), 1e-12)

    def test_latitude_pi_over_4_matches_solid_angle(self):
        pts, nrms = holonomy.latitude_loop_embedded(np.pi / 4.0,
                                                    samples=8000)
        theta = np.pi / 4.0
        v0 = np.array([np.cos(theta), 0.0, -np.sin(theta)])  # e_θ
        result = holonomy.holonomy_embedded(pts, nrms, v0)
        anchor = holonomy.cap_solid_angle(theta)
        self.assertLess(wrapped_diff(result.angle_rad, anchor), 1e-5)

    def test_latitude_pi_over_3_matches_pi(self):
        pts, nrms = holonomy.latitude_loop_embedded(np.pi / 3.0,
                                                    samples=8000)
        theta = np.pi / 3.0
        v0 = np.array([np.cos(theta), 0.0, -np.sin(theta)])
        result = holonomy.holonomy_embedded(pts, nrms, v0)
        self.assertLess(wrapped_diff(result.angle_rad, np.pi), 1e-5)


class TestTwoRoadsAgree(unittest.TestCase):
    """The witness test: two engines that share nothing, one
    anchor. Their agreement is the seat's cross-verification."""

    def test_roads_agree_on_latitude_pi_over_4(self):
        road_a = holonomy.holonomy_metric(
            holonomy.sphere_metric(1.0),
            holonomy.latitude_loop(np.pi / 4.0, segments=180),
            (1.0, 0.0), substeps=4, periods=(None, 2.0 * np.pi))
        pts, nrms = holonomy.latitude_loop_embedded(np.pi / 4.0,
                                                    samples=8000)
        theta = np.pi / 4.0
        road_b = holonomy.holonomy_embedded(
            pts, nrms, np.array([np.cos(theta), 0.0, -np.sin(theta)]))
        self.assertLess(wrapped_diff(road_a.angle_rad,
                                     road_b.angle_rad), 1e-5)


class TestRefusals(unittest.TestCase):
    """The shape law, by the module's own error name."""

    def test_open_loop_refused_metric(self):
        with self.assertRaises(HolonomyError):
            holonomy.holonomy_metric(
                holonomy.flat_metric,
                [(0.0, 0.0), (1.0, 0.0), (1.0, 1.0)], (1.0, 0.0))

    def test_open_loop_refused_embedded(self):
        pts, nrms = holonomy.plane_square_loop_embedded()
        with self.assertRaises(HolonomyError):
            holonomy.holonomy_embedded(pts[:-1], nrms[:-1],
                                       (1.0, 0.0, 0.0))

    def test_zero_vector_refused(self):
        loop = [(0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0),
                (0.0, 0.0)]
        with self.assertRaises(HolonomyError):
            holonomy.holonomy_metric(holonomy.flat_metric, loop,
                                     (0.0, 0.0))

    def test_non_spd_metric_refused(self):
        def bad_metric(point):
            return np.array([[1.0, 0.0], [0.0, -1.0]])
        with self.assertRaises(HolonomyError):
            holonomy.christoffel_symbols(bad_metric, (0.0, 0.0))

    def test_pole_refused_by_spd_law(self):
        # θ = 0 is the chart's singularity: g_φφ = 0 there, the
        # metric is not positive-definite, and the seat refuses
        # rather than inventing a transport through it.
        with self.assertRaises(HolonomyError):
            holonomy.holonomy_metric(
                holonomy.sphere_metric(1.0),
                holonomy.latitude_loop(0.0, segments=36), (1.0, 0.0),
                substeps=2, periods=(None, 2.0 * np.pi))

    def test_non_tangent_vector_refused_embedded(self):
        pts, nrms = holonomy.plane_square_loop_embedded()
        with self.assertRaises(HolonomyError):
            holonomy.holonomy_embedded(pts, nrms, (0.0, 0.0, 1.0))

    def test_antipodal_normals_refused(self):
        pts = [np.array([0.0, 0.0, 0.0]), np.array([1.0, 0.0, 0.0])]
        nrms = [np.array([0.0, 0.0, 1.0]), np.array([0.0, 0.0, -1.0])]
        with self.assertRaises(HolonomyError):
            holonomy.transport_embedded(pts, nrms, (1.0, 0.0, 0.0))

    def test_bad_radius_refused(self):
        with self.assertRaises(HolonomyError):
            holonomy.sphere_metric(0.0)


if __name__ == "__main__":
    unittest.main()

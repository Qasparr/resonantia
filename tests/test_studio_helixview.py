# 93
# ---------------------------------------------------------------------
# test_studio_helixview.py -- The Helix View study scene,
# weighed pure.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe, ARR,
# All Rights Reserved, Without Prejudice.
# Written I day of December, Anno V:xii e.n. (2026 e.v.), under the
# Method of Science, Aim of Religion -- Scientific Illuminism.
#
# MECHANISM: what is weighed here is the scene's pure core with
# no ffmpeg in the room: the helix against its definition; the
# projection convention at its two sworn ends (elevation 90 is
# exactly (x, y); elevation 0 is the side view, whose traces are
# the cos and sin samples); the projection rows' orthonormality;
# the view law's endpoints and easing; the shadow's equality
# with the down-axis projection at every s, and the s = 1 view's
# radius deviation from the unit circle under 1e-9; and the
# timeline's frame arithmetic (360 frames, 12.0 s, the holds and
# the descent in their sworn counts). The live render -- draw,
# encode -- is weighed by the run record, not here. The scene
# is a STUDY SCENE: unsealed, no ledger kind claimed.
# ---------------------------------------------------------------------

import math
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from resonance.studio import helixview as hv

W, H = 1280, 720


class HelixTests(unittest.TestCase):
    """The helix against its definition r(t) = (cos t, sin t, t)."""

    def test_points_are_the_definition(self):
        pts = hv.helix_points([0.0, math.pi / 2, math.pi])
        self.assertAlmostEqual(pts[0][0], 1.0, delta=1e-12)
        self.assertAlmostEqual(pts[0][1], 0.0, delta=1e-12)
        self.assertAlmostEqual(pts[0][2], 0.0, delta=1e-12)
        self.assertAlmostEqual(pts[1][0], 0.0, delta=1e-12)
        self.assertAlmostEqual(pts[1][1], 1.0, delta=1e-12)
        self.assertAlmostEqual(pts[1][2], math.pi / 2, delta=1e-12)
        self.assertAlmostEqual(pts[2][0], -1.0, delta=1e-12)
        self.assertAlmostEqual(pts[2][2], math.pi, delta=1e-12)

    def test_samples_span_and_count(self):
        pts = hv.helix_samples()
        self.assertEqual(len(pts), hv.N_SAMPLES)
        self.assertEqual(pts[0][2], 0.0)
        self.assertAlmostEqual(pts[-1][2], hv.T_MAX, delta=1e-12)

    def test_every_sample_is_on_the_unit_cylinder(self):
        for x, y, _z in hv.helix_samples():
            self.assertAlmostEqual(math.hypot(x, y), 1.0,
                                   delta=1e-12)


class ProjectionTests(unittest.TestCase):
    """The convention at its sworn ends, and its orthonormality."""

    def test_down_axis_is_exactly_x_y(self):
        pts = hv.helix_samples(37)
        got = hv.camera_project(pts, 0.0, 90.0)
        for (u, v), (x, y, _z) in zip(got, pts):
            self.assertAlmostEqual(u, x, delta=1e-12)
            self.assertAlmostEqual(v, y, delta=1e-12)

    def test_side_view_is_x_and_z(self):
        pts = hv.helix_samples(37)
        got = hv.camera_project(pts, 0.0, 0.0)
        for (u, v), (x, _y, z) in zip(got, pts):
            self.assertAlmostEqual(u, x, delta=1e-12)
            self.assertAlmostEqual(v, z, delta=1e-12)

    def test_side_trace_is_the_cosine_samples(self):
        # Elevation 0, azimuth 0: the screen's u over the helix
        # is cos t itself -- the reel's cosine side projection.
        ts = [hv.T_MAX * i / 50 for i in range(51)]
        got = hv.camera_project(hv.helix_points(ts), 0.0, 0.0)
        for (u, _v), t in zip(got, ts):
            self.assertAlmostEqual(u, math.cos(t), delta=1e-12)

    def test_side_trace_is_the_sine_samples(self):
        # Azimuth -90 at elevation 0 turns the y axis into the
        # screen's u: the trace is sin t -- the sine projection.
        ts = [hv.T_MAX * i / 50 for i in range(51)]
        got = hv.camera_project(hv.helix_points(ts), -90.0, 0.0)
        for (u, _v), t in zip(got, ts):
            self.assertAlmostEqual(u, math.sin(t), delta=1e-12)

    def test_projection_rows_are_orthonormal(self):
        for azimuth, elevation in ((0.0, 90.0), (0.0, 0.0),
                                   (37.0, 35.0), (216.0, 90.0),
                                   (123.4, 56.7), (-90.0, 12.5)):
            rows = hv.projection_matrix(azimuth, elevation)
            for row in rows:
                self.assertAlmostEqual(
                    math.sqrt(sum(c * c for c in row)), 1.0,
                    delta=1e-12)
            for i in range(3):
                for j in range(i + 1, 3):
                    dot = sum(a * b for a, b in zip(rows[i],
                                                    rows[j]))
                    self.assertAlmostEqual(dot, 0.0, delta=1e-12)

    def test_projection_preserves_radius_down_axis_any_azimuth(self):
        # A turn about the axis cannot change the (x, y) radius:
        # at elevation 90 every azimuth seats the points on the
        # unit circle.
        pts = hv.helix_samples(73)
        for azimuth in (0.0, 45.0, 216.0, 359.9):
            for u, v in hv.camera_project(pts, azimuth, 90.0):
                self.assertAlmostEqual(math.hypot(u, v), 1.0,
                                       delta=1e-12)


class ViewLawTests(unittest.TestCase):
    """The view law: its ends, its easing, its sworn numbers."""

    def test_endpoints_exact(self):
        self.assertEqual(hv.view_state(0.0), (0.0, 35.0))
        azimuth, elevation = hv.view_state(1.0)
        self.assertEqual(azimuth, 216.0)          # 0.6 turns
        self.assertEqual(elevation, 90.0)         # exactly down

    def test_smoothstep_ends_and_midpoint(self):
        self.assertEqual(hv.smoothstep(0.0), 0.0)
        self.assertEqual(hv.smoothstep(1.0), 1.0)
        self.assertEqual(hv.smoothstep(0.5), 0.5)
        self.assertEqual(hv.smoothstep(-1.0), 0.0)   # clamped
        self.assertEqual(hv.smoothstep(2.0), 1.0)    # clamped

    def test_elevation_rises_monotonically(self):
        prev = -1.0
        for i in range(101):
            _az, elevation = hv.view_state(i / 100)
            self.assertGreaterEqual(elevation, prev)
            prev = elevation

    def test_radius_deviation_at_s1_under_1e_9(self):
        self.assertLess(hv.projected_radius_deviation(1.0), 1e-9)

    def test_radius_deviation_at_oblique_is_honestly_large(self):
        # At the oblique opening the z term leans into v: the
        # figure is a spiral, not a circle, and the number says
        # so -- the collapse is measured, not asserted.
        self.assertGreater(hv.projected_radius_deviation(0.0), 0.5)


class ShadowTests(unittest.TestCase):
    """The shadow: the down-axis projection, at every s."""

    def test_shadow_is_x_y_point_for_point(self):
        pts = hv.helix_samples(53)
        for (u, v), (x, y, _z) in zip(hv.shadow_points(pts), pts):
            self.assertAlmostEqual(u, x, delta=1e-12)
            self.assertAlmostEqual(v, y, delta=1e-12)

    def test_shadow_equals_down_axis_projection_at_every_s(self):
        # The shadow does not take s at all -- it is the one
        # unmoving figure -- so for every s on the descent it
        # still equals camera_project(points, 0, 90) exactly.
        pts = hv.helix_samples(53)
        want = hv.camera_project(pts, 0.0, 90.0)
        for i in range(11):
            _s = i / 10
            self.assertEqual(hv.shadow_points(pts), want)

    def test_s1_view_lies_on_the_shadow_circle(self):
        # At s = 1 the camera's azimuth is 216 degrees: the
        # projected points are the shadow's points turned about
        # the centre -- the same circle, radius 1 throughout.
        pts = hv.helix_samples()
        azimuth, elevation = hv.view_state(1.0)
        for u, v in hv.camera_project(pts, azimuth, elevation):
            self.assertAlmostEqual(math.hypot(u, v), 1.0,
                                   delta=1e-9)


class TimelineTests(unittest.TestCase):
    """The frame arithmetic: 360 frames, 12.0 s, sworn phases."""

    def test_frame_counts_and_duration(self):
        self.assertEqual(hv.HOLD_FRAMES, 60)
        self.assertEqual(hv.DESCENT_FRAMES, 240)
        self.assertEqual(hv.TOTAL_FRAMES, 360)
        self.assertEqual(hv.FPS, 30)
        self.assertAlmostEqual(hv.DURATION_S, 12.0, delta=1e-12)
        self.assertAlmostEqual(hv.TOTAL_FRAMES / hv.FPS, 12.0,
                               delta=1e-12)

    def test_timeline_phases(self):
        self.assertEqual(hv.timeline(0)[0], 0.0)          # hold
        self.assertEqual(hv.timeline(59)[0], 0.0)
        self.assertEqual(hv.timeline(60)[0], 0.0)         # descent
        self.assertEqual(hv.timeline(299)[0], 1.0)
        self.assertEqual(hv.timeline(300)[0], 1.0)        # circle
        self.assertEqual(hv.timeline(359)[0], 1.0)

    def test_reveal_completes_in_the_opening_hold(self):
        self.assertAlmostEqual(hv.timeline(0)[1], 1 / 60,
                               delta=1e-12)
        self.assertEqual(hv.timeline(59)[1], 1.0)
        self.assertEqual(hv.timeline(200)[1], 1.0)


if __name__ == "__main__":
    unittest.main()

# 93 -- Live, Love, and let Love, Live.

# 93
# ---------------------------------------------------------------------
# test_studio_borromeanscene.py -- The Borromean Link scene,
# weighed light, in the house pattern.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe,
# ARR, All Rights Reserved, Without Prejudice.
# Written II day of December, Anno V:xii e.n. (2026 e.v.), under
# the Method of Science, Aim of Religion -- Scientific Illuminism.
#
# MECHANISM: what is weighed here is the scene's pure core with
# no ffmpeg in the room: the components are the bench's own
# (points equal borromean's at the same N, imported not copied);
# the rotation is rigid (the inter-component minimum distance,
# weighed by the bench's own min_distance, invariant at sampled
# phases at the bench's 1.0) and closed (phase 0 == phase 2*pi);
# the three colour seats are the three house colours as
# specified; the frame drawn is exactly 31 nodes counted from
# pyramidasphere's own function; the card names the exhibit;
# and the encode law is mp4profile's, its constants referenced
# in the scene's source, never restated as literals. The live
# render -- draw, encode -- is weighed by the run record.
# ---------------------------------------------------------------------

import math
import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from resonance.studio import borromean
from resonance.studio import borromeanscene as bs
from resonance.studio import mp4profile
from resonance.studio import pyramidasphere as pyr
from resonance.studio import twinrails as tr
from resonance.studio import visualize as viz

W, H = 1280, 720
N = 360
SOURCE = (Path(__file__).resolve().parents[1] / "resonance"
          / "studio" / "borromeanscene.py").read_text()


class ImportedConfigurationTests(unittest.TestCase):
    """The scene's components are the bench's own points."""

    def test_points_equal_the_benchs_at_the_same_n(self):
        bench = borromean.borromean_components(N)
        scene = bs.scene_components(N)
        self.assertEqual(sorted(scene), ["A", "B", "C"])
        for name in ("A", "B", "C"):
            self.assertTrue(np.array_equal(scene[name],
                                           bench[name]))

    def test_scene_sampling_is_the_benchs_coarse_sampling(self):
        self.assertEqual(bs.SAMPLE_N, borromean.COARSE_N)
        self.assertEqual(bs.SAMPLE_N, N)


class RotationTests(unittest.TestCase):
    """The rotation about (1, 1, 1): rigid, and closed."""

    def test_rotation_is_rigid_at_sampled_phases(self):
        for deg in (0, 60, 120, 200, 240, 315):
            carried = bs.rotated_components(math.radians(deg), N)
            self.assertAlmostEqual(bs.inter_min_distance(carried),
                                   1.0, delta=1e-9)

    def test_unrotated_min_distance_is_the_benchs(self):
        self.assertAlmostEqual(
            bs.inter_min_distance(bs.scene_components(N)),
            1.0, delta=1e-9)

    def test_rotation_closes(self):
        a = bs.rotated_components(0.0, N)
        b = bs.rotated_components(2.0 * math.pi, N)
        for name in ("A", "B", "C"):
            self.assertTrue(np.allclose(a[name], b[name],
                                        atol=1e-9))

    def test_rotation_preserves_each_components_shape(self):
        base = bs.scene_components(N)["A"]
        carried = bs.rotate_points(base, 1.234)
        d0 = np.linalg.norm(base[0] - base[100])
        d1 = np.linalg.norm(carried[0] - carried[100])
        self.assertAlmostEqual(d0, d1, delta=1e-9)


class ViewTests(unittest.TestCase):
    """The view: no component ever projects edge-on."""

    def test_no_component_is_edge_on_at_the_still_phases(self):
        cx, cy, _r = bs.sphere_seat(W, H)
        scale = bs.figure_scale(W, H)
        for deg in (0, 120, 240):
            for name, pts in bs.rotated_components(
                    math.radians(deg), N).items():
                proj = [bs.project(tuple(p * scale), cx, cy)
                        for p in pts]
                xs = [p[0] for p in proj]
                ys = [p[1] for p in proj]
                self.assertGreater(max(xs) - min(xs), 20.0)
                self.assertGreater(max(ys) - min(ys), 20.0)


class ColourSeatTests(unittest.TestCase):
    """The three seats are the three house colours specified."""

    def test_purple_is_twinrails_rail_purple(self):
        self.assertEqual(bs.COLOUR_A, (158, 92, 240))
        self.assertEqual(bs.COLOUR_A, tr.COLOUR_RAIL_PURPLE)

    def test_gold_is_the_familys_gold(self):
        self.assertEqual(bs.COLOUR_B, viz.COLOUR_GOLD)
        self.assertEqual(bs.COLOUR_B, pyr.COLOUR_GOLD)

    def test_green_is_pyramidaspheres_green(self):
        self.assertEqual(bs.COLOUR_C, pyr.COLOUR_GREEN)
        self.assertEqual(bs.COLOUR_C, (36, 205, 122))

    def test_the_three_seats_are_distinct(self):
        self.assertEqual(len({bs.COLOUR_A, bs.COLOUR_B,
                              bs.COLOUR_C}), 3)


class FrameTests(unittest.TestCase):
    """The frame drawn is exactly 31 nodes, the family's own."""

    def test_frame_is_exactly_31_nodes(self):
        self.assertEqual(len(bs.frame_nodes(W, H)), 31)
        self.assertEqual(len(bs.frame_nodes(W, H)),
                         len(pyr.pyramid_nodes(W, H)))

    def test_sphere_seat_is_primecollapses(self):
        from resonance.studio import primecollapse as pc
        self.assertEqual(bs.sphere_seat(W, H),
                         pc.sphere_seat(W, H))


class CardTests(unittest.TestCase):
    """The card names the exhibit and carries the Flagpole."""

    def test_occasion_names_the_exhibit(self):
        self.assertIn("Omar M. Eamiguel", bs.OCCASION)
        self.assertIn("Borromean Surface post", bs.OCCASION)
        self.assertIn("2026-11-30", bs.OCCASION)
        self.assertIn("exhibit in pontifex", bs.OCCASION)

    def test_card_title_and_flagpole_in_source(self):
        self.assertEqual(bs.CARD_TITLE_LINES,
                         ("LEX STELLARRVM", "THE BORROMEAN LINK"))
        self.assertIn("All Rights Reserved, Without Prejudice",
                      SOURCE)
        self.assertIn("Live, Love, and let Love, Live.", SOURCE)


class EncodeLawTests(unittest.TestCase):
    """The encode law is mp4profile's, referenced not restated."""

    def test_constants_referenced(self):
        for name in ("VIDEO_CODEC", "PIX_FMT", "PRESET", "CRF",
                     "MOVFLAGS"):
            self.assertIn(f"mp4profile.{name}", SOURCE)

    def test_no_encode_literals_restated(self):
        self.assertNotIn('"libx264"', SOURCE)
        self.assertNotIn('"yuv420p"', SOURCE)
        self.assertNotIn('"+faststart"', SOURCE)

    def test_the_referenced_law_is_the_house_law(self):
        self.assertEqual(mp4profile.VIDEO_CODEC, "libx264")
        self.assertEqual(mp4profile.PIX_FMT, "yuv420p")
        self.assertEqual(mp4profile.CRF, 18)
        self.assertEqual(mp4profile.MOVFLAGS, "+faststart")


if __name__ == "__main__":
    unittest.main()
# 93 -- Live, Love, and let Love, Live.

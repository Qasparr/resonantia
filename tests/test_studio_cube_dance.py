#!/usr/bin/env python3
# =============================================================================
# RESONANTIA — tests/test_studio_cube_dance.py — the Cube Dance
#
# Thelemic date: XXI day of December, dies Lunae,
# Anno V:xii e.n. (2026 e.v.)
#
# 93.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# Scientific Illuminism Doctrine: Enterprise • Educational •
# Research & Development.
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
# All Rights Reserved, Without Prejudice. Right of claim hereby
# reserved and coined under the authority of the Living Man.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#
# SCIENTIFIC ILLUMINISM: the founder asked (2026-12-21) whether
# cube dance had been applied to Resonantia. Audit: it had not —
# the parallel cubes stood as cited data, the XXX Pyramid /
# 77 Sphere offices as spiral synchronization, and no cube
# traversed. These tests judge the stage built to answer him:
# the walk re-derived corner by corner, the identity at depth 0,
# the record cited not copied, and the dance present in the
# Engine Complete chain's own report — applied, not merely
# importable. A dance that cannot be re-derived is a claim.
#
# "Live, Love, and let Love, Live."
# =============================================================================

"""Tests for resonance/studio/cube_dance.py and its chain seat."""

import unittest

import numpy as np

from resonance.studio import cube_dance, cubes, engine_seats


class TestTheWalk(unittest.TestCase):
    """The dance floor: eight corners, edges only, cycle closed."""

    def test_gray_cycle_flips_one_sign_per_step(self):
        # MECHANISM: consecutive corners — the closing step from
        # corner 8 back to corner 1 included — differ in exactly
        # one sign, which is the definition of a cube edge; all
        # eight corners are visited, none repeated.
        corners = cube_dance.CUBE_CORNERS
        self.assertEqual(len(set(corners)), 8)
        for i, corner in enumerate(corners):
            nxt = corners[(i + 1) % len(corners)]
            flips = sum(1 for a, b in zip(corner, nxt) if a != b)
            self.assertEqual(flips, 1, f"step {i} -> {i + 1}")
            self.assertTrue(all(abs(c) == 1.0 for c in corner))

    def test_walk_travels_edges_and_closes(self):
        # MECHANISM: interpolated positions stay inside the cube
        # ([-1, 1] per coordinate), pass through the corners at
        # whole steps, and a full turn returns to the start.
        at_corners = cube_dance.corner_walk(np.arange(8, dtype=float))
        np.testing.assert_allclose(
            at_corners, np.asarray(cube_dance.CUBE_CORNERS))
        dense = cube_dance.corner_walk(np.linspace(0, 8, 8001))
        self.assertTrue(np.all(np.abs(dense) <= 1.0))
        np.testing.assert_allclose(dense[0], dense[-1])

    def test_parallel_cubes_never_share_a_position(self):
        # The 93-cube trails by a quarter-cycle; on a dense
        # sampling the two walks never coincide, so the pair is
        # parallel in fact, not only in name.
        pos77, pos93 = cube_dance.CubeDance().positions(8192)
        apart = np.linalg.norm(pos77 - pos93, axis=1)
        self.assertGreater(float(np.min(apart)), 0.0)


class TestTheStage(unittest.TestCase):
    """The audio contract, on the SpiralSync precedent."""

    def test_depth_zero_is_exact_identity(self):
        probe = np.linspace(-0.5, 0.5, 4096)
        x = np.vstack([probe, probe[::-1]])
        out, report = cube_dance.CubeDance(depth=0.0).process(x, 48000)
        np.testing.assert_array_equal(out, x)
        self.assertEqual(report["envelope_mean"], 1.0)

    def test_dance_moves_the_signal_without_relevelling(self):
        # MECHANISM: at depth > 0 the output differs from the
        # input (the dance is applied, not decorative), the
        # envelope mean is unity (shapes, never re-levels), and
        # the pan gains obey the constant-power law.
        t = np.arange(48000) / 48000
        x = np.vstack([0.25 * np.sin(2 * np.pi * 432 * t)] * 2)
        dance = cube_dance.CubeDance(turns=1.0, depth=0.5)
        out, report = dance.process(x, 48000)
        self.assertFalse(np.allclose(out, x))
        self.assertEqual(report["envelope_mean"], 1.0)
        pan_l, pan_r, _, envelope = dance.trajectory(48000)
        np.testing.assert_allclose(
            pan_l ** 2 + pan_r ** 2, np.ones(48000), atol=1e-12)
        self.assertAlmostEqual(float(np.mean(envelope)), 1.0, places=12)

    def test_mono_in_stereo_out_and_bad_shape_refused(self):
        out, _ = cube_dance.CubeDance().process(np.zeros(128), 48000)
        self.assertEqual(out.shape, (2, 128))
        with self.assertRaises(ValueError):
            cube_dance.CubeDance().process(np.zeros((3, 128)), 48000)
        with self.assertRaises(ValueError):
            cube_dance.CubeDance(depth=1.5)

    def test_report_cites_the_record_not_a_copy(self):
        # The parallel figures and circuit verbs in the report
        # are the shared record's own — proven at the seam, so a
        # drifted copy typed into the stage would fail here.
        _, report = cube_dance.CubeDance().process(
            np.zeros((2, 64)), 48000)
        self.assertEqual(report["parallel_cubes"],
                         cubes.parallel_summary())
        self.assertEqual(report["parallel_cubes"]["77"]["cube"],
                         456533)
        self.assertEqual(report["parallel_cubes"]["93"]["cube"],
                         804357)
        verbs = [row["verb"] for row in report["synergy_circuit"]]
        self.assertEqual(verbs, ["resonates", "amplifies",
                                 "harmonizes (the arc beneath)"])
        # The tier prints in every report: desk-built mechanism,
        # never the founder's definition dressed as record.
        self.assertIn("DESK-BUILT", report["tier"])

    def test_self_checks_all_pass(self):
        results = cube_dance.cube_dance_checks()
        self.assertTrue(results)
        for name, passed, got in results:
            self.assertTrue(passed, f"{name}: {got}")


class TestAppliedInTheChain(unittest.TestCase):
    """Applied to Resonantia means in the path, not on a shelf."""

    def test_chain_runs_the_cube_dance_stage(self):
        # MECHANISM: the Engine Complete chain's report carries
        # a cube_dance stage after spiral_sync, at the seated
        # default depth, citing the same parallel record.
        chain = engine_seats.EngineCompleteChain()
        sources = [engine_seats.InputSource(
            "lead", "voice",
            0.1 * np.sin(2 * np.pi * 432
                         * np.arange(24000) / 48000), pan=0.0)]
        out, report = chain.run(sources)
        self.assertEqual(out.shape[0], 2)
        stages = report["stages"]
        self.assertIn("spiral_sync", stages)
        self.assertIn("cube_dance", stages)
        self.assertGreater(stages["cube_dance"]["depth"], 0.0)
        self.assertEqual(
            stages["cube_dance"]["parallel_cubes"]["77"]["cube"],
            456533)


if __name__ == "__main__":
    unittest.main()


# =============================================================================
# Closing motto: "Live, Love, and let Love, Live."
# 93. All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# =============================================================================

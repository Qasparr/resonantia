# 93
# ---------------------------------------------------------------------
# test_studio_playerviz.py -- The Player Visualizer demo driver,
# weighed pure: the bench mirror of the phone's Stage C law.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe, ARR,
# All Rights Reserved, Without Prejudice.
# Written I day of December, Anno V:xii e.n. (2026 e.v.), under the
# Method of Science, Aim of Religion -- Scientific Illuminism.
#
# MECHANISM: what is weighed here is the mirror's fidelity, with
# no ffmpeg in the room. The weighing is held against the SAME
# planted tones the phone's C++ host battery planted (viz_host_
# test.cpp): silence weighs exactly the floor; a 1000 Hz tone at
# 0.5 reads its own ~-6 dB in MID and stays out of the other
# folds. The law is held at its endpoints, as the Java battery
# holds it: silence seats the field at the floor exactly;
# full-band drive seats the rose bloomed in one weighing; the
# peak holds for the table's 18 weighings and then falls to the
# exact floor; a law born at the rose starts at s = 1. And the
# driver end to end: a silent signal's states never leave the
# floor; a loud three-fold program's states rise toward the
# rose. The render itself is weighed by its run record.
# ---------------------------------------------------------------------

import math
import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from resonance.studio import playerviz as pv

SR = 48000


def tone(hz, amp, seconds, sr=SR):
    n = int(seconds * sr)
    t = np.arange(n) / sr
    return (amp * np.sin(2.0 * np.pi * hz * t)).astype(np.float64)


class WeighingTests(unittest.TestCase):
    """The mirror's weighing against the phone battery's tones."""

    def test_silence_weighs_the_floor(self):
        rows = pv.weigh(np.zeros(SR), SR)
        self.assertTrue(rows)
        for row in rows:
            self.assertEqual(row, (pv.FLOOR_DB,) * 3)

    def test_mid_tone_reads_its_own_db(self):
        rows = pv.weigh(tone(1000.0, 0.5, 1.0), SR)
        low, mid, high = rows[-1]
        # The C++ battery measured -6.65 for this exact plant.
        self.assertTrue(-8.0 < mid < -4.0, f"MID {mid}")
        self.assertLess(low, -35.0)
        self.assertLess(high, -35.0)

    def test_low_and_high_tones_seat_in_their_folds(self):
        low, mid, high = pv.weigh(tone(100.0, 0.5, 1.0), SR)[-1]
        self.assertTrue(-8.0 < low < -4.0, f"LOW {low}")
        self.assertLess(mid, -35.0)
        low, mid, high = pv.weigh(tone(8000.0, 0.5, 1.0), SR)[-1]
        self.assertTrue(-8.0 < high < -4.0, f"HIGH {high}")
        self.assertLess(mid, -35.0)


class LawTests(unittest.TestCase):
    """The law's endpoints, as the Java battery swears them."""

    def test_silence_rests_at_the_floor_exactly(self):
        law = pv.PlayerLaw()
        for _ in range(200):
            law.on_bands(-120, -120, -120)
        self.assertEqual(law.collapse, 0.0)
        self.assertEqual(law.bloom, 0.0)
        self.assertEqual(law.light, 0.0)

    def test_full_drive_blooms_in_one_weighing(self):
        law = pv.PlayerLaw()
        law.on_bands(0, 0, 0)
        self.assertEqual(law.collapse, 1.0)
        self.assertEqual(law.bloom, 1.0)
        self.assertEqual(law.light, 1.0)

    def test_peak_hold_then_exact_floor(self):
        law = pv.PlayerLaw()
        law.on_bands(0, 0, 0)
        for _ in range(18):
            law.on_bands(-120, -120, -120)
        self.assertEqual(law.collapse, 1.0)
        for _ in range(200):
            law.on_bands(-120, -120, -120)
        self.assertEqual(law.collapse, 0.0)

    def test_born_at_the_rose(self):
        law = pv.PlayerLaw(born_at_rose=True)
        self.assertEqual(law.collapse, 1.0)
        self.assertEqual(law.bloom, 1.0)

    def test_program_energy_is_the_folds_mean(self):
        law = pv.PlayerLaw()
        law.on_bands(-40, -80, -80)
        self.assertAlmostEqual(law.collapse, 0.5 / 3.0, places=12)
        self.assertEqual(law.bloom, 0.0)


class DriveTests(unittest.TestCase):
    """The driver, end to end, on planted signals."""

    def test_silent_signal_never_leaves_the_floor(self):
        states = pv.drive(np.zeros(2 * SR), SR)
        self.assertTrue(states)
        self.assertTrue(all(st["s"] == 0.0 for st in states))

    def test_loud_program_rises_toward_the_rose(self):
        mix = (tone(100.0, 0.25, 3.0) + tone(1000.0, 0.25, 3.0)
               + tone(8000.0, 0.25, 3.0))
        states = pv.drive(mix, SR)
        peak = max(st["s"] for st in states)
        # Each fold reads ~-12.7 dB -> e ~ 0.84 -> s ~ 0.84.
        self.assertGreater(peak, 0.7, f"peak s {peak}")
        self.assertLessEqual(peak, 1.0)


if __name__ == "__main__":
    unittest.main()

# 93 -- Live, Love, and let Love, Live.

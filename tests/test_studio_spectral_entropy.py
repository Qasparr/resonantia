#!/usr/bin/env python3
# =============================================================================
# RESONANTIA — tests/test_studio_spectral_entropy.py — the
# spectrum's Shannon face judged by distributions known before
# any FFT runs, and by signals whose spectra are known by
# construction.
#
# 93.
# Date: Sol in 9° 27' Sagittarius (249° 27'), Luna in 14° 17'
#   Virgo (164° 17'), dies Martis, Moon 10 / Day 5 of 28,
#   Anno V:xii e.n.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe,
# ARR — All Rights Reserved, Without Prejudice.
# Method of Science, Aim of Religion — Scientific Illuminism.
#
# SCIENTIFIC ILLUMINISM: the power-domain core is asserted
# against hand-computed entropies ([1,1] → 1 bit exactly;
# [3,1] → 0.811278…; flat over 8 bins → 3 bits). The frame road
# is asserted against signals built to land on known bins:
# whole-cycle tones under the rectangular window put their
# power in one bin per tone, so one tone reads ≈ 0 bits and
# two equal tones ≈ 1 bit — values fixed by construction, not
# by the module. Seeded white noise must read near the flat
# ceiling. The Hann road's leakage is measured and asserted
# HIGHER than the rectangular read of the same tone — the
# window's cost printed as a number, not hidden. Refusals are
# asserted by the module's own error name. No snapshots.
#
# All Rights Reserved, Without Prejudice.
# "Live, Love, and let Love, Live."
# =============================================================================

"""Tests for resonance/studio/spectral_entropy.py."""

import math
import random
import unittest

from resonance.studio import spectral_entropy as se
from resonance.studio.spectral_entropy import SpectralEntropyError

SR = 8000
N = 800


def tone(cycles, n=N):
    """A bin-exact sine: `cycles` whole periods in the frame."""
    return [math.sin(2.0 * math.pi * cycles * i / n) for i in range(n)]


class TestPowerDomain(unittest.TestCase):
    """The core sum, against hand-computed distributions."""

    def test_two_equal_powers_one_bit(self):
        h, norm = se.entropy_of_powers([1.0, 1.0])
        self.assertEqual(h, 1.0)
        self.assertEqual(norm, 1.0)

    def test_biased_pair(self):
        h, _ = se.entropy_of_powers([3.0, 1.0])
        self.assertAlmostEqual(h, 0.8112781244591328, places=12)

    def test_flat_eight_bins_three_bits(self):
        h, norm = se.entropy_of_powers([1.0] * 8)
        self.assertAlmostEqual(h, 3.0, places=12)
        self.assertAlmostEqual(norm, 1.0, places=12)

    def test_single_bin_is_zero(self):
        self.assertEqual(se.entropy_of_powers([5.0]), (0.0, 0.0))

    def test_zero_bins_contribute_nothing(self):
        h, _ = se.entropy_of_powers([1.0, 0.0, 1.0, 0.0])
        self.assertEqual(h, 1.0)

    def test_scale_invariance(self):
        # Entropy reads the distribution's shape, not its size:
        # multiplying every power by a constant changes nothing.
        h1, _ = se.entropy_of_powers([3.0, 1.0, 2.0])
        h2, _ = se.entropy_of_powers([300.0, 100.0, 200.0])
        self.assertAlmostEqual(h1, h2, places=12)


class TestFrameRoad(unittest.TestCase):
    """The fourier-riding read, against constructed signals."""

    def test_one_tone_near_zero(self):
        h, norm = se.spectral_entropy(tone(50), SR)
        self.assertLess(h, 0.01)
        self.assertLess(norm, 0.01)

    def test_two_equal_tones_one_bit(self):
        both = [a + b for a, b in zip(tone(50), tone(120))]
        h, _ = se.spectral_entropy(both, SR)
        self.assertAlmostEqual(h, 1.0, delta=0.01)

    def test_white_noise_near_ceiling(self):
        # NOT 1.0, and the reason is printed: a single frame's
        # periodogram ordinates are exponentially distributed,
        # not flat, so white noise reads ≈ 0.94 normalised — the
        # flat ceiling belongs to a flat spectrum, not to noise.
        # (First strike of this test asserted > 0.95 and failed
        # at 0.9439; the bound, not the module, was wrong, and
        # the correction stands here in the open.)
        rng = random.Random(93)
        noise = [rng.uniform(-1.0, 1.0) for _ in range(4096)]
        _, norm = se.spectral_entropy(noise, SR)
        self.assertGreater(norm, 0.90)
        self.assertLess(norm, 0.98)

    def test_hann_leakage_raises_entropy(self):
        # The window's cost, measured: the same tone read under
        # Hann spreads power across neighbouring bins.
        rect, _ = se.spectral_entropy(tone(50), SR)
        hann, _ = se.spectral_entropy(tone(50), SR, window="hann")
        self.assertGreater(hann, rect + 0.5)


class TestRefusals(unittest.TestCase):
    """Refusals, by the module's own error name."""

    def test_silence_refused(self):
        with self.assertRaises(SpectralEntropyError):
            se.spectral_entropy([0.0] * N, SR)

    def test_empty_powers_refused(self):
        with self.assertRaises(SpectralEntropyError):
            se.entropy_of_powers([])

    def test_negative_power_refused(self):
        with self.assertRaises(SpectralEntropyError):
            se.entropy_of_powers([1.0, -0.5, 1.0])


class TestSelfChecks(unittest.TestCase):
    def test_module_self_checks_entire(self):
        checks = se.spectral_entropy_checks()
        self.assertTrue(all(ok for _, ok, _ in checks),
                        [n for n, ok, _ in checks if not ok])
        self.assertEqual(len(checks), 5)


if __name__ == "__main__":
    unittest.main()

# 93 — Live, Love, and let Love, Live.

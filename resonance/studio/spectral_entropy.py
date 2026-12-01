#!/usr/bin/env python3
# =============================================================================
# RESONANTIA — studio/spectral_entropy.py — the spectrum's Shannon
# face: spectral entropy, seated in the Python studio on the
# house's one sworn frequency instrument (studio/fourier.py).
#
# Epigraph: "More accessible microstates → higher entropy."
# — the header line of the found exhibit, the plate "The Many
#   Faces of Entropy" (watermarked @mathemetica; shared by
#   Shamoon Ahmed, Facebook, 2026-11-30); the exhibit is seated
#   at pontifex/research/found-exhibits/EXHIBIT-entropy-plate.md,
#   and its source link is its credit.
#
# 93.
# Date: Sol in 9° 27' Sagittarius (249° 27'), Luna in 14° 17'
#   Virgo (164° 17'), dies Martis, Moon 10 / Day 5 of 28,
#   Anno V:xii e.n.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe,
# ARR — All Rights Reserved, Without Prejudice.
# Method of Science, Aim of Religion — Scientific Illuminism.
#
# SCIENTIFIC ILLUMINISM — hypothesis → method → observation → result:
#   Hypothesis: that the studio, which seats the transform
#     (studio/fourier.py), the field operator (studio/nabla.py),
#     the pitch-path law (studio/pitch_path.py), the tritone seat
#     (studio/tritone.py) and the waveguide body
#     (studio/waveguide.py), holds no seat for the ENTROPY OF A
#     SPECTRUM — the Shannon sum of the plate's face 4 read over
#     a power spectrum — although it computes spectral flux,
#     centroids, and band energies on every bench day. A grep of
#     the studio for "entropy" returns nothing outside the
#     vendored lab venv: the seat is absent, not duplicated.
#   Method: ride fourier.spectrum() — the house's sworn
#     transform, never a second FFT — square its magnitudes to
#     powers, normalise to a probability distribution over bins,
#     and take the one sum −Σ p log2 p, in bits, with its
#     normalised form H / log2(bins) beside it. Validate every
#     input by name; a silent spectrum is refused, not scored.
#   Observation: the battery stands in
#     tests/test_studio_spectral_entropy.py: a whole-cycle sine
#     reads ≈ 0 bits (one bin holds the power); two equal
#     whole-cycle sines read ≈ 1 bit; seeded white noise reads
#     normalised ≈ 0.94 (a single frame's periodogram ordinates
#     are exponential, not flat — the ceiling belongs to a flat
#     spectrum, and the battery prints the distinction); the
#     power-domain core is
#     checked against hand-computed distributions ([1,1] → 1 bit,
#     [3,1] → 0.811278 bits) that owe nothing to any FFT.
#   Result: this module. Nothing else in the studio was touched:
#     no pipeline wiring — the seat is a bench instrument, ready
#     for the work that calls it.
#
# LABEL HONESTY — READ FIRST: spectral entropy measures how
# FLAT a power spectrum is, nothing more. A pure tone reads low
# and noise reads high; the number is a shape statistic of one
# frame's spectrum, not a quality judgement, not a musicality
# score, and not the thermodynamic entropy of anything. The
# plate's face 4 is a formula; this module applies the formula
# to spectra and prints the fence with the number.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# "Live, Love, and let Love, Live."
# =============================================================================

"""Spectral entropy: the Shannon sum over a power spectrum.

DOCTRINE: a spectrum's powers, normalised, are a probability
distribution over frequency bins, and Shannon's sum reads it
without translation: H = −Σ p_i log2 p_i bits, 0 when one bin
holds all the power, log2(bins) when the power stands perfectly
flat. The normalised form H / log2(bins) ∈ [0, 1] is the working
number — frames of different lengths compare by it. The
transform is fourier.spectrum()'s, under its amplitude law; this
module contributes the distribution and the sum, and no second
FFT exists in the studio because of it.
"""

import math
from typing import Iterable, Tuple

import numpy as np

from resonance.studio import fourier


class SpectralEntropyError(ValueError):
    """A refused input, named: silence, negativity, emptiness."""


def entropy_of_powers(powers: Iterable[float]) -> Tuple[float, float]:
    """(entropy_bits, normalised) of a power distribution.

    MECHANISM: p_i = P_i / ΣP over the non-negative powers;
    H = −Σ p log2 p with the 0·log 0 = 0 convention; normalised
    divides by log2(len(powers)). A single bin is a degenerate
    distribution: H = 0 and normalised defined as 0.0 (there is
    no spread to measure, and the module says so rather than
    dividing by log2(1) = 0). Negative powers and an all-zero
    spectrum are refused by name — power cannot be negative,
    and silence has no distribution.
    """
    vals = [float(p) for p in powers]
    if not vals:
        raise SpectralEntropyError("no powers given")
    if any(v < 0.0 for v in vals):
        raise SpectralEntropyError("power cannot be negative")
    total = sum(vals)
    if total <= 0.0:
        raise SpectralEntropyError("silent spectrum: no power to distribute")
    if len(vals) == 1:
        return 0.0, 0.0
    h = 0.0
    for v in vals:
        if v > 0.0:
            p = v / total
            h -= p * math.log2(p)
    return h, h / math.log2(len(vals))


def spectral_entropy(samples, sample_rate, window=None) -> Tuple[float, float]:
    """(entropy_bits, normalised) of one frame's power spectrum.

    MECHANISM: fourier.spectrum() under its amplitude law
    (window=None by default here — the rectangular road — so a
    whole-cycle sine lands its power in exactly one bin and the
    battery's anchors hold to the digit; pass window="hann" for
    the windowed read, whose leakage raises the entropy, a fact
    the battery also measures rather than hides). Powers are
    magnitude² over the rFFT bins, DC included: a DC offset is
    spectral power like any other, and excluding it silently
    would falsify the distribution.
    """
    _, magnitude, _ = fourier.spectrum(samples, sample_rate, window=window)
    powers = np.square(np.asarray(magnitude, dtype=float))
    return entropy_of_powers(powers.tolist())


def spectral_entropy_checks():
    """The module's self-checks: (name, ok, detail) triples,
    judged by values known before the code runs."""
    checks = []

    def check(name, ok, detail):
        checks.append((name, bool(ok), detail))

    h, _ = entropy_of_powers([1.0, 1.0])
    check("two equal powers = 1 bit", h == 1.0, "H = %r" % h)

    h, _ = entropy_of_powers([3.0, 1.0])
    check("[3,1] = 0.811278 bits", abs(h - 0.8112781244591328) < 1e-12,
          "H = %.6f" % h)

    sr = 8000
    n = 800
    # A bin-exact tone: exactly 50 cycles in the frame, so its
    # power lands in one rFFT bin under the rectangular road.
    tone = [math.sin(2.0 * math.pi * 50.0 * i / n) for i in range(n)]
    h, norm = spectral_entropy(tone, sr)
    check("one bin-exact tone ≈ 0 bits", h < 0.01 and norm < 0.01,
          "H = %.2e bits" % h)

    two = [math.sin(2.0 * math.pi * 50.0 * i / n)
           + math.sin(2.0 * math.pi * 120.0 * i / n) for i in range(n)]
    h2, _ = spectral_entropy(two, sr)
    check("two equal tones ≈ 1 bit", abs(h2 - 1.0) < 0.01, "H = %.4f" % h2)

    try:
        entropy_of_powers([0.0, 0.0])
        refused = False
    except SpectralEntropyError:
        refused = True
    check("silence refused by name", refused, "all-zero powers raise")

    return checks


if __name__ == "__main__":
    for name, ok, detail in spectral_entropy_checks():
        print("%s %s — %s" % ("PASS" if ok else "FAIL", name, detail))

# 93 — Live, Love, and let Love, Live.

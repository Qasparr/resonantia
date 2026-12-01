#!/usr/bin/env python3
# =============================================================================
# RESONANTIA — studio/phasor.py — Euler's formula seated as a named
# instrument in the Python studio: the unit phasor e^{iθ} as a named
# operation, the helix (cos t, sin t, t) and its three orthogonal
# projections as named operations, and the Fourier seat's anonymous
# bin coefficients read as the phasors they are.
#
# Epigraph: "We summarize with this, the most remarkable formula
# in mathematics: e^{iθ} = cosθ + i sinθ. This is our jewel."
# — Richard P. Feynman, The Feynman Lectures on Physics, Vol. I,
#   ch. 22 (Algebra), of Euler's formula (1748). The exhibit that
#   commissioned this seat is the reel of the page Before the
#   formula (Facebook, 2026-11-01), seated at
#   pontifex/research/found-exhibits/EXHIBIT-euler-helix-reel.md;
#   its source link is its credit.
#
# 93.
# Date: Sol in 9° 45' Sagittarius (249° 45'), Luna in 18° 19'
#   Virgo (168° 19'), dies Martis, Moon 10 / Day 5 of 28,
#   Anno V:xii e.n.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe,
# ARR — All Rights Reserved, Without Prejudice.
# Method of Science, Aim of Religion — Scientific Illuminism.
#
# SCIENTIFIC ILLUMINISM — hypothesis → method → observation → result:
#   Hypothesis: that the house computes with e^{iθ} everywhere and
#     names it nowhere — the Fourier seat (studio/fourier.py)
#     delegates its complex exponentials to numpy's rFFT, whose
#     bin coefficients ARE phasors (a magnitude riding a unit
#     e^{iφ}) that no house code ever calls by that name — so the
#     formula the reel exhibits, the oldest named object in the
#     studio's daily work, has no seat of its own.
#   Method: seat the phasor as a named operation with named
#     projections — the helix r(t) = (cos t, sin t, t), its
#     down-axis projection (the circle), its two side projections
#     (the cosine and sine traces) — and verify Euler's formula
#     by TWO roads that do not share an engine: the library read
#     (a consistency check, printed as one) and the Taylor series
#     summed term by term (the derivation road, owing nothing to
#     any library exponential). Read fourier.transform() records
#     through the seat: bin_phasor() names what a bin holds.
#   Observation: on the dense sweep (2,000,001 points over
#     [−100π, 100π]) the library read |e^{ix} − (cos x + i sin x)|
#     is 0.0 — a consistency figure only, both sides sharing
#     libm. The series road is the independent witness: at 30
#     terms its worst error on [−π, π] is 7.3e-16, falling by
#     term count exactly as a convergent series must (5 terms
#     2.3, 15 terms 2.2e-05, 25 terms 1.7e-13). The identity
#     e^{iπ} + 1 reads 1.2246467991473532e-16 — the same residual
#     the house's 2026-11-26 Synergy audit seated (1.22e-16),
#     re-struck here, not re-opened. The helix's down-axis
#     projection holds radius 1 to 1.11e-16 over [0, 8π]; its
#     radial distance is constant (variance 1.7e-34, float noise
#     about exactly 1) — a helix, not a spiral, and the audit
#     parts the reel's word at that coordinate. The projected
#     point's angle advances exactly with t (25.132741228718345
#     on both sides of the ledger over [0, 8π]): unit angular
#     speed, the rotating phasor the reel describes. The full
#     battery stands in tests/test_studio_phasor.py.
#   Result: this module. fourier.py is not touched: the seat
#     READS its records, as spectral_entropy.py rides its
#     spectrum — adoption by any call site remains a separate
#     order, site by site, as the Fourier seat's own law states.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# "Live, Love, and let Love, Live."
# =============================================================================

"""Euler's formula and the helix projections, seated by name.

DOCTRINE — WHAT THIS SEAT IS, AND WHAT IT IS NOT:
  e^{iθ} = cos θ + i sin θ (Euler, Introductio in analysin
infinitorum, 1748) is the formula under the studio's daily work:
every rFFT bin is a phasor — a magnitude riding the unit phasor
e^{iφ} — and every oscillation the house renders is a sum of
rotating phasors read through their two shadows, the cosine and
the sine. Until this seat, that object was anonymous inside
numpy. This module names it, seats the reel's geometry as named
operations, and gives the Fourier seat's coefficients their
phasor reading.

  What it is not: a second transform (fourier.py remains the
house's one frequency instrument, and this module owns no FFT),
and not a proof engine — the formula's proof road is the series
summation seated here as a computation (euler_series), whose
convergence the battery measures; the printed proof itself is
Euler's and lives in the Wells of the audit
(docs/THE-EULER-HELIX-AUDIT.md).

MECHANISM — THE TWO ROADS, PRINTED APART:
  euler_residual() compares the library's complex exponential
against the library's cosine and sine: both sides ride the same
libm, so a zero there is a CONSISTENCY read, and the docstring
says so on its face. euler_series() sums Σ (iθ)^k / k! term by
term — no library exponential, no library trigonometry — and
its approach to cos θ + i sin θ is the independent witness.
The battery swears the series road; the library road is printed
beside it for what it is.

MECHANISM — THE PROJECTIONS:
  helix_points(t) seats r(t) = (cos t, sin t, t). The three
orthogonal projections are named operations: project_down_axis
drops the axis coordinate (the view the reel opens with — the
unit circle), project_side returns one side trace (the cosine
wave, the sine wave). projection_report() measures, never
asserts: the down-axis radius deviation, the radial distance's
own min/max/variance (the helix-vs-spiral coordinate), and the
projected angle's advance against t's advance.

MECHANISM — THE PHASOR READING OF A BIN:
  bin_phasor(record, k) takes a fourier.FourierTransform record
and returns (magnitude, phase, unit): the bin's coefficient
split as magnitude × e^{i·phase}, the unit phasor being the
seat's own phasor(phase) re-struck, so the split is verified
against the seat, not merely against numpy.angle. A zero bin
has magnitude but no direction: it is refused by name, as the
house's shape law refuses every undefined reading.

AXIS LAW: angles are radians throughout, as fourier.py's phases
are radians. Angles advance counter-clockwise, the mathematical
orientation the prime-polar seat also keeps.
"""

import cmath
import math
from typing import NamedTuple, Tuple

import numpy as np

from . import fourier

__all__ = [
    "PhasorError",
    "BinPhasor",
    "phasor",
    "euler_residual",
    "euler_series",
    "euler_identity_residual",
    "helix_points",
    "project_down_axis",
    "project_side",
    "projection_report",
    "bin_phasor",
]


class PhasorError(ValueError):
    """An angle, a bin, or a trace refused by name.

    Subclasses ValueError, as the Fourier seat's error does, so
    house code catching ValueError around numeric work catches
    this too; the tests assert PhasorError itself.
    """


def _as_angle(theta, name: str = "theta") -> float:
    """MECHANISM: an angle is one finite real number of radians.

    Booleans, non-numbers, and non-finite values are refused by
    name — a phasor at an unfinite angle is a fiction.
    """
    if isinstance(theta, bool) or not isinstance(
            theta, (int, float, np.integer, np.floating)):
        raise PhasorError(f"{name}: not a number; got "
                          f"{type(theta).__name__}")
    value = float(theta)
    if not np.isfinite(value):
        raise PhasorError(f"{name}: must be finite; got {value}")
    return value


def phasor(theta) -> complex:
    """The unit phasor e^{iθ}: Euler's formula as a named operation.

    MECHANISM: cmath.exp(iθ), returned as the complex number
    cos θ + i sin θ — modulus exactly the unit the formula
    promises, to float rounding. This is the seat every other
    function here, and any caller, cites by name.
    """
    return cmath.exp(1j * _as_angle(theta))


def euler_residual(n_points: int = 200_001,
                   span: float = 4.0 * math.pi) -> float:
    """The library road: max |e^{ix} − (cos x + i sin x)| on a sweep.

    MECHANISM: numpy's complex exponential against numpy's
    cosine and sine over [−span, +span]. Both sides ride the
    same libm, so the figure is a CONSISTENCY read — it can
    catch a broken library, never prove the formula. The
    independent witness is euler_series(); the audit prints
    the two roads apart, and so does this docstring.
    """
    if not isinstance(n_points, (int, np.integer)) or \
            isinstance(n_points, bool) or n_points < 2:
        raise PhasorError(f"n_points: an integer of at least 2; "
                          f"got {n_points!r}")
    span = _as_angle(span, name="span")
    if span <= 0.0:
        raise PhasorError(f"span: must be positive; got {span}")
    x = np.linspace(-span, span, int(n_points))
    return float(np.max(np.abs(np.exp(1j * x)
                               - (np.cos(x) + 1j * np.sin(x)))))


def euler_series(theta, terms: int = 30) -> complex:
    """The derivation road: Σ (iθ)^k / k! summed term by term.

    MECHANISM: the exponential's own Taylor series at the
    imaginary argument, accumulated by recurrence (each term
    the last times iθ/k) — no library exponential and no
    library trigonometry anywhere in the sum, so its approach
    to phasor(theta) is evidence from a second engine. Even
    terms build the cosine, odd terms the sine; that split IS
    Euler's derivation, computed.
    """
    value = _as_angle(theta)
    if not isinstance(terms, (int, np.integer)) or \
            isinstance(terms, bool) or terms < 1:
        raise PhasorError(f"terms: a positive integer; got "
                          f"{terms!r}")
    z = 1j * value
    term = 1.0 + 0.0j
    total = term
    for k in range(1, int(terms)):
        term *= z / k
        total += term
    return total


def euler_identity_residual() -> float:
    """|e^{iπ} + 1| — the identity's residual, re-struck.

    MECHANISM: the seat's own phasor(π), not a library call
    made in passing. The house seated this number on
    2026-11-26 (Synergy audit: 1.22e-16); this function exists
    so any later bench re-strikes it against that seat rather
    than re-deriving it silently.
    """
    return abs(phasor(math.pi) + 1.0)


def _as_trace(t, name: str = "t") -> np.ndarray:
    """MECHANISM: a parameter trace is a finite 1-D real array."""
    if np.iscomplexobj(t):
        raise PhasorError(f"{name}: complex traces are refused — "
                          "the helix parameter is real")
    try:
        arr = np.asarray(t, dtype=float)
    except (TypeError, ValueError) as exc:
        raise PhasorError(f"{name}: not a real numeric array "
                          f"({exc})") from exc
    if arr.ndim != 1 or arr.size < 2:
        raise PhasorError(f"{name}: a 1-D trace of at least 2 "
                          "points; got shape "
                          f"{arr.shape}")
    if not np.all(np.isfinite(arr)):
        raise PhasorError(f"{name}: non-finite parameters are "
                          "refused")
    return arr


def helix_points(t) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """The helix r(t) = (cos t, sin t, t), as three arrays.

    MECHANISM: the reel's figure parametrized — the unit phasor
    e^{it} read in the plane, lifted along its own axis at unit
    rate, so one full turn climbs exactly 2π. The radius is
    the phasor's modulus: 1 at every t, by the formula.
    """
    arr = _as_trace(t)
    return np.cos(arr), np.sin(arr), arr.copy()


def project_down_axis(points) -> Tuple[np.ndarray, np.ndarray]:
    """The down-axis projection: drop the axis coordinate.

    MECHANISM: the view straight down the helix's axis — the
    (x, y) of each point, nothing else. On the helix these are
    the phasor's own coordinates, so the projection IS the unit
    circle traversed at unit angular speed; projection_report
    measures that rather than asserting it.
    """
    x, y, _ = points
    return x, y


def project_side(points, component: str) -> np.ndarray:
    """A side projection: one coordinate's trace against the axis.

    MECHANISM: component "x" returns the cosine trace, "y" the
    sine trace — the two school waves, named as the shadows
    they are. Any other component is refused by name.
    """
    x, y, _ = points
    if component == "x":
        return x
    if component == "y":
        return y
    raise PhasorError(f"component: 'x' (the cosine trace) or "
                      f"'y' (the sine trace); got {component!r}")


def projection_report(t) -> dict:
    """The reel's geometry, measured on the trace t.

    Returns a dict of measurements, never assertions:
      radius_deviation_max — the down-axis projection's worst
        departure from radius 1;
      radial_min / radial_max / radial_variance — the helix's
        own distance from its axis (the helix-vs-spiral
        coordinate: a spiral's radius grows, a helix's stands);
      angle_advance — the projected point's total signed angle
        over the trace (np.unwrap of atan2);
      parameter_advance — t's own total advance, printed
        beside angle_advance so the unit angular speed is a
        comparison, not a claim.
    """
    arr = _as_trace(t)
    points = helix_points(arr)
    x, y = project_down_axis(points)
    radius = np.hypot(x, y)
    angle = np.unwrap(np.arctan2(y, x))
    return {
        "radius_deviation_max": float(np.max(np.abs(radius - 1.0))),
        "radial_min": float(np.min(radius)),
        "radial_max": float(np.max(radius)),
        "radial_variance": float(np.var(radius)),
        "angle_advance": float(angle[-1] - angle[0]),
        "parameter_advance": float(arr[-1] - arr[0]),
    }


class BinPhasor(NamedTuple):
    """One Fourier bin read as a phasor: magnitude × e^{i·phase}.

    magnitude — the bin coefficient's modulus, in the raw
        coefficient's own units (fourier.transform's scaling
        law is the caller's to apply; this seat splits, it does
        not rescale).
    phase — the bin's angle in radians, numpy.angle's reading.
    unit — the unit phasor at that phase, re-struck through
        this seat's phasor(), so magnitude × unit rebuilding
        the coefficient is a property of the seat, sworn by
        the battery.
    """

    magnitude: float
    phase: float
    unit: complex


def bin_phasor(record, k) -> BinPhasor:
    """Read bin k of a fourier.transform() record as a phasor.

    MECHANISM: the record's raw coefficient split into its
    modulus and its unit phasor — the named reading of what
    the Fourier seat holds anonymously. A record that is not
    a FourierTransform, a bin outside the record, and a zero
    bin (magnitude without direction) are each refused by
    name.
    """
    if not isinstance(record, fourier.FourierTransform):
        raise PhasorError("record: hand the FourierTransform "
                          "fourier.transform() returned")
    if not isinstance(k, (int, np.integer)) or \
            isinstance(k, bool):
        raise PhasorError(f"k: an integer bin index; got {k!r}")
    coefficients = record.coefficients
    if k < 0 or k >= coefficients.size:
        raise PhasorError(f"k: bin {k} outside the record's "
                          f"{coefficients.size} bins")
    coefficient = complex(coefficients[k])
    magnitude = abs(coefficient)
    if magnitude == 0.0:
        raise PhasorError(f"k: bin {k} is exactly zero — a "
                          "magnitude with no direction has no "
                          "phasor reading")
    phase = math.atan2(coefficient.imag, coefficient.real)
    return BinPhasor(magnitude=magnitude, phase=phase,
                     unit=phasor(phase))

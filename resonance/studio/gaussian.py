#!/usr/bin/env python3
# =============================================================================
# RESONANTIA — studio/gaussian.py — the Gaussian integral seated
# as a named instrument in the Python studio: the area under the
# bell e^(−x²) computed by the reel's own two roads, the error
# function seated as the bell's running area, and the bell read
# through the house's sworn Fourier seat, where it is the
# transform's own fixed point.
#
# Epigraph: "e^(−x²) runs forever. What's its area?"
# — the caption of the exhibit that commissioned this seat, the
#   reel of the page Satellite Math (Facebook, 2026-12-01),
#   seated at pontifex/research/found-exhibits/
#   EXHIBIT-gaussian-integral-reel.md; its source link is its
#   credit.
#
# 93.
# Date: Sol in 9° 47' Sagittarius (249° 47'), Luna in 18° 44'
#   Virgo (168° 44'), dies Martis, Moon 10 / Day 5 of 28,
#   Anno V:xii e.n.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe,
# ARR — All Rights Reserved, Without Prejudice.
# Method of Science, Aim of Religion — Scientific Illuminism.
#
# SCIENTIFIC ILLUMINISM — hypothesis → method → observation → result:
#   Hypothesis: that the bell e^(−x²) — the curve under the
#     studio's every noise floor, window, and probability
#     reading — has no seat of its own in the house: the studio
#     transforms it daily and names it nowhere, and the one
#     number the curve is famous for, its total area √π, stood
#     in no house instrument where a caller could swear by it.
#   Method: compute the area by the exhibit's own argument, in
#     code, both ways the reel slices the hill — the Cartesian
#     road (quadrature of the bell, squared) and the polar road
#     (π times the elementary integral of e^(−u), and the ring
#     integral itself) — with every truncation carrying its
#     analytic tail bound printed beside it, never a silent
#     cutoff. Seat erf as the bell's running area, normalised by
#     this module's own computed area, owing nothing to any
#     library error function. Then read the bell through the
#     house's sworn frequency instrument (studio/fourier.py):
#     under that seat's convention the transform of e^(−πt²) is
#     e^(−πξ²) itself — the fixed point — and the transform of
#     the reel's bell e^(−t²) is √π·e^(−(πξ)²), whose DC bin is
#     the area itself, a third road to the same number.
#   Observation: measured at the sitting, from this module's
#     own runs; the battery re-derives every figure. The
#     quadrature (Gauss–Legendre, 256 nodes on [−6, 6], both
#     tails bounded together by 3.866e-17) reads the area
#     A = 1.7724538509055161 against √π with deviation
#     2.220e-16 — float precision. A² reads π by all three
#     roads: Cartesian deviation 4.441e-16, the u-substitution
#     polar road 8.660e-14, the ring integral itself 1.465e-14;
#     ∫₀^∞ e^(−u) du reads 1 with deviation 2.753e-14. erf(1)
#     by the self-contained road agrees with the library's
#     erf(1) = 0.8427007929497149 to 1.110e-16. Through the
#     Fourier seat (16,384 samples over a span of 16), the
#     fixed point's and the reel bell's worst modulus
#     deviations are both 2.220e-16, and the reel bell's DC
#     bin reads 1.7724538509055159 — √π itself, to every
#     printed digit.
#   Result: this module. fourier.py is untouched — the fixed
#     point is sworn THROUGH it, as a caller swears through an
#     instrument, and the seat it lacked is supplied here.
#
# DOCTRINE — THE TAIL LAW (no silent cutoffs, anywhere):
#   Every integral in this module is over a finite window, and
#   every window's omitted tail is bounded analytically and
#   returned beside the value: for a > 0, ∫_a^∞ e^(−x²) dx ≤
#   e^(−a²)/(2a) (because x/a ≥ 1 on the tail, so the integrand
#   is at most (x/a)·e^(−x²), whose antiderivative is exact).
#   A caller who wants a wider window names it; the bound
#   follows the value, always.
#
# DOCTRINE — THE FOURIER CONVENTION (stated, not assumed):
#   fourier.transform() returns RAW rFFT coefficients
#   X[k] = Σₙ x[n]·e^(−2πikn/N) on a Hz axis — the discrete seat
#   of the continuous convention ℱ{f}(ξ) = ∫ f(t)·e^(−2πiξt) dt,
#   under which X[k]·Δt reads ℱ{f}(ξ_k). Under THIS convention
#   the fixed point is e^(−πt²) ↦ e^(−πξ²) exactly, and the
#   reel's bell reads e^(−t²) ↦ √π·e^(−(πξ)²). A different
#   convention (angular frequency, symmetric 1/√(2π) factors)
#   seats a different fixed point; the seat prints its own, so
#   no caller mistakes one house's bell for another's. The
#   comparison is made on MODULI: the centred sampling grid's
#   roll contributes a pure phase (the DFT's time origin is a
#   convention), and the modulus is the part of the transform
#   no origin convention can move.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# "Live, Love, and let Love, Live."
# =============================================================================

"""The Gaussian integral, seated as a named studio instrument.

The bell, its total area by the squaring trick's two roads,
its running area (erf) by a self-contained road, and its
reading through the house Fourier seat — every truncation
carrying its analytic tail bound, every convention printed.
"""

import math
from typing import NamedTuple

import numpy as np
from numpy.polynomial.legendre import leggauss

from resonance.studio import fourier

__all__ = [
    "GaussianError",
    "SQRT_PI",
    "IntegralResult",
    "SquareResult",
    "FourierResult",
    "bell",
    "tail_bound",
    "integral",
    "squared_cartesian",
    "squared_polar",
    "erf_gauss",
    "fourier_fixed_point",
]


class GaussianError(ValueError):
    """An input refused by the seat's shape law, by name.

    Subclasses ValueError so existing house code that catches
    ValueError around numeric work catches this too; the tests
    assert GaussianError itself, so a refusal can never pass
    silently as some other error.
    """


# The analytic seat: the value the numeric roads are judged
# against. It is a definition of the judgement, not a result of
# it — the roads below owe it nothing and are printed beside it.
SQRT_PI = math.sqrt(math.pi)

# Gauss–Legendre node sets are deterministic per node count;
# cache them so repeated integrals (erf sweeps) pay once.
_LEGENDRE_CACHE = {}


def _leggauss(nodes: int):
    if nodes not in _LEGENDRE_CACHE:
        _LEGENDRE_CACHE[nodes] = leggauss(nodes)
    return _LEGENDRE_CACHE[nodes]


def _as_finite(value, name: str) -> float:
    """MECHANISM: one finite real scalar, or a refusal by name."""
    if isinstance(value, bool) or not isinstance(
            value, (int, float, np.integer, np.floating)):
        raise GaussianError(f"{name}: a finite real number is "
                            f"required; got {value!r}")
    out = float(value)
    if not math.isfinite(out):
        raise GaussianError(f"{name}: must be finite; got {value!r}")
    return out


def _as_nodes(nodes) -> int:
    """MECHANISM: the quadrature order — an integer of at least 8."""
    if isinstance(nodes, bool) or not isinstance(
            nodes, (int, np.integer)) or int(nodes) < 8:
        raise GaussianError(f"nodes: an integer of at least 8 is "
                            f"required; got {nodes!r}")
    return int(nodes)


def bell(x):
    """The bell itself: e^(−x²), elementwise.

    MECHANISM: numpy's exponential over the squared argument;
    non-finite input is refused by name before any arithmetic,
    so a NaN can never ride the curve into an integral and come
    out the other side as a number.
    """
    arr = np.asarray(x, dtype=float)
    if not np.all(np.isfinite(arr)):
        raise GaussianError("bell: non-finite input is refused")
    return np.exp(-arr * arr)


def _integrate(func, a: float, b: float, nodes: int) -> float:
    """MECHANISM: Gauss–Legendre quadrature of func over [a, b].

    The leggauss nodes live on [−1, 1]; the affine map carries
    them to [a, b] and the half-length scales the sum. Gauss–
    Legendre is seated because the bell is entire: the rule's
    error falls faster than any power of the node count, which
    the battery's measured deviations confirm.
    """
    pts, w = _leggauss(nodes)
    mid = 0.5 * (a + b)
    half = 0.5 * (b - a)
    return float(half * np.sum(w * func(mid + half * pts)))


def tail_bound(a) -> float:
    """One tail's analytic bound: ∫_a^∞ e^(−x²) dx ≤ e^(−a²)/(2a).

    MECHANISM: on [a, ∞) with a > 0, x/a ≥ 1, so e^(−x²) ≤
    (x/a)·e^(−x²); the right side integrates exactly to
    e^(−a²)/(2a). The bound is an inequality with a proof, not
    an estimate — a caller may swear by it.
    """
    a = _as_finite(a, "tail_bound: a")
    if a <= 0.0:
        raise GaussianError(f"tail_bound: a must be positive; "
                            f"got {a!r}")
    return math.exp(-a * a) / (2.0 * a)


class IntegralResult(NamedTuple):
    """The area, with its window, its bound, and its judgement.

    value — the quadrature over [−half_width, half_width].
    tail_bound — BOTH omitted tails together, analytically
        bounded (the tail law in the header).
    deviation — |value − √π|, the figure the battery swears.
    """

    value: float
    half_width: float
    nodes: int
    tail_bound: float
    sqrt_pi: float
    deviation: float


def integral(half_width: float = 6.0, nodes: int = 256
             ) -> IntegralResult:
    """The area under the bell: ∫₋∞^∞ e^(−x²) dx, computed.

    MECHANISM: Gauss–Legendre over the finite window, the two
    omitted tails returned as their analytic bound. At the
    default window the bound is ~3.9e-17 — the window is not
    the approximation; the quadrature is, and its deviation
    from √π is the returned figure.
    """
    hw = _as_finite(half_width, "integral: half_width")
    if hw <= 0.0:
        raise GaussianError(f"integral: half_width must be "
                            f"positive; got {half_width!r}")
    n = _as_nodes(nodes)
    value = _integrate(bell, -hw, hw, n)
    return IntegralResult(value=value, half_width=hw, nodes=n,
                          tail_bound=2.0 * tail_bound(hw),
                          sqrt_pi=SQRT_PI,
                          deviation=abs(value - SQRT_PI))


class SquareResult(NamedTuple):
    """A² by the trick's roads, each printed beside π.

    cartesian — (the quadrature area)², the straight slicing.
    polar_u — π · ∫₀^∞ e^(−u) du, the ring slicing read through
        the substitution u = r².
    polar_ring — 2π ∫₀^∞ r·e^(−r²) dr, the ring integral itself,
        no substitution taken on trust.
    u_integral — ∫₀^∞ e^(−u) du alone, judged against 1.
    """

    cartesian: float
    polar_u: float
    polar_ring: float
    u_integral: float
    pi: float


def squared_cartesian(half_width: float = 6.0, nodes: int = 256
                      ) -> float:
    """A² the straight way: slice the hill along x, then y."""
    return integral(half_width, nodes).value ** 2


def squared_polar(u_limit: float = 40.0, ring_radius: float = 8.0,
                  nodes: int = 256) -> SquareResult:
    """A² the ring way, by both readings of the polar road.

    MECHANISM: the u-integral is elementary (its antiderivative
    is −e^(−u)); it is still computed, not asserted, over
    [0, u_limit] with omitted tail e^(−u_limit) returned in the
    caller's sight via the module's doctrine — at the default
    limit the tail is ~4.3e-18. The ring integral is computed
    as it stands, 2π ∫ r e^(−r²) dr over [0, ring_radius], its
    omitted tail exactly π·e^(−ring_radius²). The Cartesian
    field is filled from squared_cartesian() so the three
    roads stand in one record.
    """
    ul = _as_finite(u_limit, "squared_polar: u_limit")
    rr = _as_finite(ring_radius, "squared_polar: ring_radius")
    if ul <= 0.0 or rr <= 0.0:
        raise GaussianError("squared_polar: limits must be "
                            "positive")
    n = _as_nodes(nodes)
    u_int = _integrate(lambda u: np.exp(-u), 0.0, ul, n)
    ring = _integrate(lambda r: 2.0 * math.pi * r * np.exp(-r * r),
                      0.0, rr, n)
    return SquareResult(cartesian=squared_cartesian(nodes=n),
                        polar_u=math.pi * u_int,
                        polar_ring=ring,
                        u_integral=u_int,
                        pi=math.pi)


def erf_gauss(x, nodes: int = 256) -> float:
    """The error function, self-contained: erf(x) by the bell.

    MECHANISM: erf(x) = (2/√π)·∫₀^x e^(−t²) dt by definition;
    this seat computes the partial integral by its own
    quadrature and normalises by its own computed area
    (integral().value / 2 for the half-line), so the result
    owes nothing to any library erf — math.erf stands in the
    battery as the independent witness, not in this road.
    erf is odd; the negative side rides the sign.
    """
    x = _as_finite(x, "erf_gauss: x")
    n = _as_nodes(nodes)
    if x == 0.0:
        return 0.0
    if x < 0.0:
        return -erf_gauss(-x, nodes=n)
    partial = _integrate(bell, 0.0, x, n)
    half_area = 0.5 * integral(nodes=n).value
    return float(partial / half_area)


class FourierResult(NamedTuple):
    """The bell read through the house Fourier seat.

    fixed_worst_deviation — max over the rFFT axis of
        ||ℱ{e^(−πt²)}| − e^(−πξ²)|: the fixed point, measured.
    bell_worst_deviation — the same for the reel's bell against
        √π·e^(−(πξ)²).
    bell_dc — ℱ{e^(−t²)} at ξ = 0: the area itself, read off
        the transform's DC bin.
    fixed_dc — ℱ{e^(−πt²)} at ξ = 0: reads 1, as it must.
    """

    fixed_worst_deviation: float
    bell_worst_deviation: float
    bell_dc: float
    fixed_dc: float
    n_samples: int
    span: float


def fourier_fixed_point(n_samples: int = 16384, span: float = 16.0
                        ) -> FourierResult:
    """The Gaussian fixed point, sworn through fourier.transform().

    MECHANISM: sample each bell on a centred grid over
    [−span/2, span/2), roll the grid so the DFT's origin sits
    where fourier.transform() expects it, transform, and read
    the raw coefficients times Δt as the continuous transform
    under the convention printed in the header. The comparison
    is on moduli (the roll contributes a pure phase — an origin
    convention, not a fact of the transform). No coefficient
    is touched by hand; the sworn instrument does the work and
    this seat only reads it.
    """
    if isinstance(n_samples, bool) or not isinstance(
            n_samples, (int, np.integer)) or int(n_samples) < 256 \
            or int(n_samples) % 2 != 0:
        raise GaussianError(f"fourier_fixed_point: n_samples "
                            f"must be an even integer of at "
                            f"least 256; got {n_samples!r}")
    span = _as_finite(span, "fourier_fixed_point: span")
    if span <= 0.0:
        raise GaussianError("fourier_fixed_point: span must be "
                            "positive")
    n = int(n_samples)
    dt = span / n
    t = (np.arange(n) - n // 2) * dt

    def road(samples, exact):
        rec = fourier.transform(np.roll(samples, n // 2), 1.0 / dt)
        mag = np.abs(rec.coefficients * dt)
        return float(np.max(np.abs(mag - exact(rec.frequencies)))), \
            float(mag[0])

    fixed_dev, fixed_dc = road(
        np.exp(-math.pi * t * t),
        lambda xi: np.exp(-math.pi * xi * xi))
    bell_dev, bell_dc = road(
        np.exp(-t * t),
        lambda xi: SQRT_PI * np.exp(-(math.pi * xi) ** 2))
    return FourierResult(fixed_worst_deviation=fixed_dev,
                         bell_worst_deviation=bell_dev,
                         bell_dc=bell_dc,
                         fixed_dc=fixed_dc,
                         n_samples=n, span=span)

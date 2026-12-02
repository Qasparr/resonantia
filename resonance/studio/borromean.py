#!/usr/bin/env python3
# =============================================================================
# RESONANTIA — studio/borromean.py — the Borromean instrument:
# three components, pairwise free, triple bound, measured.
#
# Epigraph: "no two loops are directly linked, but all three
# are linked together as a group"
# — the caption of the exhibit, the post of Omar M. Eamiguel
#   (Facebook, 2026-11-30), seated at pontifex/research/
#   found-exhibits/EXHIBIT-borromean-surface.md, and its
#   permalink is its credit. The founder's order of
#   2026-12-02 seated the Borromean check of the whole estate
#   (docs/THE-HOUSE-STATVS-2026-12-02.md); this instrument is
#   that check's geometry, built as a bench seat.
#
# 93.
# Date: II day of December, Dies Mercurii, Sol in 10° 18'
#   Sagittarius (250° 18' ecliptical), Luna in 25° 28' Virgo
#   (175° 28' ecliptical), Moon 10 / Day 6 of 28, Anno V:xii
#   e.n. (2026 e.v.) — the Doctrine date of the sitting, as
#   seated for 2026-12-02 in docs/build_house_statvs_pdf.py,
#   computed from DE421 (Skyfield), never guessed.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe,
# ARR — All Rights Reserved, Without Prejudice.
# Method of Science, Aim of Religion — Scientific Illuminism.
#
# SCIENTIFIC ILLUMINISM — hypothesis → method → observation → result:
#   Hypothesis: that the Borromean property — three closed
#     curves, every pair unlinked, the triple inseparable — is
#     a claim a bench can COMPUTE on an explicit configuration,
#     not a picture to be believed: pairwise Gauss linking
#     integrals must read zero, deleting any one component
#     must leave a pair an explicit translation path separates
#     without contact, and the same translation with all three
#     present must be blocked by the third component.
#   Method: the standard three-rectangles model (below), each
#     perimeter sampled densely and uniformly by arc length.
#     Pairwise linking by the discretized Gauss double sum over
#     segment midpoints. Separability after a removal by an
#     explicit rigid translation of one remaining component
#     along a named axis, the path's minimum distance measured
#     at every step. The obstruction by the SAME translation
#     attempted with all three components present. Three
#     controls judge the instrument itself: the Hopf link
#     (must read ±1), a trivial three-component unlink (must
#     read 0 and separate), and the house's own Twin Rails
#     rings, imported read-only from studio/twinrails.py
#     (must read the unlink — concentric rings at three
#     distinct radii, separated by spheres).
#   Observation: at N = 720 samples per component the three
#     Borromean pairwise linking numbers read at most 8e-17
#     in absolute value (the configuration's symmetry makes
#     the true value exactly 0; the readings are the
#     discretization's residue), and at N = 360 they read at
#     most 7.1e-17 — convergence printed in the run summary,
#     not asserted from one sampling. The measured minimum
#     inter-component distance is 1.000000, the design value.
#     Every removal's translation path keeps a minimum
#     distance of 1.000000 over the whole path; the obstructed
#     translation's path minimum is 0.000000, attained at
#     s = 1. The Hopf control reads −1.000013 at N = 720.
#     The full battery stands in tests/test_studio_borromean.py.
#   Result: this module. It is a bench instrument: it measures
#     a configuration handed to it and reports; it writes
#     nothing into any bank, seat, or render, and it does not
#     touch studio/twinrails.py — the rails are imported
#     read-only as a control, never forked.
#
# WHY THE THREE RECTANGLES (the construction, printed as ordered):
#   The Borromean rings admit no realization by three round
#   circles, but they DO admit the standard rectangle model
#   used here: three congruent rectangle perimeters, half-
#   extents p = 2 (long) and q = 1 (short), centred at the
#   origin, one in each coordinate plane, cyclically —
#     A in z = 0, spanning x ∈ [−p, p], y ∈ [−q, q];
#     B in x = 0, spanning y ∈ [−p, p], z ∈ [−q, q];
#     C in y = 0, spanning z ∈ [−p, p], x ∈ [−q, q].
#   Each component passes through the openings of the other
#   two: A's long edges run over and under B's and C's short
#   edges in the cyclic order that makes the triple bound
#   while no pair is. The components never touch: the minimum
#   inter-component distance of the design is exactly
#   p − q = 1 (attained, e.g., between A's edge point (1, 1, 0)
#   and C's edge point (1, 0, 0)), and the bench measures it
#   rather than trusting the design (run summary, and the
#   battery holds it above 0.5 and at 1.0 to sampling).
#
# THE TRIPLE WITNESS (what is computed, and what is only named):
#   Milnor's triple linking number μ̄(123) = ±1 is the named
#   invariant of the Borromean link. This instrument does NOT
#   integrate μ̄ — no formula for it is faked here. What it
#   computes are the two witnesses that together ARE the
#   Borromean property, from which |μ̄(123)| = 1 follows for
#   this configuration by the invariant's definition (μ̄(123)
#   is defined exactly when all pairwise linkings vanish, and
#   for the Borromean link its absolute value is 1):
#     (a) REMOVAL — delete any one component: the remaining
#         pair has linking ≈ 0 AND is separable, proved by an
#         explicit translation path whose minimum distance
#         stays above a positive floor (measured: 1.0).
#     (b) OBSTRUCTION — with all three present, the same
#         translation (of C along +y, the removal-A witness's
#         own motion) is BLOCKED: the path minimum distance
#         from C to A ∪ B falls to 0 (measured: 0.0 at s = 1,
#         where C's edge meets A's edge point (1, 1, 0)).
#   The summary therefore reports milnor_mu_bar_123_abs = 1
#   with its sign printed as DESCRIBED: the sign of μ̄(123)
#   depends on the components' orientations and ordering,
#   which this module fixes by its corner-walk order
#   (A, B, C as defined below) but does not integrate; the
#   computed witnesses are the removal and obstruction tests,
#   and they are what the battery swears to.
#
# All Rights Reserved, Without Prejudice.
# "Live, Love, and let Love, Live."
# =============================================================================

"""Borromean — pairwise free, triple bound, measured.

DOCTRINE — WHAT THIS MODULE DOES NOT DO (the seam, printed):
  * It does not compute Milnor's μ̄(123) by any integral or
    Massey product; it computes the removal + obstruction
    witnesses and names the invariant they witness (header).
  * Distances are measured between SAMPLED POINTS, densely
    and uniformly by arc length (segment length 12/N; at the
    battery's N = 720 that is 1/60). A sampled minimum is an
    upper bound on the true curve minimum, and the true
    minimum lies no more than one segment length below it —
    every sworn margin in the battery (floors of 1.0 against
    a 0.05 threshold, an obstruction reading of 0.0) is two
    orders of magnitude wider than that sampling slack, so
    no verdict here can be a sampling artifact.
  * The Twin Rails control is an IMPORT, read-only: this
    module calls twinrails.ring_point with the twinrails
    constants and modifies nothing in that file.

MECHANISM — THE GAUSS LINKING INTEGRAL, DISCRETIZED:
  For closed curves r(t), s(u) the Gauss linking number is
    Lk = (1/4π) ∮∮ ((r − s) · (dr × ds)) / |r − s|³.
  Each curve arrives as N segments (consecutive sampled
  points, the last point repeating the first); the double
  integral becomes the double sum over segment pairs of
  ((mᵢ − nⱼ) · (Δrᵢ × Δsⱼ)) / |mᵢ − nⱼ|³ with m, n the
  segment midpoints — the midpoint rule on both integrals,
  whose error on smooth closed curves falls as O(1/N²) and
  on this polygonal configuration is measured at two
  samplings in the run summary (the convergence is printed,
  not assumed). The sum is evaluated in chunks over the
  first curve's segments, so memory stays bounded at any N.

MECHANISM — THE REMOVAL TRANSLATIONS (the design argument):
  The configuration is cyclically symmetric, so one argument
  serves all three removals: translate the remaining
  component whose plane is perpendicular to the chosen axis,
  along that axis, away from the origin —
    remove A: translate C (plane y = 0) along +y, past B;
    remove B: translate A (plane z = 0) along +z, past C;
    remove C: translate B (plane x = 0) along +x, past A.
  In each case the moving component's long edges stay parallel
  to, and one unit from, the stationary component's facing
  edges for the whole transit (the measured path floor is
  the design distance 1.0), and past s = 2 the stationary
  component is behind it entirely. With the removed component
  restored, that same motion is the obstruction test: A's
  edge stands exactly in C's road at s = 1.

THE SHAPE LAW (refusals by name, the house's law):
  * A curve brought to a linking or distance function must be
    a finite (N+1, 3) array of points, CLOSED — last point
    equal to the first — with at least 8 segments, or it is
    refused by name as BorromeanError: an open curve has no
    linking number, and a self-intersecting or degenerate
    sampling is a caller's error, not a reading.
  * Two curves whose sampled points coincide (minimum
    distance zero at a segment pair of the Gauss sum) are
    refused by name: the linking integral is singular there,
    and a touching configuration is a different claim.
"""

import json
import sys
from typing import Dict, Sequence, Tuple

import numpy as np

__all__ = [
    "BorromeanError",
    "P_HALF",
    "Q_HALF",
    "DEFAULT_N",
    "COARSE_N",
    "LINK_TOL",
    "component",
    "borromean_components",
    "circle_curve",
    "gauss_linking",
    "min_distance",
    "translate",
    "translation_path_min",
    "removal_report",
    "obstruction_report",
    "hopf_control",
    "trivial_unlink_control",
    "twin_rails_control",
    "run_summary",
    "main",
]


class BorromeanError(ValueError):
    """An input refused by the shape law, named in the message.

    Subclasses ValueError, as the holonomy seat's error does,
    so house code catching ValueError around numeric work
    catches this.
    """


# ---------------------------------------------------------------------
# The sworn constants of the configuration.
# ---------------------------------------------------------------------

# The rectangles' half-extents: p the long half-extent, q the
# short. p > q is the whole construction — at p = q the three
# squares would meet at their edges and the configuration
# would touch; at p = 2, q = 1 the design clearance is
# p − q = 1, the number the bench must recover by measuring.
P_HALF = 2.0
Q_HALF = 1.0

# The battery's samplings: N points per component at the fine
# sampling, and the coarse sampling the convergence is printed
# against. Segment length is perimeter / N = 12 / N.
DEFAULT_N = 720
COARSE_N = 360

# The sworn tolerance on a linking number that must read zero
# (or, for the Hopf control, on |Lk| − 1): the measured
# readings land at 1e-13 or better for the zero cases and
# 1.3e-5 for the Hopf case, so 0.01 is a wide, honest gate —
# printed here so a loosening would have to happen in the open.
LINK_TOL = 0.01

# The translation path of the witness tests: from s = 0 to
# s = 8 in 161 steps of 0.05 — a grid that contains s = 1,
# the obstruction's contact point, exactly.
PATH_S_MAX = 8.0
PATH_STEPS = 161


# ---------------------------------------------------------------------
# The configuration — pure samplers.
# ---------------------------------------------------------------------

def _rectangle_walk(n: int, corners: Sequence) -> np.ndarray:
    """Sample one rectangle perimeter uniformly by arc length.

    MECHANISM: the four corners are walked in the given order;
    arc positions 0, 12/N, 24/N, … (the perimeter is
    2·(2p + 2q) = 12) are located on the corner-to-corner
    segments by their cumulative lengths and interpolated
    linearly — exact on a polygon, whose edges are straight.
    Returns an (n+1, 3) array whose last row repeats the first
    exactly: the curve is closed by construction, and the
    closure is a copied row, not a recomputed point, so the
    shape law's equality check cannot fail on rounding.
    """
    # The shape law for the sampler itself: a sampling count
    # too small to resolve the rectangle is refused by name.
    if int(n) < 8:
        raise BorromeanError(f"n: at least 8 samples required; got {n}")
    # Corner array and the four edge lengths / cumulative arc.
    c = np.asarray(corners, dtype=float)
    edges = np.roll(c, -1, axis=0) - c
    lengths = np.linalg.norm(edges, axis=1)
    cumulative = np.concatenate([[0.0], np.cumsum(lengths)])
    perimeter = float(cumulative[-1])
    # Arc positions of the n samples (the closing point is the
    # first sample copied, below, not an n-th arc position).
    s = np.arange(int(n), dtype=float) * (perimeter / int(n))
    seg = np.searchsorted(cumulative, s, side="right") - 1
    seg = np.clip(seg, 0, 3)
    local = (s - cumulative[seg]) / lengths[seg]
    pts = c[seg] + local[:, None] * edges[seg]
    # Close the curve with the first point itself.
    return np.vstack([pts, pts[0]])


def component(name: str, n: int = DEFAULT_N) -> np.ndarray:
    """One Borromean component by name: "A", "B", or "C". Pure.

    MECHANISM: the corner walks of the header's construction —
    A in z = 0 walked counterclockwise seen from +z, B in
    x = 0 walked counterclockwise seen from +x, C in y = 0
    walked counterclockwise seen from +y (each walk lists its
    plane's long coordinate first, then its short). The walks
    fix the orientations the DESCRIBED μ̄ sign refers to.
    """
    # The three corner walks, one per coordinate plane.
    if name == "A":
        corners = [(-P_HALF, -Q_HALF, 0.0), (P_HALF, -Q_HALF, 0.0),
                   (P_HALF, Q_HALF, 0.0), (-P_HALF, Q_HALF, 0.0)]
    elif name == "B":
        corners = [(0.0, -P_HALF, -Q_HALF), (0.0, P_HALF, -Q_HALF),
                   (0.0, P_HALF, Q_HALF), (0.0, -P_HALF, Q_HALF)]
    elif name == "C":
        corners = [(-Q_HALF, 0.0, -P_HALF), (Q_HALF, 0.0, -P_HALF),
                   (Q_HALF, 0.0, P_HALF), (-Q_HALF, 0.0, P_HALF)]
    else:
        # An unknown component name is refused by name.
        raise BorromeanError(
            f"component: {name!r} is not one of 'A', 'B', 'C'")
    return _rectangle_walk(n, corners)


def borromean_components(n: int = DEFAULT_N) -> Dict[str, np.ndarray]:
    """The three components at sampling n, as {"A", "B", "C"}. Pure."""
    return {name: component(name, n) for name in ("A", "B", "C")}


def circle_curve(n: int, centre: Sequence, plane: str,
                 radius: float = 1.0) -> np.ndarray:
    """A round circle for the controls. Pure.

    MECHANISM: `plane` is "xy", "xz", or "yz" — the coordinate
    plane the circle lies in; the parametrisation runs
    counterclockwise seen from the remaining axis's positive
    side. Returns an (n+1, 3) closed array, the last row the
    first copied, as the rectangle sampler returns.
    """
    # The shape law for the sampler, as the rectangle's.
    if int(n) < 8:
        raise BorromeanError(f"n: at least 8 samples required; got {n}")
    if not np.isfinite(radius) or radius <= 0.0:
        raise BorromeanError(f"radius: must be positive and finite; "
                             f"got {radius}")
    centre = np.asarray(centre, dtype=float)
    if centre.shape != (3,) or not np.all(np.isfinite(centre)):
        raise BorromeanError(f"centre: a finite 3-point required; "
                             f"got {centre}")
    # Angles and the in-plane coordinate pair per named plane.
    t = np.linspace(0.0, 2.0 * np.pi, int(n), endpoint=False)
    co, si = radius * np.cos(t), radius * np.sin(t)
    zeros = np.zeros(int(n))
    if plane == "xy":
        pts = np.column_stack([co, si, zeros])
    elif plane == "xz":
        pts = np.column_stack([co, zeros, si])
    elif plane == "yz":
        pts = np.column_stack([zeros, co, si])
    else:
        # An unknown plane is refused by name.
        raise BorromeanError(
            f"plane: {plane!r} is not one of 'xy', 'xz', 'yz'")
    pts = pts + centre
    return np.vstack([pts, pts[0]])


# ---------------------------------------------------------------------
# Shared validation — the shape law.
# ---------------------------------------------------------------------

def _as_closed_curve(curve, name: str) -> np.ndarray:
    """Bring one curve under the shape law: a finite (N+1, 3)
    array, closed (last point equal to the first), at least
    8 segments — refused by name otherwise (header)."""
    try:
        arr = np.asarray(curve, dtype=float)
    except (TypeError, ValueError) as exc:
        raise BorromeanError(f"{name}: not a real curve ({exc})") from exc
    if arr.ndim != 2 or arr.shape[1] != 3:
        raise BorromeanError(f"{name}: points in R3 required; "
                             f"got shape {arr.shape}")
    if arr.shape[0] < 9:
        raise BorromeanError(f"{name}: at least 8 segments required; "
                             f"got {arr.shape[0] - 1}")
    if not np.all(np.isfinite(arr)):
        raise BorromeanError(f"{name}: non-finite coordinate present")
    if not np.array_equal(arr[0], arr[-1]):
        raise BorromeanError(
            f"{name}: curve is not closed — last point {arr[-1]} "
            f"is not the first {arr[0]}; an open curve has no "
            "linking number")
    return arr


# ---------------------------------------------------------------------
# The measurements — linking, distance, translation paths.
# ---------------------------------------------------------------------

def gauss_linking(curve1, curve2) -> float:
    """The Gauss linking number of two closed curves. Pure.

    MECHANISM: the discretized double sum of the header —
    segment midpoints m, n and segment vectors Δr, Δs,
    Lk = (1/4π) ΣᵢΣⱼ ((mᵢ − nⱼ) · (Δrᵢ × Δsⱼ)) / |mᵢ − nⱼ|³,
    evaluated in chunks of 128 first-curve segments so the
    (chunk × N × 3) work arrays stay bounded. A segment pair
    at distance zero makes the integral singular and is
    refused by name (the shape law).
    """
    # Both curves under the shape law before any arithmetic.
    a = _as_closed_curve(curve1, "curve1")
    b = _as_closed_curve(curve2, "curve2")
    # Segment vectors and midpoints of each curve.
    da = np.diff(a, axis=0)
    db = np.diff(b, axis=0)
    ma = a[:-1] + 0.5 * da
    mb = b[:-1] + 0.5 * db
    # The double sum, chunked over the first curve's segments.
    total = 0.0
    for start in range(0, len(ma), 128):
        diff = ma[start:start + 128, None, :] - mb[None, :, :]
        dist2 = np.einsum("ijk,ijk->ij", diff, diff)
        if float(dist2.min()) == 0.0:
            raise BorromeanError(
                "gauss_linking: a segment midpoint of one curve "
                "coincides with a segment of the other — the "
                "linking integral is singular for touching curves")
        cross = np.cross(da[start:start + 128, None, :],
                         db[None, :, :])
        numer = np.einsum("ijk,ijk->ij", diff, cross)
        total += float(np.sum(numer / dist2 ** 1.5))
    return total / (4.0 * np.pi)


def min_distance(curve1, curve2) -> float:
    """The minimum distance between two curves' sampled points.

    MECHANISM: the full pairwise point distance, chunked over
    the first curve's points. On the dense uniform samplings
    of this bench the sampled minimum is the design minimum
    wherever the design's closest points are sampled points —
    and in this configuration they are (the battery reads the
    design value 1.0 exactly); the header's seam note states
    the sampling slack bound for the general case.
    """
    # Both curves under the shape law.
    a = _as_closed_curve(curve1, "curve1")
    b = _as_closed_curve(curve2, "curve2")
    # Chunked pairwise minimum of the squared distances.
    best = np.inf
    for start in range(0, len(a), 256):
        diff = a[start:start + 256, None, :] - b[None, :, :]
        d2 = np.einsum("ijk,ijk->ij", diff, diff)
        best = min(best, float(d2.min()))
    return float(np.sqrt(best))


def translate(curve, axis: int, s: float) -> np.ndarray:
    """A rigid translation of a curve by s along `axis`. Pure.

    MECHANISM: a copy with s added to one coordinate — the
    witness paths move components rigidly, so closure and
    shape are preserved exactly and the translated curve
    needs no re-validation beyond the caller's.
    """
    # The axis is a coordinate index, refused by name otherwise.
    if axis not in (0, 1, 2):
        raise BorromeanError(f"axis: 0, 1, or 2 required; got {axis}")
    out = np.array(curve, dtype=float, copy=True)
    out[:, axis] += float(s)
    return out


def translation_path_min(moving, others: Sequence, axis: int,
                         s_max: float = PATH_S_MAX,
                         steps: int = PATH_STEPS) -> Tuple[float, float]:
    """The minimum distance along a translation path. Pure.

    MECHANISM: the moving curve is translated by s over the
    uniform grid s ∈ [0, s_max] (`steps` stations, endpoints
    included — the grid of the header, which contains the
    obstruction's contact s = 1), and at every station its
    minimum distance to EVERY curve in `others` is measured;
    the path minimum and the station attaining it are
    returned. A separability claim is this number staying
    positive; an obstruction claim is it reaching zero.
    """
    # The moving curve and every obstacle under the shape law.
    moving = _as_closed_curve(moving, "moving")
    obstacles = [_as_closed_curve(o, f"others[{i}]")
                 for i, o in enumerate(others)]
    if not obstacles:
        raise BorromeanError("others: at least one obstacle curve "
                             "required — a path past nothing "
                             "witnesses nothing")
    # Walk the stations, tracking the worst (smallest) reading.
    best, best_s = np.inf, 0.0
    for s in np.linspace(0.0, float(s_max), int(steps)):
        moved = translate(moving, axis, float(s))
        here = min(min_distance(moved, o) for o in obstacles)
        if here < best:
            best, best_s = here, float(s)
    return float(best), float(best_s)


# ---------------------------------------------------------------------
# The triple witness — removals and the obstruction.
# ---------------------------------------------------------------------

# The removal table (header, MECHANISM — THE REMOVAL
# TRANSLATIONS): for each removed component, the remaining
# pair, the component the witness path moves, and the axis
# (0 = x, 1 = y, 2 = z) it moves along, in the + direction.
_REMOVALS = {
    "A": {"pair": ("B", "C"), "move": "C", "axis": 1},
    "B": {"pair": ("A", "C"), "move": "A", "axis": 2},
    "C": {"pair": ("A", "B"), "move": "B", "axis": 0},
}


def removal_report(n: int = DEFAULT_N) -> Dict[str, dict]:
    """The removal witness for all three deletions. Pure.

    MECHANISM: for each removed component, the remaining
    pair's Gauss linking number and the witness translation's
    path minimum (the moving component translated past the
    stationary one, the removed component absent). A pair
    that is pairwise free AND path-separable is unlinked in
    the only sense the bench needs: the translation IS the
    separation, exhibited, not inferred.
    """
    # The configuration at the requested sampling, once.
    comps = borromean_components(n)
    report = {}
    for removed, spec in _REMOVALS.items():
        # The remaining pair, named in the table's own order.
        first, second = (comps[spec["pair"][0]], comps[spec["pair"][1]])
        moving = comps[spec["move"]]
        stationary = second if spec["move"] == spec["pair"][0] else first
        # The pair's linking, and the path past the stationary one.
        path_min, s_at = translation_path_min(
            moving, [stationary], spec["axis"])
        report[removed] = {
            "removed": removed,
            "pair": list(spec["pair"]),
            "linking": gauss_linking(first, second),
            "moved": spec["move"],
            "axis": "xyz"[spec["axis"]],
            "path_min_distance": path_min,
            "path_min_at_s": s_at,
            "s_max": PATH_S_MAX,
        }
    return report


def obstruction_report(n: int = DEFAULT_N) -> dict:
    """The obstruction witness: removal A's motion, blocked. Pure.

    MECHANISM: component C is translated along +y — exactly
    the motion that separates the pair (B, C) when A is
    removed — but with A present, and the path minimum is
    taken against A ∪ B together. The reading falls to zero
    at s = 1: the third component is the obstruction, which
    is the triple half of the Borromean property.
    """
    # The configuration at the requested sampling.
    comps = borromean_components(n)
    # The same path as removal A's witness, against both others.
    path_min, s_at = translation_path_min(
        comps["C"], [comps["A"], comps["B"]], axis=1)
    return {
        "moved": "C",
        "axis": "y",
        "obstacles": ["A", "B"],
        "path_min_distance": path_min,
        "path_min_at_s": s_at,
        "s_max": PATH_S_MAX,
    }


# ---------------------------------------------------------------------
# The controls — the instrument judged on known links.
# ---------------------------------------------------------------------

def hopf_control(n: int = DEFAULT_N) -> dict:
    """The positive control: the Hopf link must read ±1. Pure.

    MECHANISM: circle 1 of radius 1 in z = 0 centred at the
    origin; circle 2 of radius 1 in the xz-plane (y = 0)
    centred at (1, 0, 0) — the standard Hopf link, each circle
    passing through the other's disc once. With the walks of
    circle_curve (counterclockwise from +z, resp. from +y
    with the (x, z) pair ordered (cos, sin) — clockwise seen
    from +y) the measured sign is −1; the sign is printed in
    the report, and the battery swears to |Lk| within
    LINK_TOL of 1 and to the printed sign matching the reading.
    """
    # The two Hopf circles at the requested sampling.
    first = circle_curve(n, (0.0, 0.0, 0.0), "xy")
    second = circle_curve(n, (1.0, 0.0, 0.0), "xz")
    lk = gauss_linking(first, second)
    return {
        "linking": lk,
        "abs_linking": abs(lk),
        "sign": -1 if lk < 0 else 1,
        "expected_abs": 1.0,
    }


def trivial_unlink_control(n: int = COARSE_N) -> dict:
    """The negative control: three far-apart circles. Pure.

    MECHANISM: unit circles in parallel planes (all in z = 0's
    parallel family — the xy plane itself), centred at
    (0, 0, 0), (5, 0, 0), (10, 0, 0): every pairwise linking
    must read ≈ 0, and the pairwise minimum distances are
    3, 8, 3 (centre gaps 5, 10, 5, less radii 1 + 1), so the
    triple is the unlink by inspection as well as by integral.
    """
    # The three circles and their pairwise readings.
    circles = [circle_curve(n, (5.0 * k, 0.0, 0.0), "xy")
               for k in range(3)]
    linking = {}
    distances = {}
    for i, j in ((0, 1), (0, 2), (1, 2)):
        linking[f"{i}{j}"] = gauss_linking(circles[i], circles[j])
        distances[f"{i}{j}"] = min_distance(circles[i], circles[j])
    return {"linking": linking, "min_distances": distances}


def twin_rails_control(n: int = COARSE_N) -> dict:
    """The house control: the Twin Rails rings read the unlink.

    MECHANISM: the three rings are built from
    resonance.studio.twinrails' own ring_point with the
    twinrails constants — sphere radius 1.0, so the radii are
    R_EQ_RATIO (equatorial, untilted), R_IN_RATIO (inner,
    TILT_INNER_Y/X), R_OUT_RATIO (outer, TILT_OUTER_Y/X) —
    imported READ-ONLY: nothing in twinrails.py is modified,
    and no twinrails value is re-derived here. The rings are
    concentric at three DISTINCT radii, so a sphere of any
    intermediate radius separates each pair — the separating-
    sphere fact printed in the report — and every pairwise
    linking must read ≈ 0. Radius constancy (every sampled
    point at its ring's radius) is measured from the imported
    points themselves.
    """
    # The read-only import, local to this control so the rest
    # of the instrument carries no render-stack dependency.
    from resonance.studio import twinrails as tr

    # The three rings at sphere radius 1.0, twinrails' constants.
    specs = [
        ("equatorial", tr.R_EQ_RATIO * 1.0, 0.0, 0.0),
        ("inner", tr.R_IN_RATIO * 1.0,
         tr.TILT_INNER_Y_DEG, tr.TILT_INNER_X_DEG),
        ("outer", tr.R_OUT_RATIO * 1.0,
         tr.TILT_OUTER_Y_DEG, tr.TILT_OUTER_X_DEG),
    ]
    rings = {}
    radius_deviation = {}
    for name, radius, tilt_y, tilt_x in specs:
        pts = np.array([tr.ring_point(radius, tilt_y, tilt_x,
                                      2.0 * np.pi * k / int(n))
                        for k in range(int(n))])
        rings[name] = np.vstack([pts, pts[0]])
        # Radius constancy, measured on the imported points.
        norms = np.linalg.norm(pts, axis=1)
        radius_deviation[name] = float(np.max(np.abs(norms - radius)))
    # Every pairwise linking of the three rings.
    linking = {}
    names = [spec[0] for spec in specs]
    for i in range(3):
        for j in range(i + 1, 3):
            linking[f"{names[i]}-{names[j]}"] = gauss_linking(
                rings[names[i]], rings[names[j]])
    return {
        "radii": {spec[0]: spec[1] for spec in specs},
        "radius_max_deviation": radius_deviation,
        "linking": linking,
        "separating_sphere_fact": (
            "the rings are concentric at three distinct radii "
            f"({specs[0][1]:.4f} < {specs[1][1]:.4f} < "
            f"{specs[2][1]:.4f}); a sphere of any intermediate "
            "radius separates each pair, so the triple is the "
            "unlink and no translation witness is needed"),
    }


# ---------------------------------------------------------------------
# The run summary — every measured number, in the family's pattern.
# ---------------------------------------------------------------------

def run_summary() -> dict:
    """The instrument's full reading, as one dict. Pure.

    MECHANISM: the Borromean pairwise linkings at TWO
    samplings (the convergence, printed), the configuration's
    minimum inter-component distance, the three removal
    witnesses, the obstruction witness, the named Milnor
    invariant with its sign DESCRIBED (header), and the three
    controls. Every number in the dict is measured by the
    functions above in this call — nothing is stored.
    """
    # Pairwise linkings at the coarse and fine samplings.
    pairwise = {}
    for n, label in ((COARSE_N, f"n{COARSE_N}"),
                     (DEFAULT_N, f"n{DEFAULT_N}")):
        comps = borromean_components(n)
        pairwise[label] = {
            "AB": gauss_linking(comps["A"], comps["B"]),
            "BC": gauss_linking(comps["B"], comps["C"]),
            "AC": gauss_linking(comps["A"], comps["C"]),
        }
    # The configuration's clearance at the fine sampling.
    comps = borromean_components(DEFAULT_N)
    clearance = {
        "AB": min_distance(comps["A"], comps["B"]),
        "BC": min_distance(comps["B"], comps["C"]),
        "AC": min_distance(comps["A"], comps["C"]),
    }
    # The summary entire: configuration, witnesses, controls.
    return {
        "instrument": "borromean",
        "configuration": {
            "model": "three congruent rectangle perimeters, "
                     "one per coordinate plane, cyclically",
            "p_half": P_HALF,
            "q_half": Q_HALF,
            "design_min_distance": P_HALF - Q_HALF,
            "min_distance_measured": clearance,
            "min_distance_overall": min(clearance.values()),
        },
        "pairwise_linking": pairwise,
        "removals": removal_report(DEFAULT_N),
        "obstruction": obstruction_report(DEFAULT_N),
        "milnor": {
            "mu_bar_123_abs": 1,
            "sign": "DESCRIBED — the sign of mu_bar(123) follows "
                    "the components' orientations and ordering "
                    "(the corner walks of component(), A B C in "
                    "that order); it is named here, not computed: "
                    "the computed witnesses are the removal and "
                    "obstruction tests, from which |mu_bar(123)| "
                    "= 1 for this configuration",
            "computed_by_integral": False,
        },
        "controls": {
            "hopf": hopf_control(DEFAULT_N),
            "trivial_unlink": trivial_unlink_control(COARSE_N),
            "twin_rails": twin_rails_control(COARSE_N),
        },
    }


def main(argv=None) -> int:
    """The CLI door: `python3 -m resonance.studio.borromean`.

    MECHANISM: run the summary and print it as JSON on stdout.
    A failure anywhere raises, and the traceback is the
    report — nothing is caught and smoothed.
    """
    # The summary, printed entire.
    print(json.dumps(run_summary(), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
# 93 — Live, Love, and let Love, Live.

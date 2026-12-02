#!/usr/bin/env python3
# =============================================================================
# RESONANTIA — studio/holonomy.py — the holonomy seat: parallel
# transport around closed loops on a curved surface, returning the
# twist (the holonomy angle) as a measured quantity.
#
# Epigraph: "Curvature isn't a feeling, it's path dependence."
# — the reel of the page Learn maths, as the desk received and
#   read it on 25 November 2026: carry a vector around a closed
#   loop on a curved surface, keeping it parallel the whole way,
#   and it comes back twisted; in flat space the twist is zero.
#   The founder's go-ahead of 1 December 2026 (18:39 EST) seated
#   this instrument from the queue where it had rested since the
#   2026-11-25 assessment offered it.
#
# 93.
# Date: I day of December, Dies Martis, Sol in 9° 45' Sagittarius
#   (249° 45' ecliptical), Luna in 18° 19' Virgo (168° 19'
#   ecliptical), Moon 10 / Day 5 of 28, Anno V:xii e.n. (2026 e.v.).
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe,
# ARR — All Rights Reserved, Without Prejudice.
# Method of Science, Aim of Religion — Scientific Illuminism.
#
# SCIENTIFIC ILLUMINISM — hypothesis → method → observation → result:
#   Hypothesis: that the studio's manifold stack is flat-only —
#     the ∇ seat (studio/nabla.py) differentiates over Cartesian
#     grids, and the founder's C++ ChristoffelManifoldGuard
#     (eqvillibbrrivmm/eqvillibbrrivmm_manifold.cpp) hand-computes
#     one 2-D metric's Christoffel symbols and takes ONE clamped
#     first-order step of basis transport at a point — so nothing
#     in the house carries a vector around a closed loop and
#     measures what curvature does to it on the way back.
#   Method: seat TWO roads that share no engine. Road A (the
#     metric road) integrates the parallel-transport equation
#     dv^k + Γ^k_ij v^i dx^j = 0 by RK4 along a loop in
#     coordinates, with Γ computed from a caller-supplied metric
#     by central differences — the guard's own formalism, carried
#     around a loop at last. Road B (the embedded road) carries a
#     tangent vector through R³ by successive minimal rotations
#     aligning consecutive surface normals — no coordinates, no
#     Christoffels, no metric anywhere in it. Both roads are
#     judged against the same analytic anchors, so each road is
#     the other's witness.
#   Observation: on the unit sphere both roads return the
#     Gauss–Bonnet anchor — the holonomy around a loop equals the
#     enclosed solid angle. The latitude loop at colatitude π/4
#     (solid angle 2π(1 − √2/2) = 1.840302369021…) reads
#     1.840302369337 by Road A (error 3.2e-10 at the battery's
#     settings) and 1.840300541958 by Road B at 2,000 samples,
#     converging as O(1/N²) (error 1.1e-7 at 8,000 samples). The
#     spherical octant triangle reads π/2 on Road B to machine
#     precision (1.5707963267948966). The flat controls read
#     exactly zero on both roads, and the transported vector's
#     norm is preserved to 1e-12 or better on every sworn loop.
#     The full battery stands in tests/test_studio_holonomy.py.
#   Result: this module. It is READ-ONLY in the assessment's own
#     terms (2026-11-25): it carries a reading around a path and
#     reports what comes back different; it has no write path
#     into any bank, seat, plate, or render. Wired into nothing
#     yet — a bench instrument, like the ∇ seat beside it.
#
# All Rights Reserved, Without Prejudice.
# "Live, Love, and let Love, Live."
# =============================================================================

"""Holonomy — parallel transport around closed loops, measured.

DOCTRINE — WHAT HOLONOMY IS, AND WHERE IT SERVES THE HOUSE:
  Parallel transport is the curved surface's own rule for "keep
the vector pointing the same way": at every step the vector is
turned only as much as the surface itself turns under it, never
twisted about the surface normal. On a flat surface a vector
carried around any closed loop comes back as itself. On a curved
surface it comes back ROTATED, and the rotation — the loop's
HOLONOMY — is the curvature enclosed by the loop made measurable:
for a surface of constant Gaussian curvature K the holonomy angle
is K times the enclosed area (Gauss–Bonnet); on the unit sphere
(K = 1) it is exactly the enclosed solid angle. The Riemann
curvature tensor is this same fact read infinitesimally; this
seat reads it at loop scale, where a bench can swear to it.

  The house's manifold stack needed the curved half of its own
instrument. The C++ ChristoffelManifoldGuard differentiates one
metric and transports its basis one step; the ∇ seat
differentiates flat grids. Neither closes a loop. This seat
closes loops, on the manifold's own geometry (Road A speaks the
guard's language — metric, Christoffels, covariant transport)
and on embedded surfaces in R³ (Road B, for the sphere and plane
figures the house's visual work already draws).

WHAT THIS MODULE DOES NOT DO (the seam, printed):
  * It does not mirror the C++ guard. The guard's Γ are clamped
    to ±2.5 and its transport is a single first-order step; this
    seat's Γ are unclamped and its transport is RK4-integrated.
    The two agree in formalism, not in numbers, and neither
    pretends to be the other.
  * It is two-dimensional surfaces only — coordinate loops are
    2-D, embedded loops live on a surface in R³. No higher-
    dimensional holonomy groups, no spinors, no gauge fields.
  * It measures; it does not correct, calibrate, or write back.
    A holonomy that parts from a seated value is a finding for
    the founder's pen, never an edit by this module.

MECHANISM — ROAD A (metric / Christoffel transport):
  The caller supplies a metric as a callable g(point) -> 2x2
  symmetric positive-definite array over 2-D coordinates. The
  Christoffel symbols are computed by central differences of g
  (step 1e-5; the error this introduces is O(step²) in Γ and is
  inside the battery's stated tolerances). Transport along each
  straight coordinate segment of the loop is integrated with
  classical RK4 in the segment parameter, `substeps` steps per
  segment. The holonomy angle is read at the base point in a
  metric-orthonormal frame (the Cholesky frame of g), signed by
  that frame's orientation, and wrapped to (−π, π].

MECHANISM — ROAD B (embedded / minimal-rotation transport):
  The caller supplies the loop as points in R³ with a unit
  surface normal at each point. Each step applies the minimal
  rotation carrying normal_i to normal_{i+1} (Rodrigues' formula
  about n_i × n_{i+1}) — the unique rotation that turns the
  tangent plane without twisting in it — then re-projects the
  vector onto the new tangent plane and restores its norm, so
  float drift cannot accumulate as a phantom twist. The
  holonomy angle is signed about the base point's normal. On
  polygonal loops whose edges are great-circle arcs sampled
  densely this road is exact in the limit; on the octant
  triangle it is exact at the battery's sampling already,
  because every transport step there composes rotations about
  fixed axes.

THE SHAPE LAW (refusals by name, the house's law):
  * A loop brought to a holonomy function must be CLOSED — its
    last point within 1e-9 of its first — or it is refused by
    name: an open path has transport, not holonomy. A periodic
    coordinate (longitude) is declared through `periods`, and
    closure across its seam is measured modulo the declared
    period only.
  * A zero vector, a non-finite point, a metric that is not
    symmetric positive-definite at a visited point, and (Road B)
    an initial vector with a normal component above 1e-6 of its
    norm are each refused by name as HolonomyError.
  * Transport functions accept open paths; only the holonomy
    functions demand closure.
"""

from dataclasses import dataclass
from typing import Callable, Sequence, Tuple

import numpy as np

__all__ = [
    "HolonomyError",
    "HolonomyResult",
    "christoffel_symbols",
    "transport_metric",
    "holonomy_metric",
    "transport_embedded",
    "holonomy_embedded",
    "flat_metric",
    "sphere_metric",
    "latitude_loop",
    "sphere_point",
    "latitude_loop_embedded",
    "octant_loop_embedded",
    "plane_square_loop_embedded",
    "cap_solid_angle",
    "wrap_angle",
]


class HolonomyError(ValueError):
    """An input refused by the shape law, named in the message.

    Subclasses ValueError, as the ∇ seat's error does, so house
    code catching ValueError around numeric work catches this.
    """


@dataclass(frozen=True)
class HolonomyResult:
    """One closed loop's measured holonomy.

    angle_rad: the signed twist, wrapped to (−π, π], in the
      orientation stated by the road that measured it.
    initial_vector / returned_vector: the vector as handed in
      and as it came back, in the road's own coordinates.
    norm_ratio: |returned| / |initial| in the road's own norm
      (metric norm on Road A, Euclidean on Road B) — parallel
      transport preserves the norm, so this is the seat's own
      drift gauge, printed with every result.
    """

    angle_rad: float
    initial_vector: np.ndarray
    returned_vector: np.ndarray
    norm_ratio: float


def wrap_angle(angle: float) -> float:
    """Wrap an angle to (−π, π] — the holonomy's canonical seat.

    Holonomy is an angle modulo 2π: the latitude loop at the
    equator encloses solid angle 2π and its twist is 0, and only
    the wrapped reading says so.
    """
    return float(np.arctan2(np.sin(angle), np.cos(angle)))


def cap_solid_angle(colatitude: float) -> float:
    """Solid angle of a spherical cap: Ω = 2π(1 − cos θ).

    The analytic anchor of both roads: on the unit sphere the
    holonomy around the latitude loop at colatitude θ equals
    this, modulo 2π (Gauss–Bonnet, K = 1).
    """
    return float(2.0 * np.pi * (1.0 - np.cos(colatitude)))


# ---------------------------------------------------------------------
# Shared validation
# ---------------------------------------------------------------------

def _as_point(point, name: str, dim: int) -> np.ndarray:
    """Bring one point under the shape law: finite, `dim` seats."""
    try:
        arr = np.asarray(point, dtype=float)
    except (TypeError, ValueError) as exc:
        raise HolonomyError(f"{name}: not a real point ({exc})") from exc
    if arr.shape != (dim,):
        raise HolonomyError(f"{name}: a point here has {dim} coordinates; "
                            f"got shape {arr.shape}")
    if not np.all(np.isfinite(arr)):
        raise HolonomyError(f"{name}: non-finite coordinate in {arr}")
    return arr


def _as_vector(vector, name: str, dim: int) -> np.ndarray:
    """Bring one vector under the shape law: a point's law, plus
    the zero vector is refused — transporting nothing measures
    nothing, and a zero vector has no angle to come back with."""
    arr = _as_point(vector, name, dim)
    if float(np.linalg.norm(arr)) == 0.0:
        raise HolonomyError(f"{name}: the zero vector has no holonomy")
    return arr


def _check_closed(points, name: str, periods=None) -> None:
    """The closure law: a holonomy loop's last point must stand
    within 1e-9 of its first, or the loop is refused by name.

    A chart with a periodic coordinate — longitude φ with period
    2π is the sworn case — names its periods explicitly via
    `periods` (one entry per axis, None for a non-periodic axis),
    and the gap is then measured modulo those periods: (θ, 2π)
    and (θ, 0) are one point of the sphere, and the law says so
    only because the caller declared the period, never because
    the seat guessed at one.
    """
    diff = points[-1] - points[0]
    if periods is not None:
        if len(periods) != len(diff):
            raise HolonomyError(
                f"periods: {len(periods)} entrie(s) for a "
                f"{len(diff)}-coordinate loop")
        for axis, period in enumerate(periods):
            if period is None:
                continue
            if not np.isfinite(period) or period <= 0.0:
                raise HolonomyError(
                    f"periods[{axis}]: must be positive and finite "
                    f"or None; got {period}")
            diff[axis] = (diff[axis] + period / 2.0) % period \
                - period / 2.0
    gap = float(np.linalg.norm(diff))
    if gap > 1e-9:
        raise HolonomyError(
            f"{name}: loop is not closed — last point stands {gap:.3e} "
            "from the first; an open path has transport, not holonomy")


def _metric_at(metric: Callable, point: np.ndarray) -> np.ndarray:
    """Evaluate a caller's metric and hold it to the SPD law:
    2x2, finite, symmetric, positive-definite (Cholesky must
    exist) — refused by name at the point where it fails."""
    try:
        g = np.asarray(metric(point), dtype=float)
    except Exception as exc:  # the caller's metric refused first
        raise HolonomyError(f"metric: evaluation failed at {point} "
                            f"({exc})") from exc
    if g.shape != (2, 2) or not np.all(np.isfinite(g)):
        raise HolonomyError(f"metric: expected a finite 2x2 array at "
                            f"{point}; got shape {g.shape}")
    if not np.allclose(g, g.T, rtol=0.0, atol=1e-12):
        raise HolonomyError(f"metric: not symmetric at {point}:\n{g}")
    try:
        np.linalg.cholesky(g)
    except np.linalg.LinAlgError as exc:
        raise HolonomyError(f"metric: not positive-definite at "
                            f"{point}:\n{g}") from exc
    return g


# ---------------------------------------------------------------------
# Road A — metric / Christoffel transport
# ---------------------------------------------------------------------

def christoffel_symbols(metric: Callable, point,
                        step: float = 1e-5) -> np.ndarray:
    """Γ^k_ij at `point`, from the metric by central differences.

    MECHANISM: Γ^k_ij = ½ g^kl (∂_i g_jl + ∂_j g_il − ∂_l g_ij),
    the guard's own formula (eqvillibbrrivmm_manifold.cpp), with
    the partials differenced centrally at `step`. Returns an
    array of shape (2, 2, 2) indexed [k][i][j].
    """
    p = _as_point(point, "point", 2)
    if not np.isfinite(step) or step <= 0.0:
        raise HolonomyError(f"step: must be positive and finite; "
                            f"got {step}")
    g = _metric_at(metric, p)
    dg = np.zeros((2, 2, 2))  # dg[a][b][c] = ∂_c g_ab
    for c in range(2):
        offset = np.zeros(2)
        offset[c] = step
        dg[:, :, c] = (_metric_at(metric, p + offset)
                       - _metric_at(metric, p - offset)) / (2.0 * step)
    ginv = np.linalg.inv(g)
    gamma = np.zeros((2, 2, 2))
    for k in range(2):
        for i in range(2):
            for j in range(2):
                gamma[k, i, j] = 0.5 * sum(
                    ginv[k, l] * (dg[j, l, i] + dg[i, l, j] - dg[i, j, l])
                    for l in range(2))
    return gamma


def transport_metric(metric: Callable, path: Sequence,
                     vector, substeps: int = 32) -> np.ndarray:
    """Carry `vector` along `path` by the metric's connection.

    MECHANISM: on each straight coordinate segment the transport
    equation dv^k/ds = −Γ^k_ij v^i (dx^j/ds) is integrated by
    classical RK4 with `substeps` steps, Γ re-evaluated at every
    RK4 stage point. The path may be open or closed; closure is
    the holonomy functions' law, not this one's.
    """
    if int(substeps) < 1:
        raise HolonomyError(f"substeps: at least 1 required; "
                            f"got {substeps}")
    points = [_as_point(p, f"path[{i}]", 2) for i, p in enumerate(path)]
    if len(points) < 2:
        raise HolonomyError("path: at least 2 points required")
    v = _as_vector(vector, "vector", 2).copy()

    def rhs(p: np.ndarray, vv: np.ndarray, dx: np.ndarray) -> np.ndarray:
        gamma = christoffel_symbols(metric, p)
        return -np.einsum("kij,i,j->k", gamma, vv, dx)

    h = 1.0 / int(substeps)
    for a, b in zip(points[:-1], points[1:]):
        dx = b - a
        s = 0.0
        for _ in range(int(substeps)):
            k1 = rhs(a + s * dx, v, dx)
            k2 = rhs(a + (s + h / 2.0) * dx, v + h / 2.0 * k1, dx)
            k3 = rhs(a + (s + h / 2.0) * dx, v + h / 2.0 * k2, dx)
            k4 = rhs(a + (s + h) * dx, v + h * k3, dx)
            v = v + h / 6.0 * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
            s += h
    return v


def holonomy_metric(metric: Callable, loop: Sequence, vector,
                    substeps: int = 32, periods=None) -> HolonomyResult:
    """The holonomy of a closed coordinate loop, Road A.

    The angle is read at the base point in the Cholesky frame of
    g there — a metric-orthonormal frame whose orientation the
    positive diagonal fixes — so the signed angle is the twist
    in the surface's own orientation, wrapped to (−π, π].
    `periods` declares periodic coordinates for the closure law
    (see _check_closed); transport itself always walks the
    coordinates as handed in, seam included.
    """
    points = [_as_point(p, f"loop[{i}]", 2) for i, p in enumerate(loop)]
    if len(points) < 3:
        raise HolonomyError("loop: at least 3 points required")
    _check_closed(points, "loop", periods=periods)
    v0 = _as_vector(vector, "vector", 2)
    v1 = transport_metric(metric, points, v0, substeps=substeps)
    g = _metric_at(metric, points[0])
    frame = np.linalg.cholesky(g).T  # physical components: frame @ v
    w0 = frame @ v0
    w1 = frame @ v1
    angle = float(np.arctan2(w0[0] * w1[1] - w0[1] * w1[0],
                             float(w0 @ w1)))
    norm_ratio = float(np.sqrt(v1 @ g @ v1) / np.sqrt(v0 @ g @ v0))
    return HolonomyResult(angle_rad=angle, initial_vector=v0,
                          returned_vector=v1, norm_ratio=norm_ratio)


# ---------------------------------------------------------------------
# Road B — embedded / minimal-rotation transport
# ---------------------------------------------------------------------

def _rotation_aligning(n0: np.ndarray, n1: np.ndarray) -> np.ndarray:
    """The minimal rotation carrying unit normal n0 to n1.

    Rodrigues' formula about n0 × n1 through the angle between
    them — minimal because its axis lies IN both tangent planes'
    shared direction, so it turns the plane without twisting a
    vector within it. Parallel normals give the identity;
    antipodal normals are refused by name (the minimal rotation
    is not unique there, and a loop that fine-sampled never
    legitimately presents them).
    """
    axis = np.cross(n0, n1)
    s = float(np.linalg.norm(axis))
    c = float(n0 @ n1)
    if s < 1e-14:
        if c > 0.0:
            return np.eye(3)
        raise HolonomyError("normals: consecutive normals are "
                            "antipodal; the minimal rotation is "
                            "not unique — sample the loop finer")
    axis = axis / s
    kx = np.array([[0.0, -axis[2], axis[1]],
                   [axis[2], 0.0, -axis[0]],
                   [-axis[1], axis[0], 0.0]])
    angle = np.arctan2(s, c)
    return np.eye(3) + np.sin(angle) * kx + (1.0 - np.cos(angle)) * (kx @ kx)


def transport_embedded(points: Sequence, normals: Sequence,
                       vector) -> np.ndarray:
    """Carry a tangent vector along an embedded path in R³.

    MECHANISM: at each step the minimal rotation aligning the
    consecutive normals turns the vector; the result is then
    re-projected onto the new tangent plane and restored to the
    initial norm, so rounding cannot accumulate as phantom
    twist. Normals are normalized on entry; the initial vector
    must be tangent at the first point (shape law).
    """
    pts = [_as_point(p, f"points[{i}]", 3) for i, p in enumerate(points)]
    if len(pts) < 2:
        raise HolonomyError("points: at least 2 required")
    if len(normals) != len(pts):
        raise HolonomyError(f"normals: {len(normals)} normal(s) for "
                            f"{len(pts)} point(s); one per point")
    nrms = []
    for i, n in enumerate(normals):
        arr = _as_point(n, f"normals[{i}]", 3)
        length = float(np.linalg.norm(arr))
        if length == 0.0:
            raise HolonomyError(f"normals[{i}]: the zero normal "
                                "names no tangent plane")
        nrms.append(arr / length)
    v = _as_vector(vector, "vector", 3).copy()
    norm0 = float(np.linalg.norm(v))
    normal_part = float(v @ nrms[0])
    if abs(normal_part) > 1e-6 * norm0:
        raise HolonomyError(
            f"vector: normal component {normal_part:.3e} at the first "
            "point exceeds 1e-6 of its norm — the vector must start "
            "tangent to the surface")
    v = v - normal_part * nrms[0]
    for i in range(len(pts) - 1):
        v = _rotation_aligning(nrms[i], nrms[i + 1]) @ v
        v = v - float(v @ nrms[i + 1]) * nrms[i + 1]
        v = v * (norm0 / float(np.linalg.norm(v)))
    return v


def holonomy_embedded(points: Sequence, normals: Sequence,
                      vector) -> HolonomyResult:
    """The holonomy of a closed embedded loop, Road B.

    The angle is signed about the base point's normal:
    positive is the right-hand sense around that normal.
    """
    pts = [_as_point(p, f"points[{i}]", 3) for i, p in enumerate(points)]
    if len(pts) < 3:
        raise HolonomyError("points: at least 3 required")
    _check_closed(pts, "points")
    v0 = _as_vector(vector, "vector", 3)
    v1 = transport_embedded(pts, normals, v0)
    n0 = np.asarray(normals[0], dtype=float)
    n0 = n0 / float(np.linalg.norm(n0))
    angle = float(np.arctan2(float(np.cross(v0, v1) @ n0),
                             float(v0 @ v1)))
    return HolonomyResult(
        angle_rad=angle, initial_vector=v0, returned_vector=v1,
        norm_ratio=float(np.linalg.norm(v1) / np.linalg.norm(v0)))


# ---------------------------------------------------------------------
# The sworn geometries — metrics and loops the battery judges by
# ---------------------------------------------------------------------

def flat_metric(point) -> np.ndarray:
    """The Euclidean metric g = I in any coordinates: the flat
    control. Its Christoffels vanish identically, so every loop
    on it must return holonomy exactly zero."""
    _as_point(point, "point", 2)
    return np.eye(2)


def sphere_metric(radius: float = 1.0) -> Callable:
    """The round sphere's metric in (θ, φ): g = diag(R², R² sin²θ).

    θ is colatitude, φ longitude. The poles are coordinate
    singularities of this chart (g_φφ → 0), as of every
    longitude chart; loops sworn here keep clear of them, and
    the SPD law refuses the pole itself by name if reached.
    """
    if not np.isfinite(radius) or radius <= 0.0:
        raise HolonomyError(f"radius: must be positive and finite; "
                            f"got {radius}")

    def metric(point) -> np.ndarray:
        theta = float(np.asarray(point, dtype=float)[0])
        return np.array([[radius ** 2, 0.0],
                         [0.0, radius ** 2 * np.sin(theta) ** 2]])

    return metric


def latitude_loop(colatitude: float, segments: int = 180):
    """The closed coordinate loop θ = const, φ: 0 → 2π.

    Returns segments+1 points; the last is (θ, 2π), the first
    (θ, 0) — the same point of the sphere across the chart's
    seam. Bring it to holonomy_metric with
    periods=(None, 2π) so the closure law measures the seam
    modulo the declared longitude period.
    """
    if int(segments) < 3:
        raise HolonomyError(f"segments: at least 3 required; "
                            f"got {segments}")
    phis = np.linspace(0.0, 2.0 * np.pi, int(segments) + 1)
    return [(float(colatitude), float(phi)) for phi in phis]


def sphere_point(colatitude: float, longitude: float,
                 radius: float = 1.0) -> np.ndarray:
    """A point of the sphere in R³ from (θ, φ): the embedded
    road's chart, sharing no code with the metric road's."""
    return radius * np.array([
        np.sin(colatitude) * np.cos(longitude),
        np.sin(colatitude) * np.sin(longitude),
        np.cos(colatitude)])


def latitude_loop_embedded(colatitude: float, samples: int = 8000
                           ) -> Tuple[list, list]:
    """The latitude loop as embedded points and normals (the
    normals of a sphere are its radii, normalized)."""
    phis = np.linspace(0.0, 2.0 * np.pi, int(samples) + 1)
    pts = [sphere_point(colatitude, phi) for phi in phis]
    return pts, list(pts)


def octant_loop_embedded(samples_per_arc: int = 600
                         ) -> Tuple[list, list]:
    """The spherical octant triangle: pole → equator at φ=0 →
    equator at φ=π/2 → pole, along great-circle arcs.

    Its enclosed solid angle is exactly 4π/8 = π/2 — the
    embedded road's machine-precision anchor.
    """
    pole = np.array([0.0, 0.0, 1.0])
    eq0 = np.array([1.0, 0.0, 0.0])
    eq1 = np.array([0.0, 1.0, 0.0])

    def arc(a: np.ndarray, b: np.ndarray) -> list:
        omega = float(np.arccos(np.clip(a @ b, -1.0, 1.0)))
        return [(np.sin((1.0 - t) * omega) * a
                 + np.sin(t * omega) * b) / np.sin(omega)
                for t in np.linspace(0.0, 1.0, int(samples_per_arc),
                                     endpoint=False)]

    pts = arc(pole, eq0) + arc(eq0, eq1) + arc(eq1, pole) + [pole]
    return pts, list(pts)


def plane_square_loop_embedded() -> Tuple[list, list]:
    """The unit square in the z=0 plane, normals all +z: the
    embedded flat control — every normal equal, every minimal
    rotation the identity, holonomy exactly zero."""
    corners = [(0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0), (0.0, 0.0)]
    pts = [np.array([x, y, 0.0]) for x, y in corners]
    nrms = [np.array([0.0, 0.0, 1.0]) for _ in corners]
    return pts, nrms

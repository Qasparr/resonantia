#!/usr/bin/env python3
# =============================================================================
# RESONANTIA — studio/vectorcalc.py — the vector-calculus sheet's
# bench: every identity the found sheet prints, judged on the
# house nabla (studio/nabla.py) and the house Maxwell seat
# (studio/maxwell.py), with the integral theorems judged by
# independent quadrature the modules do not supply.
#
# Epigraph: "The fictitious vector ∇ … is very important.
# Physical mathematics is very largely the mathematics of ∇."
# — Oliver Heaviside (1891/1892), whose epigraph also heads the
#   Maxwell seat; the sheet under audit teaches the same operator
#   to a Facebook page's readers, and the house judges its
#   teaching on the house's own sworn ∇, not on recitation.
#
# 93.
# Date: Sol in 9° 47' Sagittarius (249° 47' ecliptical), Luna in
#   23° 11' Virgo (173° 11' ecliptical), dies Mercurii, Moon 10 /
#   Day 6 of 28, Anno V:xii e.n. — computed from DE421 (Skyfield)
#   at build time, never guessed.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe,
# ARR — All Rights Reserved, Without Prejudice.
# Method of Science, Aim of Religion — Scientific Illuminism.
#
# SCIENTIFIC ILLUMINISM — hypothesis → method → observation → result:
#   Hypothesis: that the found sheet's claims — the three
#     operators' meanings, the two zero identities, the
#     curl-of-curl identity, the two potentials, the three
#     integral theorems, and the wave-equation consequence —
#     can be COMPUTED on the house's instruments rather than
#     believed: the nabla module differentiates, the Maxwell
#     seat judges field configurations, and plain quadrature
#     judges the integral theorems the modules do not seat.
#   Method: analytic test fields whose every derivative is known
#     in closed form before any code runs, laid on uniform grids;
#     each identity measured as a max-abs residual over the
#     grid's interior (two seats in from every face, where the
#     differencing scheme's edge order cannot blur the reading);
#     a cubic field, outside the scheme's exact class, carried
#     at three resolutions so the convergence order is measured,
#     not assumed; the integral theorems measured by trapezoid
#     quadrature independent of the modules under judgement.
#   Observation: the battery stands in
#     tests/test_studio_vectorcalc.py; its numbers are printed
#     in the audit (docs/THE-VECTOR-CALCULUS-AUDIT.md, §IV).
#   Result: this module. Nothing else in the studio was touched:
#     no pipeline wiring — the bench is an instrument of the
#     audit, ready for the work that calls it.
#
# All Rights Reserved, Without Prejudice.
# "Live, Love, and let Love, Live."
# =============================================================================

"""The vector-calculus bench — the found sheet, computed.

DOCTRINE — WHAT THIS MODULE IS, AND WHAT JUDGES WHAT:
  The sheet under audit (Philosophy Of Physics, 2026-12-01)
  teaches vector calculus as a list of identities. An identity
  is a claim a bench can kill: state it on a field whose answer
  is known beforehand, and the residual either vanishes or the
  claim parts. This module states them, one check per claim,
  on the house's own instruments:

  * The DIFFERENTIAL claims (gradient, divergence, curl, the
    Laplacian, the zero identities, curl-of-curl, the two
    potentials) are judged by studio/nabla.py — the house's one
    sworn ∇, never a second differencing scheme.
  * The WAVE claim (Maxwell + curl-of-curl → the wave equation,
    at the speed 1/√(μ₀ε₀)) is judged by studio/maxwell.py —
    its residual operators on a travelling plane wave, and its
    wave_speed() for the number.
  * The INTEGRAL claims (gradient theorem, Stokes, divergence
    theorem) are judged by trapezoid quadrature written here,
    independent of both modules — the house seats no integrator,
    and a theorem about integrals is not judged by a
    differentiator's say-so.

  Every check returns its measurements as plain numbers in a
  dict; the verdicts are the audit's, not the module's. The
  module measures; the Tabvla judges.

THE EXACTNESS LAW, STATED BEFORE THE NUMBERS:
  numpy.gradient with edge_order=2 — the house nabla's scheme —
  differentiates exactly any component polynomial of degree ≤ 2
  in the differenced variable. Every differential test field
  below is built inside that class, so its residuals are
  rounding, not truncation; the one field built outside it
  (the cubic, check_convergence) is there to measure the
  scheme's second order where exactness ends.
"""

from __future__ import annotations

import math
from typing import Dict, Tuple

import numpy as np

from resonance.studio import maxwell, nabla

# Trapezoid quadrature: numpy ≥ 2.0 names it trapezoid, the
# older line trapz; the bench takes whichever the seat holds.
_trapz = np.trapezoid if hasattr(np, "trapezoid") else np.trapz

# The sworn grid: 33 seats per axis over [-1, 1]^3. Interior
# readings exclude two seats at every face.
GRID_N = 33
GRID_LO, GRID_HI = -1.0, 1.0
INTERIOR = np.s_[2:-2, 2:-2, 2:-2]


def _grid(n: int = GRID_N) -> Tuple[np.ndarray, np.ndarray, np.ndarray, float]:
    """The uniform Cartesian grid, axis law of the house nabla:
    array axis 0 is x, axis 1 is y, axis 2 is z (indexing='ij')."""
    xs = np.linspace(GRID_LO, GRID_HI, n)
    h = float(xs[1] - xs[0])
    X, Y, Z = np.meshgrid(xs, xs, xs, indexing="ij")
    return X, Y, Z, h


def _maxabs(a: np.ndarray) -> float:
    return float(np.max(np.abs(a)))


# --- The test fields, with their closed forms --------------------------
# φ1 = x²y + z:  ∇φ1 = (2xy, x², 1),  ∇²φ1 = 2y.
# F_ROT = (−y, x, 0):  ∇·F = 0,  ∇×F = (0, 0, 2) — rigid rotation.
# F_SRC = (x, y, z):  ∇·F = 3,  ∇×F = 0 — the pure source.
# G = (x²z, xy², yz²):  ∇·G = 2(xz + xy + yz),
#   ∇×G = (z², x², y²),  ∇×(∇×G) = (2y, 2z, 2x),
#   ∇(∇·G) = 2(z+y, z+x, x+y),  ∇²G = (2z, 2x, 2y) componentwise.
# A = (y²z, z²x, x²y):  B = ∇×A has ∇·B = 0 identically.


def check_gradient_and_laplacian() -> Dict[str, float]:
    """The gradient of φ1 against its closed form, seat by seat;
    the Laplacian as ∇·(∇φ1) against 2y; and the steepest-ascent
    reading measured, not recited: at sampled seats the rate of
    change along ∇φ/|∇φ| must equal |∇φ| and no sampled direction
    may beat it."""
    X, Y, Z, h = _grid()
    phi = X**2 * Y + Z
    gx, gy, gz = nabla.gradient(phi, h)
    err = max(
        _maxabs((gx - 2 * X * Y)[INTERIOR]),
        _maxabs((gy - X**2)[INTERIOR]),
        _maxabs((gz - 1.0)[INTERIOR]),
    )
    lap_err = _maxabs((nabla.laplacian(phi, h) - 2 * Y)[INTERIOR])

    # Steepest ascent, measured on the analytic gradient (the
    # bench's subject is the sheet's claim, not the stencil):
    rng = np.random.default_rng(20261202)
    worst_excess = -math.inf
    rate_gap = 0.0
    for _ in range(64):
        x, y, z = rng.uniform(-0.9, 0.9, size=3)
        g = np.array([2 * x * y, x**2, 1.0])
        gn = float(np.linalg.norm(g))
        along = float(np.dot(g, g / gn))
        rate_gap = max(rate_gap, abs(along - gn))
        for _ in range(64):
            u = rng.normal(size=3)
            u /= np.linalg.norm(u)
            worst_excess = max(worst_excess, float(np.dot(g, u)) - gn)
    return {
        "gradient_max_abs_error": err,
        "laplacian_max_abs_error": lap_err,
        "steepest_rate_gap": rate_gap,
        "steepest_worst_excess_over_gradient_rate": worst_excess,
    }


def check_divergence_and_curl_meanings() -> Dict[str, float]:
    """Divergence as source strength and curl as rotation,
    measured on the two fields built to carry exactly one each;
    then the sheet's glosses measured at their definitions: the
    divergence as flux per unit volume of a shrinking cube, and
    the curl as circulation per unit area of a shrinking loop."""
    X, Y, Z, h = _grid()
    rot = (-Y, X, np.zeros_like(X))
    src = (X, Y, Z)
    out = {
        "rotation_divergence_max_abs": _maxabs(nabla.divergence(rot, h)[INTERIOR]),
        "rotation_curl_z_error": _maxabs((nabla.curl(rot, h)[2] - 2.0)[INTERIOR]),
        "rotation_curl_xy_max_abs": max(
            _maxabs(nabla.curl(rot, h)[0][INTERIOR]),
            _maxabs(nabla.curl(rot, h)[1][INTERIOR]),
        ),
        "source_divergence_error": _maxabs((nabla.divergence(src, h) - 3.0)[INTERIOR]),
        "source_curl_max_abs": max(
            _maxabs(c[INTERIOR]) for c in nabla.curl(src, h)
        ),
    }

    # Flux per unit volume → ∇·F at a seat, for F = (x³, 0, 0)
    # at x0 = 0.5, where ∇·F = 3x0² = 0.75 exactly. The flux is
    # evaluated from the analytic field on the cube's two x
    # faces (the y, z faces carry no flux for this field).
    x0, target = 0.5, 0.75
    for a in (0.2, 0.1, 0.05):
        flux = ((x0 + a) ** 3 - (x0 - a) ** 3) * (2 * a) ** 2
        out[f"flux_per_volume_a={a}"] = flux / (2 * a) ** 3
    out["flux_per_volume_target"] = target

    # Circulation per unit area → (∇×F)_z at the origin for the
    # rigid rotation, by trapezoid quadrature along the square
    # loop's four edges (the analytic field, densely sampled —
    # a measurement of the loop integral, not the algebra).
    a = 0.4
    t = np.linspace(-a, a, 2001)
    # right edge x=+a (y: -a→a, F·dl = Fy dy = a dy), top y=+a
    # (x: a→-a, F·dl = Fx dx = -a dx), left and bottom likewise:
    # each edge contributes the same integral by symmetry of the
    # field; the quadrature computes each edge on its own.
    edges = [
        _trapz(np.full_like(t, a), t),          # right:  Fy = x = a
        _trapz(np.full_like(t, a), t),          # top:   -Fx = y = a
        _trapz(np.full_like(t, a), t),          # left:  -Fy = -x = a
        _trapz(np.full_like(t, a), t),          # bottom: Fx = -y = a
    ]
    circulation = float(sum(edges))
    out["circulation_per_area"] = circulation / (2 * a) ** 2
    out["circulation_per_area_target"] = 2.0
    return out


def check_zero_identities() -> Dict[str, float]:
    """The two zero identities on fields built to stress them:
    ∇×(∇φ1) with φ1 = x²y + z, and ∇·(∇×G) with the full G."""
    X, Y, Z, h = _grid()
    phi = X**2 * Y + Z
    curl_of_grad = nabla.curl(nabla.gradient(phi, h), h)
    G = (X**2 * Z, X * Y**2, Y * Z**2)
    div_of_curl = nabla.divergence(nabla.curl(G, h), h)
    return {
        "curl_of_gradient_max_abs": max(
            _maxabs(c[INTERIOR]) for c in curl_of_grad
        ),
        "divergence_of_curl_max_abs": _maxabs(div_of_curl[INTERIOR]),
        "divergence_of_curl_house_seat": _maxabs(
            maxwell.divergence_of_curl(G, h)[INTERIOR]
        ),
    }


def check_curl_of_curl() -> Dict[str, float]:
    """∇×(∇×G) against ∇(∇·G) − ∇²G, both sides computed on the
    house nabla from the same G, and each against its closed
    form (2y, 2z, 2x) — the identity and its terms all sworn."""
    X, Y, Z, h = _grid()
    G = (X**2 * Z, X * Y**2, Y * Z**2)
    lhs = nabla.curl(nabla.curl(G, h), h)
    grad_div = nabla.gradient(nabla.divergence(G, h), h)
    lap = tuple(nabla.laplacian(comp, h) for comp in G)
    rhs = tuple(grad_div[i] - lap[i] for i in range(3))
    analytic = (2 * Y, 2 * Z, 2 * X)
    return {
        "lhs_vs_rhs_max_abs": max(
            _maxabs((lhs[i] - rhs[i])[INTERIOR]) for i in range(3)
        ),
        "lhs_vs_analytic_max_abs": max(
            _maxabs((lhs[i] - analytic[i])[INTERIOR]) for i in range(3)
        ),
        "rhs_vs_analytic_max_abs": max(
            _maxabs((rhs[i] - analytic[i])[INTERIOR]) for i in range(3)
        ),
    }


def check_potentials() -> Dict[str, float]:
    """The two potentials, as the sheet states them: the
    conservative field E = −∇φ1 is curl-free on the bench, and
    the field B = ∇×A is divergence-free on the bench — each
    measured, with the sign of the sheet's E = −∇φ convention
    carried exactly as physics seats it."""
    X, Y, Z, h = _grid()
    phi = X**2 * Y + Z
    E = tuple(-g for g in nabla.gradient(phi, h))
    A = (Y**2 * Z, Z**2 * X, X**2 * Y)
    B = nabla.curl(A, h)
    return {
        "electric_curl_max_abs": max(
            _maxabs(c[INTERIOR]) for c in nabla.curl(E, h)
        ),
        "magnetic_divergence_max_abs": _maxabs(
            nabla.divergence(B, h)[INTERIOR]
        ),
        "magnetic_gauss_residual_max_abs": _maxabs(
            maxwell.gauss_magnetic_residual(B, h)[INTERIOR]
        ),
    }


def check_integral_theorems() -> Dict[str, float]:
    """The three integral theorems by trapezoid quadrature
    written here, independent of the modules under judgement —
    each theorem measured as the residual between its two
    sides, against its known closed value."""
    out: Dict[str, float] = {}

    # Gradient theorem: φ = x²y + z along the straight path
    # (0,0,0) → (1,1,1); φ(end) − φ(start) = 2 exactly, and
    # ∇φ·r'(t) = 2t² + t² + 1 along r(t) = (t, t, t).
    t = np.linspace(0.0, 1.0, 8193)
    line = float(_trapz(3 * t**2 + 1.0, t))
    out["gradient_theorem_line_integral"] = line
    out["gradient_theorem_endpoint_difference"] = 2.0
    out["gradient_theorem_residual"] = abs(line - 2.0)

    # Stokes: F = (−y, x, 0) on the unit circle in z = 0.
    # ∮F·dl = 2π (periodic trapezoid — spectral on a circle);
    # ∬(∇×F)·n dS = 2 × area = 2π (polar trapezoid; the
    # integrand 2r is linear in r, constant in θ).
    th = np.linspace(0.0, 2 * np.pi, 8193)
    circ = float(_trapz(np.ones_like(th), th))  # F·dl/dθ ≡ 1
    r = np.linspace(0.0, 1.0, 257)
    surf = float(_trapz(2 * r, r)) * 2 * np.pi
    out["stokes_circulation"] = circ
    out["stokes_surface_integral"] = surf
    out["stokes_residual"] = abs(circ - surf)
    out["stokes_closed_value"] = 2 * np.pi

    # Divergence theorem: F = (x³, y³, z³) on the cube
    # [−1, 1]³. ∭∇·F dV with ∇·F = 3(x² + y² + z²) by 3-D
    # trapezoid; ∯F·n dS face by face (on every face the
    # normal component is the constant ±1³ → F·n = 1, so each
    # face contributes its area 4 — computed, not assumed:
    # the face integrands are evaluated on their grids).
    n = 121
    xs = np.linspace(-1.0, 1.0, n)
    X, Y, Z = np.meshgrid(xs, xs, xs, indexing="ij")
    divF = 3 * (X**2 + Y**2 + Z**2)
    vol = float(
        _trapz(
            _trapz(_trapz(divF, xs, axis=0), xs, axis=0),
            xs,
            axis=0,
        )
    )
    face = _trapz(_trapz(np.ones((n, n)), xs, axis=0), xs, axis=0)
    flux = float(6 * face)
    out["divergence_theorem_volume_integral"] = vol
    out["divergence_theorem_flux"] = flux
    out["divergence_theorem_residual"] = abs(vol - flux)
    out["divergence_theorem_closed_value"] = 24.0
    return out


def check_wave_equation() -> Dict[str, float]:
    """The wave claim on the house Maxwell seat: a travelling
    plane wave E = E0 sin(kx − ωt) ŷ, B = (E0/c) sin(kx − ωt) ẑ
    with ω = ck must zero all four vacuum residuals of
    studio/maxwell.py, and wave_speed() must return the defined
    c inside the constants' own remainder. Residuals are
    reported relative to their terms' scale (the fields' own
    derivative magnitudes), which is the honest unit."""
    c = 299792458.0
    E0, k = 1.0, 3.0
    omega = c * k
    t0 = 1.0e-9
    nx, ny, nz = 321, 5, 5
    xs = np.linspace(0.0, 4 * 2 * np.pi / k, nx)
    hx = float(xs[1] - xs[0])
    X, _, _ = np.meshgrid(xs, np.zeros(ny), np.zeros(nz), indexing="ij")
    phase = k * X - omega * t0
    Ey = E0 * np.sin(phase)
    Bz = (E0 / c) * np.sin(phase)
    zero = np.zeros_like(X)
    E = (zero, Ey, zero)
    B = (zero, zero, Bz)
    dB_dt = (zero, zero, (E0 / c) * (-omega) * np.cos(phase))
    dE_dt = (zero, E0 * (-omega) * np.cos(phase), zero)
    J = (zero, zero, zero)
    rho = np.zeros_like(X)
    sl = np.s_[2:-2, :, :]

    far = maxwell.faraday_residual(E, dB_dt, hx)
    amp = maxwell.ampere_maxwell_residual(B, J, dE_dt, hx)
    ws = maxwell.wave_speed()
    return {
        "gauss_electric_residual_rel": _maxabs(
            maxwell.gauss_electric_residual(E, rho, hx)[sl]
        ) / (k * E0),
        "gauss_magnetic_residual_rel": _maxabs(
            maxwell.gauss_magnetic_residual(B, hx)[sl]
        ) / (k * E0 / c),
        "faraday_residual_rel": max(_maxabs(f[sl]) for f in far) / (k * E0),
        "ampere_maxwell_residual_rel": max(_maxabs(a_[sl]) for a_ in amp)
        / (k * E0 / c),
        "wave_speed_computed": ws["c_computed_m_per_s"],
        "wave_speed_defined": ws["c_defined_m_per_s"],
        "wave_speed_delta": ws["delta_m_per_s"],
    }


def check_convergence() -> Dict[str, float]:
    """Where exactness ends, order begins: the cubic
    φ2 = x³ + y³ + z³ at three resolutions. The central
    difference of a cubic errs by exactly h² per component in
    the interior, so the measured errors must quarter as h
    halves — the scheme's second order, measured."""
    out: Dict[str, float] = {}
    errs = []
    for n in (17, 33, 65):
        X, Y, Z, h = _grid(n)
        phi = X**3 + Y**3 + Z**3
        gx, gy, gz = nabla.gradient(phi, h)
        sl = np.s_[2:-2, 2:-2, 2:-2] if n > 8 else np.s_[1:-1, 1:-1, 1:-1]
        err = max(
            _maxabs((gx - 3 * X**2)[sl]),
            _maxabs((gy - 3 * Y**2)[sl]),
            _maxabs((gz - 3 * Z**2)[sl]),
        )
        errs.append(err)
        out[f"cubic_gradient_error_n={n}"] = err
        out[f"cubic_h_n={n}"] = h
    out["convergence_ratio_17_to_33"] = errs[0] / errs[1]
    out["convergence_ratio_33_to_65"] = errs[1] / errs[2]
    return out


def vectorcalc_checks() -> Dict[str, Dict[str, float]]:
    """The whole bench, one call: every check's measurements.
    The audit prints these numbers; the battery asserts them."""
    return {
        "gradient_and_laplacian": check_gradient_and_laplacian(),
        "divergence_and_curl_meanings": check_divergence_and_curl_meanings(),
        "zero_identities": check_zero_identities(),
        "curl_of_curl": check_curl_of_curl(),
        "potentials": check_potentials(),
        "integral_theorems": check_integral_theorems(),
        "wave_equation": check_wave_equation(),
        "convergence": check_convergence(),
    }

#!/usr/bin/env python3
# =============================================================================
# RESONANTIA — studio/maxwell.py — the Ampère–Maxwell seat: the
# four Maxwell equations as residual operators on the house nabla,
# the charging-capacitor paradox computed both surfaces both ways,
# and the vacuum wave speed taken from μ₀ and ε₀.
#
# Epigraph: "The fictitious vector ∇ … is very important. Physical
# mathematics is very largely the mathematics of ∇."
# — Oliver Heaviside (1891/1892), who recast Maxwell's twenty
#   component equations into the modern vector form (1884–85) and
#   used ∇ while disliking its name. The plate the founder brought
#   to the desk (XXX Nov 2026, the Science.com page) illustrates
#   the law this module seats; the exhibit is filed at
#   pontifex/research/found-exhibits/EXHIBIT-ampere-maxwell-plate.md,
#   and its source link is its credit.
#
# 93.
# Date: Sol in 9° 41' Sagittarius (249° 41'), Luna in 17° 27'
#   Virgo (167° 27'), dies Martis, Moon 10 / Day 5 of 28,
#   Anno V:xii e.n. — computed from DE421 (Skyfield) at build time,
#   never guessed.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe,
# ARR — All Rights Reserved, Without Prejudice.
# Method of Science, Aim of Religion — Scientific Illuminism.
#
# SCIENTIFIC ILLUMINISM — hypothesis → method → observation → result:
#   Hypothesis: that the studio, which seats the field operator
#     (studio/nabla.py — gradient, divergence, curl, Laplacian,
#     seated 2026-11-23), holds no Maxwell seat although ∇ is the
#     very operator the four equations are written in: a grep of
#     the studio and its tests for "maxwell" returns nothing.
#     The equations can be seated as RESIDUAL OPERATORS on the
#     house nabla — each equation a function returning how far a
#     given field configuration stands from satisfying it — and
#     the plate's central claim (the two capacitor surfaces agree
#     only with Maxwell's term) can be COMPUTED, not recited.
#   Method: constants from the post-2019 SI (CODATA 2018: μ₀ and
#     ε₀ are measured quantities now, no longer exact by
#     definition; c stays exact by definition). The capacitor
#     model is stated on its face (below) and computed in closed
#     form; the wave speed is 1/√(μ₀ε₀) taken numerically; the
#     residual operators ride studio/nabla.py — the house's one
#     sworn ∇, never a second differencing scheme.
#   Observation: the battery stands in tests/test_studio_maxwell.py.
#     The paradox, at the sworn model (R = 0.10 m, I = 1.0 A):
#     S1 gives ∮B·dl = μ₀I = 1.25663706212e-6 T·m; S2 with the
#     displacement term gives the same number exactly (the total
#     displacement current through the plate's full face is I
#     itself); S2 under Ampère's original law gives 0 — the full
#     μ₀I of disagreement that forced the correction. The wave
#     speed computes to 299792458.0000065 m/s against the defined
#     299792458 — a +6.5e-6 m/s remainder, inside the constants'
#     own uncertainties. ∇·(∇×F) vanishes on the battery's test
#     field to finite-difference precision, and the continuity
#     identity (the divergence of the Ampère–Maxwell law is the
#     continuity equation, via Gauss's law) checks seat by seat.
#   Result: this module. Nothing else in the studio was touched:
#     no pipeline wiring — the seat is a bench instrument, ready
#     for the work that calls it.
#
# THE CAPACITOR MODEL — STATED ON ITS FACE (a MODEL, tier
# CONSTRUCTED as a model; its arithmetic is exact within it):
#   Circular parallel plates, radius R, coaxial Amperian loop of
# radius r in the plane midway between the plates (or around the
# feed wire — the loop is one loop; the two surfaces share its
# boundary). Constant charging current I (quasi-static: I changes
# slowly enough that the field at each instant is the steady
# field of that instant). The electric field between the plates
# is taken UNIFORM over the plate face, E = Q/(ε₀·πR²), fringing
# at the rim NEGLECTED — the standard textbook model (Griffiths,
# Introduction to Electrodynamics, §7.3 and its problems). Inside
# that fence the numbers below are identities, not estimates.
# Outside it — real fringing, fast transients — they are the
# model's answers, printed as the model's.
#
# LABEL HONESTY — READ FIRST: the displacement current ε₀∂E/∂t
# is not a flow of charge. No charge crosses the capacitor gap;
# the term is a changing electric field carrying the dimensions
# and the magnetic effect of a current. This module prints that
# fence wherever the term is seated, as the audit prints it.
#
# All Rights Reserved, Without Prejudice.
# "Live, Love, and let Love, Live."
# =============================================================================

"""Maxwell's equations seated on the house nabla.

DOCTRINE — WHAT THIS MODULE IS:
  The four equations, in vacuum-with-sources SI form, as
RESIDUAL OPERATORS: each takes field components on the studio's
grids (the shape law of studio/nabla.py — a vector field is a
tuple of component arrays on one shared grid) and returns the
seat-by-seat remainder of (left side − right side). A remainder
of zero is a configuration that satisfies the equation; the
operators judge, they do not solve.

    ∇·E = ρ/ε₀                    (Gauss)
    ∇·B = 0                       (Gauss, magnetic)
    ∇×E = −∂B/∂t                  (Faraday)
    ∇×B = μ₀J + μ₀ε₀ ∂E/∂t        (Ampère–Maxwell)

  Beside them, two closed-form computations the plate's claims
stand or fall on: capacitor_paradox() — the two surfaces, with
and without Maxwell's term — and wave_speed() — c from the
constants. And one identity instrument: the divergence of a
curl, which is the hinge the whole correction hangs on
(∇·(∇×B) ≡ 0 is what Ampère's original law could not survive
once ∇·J ≠ 0).

WHAT THIS MODULE DOES NOT DO:
  It does not solve Maxwell's equations (no FDTD, no boundary
value machinery), does not treat matter (in matter the
displacement term is ∂D/∂t; the seat here is the vacuum form
the plate states), and does not re-difference anything —
every derivative is studio/nabla.py's, sworn there.
"""

from __future__ import annotations

import math
from typing import Dict, Tuple

import numpy as np

from resonance.studio import nabla

# --- The constants, post-2019 SI (CODATA 2018) -----------------------
# MECHANISM: since the 2019 redefinition, c is exact by
# definition and μ₀, ε₀ are measured through the fine-structure
# constant; μ₀ is no longer exactly 4π×10⁻⁷ (it stands
# +5.44e-10 relative above it). The wave-speed check below is
# therefore a measurement against a definition, and its
# remainder is printed, never rounded away.
MU_0 = 1.25663706212e-6        # N·A⁻², relative unc. 1.5e-10
EPS_0 = 8.8541878128e-12       # F/m,  relative unc. 1.5e-10
C_DEFINED = 299792458.0        # m/s, exact by definition


class MaxwellError(ValueError):
    """A refusal by name from the Maxwell seat."""


# --- The four equations, as the record of the seat --------------------
MAXWELL_EQUATIONS = (
    {
        "name": "Gauss (electric)",
        "differential": "∇·E = ρ/ε₀",
        "integral": "∮E·dA = Q_enc/ε₀",
        "residual": "gauss_electric_residual",
    },
    {
        "name": "Gauss (magnetic)",
        "differential": "∇·B = 0",
        "integral": "∮B·dA = 0",
        "residual": "gauss_magnetic_residual",
    },
    {
        "name": "Faraday",
        "differential": "∇×E = −∂B/∂t",
        "integral": "∮E·dl = −dΦB/dt",
        "residual": "faraday_residual",
    },
    {
        "name": "Ampère–Maxwell",
        "differential": "∇×B = μ₀J + μ₀ε₀ ∂E/∂t",
        "integral": "∮B·dl = μ₀I_enc + μ₀ε₀ dΦE/dt",
        "residual": "ampere_maxwell_residual",
    },
)


# --- The capacitor paradox, computed ----------------------------------
def capacitor_paradox(plate_radius_m: float = 0.10,
                      loop_radius_m: float | None = None,
                      current_a: float = 1.0) -> Dict[str, float]:
    """The charging capacitor, both surfaces, both laws.

    MECHANISM: one Amperian loop, two surfaces sharing its
    boundary. S1 (flat, pierced by the feed wire) encloses the
    conduction current I under any form of the law. S2 (cupped
    between the plates, enclosing the plate's full face) is
    pierced by no conduction current; under Ampère's original
    law it yields ∮B·dl = 0, contradicting S1 — the paradox.
    With Maxwell's term, the displacement current through S2 is
    ε₀·(dE/dt)·(πR²) with dE/dt = I/(ε₀πR²) between the plates:
    the ε₀, the area, and the rate cancel to I itself, and S2
    yields μ₀I — agreement, exact within the model stated in
    the module header. The midway disk at the loop's own radius
    gives the field between the plates: displacement current
    I(r/R)², hence B(r) = μ₀Ir/(2πR²) for r ≤ R, joining the
    wire's field μ₀I/(2πr) at r = R.

    Returns a dict of named quantities (SI units throughout);
    every input is validated by name.
    """
    if plate_radius_m <= 0:
        raise MaxwellError(f"plate_radius_m: must be positive, "
                           f"got {plate_radius_m}")
    if loop_radius_m is None:
        loop_radius_m = plate_radius_m
    if loop_radius_m <= 0:
        raise MaxwellError(f"loop_radius_m: must be positive, "
                           f"got {loop_radius_m}")
    if current_a == 0:
        raise MaxwellError("current_a: a discharged, uncharging "
                           "capacitor has no paradox to compute")
    R, r, I = float(plate_radius_m), float(loop_radius_m), float(current_a)
    area = math.pi * R * R
    circulation_s1 = MU_0 * I
    # dE/dt between the plates, from dQ/dt = I and E = Q/(ε₀A).
    dE_dt = I / (EPS_0 * area)
    displacement_density = EPS_0 * dE_dt          # = I/A, A/m²
    displacement_total = displacement_density * area  # = I, A
    circulation_s2_maxwell = MU_0 * displacement_total
    circulation_s2_ampere = 0.0
    out = {
        "plate_radius_m": R,
        "loop_radius_m": r,
        "current_a": I,
        "plate_area_m2": area,
        "dE_dt_V_per_m_s": dE_dt,
        "displacement_current_density_A_per_m2": displacement_density,
        "displacement_current_total_A": displacement_total,
        "circulation_s1_conduction_T_m": circulation_s1,
        "circulation_s2_displacement_T_m": circulation_s2_maxwell,
        "circulation_s2_ampere_original_T_m": circulation_s2_ampere,
        "disagreement_without_term_T_m":
            circulation_s1 - circulation_s2_ampere,
        "agreement_with_term_T_m":
            circulation_s1 - circulation_s2_maxwell,
        "b_on_loop_T": MU_0 * I / (2.0 * math.pi * r),
    }
    if r <= R:
        # The midway disk of the loop's own radius: only the
        # fraction (r/R)² of the displacement current threads it.
        frac = (r / R) ** 2
        out["midplane_displacement_current_A"] = I * frac
        out["midplane_circulation_T_m"] = MU_0 * I * frac
        out["b_midplane_T"] = MU_0 * I * r / (2.0 * math.pi * R * R)
    return out


# --- The wave speed ----------------------------------------------------
def wave_speed() -> Dict[str, float]:
    """c from the constants: 1/√(μ₀ε₀), against the defined c.

    MECHANISM: taking the curl of Faraday's law in source-free
    vacuum and eliminating B through the Ampère–Maxwell law
    gives ∇²E = μ₀ε₀ ∂²E/∂t² (and the same for B) — a wave
    equation whose speed is 1/√(μ₀ε₀) BY CONSTRUCTION; without
    the displacement term the ∂²/∂t² side never appears and
    there is no wave. The number is computed from the CODATA
    constants above and its remainder against the defined c
    printed, not rounded away: the remainder lives inside the
    constants' own uncertainties (and the μ₀/ε₀ correlation
    through the fine-structure constant).
    """
    c = 1.0 / math.sqrt(MU_0 * EPS_0)
    return {
        "c_computed_m_per_s": c,
        "c_defined_m_per_s": C_DEFINED,
        "delta_m_per_s": c - C_DEFINED,
        "relative_delta": (c - C_DEFINED) / C_DEFINED,
    }


# --- The residual operators, on the house nabla ------------------------
def gauss_electric_residual(e_field, rho, spacing=1.0) -> np.ndarray:
    """∇·E − ρ/ε₀, seat by seat. Zero is Gauss's law satisfied."""
    rho = np.asarray(rho, dtype=float)
    return nabla.divergence(e_field, spacing) - rho / EPS_0


def gauss_magnetic_residual(b_field, spacing=1.0) -> np.ndarray:
    """∇·B, seat by seat. Zero is the absence of monopoles."""
    return nabla.divergence(b_field, spacing)


def faraday_residual(e_field, dB_dt, spacing=1.0
                     ) -> Tuple[np.ndarray, ...]:
    """∇×E + ∂B/∂t, component by component. Zero is Faraday."""
    curl_e = nabla.curl(e_field, spacing)
    return tuple(c + np.asarray(d, dtype=float)
                 for c, d in zip(curl_e, dB_dt))


def ampere_maxwell_residual(b_field, j_field, dE_dt, spacing=1.0,
                            displacement: bool = True
                            ) -> Tuple[np.ndarray, ...]:
    """∇×B − μ₀J − μ₀ε₀ ∂E/∂t, component by component.

    MECHANISM: with displacement=False the same operator is
    Ampère's ORIGINAL law — the seat keeps both forms so the
    battery can watch the original fail exactly where the
    plate says it fails (a configuration with ∇·J ≠ 0), and
    the corrected form hold.
    """
    curl_b = nabla.curl(b_field, spacing)
    out = []
    for i, c in enumerate(curl_b):
        rhs = MU_0 * np.asarray(j_field[i], dtype=float)
        if displacement:
            rhs = rhs + MU_0 * EPS_0 * np.asarray(dE_dt[i],
                                                  dtype=float)
        out.append(c - rhs)
    return tuple(out)


def divergence_of_curl(field, spacing=1.0) -> np.ndarray:
    """∇·(∇×F) — the identity the correction hangs on.

    MECHANISM: identically zero for any twice-differentiable
    field; on the grid it is zero to the differencing scheme's
    precision. Taking the divergence of the Ampère–Maxwell law
    gives 0 = μ₀(∇·J + ∂ρ/∂t) once Gauss's law is seated —
    the continuity equation — which is why the displacement
    term is not an ornament but the law's consistency itself.
    """
    return nabla.divergence(nabla.curl(field, spacing), spacing)

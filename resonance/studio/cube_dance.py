#!/usr/bin/env python3
# =============================================================================
# RESONANTIA — studio/cube_dance.py — the Cube Dance, applied
#
# Epigraph: "Do what thou wilt shall be the whole of the Law."
# — Liber AL vel Legis I:40.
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
# SCIENTIFIC ILLUMINISM — hypothesis → method → observation → result:
#   Hypothesis: the parallel cubes of record (77³ beside 93³,
#     studio/cubes.py) stood in Resonantia as DATA cited by a
#     scene summary, and the XXX Pyramid / 77 Sphere offices
#     stood in the audio path as spiral synchronization
#     (engine_seats.SpiralSync) — but no cube DANCED: nothing
#     traversed a cube's corners in the path. The founder's
#     question of 2026-12-21 — did you apply cube dance to
#     resonantia? — therefore answered NO at audit.
#   Method: seat the dance as an audio-path stage on the
#     SpiralSync contract — (samples, sample_rate) → (stereo,
#     report), depth 0 = exact identity — whose motion is a
#     Gray-code walk of a cube's eight corners: every step
#     flips exactly one coordinate, so every step travels an
#     EDGE, never a diagonal, and the eighth step returns to
#     the first corner. The two cubes of record dance in
#     parallel on one shared phase clock, the 93-cube offset a
#     quarter-cycle (two corners) behind the 77-cube, so the
#     pair never occupies one corner at one time.
#   Observation: the figures are not re-typed here. The report
#     cites cubes.parallel_summary() — the single shared
#     record — and the synergy circuit's verbs (resonates /
#     amplifies / harmonizes) are read from that same record,
#     so this stage cannot drift from the parallel it dances.
#   Result: CubeDance below, wired into
#     engine_seats.EngineCompleteChain after spiral_sync, so
#     the dance runs in the Resonantia path on the same clock
#     as the XXX Pyramid / 77 Sphere offices it completes.
#
# THE GATE, WITH REASONING AND PROOF (standing order 2026-12-14):
#   Reasoning: "cube dance" as a named definition stands in NO
#     house file at audit — zero hits across ~/workspace text
#     (resonance, pontifex/research, memory) on 2026-12-21.
#     What IS spec'd in house files is every component danced
#     here: the parallel cubes and their reasoning
#     (pontifex/research/cubes/CUBES.md; studio/cubes.py), the
#     synergy circuit's verbs (CUBES.md §III; the JSON record),
#     and the XXX Pyramid / 77 Sphere shared-clock offices
#     (engine_seats.py §IV). This stage is therefore DESK-BUILT
#     mechanism under the founder's name for it, printed as
#     such in every report it emits — never as his definition.
#   Proof: the audit coordinates above; the tests in
#     tests/test_studio_cube_dance.py re-derive the walk
#     (eight unique corners, one coordinate flipped per step,
#     wrap included) and the identity at depth 0.
#   Lift: the founder seats his own definition of the cube
#     dance — step order, offset, depths — and this mechanism
#     is revised to it by his pen, marked, never vanished.
#
# "Live, Love, and let Love, Live."
# =============================================================================

"""The Cube Dance: the parallel cubes, traversing, in the audio path.

DOCTRINE: a cube's dance, as desk-built here, is its corner walk.
The Gray-code order is the honest dance floor: consecutive corners
differ in exactly one sign, which is the definition of an edge of
the cube graph Q3, and the cycle closes. Two such walks — the
77-cube (456,533 = 7³ × 11³, the Enclave Sphere's field) and the
93-cube (804,357 = 3³ × 31³, the Will's cube seating the pyramid's
31) — run in parallel on one clock, quarter-cycle apart. Their
mean position drives the stage: x → constant-power pan, y → gain
trim, z → a mean-unity amplitude envelope. The seal resonates,
the sphere amplifies, the arc harmonizes: the envelope is the
amplification, normalised so the dance shapes without re-levelling.
"""

import math

import numpy as np

from resonance.studio import cubes as cubemod

# The eight corners in Gray-code order. MECHANISM: read each row
# as signs of (x, y, z); each successive row flips exactly one
# sign, and the last row flips one sign back to the first — a
# Hamiltonian cycle of the cube graph, eight edges, no diagonal,
# no corner repeated. DOCTRINE: the order is desk-chosen (any
# Gray cycle dances); the founder's pen may re-seat it.
CUBE_CORNERS = (
    (-1.0, -1.0, -1.0),
    (-1.0, -1.0, +1.0),
    (-1.0, +1.0, +1.0),
    (-1.0, +1.0, -1.0),
    (+1.0, +1.0, -1.0),
    (+1.0, +1.0, +1.0),
    (+1.0, -1.0, +1.0),
    (+1.0, -1.0, -1.0),
)
CORNERS_PER_TURN = len(CUBE_CORNERS)   # 8 edges danced per turn
# The 93-cube trails the 77-cube by two corners — a quarter of
# the cycle. MECHANISM: a whole-corner offset keeps both walks
# on edges at every instant, and a quarter-cycle keeps the pair
# distinct in the cycle's parameter — neither coincident (0)
# nor half a dance apart (4) — so their mean position keeps
# moving through the whole turn. DOCTRINE: desk-chosen,
# revisable by the founder's pen.
PARALLEL_OFFSET_STEPS = 2


def _as_stereo(samples):
    """Coerce mono/stereo samples to float64 (2, frames).

    MECHANISM: the chain's one shape law (engine_seats §0),
    restated locally so this module imports no chain and the
    chain may import this stage without a cycle. A wrong shape
    raises with its shape printed — a coordinate, not a mystery.
    """
    x = np.asarray(samples, dtype=np.float64)
    if x.ndim == 1:
        return np.vstack([x, x])
    if x.ndim == 2 and x.shape[0] == 2:
        return x
    raise ValueError(
        f"cube dance: expected mono (frames,) or stereo "
        f"(2, frames), got shape {x.shape}")


def _peak_dbfs(x):
    """Peak level in dBFS; silence floors at -inf, printed so."""
    peak = float(np.max(np.abs(x))) if x.size else 0.0
    return round(20.0 * math.log10(peak), 4) if peak > 0 else float("-inf")


def corner_walk(positions):
    """Interpolated corner positions along the Gray cycle.

    MECHANISM: `positions` are in corner-steps (8.0 = one full
    dance); each position linearly interpolates between the
    corner it has left and the corner it approaches, so the
    walk travels the cube's edges at constant speed and every
    coordinate stays in [-1, 1]. Returns an (n, 3) array.
    """
    corners = np.asarray(CUBE_CORNERS, dtype=np.float64)
    pos = np.mod(np.asarray(positions, dtype=np.float64),
                 CORNERS_PER_TURN)
    i0 = np.floor(pos).astype(int) % CORNERS_PER_TURN
    i1 = (i0 + 1) % CORNERS_PER_TURN
    frac = (pos - np.floor(pos))[:, None]
    return corners[i0] * (1.0 - frac) + corners[i1] * frac


class CubeDance:
    """The parallel cubes dancing in the audio path.

    MECHANISM: one shared phase clock (turns over the render,
    the SpiralSync law) drives both walks; the mean of the two
    cubes' positions is the dance's hand on the signal — pan,
    trim, envelope as in the module doctrine. Depth scales the
    whole excursion; depth 0 is exact identity, so the stage
    can stand in the chain seated yet silent.
    """

    def __init__(self, turns=1.0, depth=0.15):
        if not math.isfinite(float(turns)):
            raise ValueError("cube dance: turns must be finite")
        if not 0.0 <= float(depth) <= 1.0:
            raise ValueError("cube dance: depth outside [0, 1]")
        self.turns = float(turns)
        self.depth = float(depth)

    def positions(self, frames):
        """Both cubes' positions: (pos77, pos93), each (frames, 3).

        MECHANISM: the clock advances CORNERS_PER_TURN steps per
        turn, so one turn is one full dance of the cube; the
        93-cube reads the same clock PARALLEL_OFFSET_STEPS
        behind. Synchronization is by construction — one clock,
        printed in the report, never asserted from two.
        """
        if frames == 0:
            empty = np.zeros((0, 3))
            return empty, empty
        steps = (self.turns * CORNERS_PER_TURN
                 * np.arange(frames) / max(frames, 1))
        return (corner_walk(steps),
                corner_walk(steps - PARALLEL_OFFSET_STEPS))

    def trajectory(self, frames):
        """(pan_l, pan_r, trim, envelope) for `frames` frames.

        MECHANISM: mean position (x, y, z) of the two cubes;
        pan = depth·x under the constant-power law, trim =
        1 + 0.15·depth·y, envelope = 1 + 0.15·depth·z then
        normalised to mean exactly 1.0 (the sphere amplifies;
        the arc harmonizes the level back). At depth 0 every
        gain is the centre/unity gain, exactly.
        """
        if frames == 0:
            ones = np.ones(0)
            return ones, ones, ones, ones
        pos77, pos93 = self.positions(frames)
        mean = 0.5 * (pos77 + pos93)
        pan = np.clip(mean[:, 0], -1.0, 1.0) * self.depth
        angle = (pan + 1.0) * math.pi / 4.0
        trim = 1.0 + 0.15 * self.depth * mean[:, 1]
        envelope = 1.0 + 0.15 * self.depth * mean[:, 2]
        envelope = envelope / float(np.mean(envelope))
        return np.cos(angle), np.sin(angle), trim, envelope

    def process(self, samples, sample_rate):
        """Apply the dance; return (stereo, report).

        MECHANISM: each channel keeps its own signal, scaled by
        envelope × trim × pan-gain relative to centre (the
        SpiralSync law — stereo content survives the dance).
        The report cites the parallel-cubes record and the
        synergy circuit from cubes.py, never from a copy typed
        here, and prints the tier: desk-built, founder revises.
        """
        x = _as_stereo(samples)
        frames = x.shape[1]
        if self.depth == 0.0 or frames == 0:
            out = x.copy()
            envelope_mean = 1.0
        else:
            pan_l, pan_r, trim, envelope = self.trajectory(frames)
            centre = math.cos(math.pi / 4.0)
            out = np.vstack([
                x[0] * envelope * trim * (pan_l / centre),
                x[1] * envelope * trim * (pan_r / centre),
            ])
            envelope_mean = round(float(np.mean(envelope)), 6)
        record = cubemod.load_record()
        report = {
            "stage": "Cube Dance — parallel cubes 77^3 / 93^3 "
                     "traversing in the audio path",
            "tier": "DESK-BUILT mechanism under the founder's "
                    "name; no cube-dance definition stands in "
                    "the house record at audit (2026-12-21) — "
                    "the founder's definition, when seated, "
                    "revises this stage by his pen",
            "parallel_cubes": cubemod.parallel_summary(),
            "synergy_circuit": [
                {"seat": row["seat"], "verb": row["verb"]}
                for row in record["synergy_circuit"]],
            "corners_per_turn": CORNERS_PER_TURN,
            "parallel_offset_steps": PARALLEL_OFFSET_STEPS,
            "turns": self.turns,
            "depth": self.depth,
            "envelope_mean": envelope_mean,
            "sample_rate": int(sample_rate),
            "peak_dbfs": _peak_dbfs(out),
        }
        return out, report


def cube_dance_checks():
    """Self-checks, on the cubes.py pattern: [(name, passed, got)].

    MECHANISM: the walk is re-derived from CUBE_CORNERS itself —
    eight unique corners, one sign flipped per step including
    the closing step — and the stage is judged at its seams:
    depth 0 identity, envelope mean unity, the two cubes never
    sharing a position on a dense sampling of the cycle.
    """
    checks = []
    corners = [tuple(c) for c in CUBE_CORNERS]
    flips = [sum(1 for a, b in zip(corners[i],
                                   corners[(i + 1) % len(corners)])
                 if a != b)
             for i in range(len(corners))]
    checks.append(("eight unique corners, one sign flipped per "
                   "step, closing step included",
                   len(set(corners)) == 8 and flips == [1] * 8,
                   flips))
    probe = np.linspace(-0.5, 0.5, 4096)
    x = np.vstack([probe, probe[::-1]])
    out, _ = CubeDance(depth=0.0).process(x, 48000)
    checks.append(("depth 0 is exact identity",
                   bool(np.array_equal(out, x)), out.shape))
    dance = CubeDance(turns=1.0, depth=0.5)
    _, _, _, envelope = dance.trajectory(8192)
    checks.append(("envelope mean is unity — the dance shapes, "
                   "it does not re-level",
                   abs(float(np.mean(envelope)) - 1.0) < 1e-12,
                   round(float(np.mean(envelope)), 12)))
    pos77, pos93 = dance.positions(8192)
    apart = float(np.min(np.linalg.norm(pos77 - pos93, axis=1)))
    checks.append(("the parallel cubes never share a position",
                   apart > 0.0, round(apart, 6)))
    return checks


# =============================================================================
# Closing motto: "Live, Love, and let Love, Live."
# 93. All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# =============================================================================

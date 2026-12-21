#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════════════
#  SOLFEGGIO_BED.PY — the latest Solfeggio designs, seated together,
#  and the new reading bed (13/22/31 sound root under 432).
#
#  "Method of Science, Aim of Religion."
#  XXI day of December, Anno V:xii e.n. (2026 e.v.) — 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#
#  WHY THIS FILE EXISTS (the audit, 2026-12-21). The founder asked
#  whether the latest Solfeggio design and the new bed had been
#  applied. Measured answer, seat by seat, nothing struck:
#    * The 13-seat bank (174..1413) IS applied — as the Engine
#      Complete filter bank (engine_complete.BANK_SEATS) and its
#      processing stage (engine_seats.HarmonicBank).
#    * The 12-tone design with the 1331 extension (1317 replaced;
#      House Blueprint in pontifex NON-DESK-APPENDIX) was NOT
#      applied anywhere in the instrument: core/notes.py seats the
#      nine, studio/arpeggio.py and eqvillibbrrivmm.py play the
#      six-rung ladder, and 1331 had no computed seat.
#    * The new bed — the 13/22/31-under-432 sound root as a
#      reading-bed preset (Liberty Oz Court C, House Arsenal seat)
#      — was printed UNBUILT there, and unbuilt it stood.
#  This module seats the missing two, additively. Every prior seat
#  stands exactly as issued; this file imports their data rather
#  than restating it, so the designs cannot drift apart silently.
#
#  MECHANISM: pure data tables for the three designs (six / nine /
#  twelve-1331 / thirteen-bank, each named, none conflated), a
#  phase-integrated binaural reading bed whose separation glides
#  13 -> 22 -> 31 -> 13 Hz (the Gmega envelope of the Blueprint)
#  around a carrier centred on 432 Hz, and a report() that prints
#  the tuning relation at every crossing.
#
#  DOCTRINE (Seat 6B, ruled 2026-12-21): 432 Hz is master of the
#  Engine/Tritonal path; 440 Hz remains the standing default
#  elsewhere; the relation 440 vs 432 = +31.77 cents prints at
#  every crossing. This bed is an Engine-path preset, so its
#  carrier centres on 432 — by ruling, not by silent retune. No
#  house default is touched by importing or rendering this file.
#  Solfeggio and beat material are tradition/doctrine data; no
#  medical or therapeutic efficacy is claimed for any frequency.
#
#  INPUTS: duration, sample rate (48 kHz floor of record), gain,
#  envelope loop length. PROCESSES: piecewise-linear separation
#  envelope, cumulative-phase integration per ear. OUTPUTS:
#  stereo float32 (2, N) in house buffer form, plus report dict.
#  TOLERANCES: separation exact at envelope knots by construction;
#  carrier centre exact (L+R)/2 = 432 at every sample; peak
#  bounded by the stated gain; FFT seat tests in
#  tests/test_studio_solfeggio_bed.py.
# ═══════════════════════════════════════════════════════════════════════════

import math

import numpy as np

from resonance.core import buffers, notes
from resonance.studio import engine_complete as _ec

# ---------------------------------------------------------------------------
# I. THE DESIGNS, EACH UNDER ITS OWN NAME — reasoning rides with the seat.
# ---------------------------------------------------------------------------

# The six-rung ladder as played (arpeggio.LADDER / eqvillibbrrivmm):
# UT..LA of the mandala. Kept here as data so a caller can name the
# design it means instead of hardcoding a slice of another table.
SOLFEGGIO_LADDER_6 = (396, 417, 528, 639, 741, 852)

# The nine tradition seats of record — imported, never restated, so
# core/notes.py remains the single source for the nine.
SOLFEGGIO_9 = notes.SOLFEGGIO_FREQS

# The latest 12-tone design (House Blueprint): the standard twelve
# (…1074, 1185, 1296, 1317 in public tables — here seated as
# 174..1185 by the +111 law with its two irregular strides) with
# 1317 REPLACED by the house extension 1331 = 11^3, the 13|31
# mirror. 1331 is a root-SEAT, not a pitch floor: it stands
# ~1,948 cents above 432, and the record says so (Court C).
SOLFEGGIO_12_1331 = (174, 285, 396, 417, 528, 639,
                      741, 852, 963, 1074, 1185, 1331)
SOLFEGGIO_12_REPLACED = 1317        # the public-table seat, marked
CROWN_CARRIER_HZ = 1331.0           # root-seat; beat 13 -> 1324.5/1337.5

# The 13-seat Engine bank — imported from its seat of record.
SOLFEGGIO_13_BANK = _ec.BANK_FREQS  # 174..1413, colours in engine_complete

DESIGNS = {
    "ladder6": SOLFEGGIO_LADDER_6,
    "nine": SOLFEGGIO_9,
    "twelve1331": SOLFEGGIO_12_1331,
    "bank13": SOLFEGGIO_13_BANK,
}

# ---------------------------------------------------------------------------
# II. TUNING — Seat 6B printed at the crossing.
# ---------------------------------------------------------------------------

MASTER_ENGINE_HZ = _ec.MASTER_TUNING_HZ   # 432.0, Engine/Tritonal path
DEFAULT_ELSEWHERE_HZ = 440.0              # standing house default, untouched
# 1200*log2(440/432) = +31.7667… -> +31.77 cents, computed not copied.
RELATION_440_VS_432_CENTS = round(
    1200.0 * math.log2(DEFAULT_ELSEWHERE_HZ / MASTER_ENGINE_HZ), 2)

# ---------------------------------------------------------------------------
# III. THE READING BED — 13/22/31 sound root under 432.
# ---------------------------------------------------------------------------
# Reasoning: 13 head / 22 principal / 31 peak is the Gmega clock of
# record (persona.py system clock; Blueprint §3.2: 22 = (13+31)/2,
# step 9, sum 66). As a bed under a reading, the three are
# SEPARATIONS, not carriers: each ear receives a pure tone and the
# pair is centred on the 432 heart carrier (L = 432 - b/2,
# R = 432 + b/2), so the centre never wanders while the separation
# breathes 13 -> 22 -> 31 -> 13 across one loop. Centring is the
# Blueprint's own law ("Heart must center on 432; do NOT use
# L=432, R=440" — that pair centres on 436, half illusion).
SOUND_ROOT_HZ = (13.0, 22.0, 31.0)
BED_CARRIER_HZ = MASTER_ENGINE_HZ
BED_DEFAULT_GAIN_DB = -28.0     # the Sigma foundation level of record
BED_SAMPLE_RATE = 48000         # the 48 kHz floor; no resampling


def separation_at(t_norm):
    """Gmega separation (Hz) at loop phase t_norm in [0, 1].

    MECHANISM: piecewise-linear through the knots (0, 13),
    (1/3, 22), (2/3, 31), (1, 13) — head = tail, so loops join
    without a step. Exact at every knot by construction.
    """
    t = float(t_norm) % 1.0
    knots = ((0.0, 13.0), (1.0 / 3.0, 22.0), (2.0 / 3.0, 31.0), (1.0, 13.0))
    for (t0, b0), (t1, b1) in zip(knots, knots[1:]):
        if t0 <= t <= t1:
            return b0 + (b1 - b0) * (t - t0) / (t1 - t0)
    return 13.0  # unreachable; t in [0,1) always lands in a span


def _separation_track(n_frames, sample_rate, loop_s):
    """Vectorised separation envelope, one value per frame."""
    phase = (np.arange(n_frames, dtype=np.float64)
             / (float(sample_rate) * float(loop_s))) % 1.0
    # np.interp over the same knots separation_at() states scalarly;
    # the tests assert the two agree at the knots.
    return np.interp(phase,
                     [0.0, 1.0 / 3.0, 2.0 / 3.0, 1.0],
                     [13.0, 22.0, 31.0, 13.0])


def reading_bed(duration=60.0, sample_rate=BED_SAMPLE_RATE,
                gain_db=BED_DEFAULT_GAIN_DB, loop_s=66.0,
                carrier_hz=BED_CARRIER_HZ):
    """Render the reading bed: stereo float32 (2, N), house form.

    MECHANISM: instantaneous ear frequencies fc -/+ b(t)/2 with
    b(t) the Gmega envelope; phase is the cumulative integral of
    frequency, so the glide is phase-continuous (no clicks, no
    zipper). loop_s defaults to 66 s — the sound root's own sum
    (13+22+31) as the loop's length, stated as doctrine arithmetic,
    not as a measured optimum; any positive loop is accepted.
    Refusals name their field, with reasoning and lift, per house law.
    """
    if float(duration) <= 0:
        raise ValueError(
            f"reading_bed.duration: {duration!r} must be positive; "
            f"lift: supply seconds > 0")
    if int(sample_rate) <= 0:
        raise ValueError(
            f"reading_bed.sample_rate: {sample_rate!r} must be "
            f"positive; lift: supply the render rate (48000 of record)")
    if not -60.0 <= float(gain_db) <= 0.0:
        raise ValueError(
            f"reading_bed.gain_db: {gain_db!r} outside -60..0; "
            f"lift: seat the bed at or below programme level "
            f"(-28 dB is the foundation level of record)")
    if float(loop_s) <= 0:
        raise ValueError(
            f"reading_bed.loop_s: {loop_s!r} must be positive; "
            f"lift: supply the envelope loop in seconds (66 of record)")
    fc = float(carrier_hz)
    if fc - max(SOUND_ROOT_HZ) / 2.0 <= 0 or fc + max(SOUND_ROOT_HZ) / 2.0 \
            >= int(sample_rate) / 2.0:
        raise ValueError(
            f"reading_bed.carrier_hz: {carrier_hz!r} pushes an ear "
            f"outside (0, Nyquist) at separation 31; lift: centre "
            f"the pair inside the band (432 of record)")
    n = int(round(int(sample_rate) * float(duration)))
    sep = _separation_track(n, sample_rate, loop_s)
    amp = 10.0 ** (float(gain_db) / 20.0)
    # Cumulative phase: phi[n] = 2*pi * sum(f[0..n]) / sr. Starting
    # at the first sample's own increment keeps both ears at a zero
    # crossing together at n=-1, i.e. click-free entry.
    left = amp * np.sin(2.0 * np.pi
                        * np.cumsum(fc - sep / 2.0) / float(sample_rate))
    right = amp * np.sin(2.0 * np.pi
                         * np.cumsum(fc + sep / 2.0) / float(sample_rate))
    return buffers.validate(
        np.stack([left, right]).astype(np.float32), name="reading_bed")


def crown_pair(duration=13.0, sample_rate=BED_SAMPLE_RATE,
               gain_db=BED_DEFAULT_GAIN_DB):
    """The Blueprint crown pair: 1331 centre, 13 separation.

    L = 1324.5, R = 1337.5 exactly. Offered as its own seat, NOT
    folded into the reading bed by default — a reading bed that
    also sings the crown is a different preset and must be ordered
    as one. Duration defaults to 13 s, the Sigma beat's own count.
    """
    if float(duration) <= 0:
        raise ValueError(
            f"crown_pair.duration: {duration!r} must be positive; "
            f"lift: supply seconds > 0")
    n = int(round(int(sample_rate) * float(duration)))
    t = np.arange(n, dtype=np.float64) / float(sample_rate)
    amp = 10.0 ** (float(gain_db) / 20.0)
    left = amp * np.sin(2.0 * np.pi * (CROWN_CARRIER_HZ - 6.5) * t)
    right = amp * np.sin(2.0 * np.pi * (CROWN_CARRIER_HZ + 6.5) * t)
    return buffers.validate(
        np.stack([left, right]).astype(np.float32), name="crown_pair")


def nearest_in_design(freq, design="twelve1331"):
    """Nearest seat of a named design to a given Hz value.

    Reasoning: 'nearest Solfeggio' is ambiguous until the design is
    named — 1300 Hz snaps to 1296 in bank13 and to 1331 in
    twelve1331, and both answers are honest under their own law.
    """
    try:
        seats = DESIGNS[design]
    except KeyError:
        raise ValueError(
            f"nearest_in_design.design: {design!r} unknown; "
            f"lift: name one of {sorted(DESIGNS)}") from None
    return min(seats, key=lambda f: abs(f - float(freq)))


def report():
    """The audit printed as data: designs, bed, and the 6B relation."""
    return {
        "designs": {name: list(seats) for name, seats in DESIGNS.items()},
        "twelve1331_replaced_seat": SOLFEGGIO_12_REPLACED,
        "crown_carrier_hz": CROWN_CARRIER_HZ,
        "crown_pair_hz": [CROWN_CARRIER_HZ - 6.5, CROWN_CARRIER_HZ + 6.5],
        "reading_bed": {
            "sound_root_hz": list(SOUND_ROOT_HZ),
            "sound_root_sum": sum(SOUND_ROOT_HZ),       # 66 = C(12,2)
            "carrier_hz": BED_CARRIER_HZ,
            "gain_db": BED_DEFAULT_GAIN_DB,
            "sample_rate": BED_SAMPLE_RATE,
            "envelope": "13 -> 22 -> 31 -> 13 separation, centred pair",
        },
        "tuning_6b": {
            "master_engine_tritonal_hz": MASTER_ENGINE_HZ,
            "default_elsewhere_hz": DEFAULT_ELSEWHERE_HZ,
            "relation_440_vs_432_cents": RELATION_440_VS_432_CENTS,
            "ruling": "6B (2026-12-21): 432 master of the "
                      "Engine/Tritonal path; 440 standing default "
                      "elsewhere; +31.77c printed at every crossing",
        },
        "efficacy_claim": "none — tradition/doctrine data only",
    }


if __name__ == "__main__":
    # Self-report strike: the tables and the relation, measured.
    import json
    print(json.dumps(report(), indent=2))
    assert RELATION_440_VS_432_CENTS == 31.77
    assert [separation_at(p) for p in (0.0, 1 / 3, 2 / 3)] == [13.0, 22.0, 31.0]
    print("93 — Method of Science. Aim of Religion.")

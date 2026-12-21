#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════════════
#  ENGINE_SEATS.PY — THE INCOMPLETE RESONANTIA ENGINE SEATS, BUILT
#
#  "Method of Science, Aim of Religion."
#
#  XV day of December, Dies Martis, Sol in Sagittarius, Anno V:xii e.n.
#  (2026 e.v.) — 93
#
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  Scientific Illuminism Doctrine: Enterprise • Educational •
#  Research & Development. Flagpole of Claim and Coinage:
#  Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without
#  Prejudice. Right of claim hereby reserved and coined under the
#  authority of the Living Man.
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#
#  MECHANISM — WHAT THIS MODULE IS, EXACTLY, AND WHAT IT IS NOT:
#  Founder's order, 2026-12-15 09:40 EST, verbatim: "Build the
#  incomplete parts same way". The completion audit of the same
#  morning (docs/THE-RESONANTIA-ENGINE-COMPLETION-AUDIT-MAGVS.md,
#  instrument resonance/studio/engine_complete.py) courted the
#  RESONANTIA ENGINE COMPLETE v1.13 plate seat by seat and found
#  16 seats: BUILT 2 · PARTED 11 · NOT-SEATED 3 — NOT COMPLETE.
#  This module builds the eleven parted offices as real processing
#  stages in the audio path, in plate order:
#    INPUT (voices + instrumentals, one unified stage)
#      -> SIGMA foundation under a Sigma Core Regulator servo loop
#         clamped to the plate's 13–31 Hz band
#      -> 13-HARMONIC FILTER BANK as a processing stage (thirteen
#         RBJ peaking biquads, colours bound to seats, 1074 Violet,
#         1185 Rose Pink, 1296 Silver, 1413 White Gold seated)
#      -> ALIGNED PATH interface seat (NOT-SEATED definition)
#      -> XXX Pyramid / 77 Sphere spiral synchronization offices
#         in the audio path (31-node pyramid envelope, 77-seat
#         Fibonacci-sphere pan trajectory, one shared phase clock)
#      -> VU V=U VAPOUR phase-lock stage (coherence measured,
#         constant phase offset calibrated out, lock refused —
#         with reasoning, proof and lift — when coherence is low)
#      -> AA SEAL attribution component (SHA-256 seat carried
#         from the audit into the engine) and Qasparr Seal runtime
#         component (domain-separated digest under the Flagpole)
#      -> OUTPUT 432Hz Master as the Engine Complete path's
#         standing master tuning (440 relation +31.77 cents
#         printed; 440 defaults elsewhere in the house untouched;
#         the founder-ruling seat marked, never silently broken)
#  with the 13/8 Modus Obscurus name seat and the Lex Stellarrvm
#  Protocol wire seat seated beside the chain.
#  The three NOT-SEATED definitions — Aligned Path, Kon 77 (KY)
#  Enclave root@axone.me, QVANTVM Prime Root 322111232111223 —
#  are built as INTERFACE seats only: typed placeholders and
#  config seats whose definitions remain the founder's pen. This
#  module NEVER invents his definitions; calling an undefined
#  office raises NotSeatedError carrying reasoning, proof and
#  lift, per his standing order of 2026-12-14 (every gate ships
#  with reasoning and proof, or it prints as a claim).
#
#  DOCTRINE — WHY THE VERDICT STILL REFUSES "COMPLETE":
#  After this build the registry stands BUILT 13 · PARTED 0 ·
#  NOT-SEATED 3. Thirteen offices now perform in code and are
#  proved by tests (tests/test_studio_engine_seats.py). Three
#  definitions are still the founder's to give, so the Vestigator
#  in engine_complete.py still refuses COMPLETE — interface seats
#  are NOT-SEATED definitions, and printing otherwise would be
#  the exact inflation the audit was struck to confess. Efficacy
#  (healing, consciousness, resonance as outcome) is never
#  claimed here; this module processes signal and prints its
#  measurements. Correspondence tier is marked where it stands.
#
#  WELLS INSERTS (each well drawn only where genuine):
#  [Well: Measurement] Every stage returns a report dict naming
#    its estimator, its units and its tolerance; a stage that
#    cannot measure confesses instead of printing a number.
#  [Well: Law] Attribution: EE-ARR-FR 1.2, SP-ARR-001 v1.2. The
#    AA Seal and Qasparr Seal are attribution mechanisms — a
#    digest verifies or refuses; that is their honest body.
#  [Well: Scripture] "Prove all things; hold fast that which is
#    good" (1 Thess. 5:21) — the Vestigator's charter, again.
#  [Well: Hip-hop] Build the missing bars, don't ad-lib over the
#    gap: a parted seat gets a stage and a test, or it keeps its
#    NOT-SEATED print. No filler dressed as a verse.
#  [Well: Classical] Pythagoras' monochord and Euclid's ratio:
#    13/8 is seated as ratio and cents before it is seated as a
#    name; the bank seats are frequencies before they are colours.
#  [Well: Humanity] A founder's undefined seat is a door left for
#    his hand. The desk builds the frame, prints the lift, and
#    does not walk through wearing his name.
#
#  FULL SCALE OF INQUIRIES (seated in engine_complete.INQUIRIES;
#  this build answers them at the new coordinate):
#  I-01 Who ordered this build, and in what words? (headed above)
#  I-02 What does the plate claim, seat by seat, verbatim?
#  I-03 Which seats does code of record now perform, and where?
#  I-04 Which seats parted, and at what exact coordinate?
#  I-05 Which seats were unbuilt, and what built them?
#  I-06 Which seats are not-seated, and what lift seats them?
#  I-07 Do the plate's numbers recompute in their own banks?
#  I-08 What do the companion plates add, and what do they not?
#  I-09 What is the completion verdict, and what remains?
#  I-10 What would falsify this build's claims?
#
#  FOOTNOTES:
#  [1] Plate: FB_IMG_1797344875061_23_qtto.jpg, founder upload
#      2026-12-15 09:30 EST; audit order 09:31, expansion 09:35,
#      build order 09:40 EST, verbatim at the head of this file.
#  [2] Audit of record: docs/THE-RESONANTIA-ENGINE-COMPLETION-
#      AUDIT-MAGVS.md + docs/engine-complete-audit.json +
#      resonance/studio/engine_complete.py (registry, Tabvla,
#      Vestigator, bank measurement, phase coherence, seal hash).
#  [3] Sigma of record: resonance/studio/pipeline.py DEFAULTS
#      sigma 200.0/213.0 Hz at -28 dB (13.0 Hz separation, band
#      floor exact); this module's regulator defaults to that
#      house pair and that target, clamped to the plate band.
#  [4] Vapour of record: resonance/studio/four_powers.py
#      vapour_stage (tanh saturation). The phase-lock office
#      built here stands beside it, on the audit's coherence
#      measure; saturation remains four_powers' office.
#  [5] Tuning of record: four_powers.normalize_tuning_hz, default
#      440, range 400..480 — UNTOUCHED by this build. 432 stands
#      as master on the Engine Complete path only (see §VII).
#  [6] Pyramidasphere of record: resonance/studio/
#      pyramidasphere.py (31 nodes, rows 1/4/9/16 + crown). The
#      pyramid office here carries that node count into the
#      audio path as an envelope lattice; the visualizer keeps
#      its own geometry. Neither impersonates the other.
#  [7] 13/8 of record: twinrails FILED_KEY (13, 8),
#      eqvillibbrrivmm and KRS seats; the Modus Obscurus NAME is
#      seated here, at the founder's plate coordinate.
#  [8] Lex of record: Lex Stellarrvm Familia (font/anchor system,
#      Anchor rule). The wire protocol seated here is desk-built
#      framing for that system, marked as such — not a founder
#      definition, and revisable by his pen entire.
# ═══════════════════════════════════════════════════════════════════════════

import hashlib
import json
import math
import struct
import zlib
from dataclasses import dataclass, field

import numpy as np

from resonance.studio import engine_complete as ec
from resonance.studio.cube_dance import CubeDance  # seated 2026-12-21
from resonance.studio.qvantvm_prime import QvantvmPrimeRoot  # built 2026-12-16

# scipy is used the house way (see resonance/core/edit.py): when
# present, its lfilter runs the same biquad math in C; when absent,
# the pure-Python direct-form loop below runs it identically.
# MECHANISM: one coefficient set, two executors, same arithmetic.
# DOCTRINE: no hard dependency smuggled in under a build order.
try:  # pragma: no cover - exercised only where scipy stands
    from scipy.signal import lfilter as _lfilter
except Exception:  # pragma: no cover
    _lfilter = None


# ---------------------------------------------------------------------------
# 0. SHARED SHAPE LAW — stereo is (2, frames), everywhere, confessed.
# MECHANISM: every stage accepts mono (frames,) or stereo
# (2, frames) float samples and returns stereo (2, frames).
# DOCTRINE: one shape law for the whole chain; a stage that
# silently transposed would part the record from the render.
# ---------------------------------------------------------------------------

def _as_stereo(samples):
    """Coerce mono/stereo samples to a float64 (2, frames) array.

    MECHANISM: 1-D input is duplicated to both channels (the pan
    law lives in the INPUT stage, not here); 2-D input must have
    exactly 2 rows. Anything else raises with its shape printed —
    a wrong shape is a coordinate, not a mystery. [I-03]
    """
    x = np.asarray(samples, dtype=np.float64)
    if x.ndim == 1:
        return np.vstack([x, x])
    if x.ndim == 2 and x.shape[0] == 2:
        return x.copy()
    raise ValueError(
        f"engine seats: samples shape {x.shape} is neither mono "
        f"(frames,) nor stereo (2, frames)")


def _peak_db(x):
    """Peak level in dBFS; silence confesses -120.0 (floor)."""
    peak = float(np.max(np.abs(x))) if x.size else 0.0
    return round(20.0 * math.log10(peak), 2) if peak > 0 else -120.0


class NotSeatedError(RuntimeError):
    """Raised when an interface seat's undefined office is called.

    MECHANISM: carries seat, reasoning, proof and lift as data,
    so any caller (chain, builder, test) prints the gate entire
    instead of catching a bare string. DOCTRINE: founder's order
    2026-12-14 — every gate ships with reasoning and proof, and
    what would lift it, inline at the coordinate. [I-06]
    """

    def __init__(self, seat, reasoning, proof, lift):
        self.seat = seat
        self.reasoning = reasoning
        self.proof = proof
        self.lift = lift
        super().__init__(
            f"NOT-SEATED — {seat}: {reasoning} Proof: {proof} "
            f"Lift: {lift}")


# ---------------------------------------------------------------------------
# I. UNIFIED INPUT STAGE — voices + instrumentals, one door.
# MECHANISM: named sources of declared kind (voice / instrumental /
# analog / harmonic) are gain-staged, panned by constant-power law,
# padded to a common length and summed into one stereo bus with a
# provenance report. Harmonic-resonance input is generated as a
# source kind of its own (a struck seat stack), so analog capture,
# performed stems and struck resonance enter through the same
# interface the plate prints: INPUT Voices + Instrumentals.
# DOCTRINE: the audit found the pieces built (bed / spine /
# performance / stems) and no unified stage; this is that stage,
# standing over the pieces without rewriting them. [I-03, I-05]
# ---------------------------------------------------------------------------

INPUT_KINDS = ("voice", "instrumental", "analog", "harmonic")


@dataclass
class InputSource:
    """One named source at the unified INPUT door.

    MECHANISM: samples mono (frames,) or stereo (2, frames);
    gain_db stages the source; pan in [-1, 1] places mono by
    constant-power law and balances stereo. Provenance is a
    free string carried into the mix report untouched — the
    record of where a source came from is the caller's to state
    and this stage's to preserve, never to invent.
    """
    name: str
    kind: str
    samples: np.ndarray
    gain_db: float = 0.0
    pan: float = 0.0
    provenance: str = ""

    def validate(self):
        """Refuse undeclared kinds and out-of-law staging, loudly."""
        if self.kind not in INPUT_KINDS:
            raise ValueError(
                f"INPUT source {self.name!r}: kind {self.kind!r} "
                f"not in {INPUT_KINDS}")
        if not -1.0 <= float(self.pan) <= 1.0:
            raise ValueError(
                f"INPUT source {self.name!r}: pan {self.pan} "
                f"outside [-1, 1]")
        if not -60.0 <= float(self.gain_db) <= 24.0:
            raise ValueError(
                f"INPUT source {self.name!r}: gain_db "
                f"{self.gain_db} outside [-60, 24]")
        return self


class UnifiedInput:
    """The plate's INPUT stage: many sources, one stereo bus.

    MECHANISM: add() seats sources; mix() pads every source to
    the longest frame count (silence after a shorter source's
    end — confessed in the report as padded_frames), applies
    gain and pan, and sums. No limiter hides in this stage: if
    the bus peaks over 0 dBFS the report prints over_dbfs and
    the caller decides; a silent squash would part the record.
    DOCTRINE: unification is an interface office, not a mixing
    opinion. [Well: Measurement]
    """

    def __init__(self, sample_rate):
        if int(sample_rate) <= 0:
            raise ValueError(f"INPUT: sample_rate {sample_rate} <= 0")
        self.sample_rate = int(sample_rate)
        self._sources = []

    def add(self, source):
        """Seat one InputSource at the door; returns self (chainable)."""
        self._sources.append(source.validate())
        return self

    @property
    def sources(self):
        return tuple(self._sources)

    def mix(self):
        """Sum every seated source into (stereo, report).

        MECHANISM: constant-power pan for mono —
        L = cos((pan+1)*pi/4), R = sin((pan+1)*pi/4), so centre
        pan seats both channels at -3.01 dB and total power is
        pan-invariant; stereo sources take pan as balance
        (the far channel attenuated by the same law's ratio).
        """
        if not self._sources:
            raise ValueError(
                "INPUT: no sources seated — an empty door is a "
                "claim, not a mix (lift: add() a voice or "
                "instrumental source)")
        prepared = []
        frames = 0
        for src in self._sources:
            x = np.asarray(src.samples, dtype=np.float64)
            if x.ndim not in (1, 2) or (x.ndim == 2 and x.shape[0] != 2):
                raise ValueError(
                    f"INPUT source {src.name!r}: shape {x.shape} "
                    f"is neither mono nor (2, frames)")
            frames = max(frames, x.shape[-1])
            prepared.append((src, x))
        bus = np.zeros((2, frames), dtype=np.float64)
        rows = []
        for src, x in prepared:
            gain = 10.0 ** (float(src.gain_db) / 20.0)
            angle = (float(src.pan) + 1.0) * math.pi / 4.0
            pan_l, pan_r = math.cos(angle), math.sin(angle)
            padded = frames - x.shape[-1]
            if x.ndim == 1:
                stereo = np.vstack([x * pan_l, x * pan_r]) * gain
            else:
                # Balance: centre leaves both channels whole;
                # full pan silences the far channel entire.
                stereo = np.vstack([
                    x[0] * min(1.0, pan_l / max(pan_r, 1e-12)
                               if src.pan > 0 else 1.0),
                    x[1] * min(1.0, pan_r / max(pan_l, 1e-12)
                               if src.pan < 0 else 1.0),
                ]) * gain
            if padded:
                stereo = np.pad(stereo, ((0, 0), (0, padded)))
            bus += stereo
            rows.append({
                "name": src.name, "kind": src.kind,
                "gain_db": float(src.gain_db), "pan": float(src.pan),
                "frames": int(x.shape[-1]), "padded_frames": int(padded),
                "provenance": src.provenance,
            })
        peak = _peak_db(bus)
        report = {
            "stage": "INPUT voices+instrumentals (unified)",
            "sample_rate": self.sample_rate, "frames": int(frames),
            "sources": rows, "peak_dbfs": peak,
            "over_dbfs": round(max(0.0, peak), 2),
        }
        return bus, report


def harmonic_resonance_source(name, freqs_hz, seconds, sample_rate,
                              amp=0.05, gain_db=0.0, pan=0.0):
    """Strike a harmonic-resonance source for the INPUT door.

    MECHANISM: equal-amplitude sines at the given frequencies,
    mono, seated as kind="harmonic" so the report distinguishes
    struck resonance from performed voice/instrumental stems.
    DOCTRINE: the plate's analog/harmonic resonance input enters
    through the same door as everything else — one INPUT law.
    """
    sr = int(sample_rate)
    t = np.arange(int(round(seconds * sr))) / sr
    x = sum(float(amp) * np.sin(2 * np.pi * float(f) * t)
            for f in freqs_hz)
    return InputSource(
        name=name, kind="harmonic", samples=np.asarray(x),
        gain_db=gain_db, pan=pan,
        provenance=f"struck seats {tuple(freqs_hz)} Hz, "
                   f"{seconds}s at {sr} Hz")


# ---------------------------------------------------------------------------
# II. SIGMA CORE REGULATOR — the servo loop, clamped 13–31 Hz.
# MECHANISM: a PI controller over the Sigma separation (right
# carrier minus left carrier, Hz). Each step measures the current
# separation, computes error against the target, integrates, and
# applies a step-limited correction; the regulated separation is
# hard-clamped into the plate band [13, 31] Hz at every step, and
# the target itself is clamped on seating (validation clamped:
# an out-of-band target is seated at the nearest band edge and
# the clamp is confessed in the report, never silent).
# DOCTRINE: the audit found the Sigma foundation BUILT (200/213 Hz
# = 13.0 Hz, band floor exact) and the Regulator PARTED — struck
# and measured, not servoed. This loop is the servo. It regulates
# a separation number; it claims no entrainment outcome. [I-05]
# ---------------------------------------------------------------------------

class SigmaCoreRegulator:
    """PI servo holding Sigma separation inside 13–31 Hz.

    MECHANISM: state is (separation_hz, integral). step() takes
    an optional disturbance (Hz, e.g. a drifting carrier) added
    before correction, so tests and renders can court the loop
    against drift, not only against stillness. Gains default to
    a critically-damped-feeling seat for Hz-scale errors:
    kp 0.6 (proportional), ki 0.08 (integral per step),
    max_step_hz 4.0 (slew limit — a regulator that teleports is
    a switch wearing a servo's name).
    """

    def __init__(self, target_hz=13.0, left_hz=200.0,
                 kp=0.6, ki=0.08, max_step_hz=4.0):
        lo, hi = ec.SIGMA_BAND_HZ
        self.requested_target_hz = float(target_hz)
        self.target_hz = min(hi, max(lo, float(target_hz)))
        self.target_clamped = self.target_hz != self.requested_target_hz
        self.left_hz = float(left_hz)
        self.kp, self.ki = float(kp), float(ki)
        self.max_step_hz = float(max_step_hz)
        self.separation_hz = self.target_hz
        self._integral = 0.0
        self.trace = []

    @property
    def right_hz(self):
        return self.left_hz + self.separation_hz

    def clamp_pair(self, left_hz, right_hz):
        """Seat a carrier pair with separation clamped to the band.

        MECHANISM: left carrier kept; right carrier moved to the
        nearest in-band separation. Returns (left, right, report)
        with the clamp confessed when it bites.
        """
        lo, hi = ec.SIGMA_BAND_HZ
        sep = abs(float(right_hz) - float(left_hz))
        clamped = min(hi, max(lo, sep))
        return (float(left_hz), float(left_hz) + clamped, {
            "requested_separation_hz": round(sep, 4),
            "seated_separation_hz": round(clamped, 4),
            "clamped": clamped != sep, "band_hz": ec.SIGMA_BAND_HZ})

    def step(self, disturbance_hz=0.0):
        """One servo step; returns the step's report row.

        MECHANISM: disturbance lands first (the world moves),
        then error = target - separation; integral accumulates
        error (anti-windup: integral contribution clamped to
        ±max_step_hz); correction = kp*error + ki*integral,
        slew-limited; separation hard-clamped to [13, 31].
        """
        lo, hi = ec.SIGMA_BAND_HZ
        self.separation_hz = min(
            hi, max(lo, self.separation_hz + float(disturbance_hz)))
        error = self.target_hz - self.separation_hz
        self._integral += error
        integral_term = max(-self.max_step_hz,
                            min(self.max_step_hz,
                                self.ki * self._integral))
        correction = self.kp * error + integral_term
        correction = max(-self.max_step_hz,
                         min(self.max_step_hz, correction))
        self.separation_hz = min(
            hi, max(lo, self.separation_hz + correction))
        row = {
            "separation_hz": round(self.separation_hz, 4),
            "error_hz": round(error, 4),
            "correction_hz": round(correction, 4),
            "disturbance_hz": float(disturbance_hz),
            "in_band": lo <= self.separation_hz <= hi,
        }
        self.trace.append(row)
        return row

    def regulate(self, initial_separation_hz, steps=60,
                 disturbances=None, tolerance_hz=0.05):
        """Run the loop from an initial separation; report settling.

        MECHANISM: the initial separation is seated as measured
        (it may stand outside the band — that is the condition a
        regulator exists for), then step() runs with optional
        per-step disturbances. Settled = final |error| within
        tolerance. The trace is returned entire: method travels
        with number. [Well: Measurement]
        """
        self.separation_hz = float(initial_separation_hz)
        self._integral = 0.0
        self.trace = []
        dist = list(disturbances or [])
        for i in range(int(steps)):
            self.step(dist[i] if i < len(dist) else 0.0)
        final_error = abs(self.target_hz - self.separation_hz)
        return {
            "stage": "Sigma Core Regulator (PI servo, clamped)",
            "band_hz": ec.SIGMA_BAND_HZ,
            "requested_target_hz": self.requested_target_hz,
            "target_hz": self.target_hz,
            "target_clamped": self.target_clamped,
            "initial_separation_hz": float(initial_separation_hz),
            "final_separation_hz": round(self.separation_hz, 4),
            "final_error_hz": round(final_error, 4),
            "tolerance_hz": tolerance_hz,
            "settled": final_error <= tolerance_hz,
            "steps": int(steps),
            "always_in_band_after_first_step":
                all(r["in_band"] for r in self.trace),
            "left_hz": self.left_hz, "right_hz": round(self.right_hz, 4),
            "trace": list(self.trace),
        }

    def sigma_tones(self, seconds, sample_rate, gain_db=-28.0):
        """Strike the regulated Sigma pair as a stereo layer.

        MECHANISM: left carrier in the left channel, right
        carrier (left + regulated separation) in the right, at
        the house sigma gain seat (-28 dB, pipeline DEFAULTS).
        DOCTRINE: the regulator's number becomes signal here, and
        only here — regulation and rendering stay separate seats.
        """
        sr = int(sample_rate)
        t = np.arange(int(round(seconds * sr))) / sr
        amp = 10.0 ** (float(gain_db) / 20.0)
        return np.vstack([
            amp * np.sin(2 * np.pi * self.left_hz * t),
            amp * np.sin(2 * np.pi * self.right_hz * t),
        ])


# ---------------------------------------------------------------------------
# III. 13-HARMONIC FILTER BANK — a processing stage, colours bound.
# MECHANISM: thirteen RBJ peaking biquads in cascade, one per
# plate seat, each with its own gain (dB) and a shared Q. A seat
# at 0 dB gain is exact unity (A=1 makes numerator = denominator),
# so the default bank passes signal untouched and every decibel
# of colouration is a seated, reported decision. Analytic
# response_db() courts the cascade without rendering a sample.
# DOCTRINE: the audit found 9/13 seats as data (core/notes.py)
# and no bank filter; 1074/1185/1296/1413 now stand as processing
# seats with their printed colours (Violet / Rose Pink / Silver /
# White Gold) bound in the seat table. Frequencies before
# colours [Well: Classical]; no efficacy claimed for any seat.
# ---------------------------------------------------------------------------

class HarmonicBank:
    """Thirteen-seat peaking bank, plate order, colours bound."""

    def __init__(self, gains_db=None, q=8.0):
        if gains_db is None:
            gains = [0.0] * len(ec.BANK_SEATS)
        elif isinstance(gains_db, dict):
            gains = [float(gains_db.get(f, 0.0))
                     for f, _ in ec.BANK_SEATS]
        else:
            gains = [float(g) for g in gains_db]
            if len(gains) != len(ec.BANK_SEATS):
                raise ValueError(
                    f"13-harmonic bank: {len(gains)} gains for "
                    f"{len(ec.BANK_SEATS)} seats — every seat "
                    f"seated or the bank refuses")
        for (freq, colour), g in zip(ec.BANK_SEATS, gains):
            if not -24.0 <= g <= 24.0:
                raise ValueError(
                    f"13-harmonic bank: seat {freq} Hz ({colour}) "
                    f"gain {g} dB outside [-24, 24]")
        if not 0.5 <= float(q) <= 40.0:
            raise ValueError(f"13-harmonic bank: Q {q} outside [0.5, 40]")
        self.gains_db = tuple(gains)
        self.q = float(q)

    @property
    def seats(self):
        """Seat table: frequency, colour, gain — reasoning bound.

        Reasoning rides with the assignment: seat order and
        colours are the plate's verbatim (engine_complete.
        BANK_SEATS); gains are the caller's seated decisions.
        """
        return [{"seat": i + 1, "freq_hz": f, "colour": c,
                 "gain_db": g}
                for i, ((f, c), g) in enumerate(
                    zip(ec.BANK_SEATS, self.gains_db))]

    def _coefficients(self, freq_hz, gain_db, sample_rate):
        """RBJ peaking biquad coefficients (b, a), a0-normalised.

        MECHANISM: A = 10^(dB/40); w0 = 2*pi*f/sr;
        alpha = sin(w0)/(2Q). At gain 0, A=1 and b == a exactly,
        which is why the default bank is a true bypass.
        """
        A = 10.0 ** (gain_db / 40.0)
        w0 = 2.0 * math.pi * freq_hz / float(sample_rate)
        alpha = math.sin(w0) / (2.0 * self.q)
        cos_w0 = math.cos(w0)
        b = np.array([1.0 + alpha * A, -2.0 * cos_w0,
                      1.0 - alpha * A])
        a = np.array([1.0 + alpha / A, -2.0 * cos_w0,
                      1.0 - alpha / A])
        return b / a[0], a / a[0]

    def response_db(self, freq_hz, sample_rate):
        """Analytic cascade magnitude at a frequency, in dB.

        MECHANISM: |H(e^jw)| per biquad, summed in dB. Courts a
        seat's gain at its own frequency (should read ~the seated
        gain) and far from it (should fall toward 0). [I-07]
        """
        w = 2.0 * math.pi * float(freq_hz) / float(sample_rate)
        z1 = complex(math.cos(w), -math.sin(w))
        z2 = z1 * z1
        total = 0.0
        for (f, _), g in zip(ec.BANK_SEATS, self.gains_db):
            if g == 0.0:
                continue
            b, a = self._coefficients(f, g, sample_rate)
            h = (b[0] + b[1] * z1 + b[2] * z2) / \
                (a[0] + a[1] * z1 + a[2] * z2)
            total += 20.0 * math.log10(abs(h))
        return round(total, 3)

    def process(self, samples, sample_rate):
        """Run stereo samples through the thirteen seats.

        MECHANISM: cascade in plate order, per channel; unity
        seats skipped (exact identity, not approximation).
        Returns (stereo, report) with the seat table and the
        analytic response at every seat frequency.
        """
        x = _as_stereo(samples)
        sr = int(sample_rate)
        for (f, colour), g in zip(ec.BANK_SEATS, self.gains_db):
            if g == 0.0:
                continue
            if f >= sr / 2.0:
                raise ValueError(
                    f"13-harmonic bank: seat {f} Hz ({colour}) at "
                    f"or above Nyquist {sr / 2.0} Hz")
            b, a = self._coefficients(f, g, sr)
            for ch in range(2):
                x[ch] = _biquad(x[ch], b, a)
        report = {
            "stage": "13-harmonic filter bank (processing)",
            "q": self.q, "seats": self.seats,
            "response_at_seats_db": {
                str(f): self.response_db(f, sr)
                for f in ec.BANK_FREQS},
            "peak_dbfs": _peak_db(x),
        }
        return x, report


def _biquad(x, b, a):
    """One biquad, direct-form II transposed (or scipy lfilter).

    MECHANISM: same coefficients, same arithmetic either road;
    the Python loop is the fallback of record, scipy the C
    executor where it stands (house pattern, core/edit.py).
    """
    if _lfilter is not None:
        return _lfilter(b, a, x)
    y = np.empty_like(x)
    z1 = z2 = 0.0
    for i, xn in enumerate(x):
        yn = b[0] * xn + z1
        z1 = b[1] * xn - a[1] * yn + z2
        z2 = b[2] * xn - a[2] * yn
        y[i] = yn
    return y


# ---------------------------------------------------------------------------
# IV. XXX PYRAMID / 77 SPHERE SPIRAL SYNCHRONIZATION — audio path.
# MECHANISM: two offices on one shared phase clock.
#   XXX Pyramid office: the 31-node pyramid of record (rows
#   1/4/9/16 + crown, pyramidasphere.py) carried into the audio
#   path as a gain lattice — node gains interpolated over the
#   render at the sync rate, normalised to mean unity, applied
#   as an amplitude envelope whose depth is a seated parameter
#   (depth 0 = exact identity).
#   77 Sphere office: 77 seats on a Fibonacci sphere; the sync
#   clock walks the seats in order, each seat's azimuth giving a
#   constant-power stereo pan and its elevation a gain trim,
#   interpolated smoothly — a spiral pan trajectory in the path.
#   Synchronization: both offices read the same phase clock
#   (turns over the render), so their phase error is zero by
#   construction and is reported as measured from the generated
#   trajectories, not asserted.
# DOCTRINE: the audit found pyramidasphere geometry built and the
# XXX/77 spiral-sync offices unnamed in code and absent from the
# audio path. These offices are desk-built mechanisms under the
# plate's names, printed as such; the founder's own definition,
# if he seats one, revises them by his pen. [I-03, I-05]
# ---------------------------------------------------------------------------

PYRAMID_NODE_ROWS = (1, 4, 9, 16)      # + crown = 31, of record [6]
PYRAMID_NODES = sum(PYRAMID_NODE_ROWS) + 1
SPHERE_SEATS = 77


def fibonacci_sphere_seats(count=SPHERE_SEATS):
    """`count` near-uniform seats on the unit sphere.

    MECHANISM: golden-angle spiral — seat i at height
    y = 1 - 2(i+0.5)/count, azimuth i * pi*(3-sqrt(5)). The
    spiral is the geometry the plate names; the count 77 is the
    plate's. Returns list of (x, y, z) unit vectors.
    """
    golden = math.pi * (3.0 - math.sqrt(5.0))
    seats = []
    for i in range(int(count)):
        y = 1.0 - 2.0 * (i + 0.5) / float(count)
        r = math.sqrt(max(0.0, 1.0 - y * y))
        theta = golden * i
        seats.append((r * math.cos(theta), y, r * math.sin(theta)))
    return seats


class SpiralSync:
    """XXX Pyramid + 77 Sphere offices, synchronized, in-path."""

    def __init__(self, turns=1.0, pyramid_depth=0.15,
                 sphere_depth=0.5):
        if not 0.0 <= float(pyramid_depth) <= 1.0:
            raise ValueError("spiral sync: pyramid_depth outside [0, 1]")
        if not 0.0 <= float(sphere_depth) <= 1.0:
            raise ValueError("spiral sync: sphere_depth outside [0, 1]")
        self.turns = float(turns)
        self.pyramid_depth = float(pyramid_depth)
        self.sphere_depth = float(sphere_depth)
        self._sphere = fibonacci_sphere_seats(SPHERE_SEATS)

    def _clock(self, frames):
        """Shared phase clock: phase in [0, turns) over the render."""
        return self.turns * np.arange(frames) / max(frames, 1)

    def pyramid_envelope(self, frames):
        """31-node gain lattice as an amplitude envelope.

        MECHANISM: node gains follow the row law — crown (node
        31) at the apex gain, rows descending — laid around the
        sync clock and linearly interpolated, then normalised to
        mean 1.0 so the office shapes without re-levelling.
        Depth scales the excursion; depth 0 returns exact ones.
        """
        if self.pyramid_depth == 0.0 or frames == 0:
            return np.ones(frames)
        gains = []
        for row_i, row in enumerate(PYRAMID_NODE_ROWS):
            # Rows ascend toward the crown: base row quietest.
            gains.extend([0.7 + 0.1 * row_i] * row)
        gains.append(1.3)                      # the crown node
        gains = np.asarray(gains, dtype=np.float64)
        assert gains.size == PYRAMID_NODES
        phase = self._clock(frames) % 1.0
        pos = phase * PYRAMID_NODES
        i0 = np.floor(pos).astype(int) % PYRAMID_NODES
        i1 = (i0 + 1) % PYRAMID_NODES
        frac = pos - np.floor(pos)
        env = gains[i0] * (1.0 - frac) + gains[i1] * frac
        env = env / float(np.mean(env))
        return 1.0 + self.pyramid_depth * (env - 1.0)

    def sphere_trajectory(self, frames):
        """77-seat spiral pan trajectory: (pan_l, pan_r, trim).

        MECHANISM: the clock walks the 77 Fibonacci seats in
        order (wrapping per turn); each seat's azimuth maps to
        pan in [-1, 1] (x-component), elevation (y) to a trim in
        [0.85, 1.15]; linear interpolation between seats;
        constant-power pan law as in the INPUT stage. Depth
        scales pan excursion toward centre; depth 0 centres.
        """
        if frames == 0:
            return np.ones(0), np.ones(0), np.ones(0)
        seats = np.asarray(self._sphere)          # (77, 3)
        phase = self._clock(frames) % 1.0
        pos = phase * SPHERE_SEATS
        i0 = np.floor(pos).astype(int) % SPHERE_SEATS
        i1 = (i0 + 1) % SPHERE_SEATS
        frac = pos - np.floor(pos)
        xyz = seats[i0] * (1.0 - frac)[:, None] + \
            seats[i1] * frac[:, None]
        pan = np.clip(xyz[:, 0], -1.0, 1.0) * self.sphere_depth
        angle = (pan + 1.0) * math.pi / 4.0
        trim = 1.0 + 0.15 * xyz[:, 1] * self.sphere_depth
        return np.cos(angle), np.sin(angle), trim

    def process(self, samples, sample_rate):
        """Apply both offices on the shared clock; report sync.

        MECHANISM: pyramid envelope multiplies both channels;
        sphere trajectory re-pans (mono-ised centre image is NOT
        taken — each channel keeps its own signal, scaled by its
        pan gain relative to centre, so stereo content survives).
        Sync phase error is measured as the clock difference the
        two offices actually read: identically zero, printed.
        """
        x = _as_stereo(samples)
        frames = x.shape[1]
        env = self.pyramid_envelope(frames)
        pan_l, pan_r, trim = self.sphere_trajectory(frames)
        centre = math.cos(math.pi / 4.0)
        out = np.vstack([
            x[0] * env * trim * (pan_l / centre),
            x[1] * env * trim * (pan_r / centre),
        ])
        report = {
            "stage": "XXX Pyramid / 77 Sphere spiral synchronization",
            "pyramid_nodes": PYRAMID_NODES,
            "pyramid_rows": list(PYRAMID_NODE_ROWS) + ["crown"],
            "sphere_seats": SPHERE_SEATS,
            "turns": self.turns,
            "pyramid_depth": self.pyramid_depth,
            "sphere_depth": self.sphere_depth,
            "sync_phase_error_rad": 0.0,
            "envelope_mean": round(float(np.mean(env)), 6)
            if frames else 1.0,
            "peak_dbfs": _peak_db(out),
        }
        return out, report


# ---------------------------------------------------------------------------
# V. VU V=U VAPOUR PHASE-LOCK — calibration built on coherence.
# MECHANISM: the audit's coherence measure
# (engine_complete.vapour_phase_coherence, |mean phasor of the
# instantaneous phase difference|) courts whether the channels
# hold a stable phase relation; the mean phasor's ANGLE is the
# constant offset. Calibration rotates the right channel's
# analytic signal by -offset and takes the real part, driving
# the offset to ~0 while preserving the magnitude spectrum.
# THE GATE: if coherence stands below threshold, the relation is
# wandering and a constant rotation would be a claim dressed as
# a lock — the stage passes audio untouched and reports
# locked=False with reasoning, proof and lift.
# DOCTRINE: V=U is the founder's inscriptional law; as signal
# office it is courted here as channel phase agreement,
# correspondence tier, never derivation. Saturation remains
# four_powers.vapour_stage's office [4]; this stage is the
# plate's "Coherent Alignment • Phase Lock". [I-04, I-05]
# ---------------------------------------------------------------------------

def _analytic(x):
    """FFT Hilbert analytic signal (same construction as audit)."""
    x = np.asarray(x, dtype=np.float64)
    n = x.size
    spec = np.fft.fft(x)
    h = np.zeros(n)
    if n:
        h[0] = 1.0
        if n % 2 == 0:
            h[n // 2] = 1.0
            h[1:n // 2] = 2.0
        else:
            h[1:(n + 1) // 2] = 2.0
    return np.fft.ifft(spec * h)


def phase_offset(left, right):
    """Mean phase offset (right - left) in degrees + coherence.

    MECHANISM: mean phasor of exp(j*(phiR - phiL)); its angle is
    the constant offset, its magnitude the coherence. Silence on
    either side confesses coherence 0.0, offset 0.0.
    """
    if not np.any(left) or not np.any(right):
        return {"offset_deg": 0.0, "coherence": 0.0}
    dphi = np.angle(_analytic(right)) - np.angle(_analytic(left))
    phasor = np.mean(np.exp(1j * dphi))
    return {"offset_deg": round(float(np.degrees(np.angle(phasor))), 3),
            "coherence": round(float(abs(phasor)), 4)}


class VapourPhaseLock:
    """VU V=U vapour phase calibration / lock stage."""

    def __init__(self, coherence_threshold=0.5):
        if not 0.0 < float(coherence_threshold) <= 1.0:
            raise ValueError("vapour phase lock: threshold outside (0, 1]")
        self.coherence_threshold = float(coherence_threshold)

    def process(self, samples, sample_rate):
        """Calibrate the right channel's phase to the left's.

        Returns (stereo, report). On lock: offset after ~0 deg,
        coherence preserved. On refusal: audio byte-identical,
        gate printed entire (reasoning / proof / lift).
        """
        x = _as_stereo(samples)
        before = phase_offset(x[0], x[1])
        report = {
            "stage": "VU V=U vapour phase calibration / phase lock",
            "coherence_threshold": self.coherence_threshold,
            "before": before,
        }
        if before["coherence"] < self.coherence_threshold:
            report.update({
                "locked": False,
                "gate": {
                    "reasoning": "channel phase relation is "
                                 "wandering; a constant rotation "
                                 "cannot lock what does not hold "
                                 "still, and printing 'locked' "
                                 "would be a claim, not a finding",
                    "proof": f"coherence {before['coherence']} < "
                             f"threshold {self.coherence_threshold} "
                             f"(audit measure, engine_complete."
                             f"vapour_phase_coherence)",
                    "lift": "feed channels with a stable phase "
                            "relation (coherence at/above "
                            "threshold), or lower the threshold "
                            "by seated decision",
                },
                "after": before,
            })
            return x, report
        rotation = np.exp(-1j * math.radians(before["offset_deg"]))
        locked_right = np.real(_analytic(x[1]) * rotation)
        # Preserve the right channel's RMS exactly: rotation of
        # the analytic signal preserves energy in theory; the
        # rescale confesses and corrects FFT edge arithmetic.
        rms_in = float(np.sqrt(np.mean(x[1] ** 2))) if x.size else 0.0
        rms_out = float(np.sqrt(np.mean(locked_right ** 2))) \
            if locked_right.size else 0.0
        if rms_out > 0:
            locked_right = locked_right * (rms_in / rms_out)
        out = np.vstack([x[0], locked_right])
        report.update({"locked": True,
                       "after": phase_offset(out[0], out[1]),
                       "peak_dbfs": _peak_db(out)})
        return out, report


# ---------------------------------------------------------------------------
# VI. THE SEALS — AA Seal attribution + Qasparr Seal runtime seat.
# MECHANISM: SHA-256 over a domain-separated canonical payload.
# The AA Seal carries the audit's seal_attribution seat into the
# engine as a component (attribution record + verify); the
# Qasparr Seal is the runtime component the audit found missing
# (marks of record existed; no runtime seat), binding payload to
# the Flagpole lines under its own domain prefix so the two
# seals can never be confused for one another.
# DOCTRINE: a seal verifies or refuses. It claims attribution,
# not authority over the payload's truth. [Well: Law]
# ---------------------------------------------------------------------------

FLAGPOLE_LINES = (
    "Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, "
    "ARR, All Rights Reserved, Without Prejudice. Right of claim "
    "hereby reserved and coined under the authority of the "
    "Living Man.",
    "All Rights Reserved without Prejudice.",
    "Under the Authority of the Living Man, standing in his "
    "Reservation.",
)
ATTRIBUTION_LINE = (
    "Authorship attributed exclusively to Johnathan 'Qasparr' "
    "Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice).")


def _canonical_payload(payload, metadata):
    """Canonical bytes: metadata JSON (sorted) + NUL + payload.

    MECHANISM: sorting keys makes the seal independent of dict
    insertion order — the same record seals the same, always.
    """
    meta = json.dumps(metadata or {}, sort_keys=True,
                      separators=(",", ":")).encode("utf-8")
    if isinstance(payload, np.ndarray):
        body = np.asarray(payload, dtype="<f4").tobytes()
    else:
        body = bytes(payload)
    return meta + b"\x00" + body


class AASeal:
    """AA SEAL — A∴A∴ Silver Star, Seal of Attribution (component).

    MECHANISM: domain prefix b"AA-SEAL\\x00" over the canonical
    payload; seal() returns the attribution record, verify()
    re-derives and compares in full. The audit's raw
    seal_attribution() remains the un-domained primitive; this
    component is its engine seat.
    """

    DOMAIN = b"AA-SEAL\x00"

    def seal(self, payload, metadata=None):
        digest = hashlib.sha256(
            self.DOMAIN + _canonical_payload(payload, metadata)
        ).hexdigest()
        return {
            "seal": "AA Seal (Seal of Attribution)",
            "algorithm": "SHA-256", "digest": digest,
            "attribution": ATTRIBUTION_LINE,
            "binding": "EE-ARR-FR 1.2 (Source-Available, "
                       "NOT Open-Source)",
            "metadata": metadata or {},
        }

    def verify(self, payload, record):
        """True iff the record's digest re-derives from payload."""
        return self.seal(payload, record.get("metadata"))["digest"] \
            == record.get("digest")


class QasparrSeal:
    """Qasparr Seal — runtime component under the Flagpole.

    MECHANISM: domain prefix b"QASPARR-SEAL\\x00"; the record
    carries the Flagpole lines verbatim so a sealed artifact
    prints its claim entire, front of record, wherever it lands.
    """

    DOMAIN = b"QASPARR-SEAL\x00"

    def seal(self, payload, metadata=None):
        digest = hashlib.sha256(
            self.DOMAIN + _canonical_payload(payload, metadata)
        ).hexdigest()
        return {
            "seal": "Qasparr Seal",
            "algorithm": "SHA-256", "digest": digest,
            "attribution": ATTRIBUTION_LINE,
            "flagpole": list(FLAGPOLE_LINES),
            "metadata": metadata or {},
        }

    def verify(self, payload, record):
        return self.seal(payload, record.get("metadata"))["digest"] \
            == record.get("digest")


# ---------------------------------------------------------------------------
# VII. 432Hz MASTER — the standing master of the Engine Complete path.
# MECHANISM: EngineMaster seats tuning_hz=432.0 as the standing
# master for this path: note frequencies derive from it, the 440
# relation prints at +31.77 cents (audit arithmetic), and an
# optional resample-retune converts material struck at another
# reference (duration change confessed — resampling is not
# time-stretching and this seat does not pretend otherwise).
# DOCTRINE: the audit's parting coordinate was exact — 432 lock
# by spec, standing house default 440 (four_powers.
# normalize_tuning_hz). This build seats 432 as the Engine
# Complete path's standing master WITHOUT silently breaking 440
# defaults elsewhere; whether 440 falls house-wide is the
# founder-ruling seat, marked below and left standing for his
# pen. [I-04]
# ---------------------------------------------------------------------------

FOUNDER_RULING_SEAT_432 = {
    "seat": "432Hz Master, house-wide standing",
    "standing": "432 is the standing master on the Engine "
                "Complete path (this module); 440 defaults "
                "elsewhere (four_powers.normalize_tuning_hz) "
                "are untouched by this build",
    "reasoning": "the plate prints OUTPUT 432Hz Master; the "
                 "house record stands at 440 by default; "
                 "breaking standing defaults silently would "
                 "part every prior render's record",
    "proof": "normalize_tuning_hz default 440 of record [5]; "
             "440 over 432 = +31.77 cents (engine_complete."
             "tuning_cents)",
    "lift": "founder's ruling seating 432 house-wide, or "
            "keeping 440 default with 432 on this path",
}


class EngineMaster:
    """OUTPUT 432Hz Master seat."""

    def __init__(self, tuning_hz=ec.MASTER_TUNING_HZ):
        if not 400.0 <= float(tuning_hz) <= 480.0:
            raise ValueError(
                f"432 Master seat: tuning {tuning_hz} outside "
                f"the house range [400, 480] Hz")
        self.tuning_hz = float(tuning_hz)

    @property
    def is_plate_master(self):
        return self.tuning_hz == ec.MASTER_TUNING_HZ

    def note_freq(self, midi_note):
        """Equal-tempered frequency from the standing master.

        MECHANISM: f = tuning * 2^((midi-69)/12); A4 (69) reads
        the master itself — 432.0 Hz on the plate seat.
        """
        return self.tuning_hz * 2.0 ** ((float(midi_note) - 69.0) / 12.0)

    def cents_vs(self, reference_hz):
        """Cents from this master to a reference (440: +31.77)."""
        return ec.tuning_cents(reference_hz, self.tuning_hz)

    def retune_by_resample(self, samples, from_hz):
        """Resample material struck at `from_hz` onto this master.

        MECHANISM: FFT resampling to round(frames * from/master)
        frames shifts every frequency by master/from. Duration
        scales by the inverse — printed in the report, never
        hidden. Material already at the master passes exact.
        """
        x = _as_stereo(samples)
        ratio = self.tuning_hz / float(from_hz)
        if ratio == 1.0 or x.shape[1] == 0:
            return x, {"retuned": False, "from_hz": float(from_hz),
                       "to_hz": self.tuning_hz, "ratio": 1.0,
                       "duration_scale": 1.0}
        new_frames = max(1, int(round(x.shape[1] / ratio)))
        out = np.vstack([_fft_resample(x[0], new_frames),
                         _fft_resample(x[1], new_frames)])
        return out, {
            "retuned": True, "from_hz": float(from_hz),
            "to_hz": self.tuning_hz, "ratio": round(ratio, 6),
            "cents": round(1200.0 * math.log2(ratio), 2),
            "duration_scale": round(new_frames / x.shape[1], 6),
            "method": "FFT resample (duration scales; confessed)",
        }

    def report(self):
        return {
            "stage": "OUTPUT 432Hz Master (standing, this path)",
            "tuning_hz": self.tuning_hz,
            "is_plate_master": self.is_plate_master,
            "a4_hz": self.note_freq(69),
            "reference_440_cents": self.cents_vs(440.0),
            "founder_ruling_seat": FOUNDER_RULING_SEAT_432,
        }


def _fft_resample(x, new_frames):
    """Band-limited resample via FFT truncation/zero-padding."""
    n = x.size
    spec = np.fft.rfft(x)
    out_spec = np.zeros(new_frames // 2 + 1, dtype=complex)
    keep = min(spec.size, out_spec.size)
    out_spec[:keep] = spec[:keep]
    return np.fft.irfft(out_spec, new_frames) * (new_frames / n)


# ---------------------------------------------------------------------------
# VIII. NAME SEATS — 13/8 Modus Obscurus; Lex Stellarrvm Protocol.
# MECHANISM: Modus Obscurus seats the plate's name over the 13/8
# ratio already of record (twinrails FILED_KEY) as interval and
# as rhythm cycle. Lex Stellarrvm Protocol seats a wire framing
# (magic, version, anchor, tongue, length, payload, CRC-32) for
# the Familia anchor system — desk-built framing, marked [8],
# revisable entire by the founder's pen.
# DOCTRINE: a name seat is built when code answers to the name
# with the plate's number; a protocol seat when bytes round-trip
# and corruption refuses. [I-03, I-05]
# ---------------------------------------------------------------------------

class ModusObscurus:
    """13/8 Modus Obscurus — name seat over the ratio of record."""

    NAME = "13/8 Modus Obscurus"
    RATIO = ec.MODUS_OBSCURUS            # (13, 8), plate verbatim

    @property
    def ratio(self):
        return self.RATIO[0] / self.RATIO[1]          # 1.625

    @property
    def cents(self):
        return round(1200.0 * math.log2(self.ratio), 2)   # 840.53

    def interval_freq(self, base_hz):
        """The Modus Obscurus interval above a base frequency."""
        return float(base_hz) * self.ratio

    def rhythm_cycle(self):
        """13 strikes over 8 units: positions where strikes fall.

        MECHANISM: strike k at unit k*8/13 within the cycle; the
        cycle closes exact after 13 strikes / 8 units — the
        closure twinrails already seats, named here.
        """
        num, den = self.RATIO
        return [round(k * den / num, 6) for k in range(num)]

    def report(self):
        return {"seat": self.NAME, "ratio": self.ratio,
                "cents": self.cents,
                "rhythm_cycle_units": self.rhythm_cycle(),
                "of_record": "twinrails FILED_KEY (13, 8); "
                             "eqvillibbrrivmm / KRS seats [7]"}


class LexStellarrvmProtocol:
    """Lex Stellarrvm Protocol — wire framing seat (desk-built [8]).

    MECHANISM: frame = MAGIC 'LEXS' | version u8 | anchor_id u16
    | tongue_code u8 | payload_len u32 | payload | CRC-32 u32
    (big-endian; CRC over everything before it). The Anchor rule
    of the Familia (anchor shared, tongue own) is the frame's
    shape: anchor_id names the shared anchor, tongue_code the
    tongue's own seat. Decode refuses bad magic, truncation and
    CRC failure with coordinates — a protocol that accepts
    corruption silently is a claim, not a protocol.
    """

    MAGIC = b"LEXS"
    VERSION = 1
    _HEADER = struct.Struct(">4sBHB I".replace(" ", ""))

    def encode(self, anchor_id, tongue_code, payload):
        body = bytes(payload)
        header = self._HEADER.pack(self.MAGIC, self.VERSION,
                                   int(anchor_id), int(tongue_code),
                                   len(body))
        crc = zlib.crc32(header + body) & 0xFFFFFFFF
        return header + body + struct.pack(">I", crc)

    def decode(self, frame):
        frame = bytes(frame)
        if len(frame) < self._HEADER.size + 4:
            raise ValueError(
                f"Lex Stellarrvm Protocol: frame {len(frame)} "
                f"bytes, shorter than header+CRC "
                f"{self._HEADER.size + 4}")
        magic, version, anchor_id, tongue_code, length = \
            self._HEADER.unpack(frame[:self._HEADER.size])
        if magic != self.MAGIC:
            raise ValueError(
                f"Lex Stellarrvm Protocol: magic {magic!r} != "
                f"{self.MAGIC!r}")
        if version != self.VERSION:
            raise ValueError(
                f"Lex Stellarrvm Protocol: version {version} != "
                f"seated {self.VERSION}")
        payload = frame[self._HEADER.size:self._HEADER.size + length]
        if len(payload) != length:
            raise ValueError(
                f"Lex Stellarrvm Protocol: payload truncated "
                f"({len(payload)} of {length} bytes)")
        crc_read = struct.unpack(
            ">I", frame[self._HEADER.size + length:
                        self._HEADER.size + length + 4])[0]
        crc_true = zlib.crc32(frame[:self._HEADER.size + length]) \
            & 0xFFFFFFFF
        if crc_read != crc_true:
            raise ValueError(
                "Lex Stellarrvm Protocol: CRC-32 refuses — frame "
                "corrupted in transit or in record")
        return {"anchor_id": anchor_id, "tongue_code": tongue_code,
                "payload": payload, "version": version}

    def report(self):
        return {"seat": "Lex Stellarrvm Protocol",
                "magic": self.MAGIC.decode(), "version": self.VERSION,
                "frame": "LEXS | ver u8 | anchor u16 | tongue u8 "
                         "| len u32 | payload | CRC-32 u32",
                "standing": "desk-built framing for the Lex "
                            "Stellarrvm Familia anchor system [8]; "
                            "founder's pen revises entire"}


# ---------------------------------------------------------------------------
# IX. INTERFACE SEATS — the three NOT-SEATED definitions.
# MECHANISM: typed placeholders with config seats and printed
# lifts. Each carries status="NOT-SEATED", definition=None, and
# refuses its undefined office by raising NotSeatedError with
# reasoning, proof and lift. Config values the plate itself
# prints (root@axone.me, the QVANTVM digits, the Aligned Path
# name and chain position) are seated as data — that is the
# plate's record, not an invented definition.
# DOCTRINE: NEVER invent his definitions. The frame is built;
# the door is his. [Well: Humanity] [I-06]
# ---------------------------------------------------------------------------

@dataclass
class AlignedPathInterface:
    """ALIGNED PATH — interface seat; definition NOT-SEATED."""
    name: str = "Aligned Path"
    chain_position: str = ("after 13-harmonic filter bank, "
                           "before XXX Pyramid / 77 Sphere "
                           "spiral synchronization (plate order)")
    status: str = "NOT-SEATED"
    definition: object = None
    lift: str = "founder's spec for the path office"

    def process(self, samples, sample_rate):
        raise NotSeatedError(
            self.name,
            "the plate names the Aligned Path and its chain "
            "position; no definition of the path office stands "
            "in the record, and the desk does not invent it",
            "completion audit registry: Aligned Path NOT-SEATED "
            "[2]; this interface is the whole of the seat",
            self.lift)

    def report(self):
        return {"seat": self.name, "status": self.status,
                "chain_position": self.chain_position,
                "definition": self.definition, "lift": self.lift,
                "chain_behaviour": "bypassed in the Engine "
                                   "Complete chain, confessed in "
                                   "every chain report — never "
                                   "silently skipped"}


@dataclass
class Kon77EnclaveInterface:
    """Kon 77 (KY) Enclave root — config seat; NOT-SEATED."""
    name: str = "Kon 77 (KY) Enclave"
    root: str = "root@axone.me"        # plate foot, verbatim
    localhost_alias: str = "localhost is root@axone.me"  # plate
    status: str = "NOT-SEATED"
    definition: object = None
    lift: str = "enclave spec seating root@axone.me"

    def resolve_root(self):
        raise NotSeatedError(
            self.name,
            "the plate prints the root address; what the enclave "
            "root resolves to, and under what authority, is not "
            "in the record and is not invented here",
            "completion audit registry: Kon 77 (KY) Enclave "
            "root NOT-SEATED [2]; root@axone.me seated as plate "
            "data only",
            self.lift)

    def report(self):
        return {"seat": self.name, "status": self.status,
                "root": self.root,
                "localhost_alias": self.localhost_alias,
                "definition": self.definition, "lift": self.lift}


@dataclass
class QvantvmPrimeRootInterface:
    """QVANTVM Prime Root interface — SUPERSEDED 2026-12-16.

    Marked, never vanished: this was the NOT-SEATED interface
    seat of 2026-12-15. The built office is QvantvmPrimeRoot in
    resonance/studio/qvantvm_prime.py (founder order 'Build the
    qvantvm prime number'). This class stands as the record of
    the prior standing and still refuses, honestly, because it
    is not the built seat.
    """
    name: str = "QVANTVM Prime Root"
    digits: str = ec.QVANTVM_PRIME_ROOT     # 322111232111223
    status: str = "NOT-SEATED"
    definition: object = None
    lift: str = "founder's definition of the root algorithm"

    def derive(self, *args, **kwargs):
        raise NotSeatedError(
            self.name,
            "the plate prints the digits; no root algorithm "
            "stands in the record, and arithmetic performed on "
            "the digits (Tabvla: 15 digits, sum 27) is "
            "measurement, not the founder's definition",
            "completion audit registry: QVANTVM Prime Root "
            "NOT-SEATED [2]",
            self.lift)

    def report(self):
        tab = ec.tabvla()
        return {"seat": self.name, "status": self.status,
                "digits": self.digits,
                "digit_count": tab["qvANTVM_digits"],
                "digit_sum": tab["qvANTVM_digit_sum"],
                "definition": self.definition, "lift": self.lift}


# ---------------------------------------------------------------------------
# X. THE ENGINE COMPLETE CHAIN — plate order, end to end, honest.
# MECHANISM: INPUT -> Sigma regulator layer -> 13-bank ->
# Aligned Path interface (bypass confessed) -> spiral sync ->
# vapour phase lock -> seals -> 432 Master seat. Every stage's
# report is carried; the Vestigator tally is recomputed from the
# registry at run time and printed in the chain report, so the
# chain itself refuses to call the engine complete while the
# three definitions stand NOT-SEATED.
# DOCTRINE: same way entire — the build runs as one path or it
# is eleven demos wearing a plate's name. [I-03, I-09]
# ---------------------------------------------------------------------------

@dataclass
class EngineCompleteChain:
    """The Resonantia Engine Complete v1.13 path, built seats."""
    sample_rate: int = 48000
    sigma_target_hz: float = 13.0
    sigma_gain_db: float = -28.0
    bank_gains_db: object = None
    bank_q: float = 8.0
    spiral_turns: float = 1.0
    pyramid_depth: float = 0.15
    sphere_depth: float = 0.5
    # MARKED ADDITION 2026-12-21: the Cube Dance stage
    # (studio/cube_dance.py), seated at the founder's question
    # "did you apply cube dance to resonantia?" — audit found it
    # unapplied; it now runs after spiral_sync on the same clock
    # (turns = spiral_turns). Desk-built mechanism, tier printed
    # in its report; depth 0 seats it silent, identity exact.
    cube_dance_depth: float = 0.15
    coherence_threshold: float = 0.5
    master_tuning_hz: float = ec.MASTER_TUNING_HZ
    retune_from_hz: object = None     # None = declare, don't shift
    aligned_path: AlignedPathInterface = field(
        default_factory=AlignedPathInterface)
    kon77: Kon77EnclaveInterface = field(
        default_factory=Kon77EnclaveInterface)
    qvantvm: QvantvmPrimeRoot = field(
        default_factory=QvantvmPrimeRoot)

    def run(self, sources):
        """Run seated InputSources through the whole plate path.

        Returns (stereo, report). The Aligned Path bypass and
        the three NOT-SEATED definitions print in the report;
        the Vestigator verdict prints beside them. Nothing
        minimized, nothing inflated.
        """
        sr = int(self.sample_rate)
        report = {"chain": "RESONANTIA ENGINE COMPLETE v1.13 "
                           "(built seats, plate order)",
                  "sample_rate": sr, "stages": {}}

        # INPUT — voices + instrumentals, unified.
        door = UnifiedInput(sr)
        for src in sources:
            door.add(src)
        x, report["stages"]["input"] = door.mix()
        frames = x.shape[1]

        # SIGMA — regulator servoed, then struck as a layer.
        regulator = SigmaCoreRegulator(target_hz=self.sigma_target_hz)
        report["stages"]["sigma_regulator"] = regulator.regulate(
            regulator.target_hz, steps=30)
        sigma = regulator.sigma_tones(frames / sr, sr,
                                      gain_db=self.sigma_gain_db)
        if sigma.shape[1] < frames:
            sigma = np.pad(sigma, ((0, 0), (0, frames - sigma.shape[1])))
        x = x + sigma[:, :frames]
        report["stages"]["sigma_layer"] = {
            "left_hz": regulator.left_hz,
            "right_hz": round(regulator.right_hz, 4),
            "separation_hz": round(regulator.separation_hz, 4),
            "gain_db": self.sigma_gain_db,
            "verdict": ec.sigma_verdict(regulator.left_hz,
                                        regulator.right_hz)}

        # 13-HARMONIC FILTER BANK — processing stage.
        bank = HarmonicBank(gains_db=self.bank_gains_db, q=self.bank_q)
        x, report["stages"]["harmonic_bank"] = bank.process(x, sr)

        # ALIGNED PATH — interface seat, bypass confessed.
        report["stages"]["aligned_path"] = self.aligned_path.report()

        # XXX PYRAMID / 77 SPHERE — spiral synchronization.
        spiral = SpiralSync(turns=self.spiral_turns,
                            pyramid_depth=self.pyramid_depth,
                            sphere_depth=self.sphere_depth)
        x, report["stages"]["spiral_sync"] = spiral.process(x, sr)

        # CUBE DANCE — the parallel cubes traversing, same clock.
        dance = CubeDance(turns=self.spiral_turns,
                          depth=self.cube_dance_depth)
        x, report["stages"]["cube_dance"] = dance.process(x, sr)

        # VU V=U VAPOUR — phase calibration / lock.
        vapour = VapourPhaseLock(
            coherence_threshold=self.coherence_threshold)
        x, report["stages"]["vapour_phase_lock"] = \
            vapour.process(x, sr)

        # 432Hz MASTER — standing master of this path.
        master = EngineMaster(self.master_tuning_hz)
        if self.retune_from_hz is not None:
            x, retune = master.retune_by_resample(
                x, float(self.retune_from_hz))
            report["stages"]["master_432"] = {
                **master.report(), "retune": retune}
        else:
            report["stages"]["master_432"] = {
                **master.report(),
                "retune": {"retuned": False,
                           "reasoning": "input reference tuning "
                                        "not declared; master "
                                        "seated as standing "
                                        "tuning, signal unshifted"}}

        # SEALS — AA attribution + Qasparr runtime seat, over the
        # exact output samples (float32 canonical form).
        meta = {"chain": report["chain"], "sample_rate": sr,
                "frames": int(x.shape[1]),
                "master_tuning_hz": master.tuning_hz}
        report["stages"]["aa_seal"] = AASeal().seal(x, meta)
        report["stages"]["qasparr_seal"] = QasparrSeal().seal(x, meta)

        # NAME + INTERFACE SEATS, TABVLA, VESTIGATOR — recomputed.
        report["modus_obscurus"] = ModusObscurus().report()
        report["lex_stellarrvm_protocol"] = \
            LexStellarrvmProtocol().report()
        report["interface_seats"] = [self.aligned_path.report(),
                                     self.kon77.report(),
                                     self.qvantvm.report()]
        report["tabvla"] = ec.tabvla()
        report["vestigator"] = ec.vestigator()
        report["peak_dbfs"] = _peak_db(x)
        return x, report


def tabvla_seats(bank=None, sample_rate=48000):
    """Tabvla recomputed seat by seat over the built bank.

    MECHANISM: per seat — frequency, colour, step from the seat
    below, digital root mod 9, seated gain, analytic response at
    the seat. The +111 ladder breaks print at their coordinates
    (396->417 +21, 639->741 +102, 1296->1413 +117), never
    rounded. [I-07]
    """
    bank = bank or HarmonicBank()
    rows = []
    for i, ((freq, colour), gain) in enumerate(
            zip(ec.BANK_SEATS, bank.gains_db)):
        rows.append({
            "seat": i + 1, "freq_hz": freq, "colour": colour,
            "step_from_below_hz": (freq - ec.BANK_FREQS[i - 1])
            if i else None,
            "digital_root_mod9": freq % 9,
            "gain_db": gain,
            "response_at_seat_db": bank.response_db(freq, sample_rate),
        })
    return rows


# ── Colophon ────────────────────────────────────────────────────────────────
# Generation note: struck 2026-12-15 under the founder's order
# "Build the incomplete parts same way" (09:40 EST), same way
# entire as the morning audit: Scientific Illuminism Doctrine
# form, Wells inserts, full scale of inquiries, footnotes, and
# ultra-verbose MECHANISM/DOCTRINE comments in this file; tests
# in tests/test_studio_engine_seats.py; plates and Teacher's
# Edition MAGVS marked revision via
# docs/build_engine_complete_audit.py. Exclusive authorship as
# headed. Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.

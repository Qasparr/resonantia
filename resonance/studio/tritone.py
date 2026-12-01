#!/usr/bin/env python3
# =============================================================================
# RESONANTIA — studio/tritone.py — the tritone seat: the octave's
# antipode and inversion's fixed point, seated in the Python studio
# as a small sworn module of pitch-class and frequency relations.
#
# Epigraph: "...The tritone is the most symmetrical interval in
# music... A symmetry that never resolves..."
# — the caption of the found exhibit, the SACRED GEOMETRY plate
#   "THE GEOMETRY OF THE TRITONE" (Facebook, 30 November 2026);
#   the exhibit is seated at pontifex/research/found-exhibits/
#   EXHIBIT-tritone-plate.md, and its source link is its credit.
#
# 93.
# Date: Sol in 9° 23' Sagittarius (249° 23'), Luna in 13° 27'
#   Virgo (163° 27'), dies Martis, Moon 10 / Day 5 of 28,
#   Anno V:xii e.n.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe,
# ARR — All Rights Reserved, Without Prejudice.
# Method of Science, Aim of Religion — Scientific Illuminism.
#
# SCIENTIFIC ILLUMINISM — hypothesis → method → observation → result:
#   Hypothesis: that the studio, which seats the transform
#     (studio/fourier.py), the field operator (studio/nabla.py),
#     the pitch-path law (studio/pitch_path.py) and the waveguide
#     body (studio/waveguide.py), holds no seat for INTERVAL
#     SYMMETRY — and that the one hard mechanism on the founder's
#     tritone plate, the interval that is the octave's antipode
#     and inversion's fixed point, is a true missing instrument:
#     a dyad at the tritone is the only dyad an inversion can
#     hold pointwise, and the directed tritone is the only
#     non-trivial directed interval equal to its own inversion.
#   Method: state the four fixed-point theorems in pitch-class
#     arithmetic (Z12) and in log-frequency, implement exactly
#     those relations and no others, validate every input by
#     name, and judge the module only by exhaustive checks over
#     the twelve pitch classes and by closed-form frequency
#     values known before any code runs.
#   Observation: the battery stands in tests/test_studio_tritone.py:
#     the antipode map is an involution with no fixed pitch class;
#     the self-inverse directed intervals are exactly {0, 6};
#     pointwise-fixing inversion indices exist for a dyad if and
#     only if the dyad is a tritone; the 432-field tritone reads
#     432·√2 = 610.940 Hz as a measurement (see LABEL HONESTY).
#   Result: this module. Nothing else in the studio was touched:
#     no pipeline wiring — the seat is a bench instrument, ready
#     for the work that calls it.
#
# LABEL HONESTY — READ FIRST: this module measures relations, it
# tunes nothing and renders nothing. The house field is 432 Hz,
# chosen and seated elsewhere; the plate's own pitch material is
# field-neutral (it speaks in semitones and ratios), and nothing
# here adopts the plate's framing (thresholds, chakras, the Eye)
# as mechanism — the audit (docs/THE-TRITONE-AUDIT.md) files that
# framing as DESCRIBED, and this module builds only on the part
# of the plate that is arithmetic: six semitones, the ratio √2 in
# equal temperament, the antipode, the fixed point. The √2 ratio
# is the EQUAL-TEMPERAMENT value: in just intonation the augmented
# 4th and diminished 5th are different ratios (45/32 and 64/45),
# and the module prints that seam rather than smoothing it —
# pitch-class functions below are temperament-free (they count
# semitones in Z12), frequency functions are equal-temperament
# by construction and say so.
#
# All Rights Reserved, Without Prejudice.
# "Live, Love, and let Love, Live."
# =============================================================================

"""The tritone: the octave's antipode and inversion's fixed point.

DOCTRINE — WHAT THE TRITONE IS, IN ARITHMETIC:
  In the twelve pitch classes (Z12), the tritone is the interval
of six semitones. Four theorems make it the symmetry seat of the
chromatic circle, and this module exists to hold exactly them:

  1. THE ANTIPODE. The translation x -> x + 6 (mod 12) is the
     unique non-identity translation of order two in Z12: applied
     twice it returns every pitch class to itself, and it fixes
     no pitch class — every note's tritone partner is a distinct
     note, diametrically opposite on the chromatic circle. The
     tritone is the octave's exact midpoint: 600 of its 1200
     cents.

  2. THE SELF-INVERSE INTERVAL. Inversion sends a directed
     interval of d semitones to 12 - d. The equation d = 12 - d
     (mod 12) has exactly two solutions, d = 0 (the unison) and
     d = 6 (the tritone). The tritone is the only non-trivial
     directed interval equal to its own inversion — inversion's
     fixed point among intervals.

  3. THE POINTWISE-FIXED DYAD. An inversion I_n(x) = (n - x)
     mod 12 fixes a pitch class pointwise only when n is even,
     and then it fixes exactly two: n/2 and n/2 + 6 — an
     antipodal pair. So a dyad whose two members are BOTH held
     pointwise by one inversion exists if and only if the dyad
     is a tritone. (Every dyad is swapped by the inversion about
     its own midpoint; that is true of all dyads and is not the
     seat's claim. The claim is the pointwise hold, and it is
     the tritone's alone.)

  4. THE EQUAL DIVISION. The tritone's ratio r = √2 is the
     unique ratio with r = 2 / r: the interval from f to f·√2
     and the interval from f·√2 up to the octave 2f are the
     same interval. The tritone is the only interval that
     divides the octave into two equal parts — theorem 2 read
     in frequency. (In log-frequency, inversion about a centre
     c sends f to c^2 / f; a tritone dyad is swapped by the
     inversion about its own geometric mean, f·2^(1/4).)

WHAT THIS MODULE DOES NOT DO:
  It does not spell notes (resonance/core/notes.py owns spelling),
  does not analyse audio, and does not rule on the plate's
  historical or metaphysical claims — the audit document carries
  those verdicts. It holds the arithmetic, sworn by exhaustion
  over Z12 and by closed forms in frequency.

MECHANISM: pure functions, no state, no audio. Pitch-class
functions take integer pitch classes (any octave — values are
read mod 12) and integer inversion indices 0..11. Frequency
functions take positive finite Hertz and work in equal
temperament: a tritone is the factor 2^(6/12) = √2 exactly.
"""

from __future__ import annotations

import math
from typing import Dict, FrozenSet, Iterable, List, Tuple

# ---------------------------------------------------------------------
# CONSTANTS — named, with their provenance.
#
# MECHANISM: the semitone count and the cent count are the
# definitions of the interval in twelve-tone equal temperament;
# the ratio is DERIVED (2^(6/12)), not assumed — the module
# computes it from the semitone count so the two can never drift
# apart. The house field constant names the studio's seated
# field; it is a measuring origin, not a claim about the plate.
# ---------------------------------------------------------------------

TRITONE_SEMITONES = 6
TRITONE_CENTS = 600.0
TRITONE_RATIO = 2.0 ** (TRITONE_SEMITONES / 12.0)  # = sqrt(2)
HOUSE_FIELD_HZ = 432.0

# The just-intonation seam, printed not smoothed (see the header):
# in 5-limit just intonation the augmented 4th is 45/32
# (590.22 cents) and the diminished 5th is 64/45 (609.78 cents) —
# two different ratios where equal temperament has the one √2.
JUST_AUGMENTED_FOURTH = 45.0 / 32.0
JUST_DIMINISHED_FIFTH = 64.0 / 45.0


class TritoneError(ValueError):
    """A refusal of the tritone seat, named at its coordinate."""


# ---------------------------------------------------------------------
# VALIDATION — every refusal by name, per house law.
# ---------------------------------------------------------------------

def _pitch_class(value: int, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise TritoneError(
            f"{name}: a pitch class must be an integer, "
            f"got {type(value).__name__}")
    return value % 12


def _inversion_index(value: int) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise TritoneError(
            f"index: an inversion index must be an integer, "
            f"got {type(value).__name__}")
    if not 0 <= value <= 11:
        raise TritoneError(
            f"index: an inversion index runs 0..11, got {value}")
    return value


def _frequency(value: float, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TritoneError(
            f"{name}: a frequency must be a real number, "
            f"got {type(value).__name__}")
    freq = float(value)
    if not math.isfinite(freq) or freq <= 0.0:
        raise TritoneError(
            f"{name}: a frequency must be positive and finite, "
            f"got {value!r}")
    return freq


def _dyad(dyad: Iterable[int]) -> FrozenSet[int]:
    members = frozenset(
        _pitch_class(pc, "dyad") for pc in dyad)
    if len(members) != 2:
        raise TritoneError(
            f"dyad: a dyad holds exactly two distinct pitch "
            f"classes, got {sorted(members)}")
    return members


# ---------------------------------------------------------------------
# THE ANTIPODE — theorem 1.
# ---------------------------------------------------------------------

def antipode(pitch_class: int) -> int:
    """The pitch class a tritone away: (pc + 6) mod 12.

    MECHANISM: the unique order-two translation of Z12. Applying
    it twice is the identity; it has no fixed pitch class.
    """
    return (_pitch_class(pitch_class, "pitch_class")
            + TRITONE_SEMITONES) % 12


def is_antipodal(a: int, b: int) -> bool:
    """True iff a and b stand a tritone apart."""
    return (_pitch_class(a, "a") - _pitch_class(b, "b")) % 12 \
        == TRITONE_SEMITONES


def interval_class(a: int, b: int) -> int:
    """The interval class of a dyad: min(d, 12 - d), d in Z12.

    MECHANISM: the unordered interval size, 0..6. The tritone is
    interval class 6 — the only class equal to its own complement
    (12 - 6 = 6), which is why augmented 4th and diminished 5th
    spellings land on the one class in equal temperament.
    """
    d = (_pitch_class(b, "b") - _pitch_class(a, "a")) % 12
    return min(d, 12 - d)


def is_tritone_dyad(dyad: Iterable[int]) -> bool:
    """True iff the dyad's two pitch classes are antipodal."""
    a, b = sorted(_dyad(dyad))
    return is_antipodal(a, b)


# ---------------------------------------------------------------------
# INVERSION — theorems 2 and 3.
# ---------------------------------------------------------------------

def invert_pitch_class(pitch_class: int, index: int) -> int:
    """I_index(pc) = (index - pc) mod 12 — reflection of the circle.

    MECHANISM: the standard pitch-class inversion. The index
    names the reflection: pitch classes x with 2x = index
    (mod 12) are held pointwise; they exist only for even index.
    """
    n = _inversion_index(index)
    return (n - _pitch_class(pitch_class, "pitch_class")) % 12


def inversion_fixed_pitch_classes(index: int) -> Tuple[int, ...]:
    """The pitch classes an inversion holds pointwise.

    MECHANISM: solves 2x = index (mod 12). For odd index there
    is no solution — the axis falls between pitch classes and
    nothing is held. For even index the solutions are index/2
    and index/2 + 6: an antipodal pair, always a tritone apart.
    This is theorem 3's engine.
    """
    n = _inversion_index(index)
    if n % 2 == 1:
        return ()
    return (n // 2, n // 2 + TRITONE_SEMITONES)


def invert_dyad(dyad: Iterable[int], index: int) -> FrozenSet[int]:
    """The image of a dyad under an inversion, as a set."""
    n = _inversion_index(index)
    return frozenset(
        invert_pitch_class(pc, n) for pc in _dyad(dyad))


def pointwise_fixing_indices(dyad: Iterable[int]) -> List[int]:
    """Inversion indices that hold BOTH members of a dyad pointwise.

    MECHANISM: brute force over the twelve inversions, by the
    theorem's own definition. The result is non-empty if and
    only if the dyad is a tritone (theorem 3): for the dyad
    {x, x + 6} the single index is 2x (mod 12) — the one axis
    that passes through both of the dyad's notes, since holding
    x pointwise wants index 2x and holding x + 6 wants
    2x + 12, the same index read mod 12.
    """
    members = _dyad(dyad)
    return [n for n in range(12)
            if all(invert_pitch_class(pc, n) == pc
                   for pc in members)]


def directed_interval(a: int, b: int) -> int:
    """The directed interval a -> b in semitones, 0..11."""
    return (_pitch_class(b, "b") - _pitch_class(a, "a")) % 12


def invert_directed_interval(interval: int) -> int:
    """The inversion of a directed interval: d -> (12 - d) mod 12."""
    if isinstance(interval, bool) or not isinstance(interval, int):
        raise TritoneError(
            f"interval: a directed interval must be an integer, "
            f"got {type(interval).__name__}")
    if not 0 <= interval <= 11:
        raise TritoneError(
            f"interval: a directed interval runs 0..11, "
            f"got {interval}")
    return (-interval) % 12


def self_inverse_directed_intervals() -> List[int]:
    """Directed intervals equal to their own inversion.

    MECHANISM: solves d = (12 - d) mod 12 over 0..11. The answer
    is exactly [0, 6] — the unison and the tritone (theorem 2).
    """
    return [d for d in range(12)
            if invert_directed_interval(d) == d]


# ---------------------------------------------------------------------
# SCALE MEMBERSHIP — the plate's T11, as arithmetic.
# ---------------------------------------------------------------------

def tritone_pairs(pitch_classes: Iterable[int]) -> List[Tuple[int, int]]:
    """All antipodal pairs inside a pitch-class set, sorted.

    MECHANISM: a pair (x, x + 6) with both members in the set,
    each pair returned once. This is the computable content of
    the claim that a scale 'contains' the tritone: the whole-tone
    collection holds 3 such pairs, the octatonic 4, the
    diminished-7th chord 2, the diatonic collection exactly 1.
    """
    members = {_pitch_class(pc, "pitch_classes")
               for pc in pitch_classes}
    pairs = {tuple(sorted((pc, antipode(pc))))
             for pc in members if antipode(pc) in members}
    return sorted(pairs)


# ---------------------------------------------------------------------
# FREQUENCY — theorem 4, equal temperament, printed as measure.
# ---------------------------------------------------------------------

def tritone_above_hz(freq_hz: float) -> float:
    """The frequency a tritone above: f · √2 (equal temperament)."""
    return _frequency(freq_hz, "freq_hz") * TRITONE_RATIO


def tritone_below_hz(freq_hz: float) -> float:
    """The frequency a tritone below: f / √2 (equal temperament)."""
    return _frequency(freq_hz, "freq_hz") / TRITONE_RATIO


def invert_frequency_hz(freq_hz: float, center_hz: float) -> float:
    """Inversion of a frequency about a centre: f -> c^2 / f.

    MECHANISM: reflection in log-frequency — the interval above
    the centre becomes the same interval below it. A tritone
    dyad (f, f·√2) is swapped by the inversion about its
    geometric mean f·2^(1/4) (theorem 4).
    """
    freq = _frequency(freq_hz, "freq_hz")
    center = _frequency(center_hz, "center_hz")
    return center * center / freq


def house_field_tritone() -> Dict[str, float]:
    """The tritone measured in the house field — a measurement.

    DOCTRINE: the field is 432 Hz, seated elsewhere as the
    house's tuning origin. This function REPORTS the field's
    tritone coordinates; it does not derive any doctrine from
    them. 432·√2 = 610.940 Hz (to three decimals); 432/√2 =
    305.470 Hz.
    """
    return {
        "field_hz": HOUSE_FIELD_HZ,
        "ratio": TRITONE_RATIO,
        "cents": TRITONE_CENTS,
        "above_hz": tritone_above_hz(HOUSE_FIELD_HZ),
        "below_hz": tritone_below_hz(HOUSE_FIELD_HZ),
    }

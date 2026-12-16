#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════════════
#  TEST_STUDIO_ENGINE_COMPLETE.PY — tests for the completion audit
#  instrument (resonance/studio/engine_complete.py).
#
#  "Method of Science, Aim of Religion."
#  XV day of December, Dies Martis, Sol in Sagittarius, Anno V:xii
#  e.n. (2026 e.v.) — 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#
#  MECHANISM: script-style tests in the house manner (each prints
#  "  ok: <name>"; failure raises). Run from repo root:
#      PYTHONPATH=. python3 tests/test_studio_engine_complete.py
#  Every test courts one plate seat or one audit law; tolerances
#  are stated where measurement, exact where arithmetic.
#
#  DOCTRINE: a test that cannot fail is a claim. The Vestigator
#  test therefore asserts the engine is NOT complete under the
#  current registry — if a future build seats every office, that
#  test must be revised by marked addition, and its failure will
#  be the announcement that completion arrived. [I-09, I-10]
#  MARKED REVISION 2026-12-15 (build order 09:40 EST): the
#  eleven parted offices were built in engine_seats.py; the
#  Vestigator test below now asserts BUILT 13 · NOT-SEATED 3,
#  still NOT complete — the three definitions are the founder's
#  pen. The morning assertion (BUILT 2) stands in git history,
#  marked, never vanished.
#
#  WELLS: [Measurement] estimators named in engine_complete.py.
#  [Law] attribution digest verified, never merely printed.
#  [Scripture] prove all things. [Hip-hop] the hook returns or
#  it doesn't. [Classical] ratio before name. [Humanity] confess
#  the parted seats in the same breath as the built ones.
#
#  FULL SCALE OF INQUIRIES: I-01..I-10 seated in
#  engine_complete.INQUIRIES; this file courts I-03, I-04, I-07,
#  I-09, I-10 mechanically.
#
#  FOOTNOTES: [1] Plate FB_IMG_1797344875061_23_qtto.jpg.
#  [2] Sigma default pipeline.py 200/213 Hz. [3] Solfeggio data
#  notes.py nine seats. [4] Vapour four_powers.py. [5] Tuning
#  normalize_tuning_hz default 440.
# ═══════════════════════════════════════════════════════════════════════════

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from resonance.studio import engine_complete as ec  # noqa: E402

SR = 48000


def tone(freq, seconds=1.0, amp=0.5, phase=0.0):
    """MECHANISM: pure sine at exact frequency. DOCTRINE: the
    monochord first — one ratio, no decoration. [Well: Classical]"""
    t = np.arange(int(SR * seconds)) / SR
    return amp * np.sin(2 * np.pi * freq * t + phase)


def t_bank_seats_frozen():
    # Plate arithmetic frozen: 13 seats, brightest center 5th.
    assert len(ec.BANK_FREQS) == 13
    assert ec.BANK_FREQS[4] == 528 == ec.BRIGHTEST_CENTER_HZ
    print("  ok: t_bank_seats_frozen")


def t_bank_measures_seat_energy():
    # A 528 tone must read ~0 dB at 528 and far below at 174.
    e = ec.bank_energies(tone(528), SR)
    assert e[528] > -1.0, e
    assert e[174] < -20.0, e
    print("  ok: t_bank_measures_seat_energy")


def t_bank_silence_floors():
    # Silence confesses the floor everywhere; no phantom energy.
    e = ec.bank_energies(np.zeros(SR), SR)
    assert all(v == -120.0 for v in e.values())
    print("  ok: t_bank_silence_floors")


def t_sigma_default_in_band():
    # House default 200/213 separates by exactly 13.0, band floor.
    v = ec.sigma_verdict(200.0, 213.0)
    assert v["separation_hz"] == 13.0 and v["in_band"]
    assert not ec.sigma_verdict(200.0, 240.0)["in_band"]
    print("  ok: t_sigma_default_in_band")


def t_phase_coherence_locked_and_wandering():
    # Identical channels lock at 1.0; quadrature wanders below.
    x = tone(432)
    assert ec.vapour_phase_coherence(x, x) > 0.99
    rng = np.random.default_rng(93)
    noise = rng.normal(0, 0.3, SR)
    assert ec.vapour_phase_coherence(x, noise) < 0.2
    print("  ok: t_phase_coherence_locked_and_wandering")


def t_tuning_cents_exact():
    # 440 over 432 = +31.77 cents; 432 over itself = 0.
    assert ec.tuning_cents(432.0) == 0.0
    assert abs(ec.tuning_cents(440.0) - 31.77) < 0.01
    print("  ok: t_tuning_cents_exact")


def t_seal_attribution_verifies():
    # Same payload, same seal; one byte changed, seal refuses.
    a = ec.seal_attribution(b"RESONANTIA ENGINE COMPLETE v1.13")
    b = ec.seal_attribution(b"RESONANTIA ENGINE COMPLETE v1.13")
    c = ec.seal_attribution(b"RESONANTIA ENGINE COMPLETE v1.14")
    assert a == b and a != c and len(a) == 64
    print("  ok: t_seal_attribution_verifies")


def t_tabvla_recomputes_plate():
    # Steps, breaks, roots, digit sum — exact arithmetic [I-07].
    t = ec.tabvla()
    assert t["steps_hz"] == [111, 111, 21, 111, 111, 102,
                             111, 111, 111, 111, 111, 117]
    assert len(t["step_breaks"]) == 3
    assert t["digital_roots_mod9"] == [3, 6, 0, 3, 6, 0, 3, 6, 0, 3, 6, 0, 0]
    assert t["qvANTVM_digits"] == 15 and t["qvANTVM_digit_sum"] == 27
    assert t["bank_sum_hz"] == 9963
    print("  ok: t_tabvla_recomputes_plate")


def t_vestigator_refuses_complete():
    # The audit law as code: NOT-SEATED definitions remain, so
    # no COMPLETE verdict — marked revision 2026-12-15, BUILT
    # 13 (eleven parted offices built in engine_seats.py),
    # NOT-SEATED 3 (founder's pen), PARTED 0.
    v = ec.vestigator()
    assert v["seats"] == 16 and not v["complete"]
    assert v["tally"] == {"BUILT": 14, "NOT-SEATED": 2}  # 2026-12-16 QVANTVM built
    assert all(lift for _, _, lift in v["remaining"])
    print("  ok: t_vestigator_refuses_complete")


def t_wells_and_inquiries_seated():
    # Expansion order: Wells + full inquiry scale in each file.
    assert len(ec.WELLS) == 6 and len(ec.INQUIRIES) == 10
    print("  ok: t_wells_and_inquiries_seated")


if __name__ == "__main__":
    for name, fn in sorted(dict(globals()).items()):
        if name.startswith("t_") and callable(fn):
            fn()
    print("10 engine-complete tests passed.")

# ── Colophon ────────────────────────────────────────────────────────────────
# Struck 2026-12-15 under the founder's expansion order. Exclusive
# authorship as headed. Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.

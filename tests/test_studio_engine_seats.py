#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════════════
#  TEST_STUDIO_ENGINE_SEATS.PY — tests for the built incomplete
#  Resonantia Engine seats (resonance/studio/engine_seats.py).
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
#      PYTHONPATH=. python3 tests/test_studio_engine_seats.py
#  Every built seat is courted by at least one test that can
#  fail: identity at zero settings, measured effect at seated
#  settings, refusal at the gates. Tolerances stated where
#  measurement, exact where arithmetic.
#
#  DOCTRINE: the three NOT-SEATED interface seats are tested for
#  REFUSAL — the test passes when the undefined office raises
#  with reasoning, proof and lift, because inventing the
#  founder's definitions would be the failure. The Vestigator
#  test asserts BUILT 13 · NOT-SEATED 3 and complete=False: the
#  day the founder seats the three definitions, that test's
#  failure is the announcement. [I-06, I-09, I-10]
#
#  WELLS: [Measurement] estimators named in engine_seats.py.
#  [Law] seals verify or refuse. [Scripture] prove all things.
#  [Hip-hop] the hook returns or it doesn't. [Classical] ratio
#  before name. [Humanity] the undefined door stays his.
#
#  FULL SCALE OF INQUIRIES: I-01..I-10 seated in
#  engine_complete.INQUIRIES; this file courts I-03, I-05, I-06,
#  I-07, I-09 mechanically.
#
#  FOOTNOTES: [1] Founder build order 2026-12-15 09:40 EST,
#  verbatim "Build the incomplete parts same way". [2] Audit of
#  record: docs/THE-RESONANTIA-ENGINE-COMPLETION-AUDIT-MAGVS.md.
#  [3] Sigma house pair pipeline.py 200/213 Hz at -28 dB.
#  [4] Vapour saturation four_powers.py; phase lock here.
#  [5] Tuning default 440 four_powers.normalize_tuning_hz,
#  untouched. [6] Pyramid 31 nodes pyramidasphere.py.
# ═══════════════════════════════════════════════════════════════════════════

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from resonance.studio import engine_complete as ec  # noqa: E402
from resonance.studio import engine_seats as es  # noqa: E402

SR = 48000


def tone(freq, seconds=0.5, amp=0.5, phase=0.0):
    """MECHANISM: pure sine at exact frequency. DOCTRINE: the
    monochord first — one ratio, no decoration. [Well: Classical]"""
    t = np.arange(int(SR * seconds)) / SR
    return amp * np.sin(2 * np.pi * freq * t + phase)


def rms(x):
    return float(np.sqrt(np.mean(np.asarray(x) ** 2)))


# --- I. Unified INPUT -------------------------------------------------------

def t_input_unifies_voice_and_instrumental():
    door = es.UnifiedInput(SR)
    door.add(es.InputSource("lead", "voice", tone(432), pan=0.0))
    door.add(es.InputSource("bed", "instrumental",
                            np.vstack([tone(216), tone(216)])))
    bus, report = door.mix()
    assert bus.shape == (2, SR // 2)
    assert [s["kind"] for s in report["sources"]] == \
        ["voice", "instrumental"]
    assert report["over_dbfs"] == 0.0
    print("  ok: t_input_unifies_voice_and_instrumental")


def t_input_pan_law_and_padding_confessed():
    door = es.UnifiedInput(SR)
    door.add(es.InputSource("left-voice", "voice", tone(440, 0.25),
                            pan=-1.0))
    door.add(es.InputSource("long-bed", "analog", tone(220, 0.5)))
    bus, report = door.mix()
    # Full-left mono: right channel carries only the centred bed.
    assert rms(bus[0]) > rms(bus[1])
    assert report["sources"][0]["padded_frames"] == SR // 4
    print("  ok: t_input_pan_law_and_padding_confessed")


def t_input_harmonic_source_and_refusals():
    src = es.harmonic_resonance_source(
        "bank-stack", ec.BANK_FREQS, 0.25, SR, amp=0.02)
    assert src.kind == "harmonic"
    door = es.UnifiedInput(SR).add(src)
    bus, report = door.mix()
    assert np.any(bus) and report["sources"][0]["kind"] == "harmonic"
    for bad in (lambda: es.UnifiedInput(SR).mix(),
                lambda: es.InputSource("x", "kazoo", tone(440)).validate(),
                lambda: es.InputSource("x", "voice", tone(440),
                                       pan=2.0).validate()):
        try:
            bad()
        except ValueError:
            pass
        else:
            raise AssertionError("INPUT refusal did not refuse")
    print("  ok: t_input_harmonic_source_and_refusals")


# --- II. Sigma Core Regulator ----------------------------------------------

def t_regulator_settles_from_above_band():
    reg = es.SigmaCoreRegulator(target_hz=22.0)
    report = reg.regulate(40.0, steps=80)
    assert report["settled"], report["final_separation_hz"]
    assert report["always_in_band_after_first_step"]
    print("  ok: t_regulator_settles_from_above_band")


def t_regulator_settles_from_below_and_holds_under_drift():
    reg = es.SigmaCoreRegulator(target_hz=13.0)
    report = reg.regulate(5.0, steps=80,
                          disturbances=[0.3] * 80)
    assert report["final_separation_hz"] <= 31.0
    assert report["final_separation_hz"] >= 13.0
    # Under constant +0.3 Hz/step drift the loop holds near the
    # band floor target instead of running away to the ceiling.
    assert report["final_separation_hz"] < 20.0
    print("  ok: t_regulator_settles_from_below_and_holds_under_drift")


def t_regulator_clamps_target_and_pair_confessed():
    reg = es.SigmaCoreRegulator(target_hz=99.0)
    assert reg.target_hz == 31.0 and reg.target_clamped
    left, right, row = reg.clamp_pair(200.0, 213.0)
    assert (left, right) == (200.0, 213.0) and not row["clamped"]
    left, right, row = reg.clamp_pair(200.0, 260.0)
    assert right - left == 31.0 and row["clamped"]
    tones = es.SigmaCoreRegulator().sigma_tones(0.25, SR)
    assert tones.shape == (2, SR // 4)
    print("  ok: t_regulator_clamps_target_and_pair_confessed")


# --- III. 13-harmonic bank --------------------------------------------------

def t_bank_all_thirteen_seats_colours_bound():
    bank = es.HarmonicBank()
    seats = bank.seats
    assert len(seats) == 13
    assert seats[9] == {"seat": 10, "freq_hz": 1074,
                        "colour": "Violet", "gain_db": 0.0}
    assert seats[12]["freq_hz"] == 1413
    assert seats[12]["colour"] == "White Gold"
    assert [s["colour"] for s in seats] == \
        [c for _, c in ec.BANK_SEATS]
    print("  ok: t_bank_all_thirteen_seats_colours_bound")


def t_bank_zero_gain_is_exact_identity():
    x = np.vstack([tone(528), tone(741)])
    out, _ = es.HarmonicBank().process(x, SR)
    assert np.array_equal(out, x)
    print("  ok: t_bank_zero_gain_is_exact_identity")


def t_bank_seat_gain_measured_at_seat():
    bank = es.HarmonicBank(gains_db={528: 12.0, 1413: -12.0})
    # Analytic court: +12 dB at 528, near 0 far away, -12 at 1413.
    assert abs(bank.response_db(528, SR) - 12.0) < 0.5
    assert abs(bank.response_db(1413, SR) + 12.0) < 0.5
    assert abs(bank.response_db(3000, SR)) < 1.0
    # Rendered court: a 528 tone grows; a 3000 tone barely moves.
    x = np.vstack([tone(528, 1.0), tone(528, 1.0)])
    out, report = bank.process(x, SR)
    assert rms(out[0, SR // 2:]) > 2.5 * rms(x[0, SR // 2:])
    assert report["response_at_seats_db"]["528"] > 11.0
    print("  ok: t_bank_seat_gain_measured_at_seat")


def t_bank_refuses_wrong_gain_count():
    try:
        es.HarmonicBank(gains_db=[0.0] * 9)
    except ValueError:
        pass
    else:
        raise AssertionError("9-gain bank did not refuse")
    print("  ok: t_bank_refuses_wrong_gain_count")


# --- IV. Spiral synchronization ---------------------------------------------

def t_spiral_counts_and_identity_at_zero_depth():
    assert es.PYRAMID_NODES == 31 and es.SPHERE_SEATS == 77
    assert len(es.fibonacci_sphere_seats()) == 77
    x = np.vstack([tone(432), tone(432)])
    out, report = es.SpiralSync(pyramid_depth=0.0,
                                sphere_depth=0.0).process(x, SR)
    # Zero depth: envelope exact ones; sphere centred (pan gains
    # equal centre law) — signal preserved to float precision.
    assert np.allclose(out, x, atol=1e-12)
    assert report["pyramid_nodes"] == 31
    assert report["sphere_seats"] == 77
    assert report["sync_phase_error_rad"] == 0.0
    print("  ok: t_spiral_counts_and_identity_at_zero_depth")


def t_spiral_offices_act_in_audio_path():
    x = np.vstack([tone(432, 1.0), tone(432, 1.0)])
    out, report = es.SpiralSync(turns=2.0).process(x, SR)
    assert not np.allclose(out, x)
    # Energy preserved in kind, not exploded: RMS within 3 dB.
    ratio_db = 20 * math.log10(rms(out) / rms(x))
    assert abs(ratio_db) < 3.0, ratio_db
    # Pan trajectory actually moves: courted on the trajectory
    # itself (quarter-window RMS balances coincide over full
    # cycles — measured, confessed, not the court's fault).
    pan_l, pan_r, trim = es.SpiralSync(turns=2.0).sphere_trajectory(SR)
    ratio = pan_l / pan_r
    assert ratio.max() > 1.5 and ratio.min() < 0.67
    env = es.SpiralSync(turns=2.0).pyramid_envelope(SR)
    assert env.max() > 1.0 > env.min()
    assert abs(float(np.mean(env)) - 1.0) < 0.01
    print("  ok: t_spiral_offices_act_in_audio_path")


# --- V. Vapour phase lock ---------------------------------------------------

def t_vapour_lock_calibrates_quadrature_offset():
    left = tone(432, 1.0)
    right = tone(432, 1.0, phase=math.pi / 2)
    before = es.phase_offset(left, right)
    assert abs(abs(before["offset_deg"]) - 90.0) < 2.0
    assert before["coherence"] > 0.99
    out, report = es.VapourPhaseLock().process(
        np.vstack([left, right]), SR)
    assert report["locked"]
    assert abs(report["after"]["offset_deg"]) < 2.0
    assert report["after"]["coherence"] > 0.99
    print("  ok: t_vapour_lock_calibrates_quadrature_offset")


def t_vapour_lock_refuses_wandering_phase_with_gate():
    rng = np.random.default_rng(93)
    x = np.vstack([tone(432, 1.0), rng.normal(0, 0.3, SR)])
    out, report = es.VapourPhaseLock().process(x, SR)
    assert not report["locked"]
    assert np.array_equal(out, x)          # untouched, confessed
    gate = report["gate"]
    assert gate["reasoning"] and gate["proof"] and gate["lift"]
    print("  ok: t_vapour_lock_refuses_wandering_phase_with_gate")


# --- VI. Seals ----------------------------------------------------------------

def t_aa_and_qasparr_seals_verify_and_part():
    payload = np.vstack([tone(528), tone(528)])
    aa, qp = es.AASeal(), es.QasparrSeal()
    rec_aa = aa.seal(payload, {"title": "Engine Complete v1.13"})
    rec_qp = qp.seal(payload, {"title": "Engine Complete v1.13"})
    assert aa.verify(payload, rec_aa)
    assert qp.verify(payload, rec_qp)
    # Domain separation: same payload, different seals.
    assert rec_aa["digest"] != rec_qp["digest"]
    # One sample changed: both refuse.
    tampered = payload.copy()
    tampered[0, 0] += 0.001
    assert not aa.verify(tampered, rec_aa)
    assert not qp.verify(tampered, rec_qp)
    assert "Flagpole of Claim and Coinage" in rec_qp["flagpole"][0]
    print("  ok: t_aa_and_qasparr_seals_verify_and_part")


# --- VII. 432 Master ----------------------------------------------------------

def t_master_432_standing_and_440_relation_printed():
    master = es.EngineMaster()
    assert master.tuning_hz == 432.0 and master.is_plate_master
    assert master.note_freq(69) == 432.0
    assert master.note_freq(81) == 864.0
    assert abs(master.cents_vs(440.0) - 31.77) < 0.01
    report = master.report()
    assert report["reference_440_cents"] == 31.77
    assert report["founder_ruling_seat"]["lift"]
    print("  ok: t_master_432_standing_and_440_relation_printed")


def t_master_retune_by_resample_shifts_pitch_confessed():
    x = np.vstack([tone(440, 1.0), tone(440, 1.0)])
    out, row = es.EngineMaster().retune_by_resample(x, 440.0)
    assert row["retuned"] and abs(row["cents"] + 31.77) < 0.01
    assert out.shape[1] > x.shape[1]        # duration scales up
    energies = ec.bank_energies(out, SR)
    # Energy moved off 440 toward the master neighbourhood:
    # exact-frequency court at 432 vs 440 via the audit bank's
    # neighbour seats is coarse; court by direct projection.
    def proj(sig, f):
        t = np.arange(sig.size) / SR
        return abs(np.sum(sig * np.hanning(sig.size) *
                          np.exp(-2j * np.pi * f * t)))
    assert proj(out[0], 432) > proj(out[0], 440)
    same, row2 = es.EngineMaster().retune_by_resample(x, 432.0)
    assert not row2["retuned"] and np.array_equal(same, x)
    print("  ok: t_master_retune_by_resample_shifts_pitch_confessed")


# --- VIII. Name seats ---------------------------------------------------------

def t_modus_obscurus_name_seat_exact():
    modus = es.ModusObscurus()
    assert modus.ratio == 1.625 and modus.cents == 840.53
    assert modus.interval_freq(432.0) == 702.0
    cycle = modus.rhythm_cycle()
    assert len(cycle) == 13 and cycle[0] == 0.0
    assert cycle[-1] < 8.0
    print("  ok: t_modus_obscurus_name_seat_exact")


def t_lex_protocol_roundtrip_and_corruption_refusal():
    lex = es.LexStellarrvmProtocol()
    frame = lex.encode(anchor_id=93, tongue_code=7,
                       payload=b"RESONANTIA")
    decoded = lex.decode(frame)
    assert decoded == {"anchor_id": 93, "tongue_code": 7,
                       "payload": b"RESONANTIA", "version": 1}
    corrupted = bytearray(frame)
    corrupted[-5] ^= 0xFF
    for bad in (bytes(corrupted), frame[:5], b"XXXX" + frame[4:]):
        try:
            lex.decode(bad)
        except ValueError:
            pass
        else:
            raise AssertionError("Lex frame corruption accepted")
    print("  ok: t_lex_protocol_roundtrip_and_corruption_refusal")


# --- IX. Interface seats refuse, with lifts -----------------------------------

def t_interface_seats_refuse_undefined_offices():
    seats = [es.AlignedPathInterface(), es.Kon77EnclaveInterface(),
             es.QvantvmPrimeRootInterface()]
    calls = [lambda: seats[0].process(np.zeros((2, 10)), SR),
             lambda: seats[1].resolve_root(),
             lambda: seats[2].derive()]
    for seat, call in zip(seats, calls):
        report = seat.report()
        assert report["status"] == "NOT-SEATED"
        assert report["definition"] is None and report["lift"]
        try:
            call()
        except es.NotSeatedError as gate:
            assert gate.reasoning and gate.proof and gate.lift
        else:
            raise AssertionError(f"{seat.name} did not refuse")
    assert seats[1].root == "root@axone.me"
    assert seats[2].digits == "322111232111223"
    print("  ok: t_interface_seats_refuse_undefined_offices")


# --- X. Chain + Tabvla + Vestigator -------------------------------------------

def t_chain_runs_plate_order_and_confesses_bypass():
    chain = es.EngineCompleteChain(
        bank_gains_db={528: 3.0})
    sources = [
        es.InputSource("lead", "voice", tone(432, 0.5), pan=0.0),
        es.harmonic_resonance_source("resonance", (528, 741),
                                     0.5, SR, amp=0.03),
    ]
    out, report = chain.run(sources)
    assert out.shape[0] == 2 and np.any(out)
    stages = report["stages"]
    assert stages["sigma_layer"]["separation_hz"] == 13.0
    assert stages["sigma_layer"]["verdict"]["in_band"]
    assert stages["aligned_path"]["status"] == "NOT-SEATED"
    assert stages["master_432"]["tuning_hz"] == 432.0
    assert stages["aa_seal"]["digest"] != \
        stages["qasparr_seal"]["digest"]
    assert es.AASeal().verify(
        out, {**stages["aa_seal"]})
    assert len(report["interface_seats"]) == 3
    # MARKED REVISION 2026-12-16: QVANTVM seat now BUILT in chain.
    assert report["interface_seats"][2]["status"] == "BUILT"
    assert report["interface_seats"][2]["duel"]["agree"] is True
    assert report["vestigator"]["complete"] is False
    print("  ok: t_chain_runs_plate_order_and_confesses_bypass")


def t_tabvla_seats_recomputed_breaks_printed():
    rows = es.tabvla_seats(es.HarmonicBank(gains_db={528: 6.0}), SR)
    assert len(rows) == 13
    assert rows[4]["freq_hz"] == 528 and rows[4]["colour"] == "Gold"
    assert rows[4]["step_from_below_hz"] == 111
    assert rows[3]["step_from_below_hz"] == 21     # 396->417 break
    assert rows[6]["step_from_below_hz"] == 102    # 639->741 break
    assert rows[12]["step_from_below_hz"] == 117   # 1296->1413
    assert rows[12]["digital_root_mod9"] == 0
    assert abs(rows[4]["response_at_seat_db"] - 6.0) < 0.5
    print("  ok: t_tabvla_seats_recomputed_breaks_printed")


def t_vestigator_built_14_not_seated_2_still_refuses():
    # MARKED REVISION 2026-12-16: QVANTVM Prime Root built under
    # founder order; prior BUILT 13 / NOT-SEATED 3 marked in MAGVS.
    v = ec.vestigator()
    assert v["seats"] == 16
    assert v["tally"] == {"BUILT": 14, "NOT-SEATED": 2}
    assert v["complete"] is False
    assert [s for s, _, _ in v["remaining"]] == [
        "Aligned Path", "Kon 77 (KY) Enclave root"]
    assert all(lift for _, _, lift in v["remaining"])
    print("  ok: t_vestigator_built_14_not_seated_2_still_refuses")


if __name__ == "__main__":
    count = 0
    for name, fn in sorted(dict(globals()).items()):
        if name.startswith("t_") and callable(fn):
            fn()
            count += 1
    print(f"{count} engine-seats tests passed.")

# ── Colophon ────────────────────────────────────────────────────────────────
# Struck 2026-12-15 under the founder's build order, same way
# entire. Exclusive authorship as headed. Method of Science.
# Aim of Religion. 93 — Live, Love, and let Love, Live.

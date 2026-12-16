#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  TEST_STUDIO_QVANTVM_PRIME.PY — Vestigator for the Prime Root.
#  "Method of Science, Aim of Religion." XVI day of December,
#  Dies Mercurii, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  Founder orders 2026-12-16: "Build the qvantvm prime number";
#  "Seal of the Duel is the Key?"; ABC + denunciation reduction.
#  MECHANISM: exact integer/hash assertions only, zero tolerance.
#  DOCTRINE: a seat unproved is a claim; these tests are the proof.
# ═══════════════════════════════════════════════════════════════════

from resonance.studio.qvantvm_prime import (
    QvantvmPrimeRoot, abc_denunciation_court, abc_form, court,
    denunciate, denunciation_reduce, factorise, is_prime, DuelError)


def t_court_structure_exact():
    c = court()
    assert c["digit_count"] == 15 and c["digit_sum"] == 27
    assert c["palindrome"] is True and c["runs_symmetric"] is True
    assert c["run_lengths"] == [1, 2, 3, 1, 1, 1, 3, 2, 1]
    assert c["digit_census"] == {"1": 6, "2": 6, "3": 3}
    assert c["three_positions_1based"] == [1, 8, 15]
    assert c["centre_digit"] == "3"
    print("  ok: t_court_structure_exact")


def t_factorisation_proved_seal_inside():
    assert factorise(322111232111223) == {3: 3, 37: 1,
                                           322433665777: 1}
    assert 27 * 37 == 999
    assert 999 * 322433665777 == 322111232111223
    assert is_prime(37) and is_prime(322433665777)
    assert not is_prime(322111232111223)
    c = court()
    assert c["seal_factor_37"] == 1
    assert c["residues"][93] == 51 and c["residues"][1776] == 999
    print("  ok: t_factorisation_proved_seal_inside")


def t_tabvla_seats():
    tab = court()["tabvla"]
    assert tab["QVANTVM"][0] == 109 and is_prime(109)
    assert tab["SEAL"][0] == 37 and tab["KEY"][0] == 41
    assert tab["PRIME"][0] == 61 and tab["ROOT"][0] == 68
    assert tab["DUEL"][0] == 42
    assert all(reason for _, reason in tab.values())
    print("  ok: t_tabvla_seats")


def t_duel_agrees_and_derivation_deterministic():
    q = QvantvmPrimeRoot()
    duel = q.witnesses()
    assert duel["agree"] is True
    assert duel["witness_a_value"] == duel["witness_b_form_reversed"]
    assert q.derive("engine-complete", 32) == \
        QvantvmPrimeRoot().derive("engine-complete", 32)
    assert q.derive("engine-complete", 32) != \
        q.derive("other-context", 32)
    assert len(q.derive("long", 100)) == 100
    print("  ok: t_duel_agrees_and_derivation_deterministic")


def t_duel_parts_fail_closed():
    tampered = QvantvmPrimeRoot(digits="322111232111224")
    try:
        tampered.derive("engine-complete")
    except DuelError as gate:
        assert gate.reasoning and gate.proof and gate.lift
    else:
        raise AssertionError("parted duel derived a key")
    print("  ok: t_duel_parts_fail_closed")


def t_seal_verify_and_foreign_refusal():
    q = QvantvmPrimeRoot()
    record = q.seal(b"93")
    assert q.verify(b"93", record) is True
    assert q.verify(b"94", record) is False
    assert q.verify(b"93", {**record, "fingerprint": "0" * 64}) \
        is False
    print("  ok: t_seal_verify_and_foreign_refusal")


def t_abc_found_palindrome():
    assert abc_form() == "CBBAAABCBAAABBC"
    assert abc_form() == abc_form()[::-1]
    print("  ok: t_abc_found_palindrome")


def t_denunciation_inflates_reduction_opens_door():
    den = denunciate(abc_form())
    assert den == "aaabcbaaabbccbbay"
    forward = den
    for _ in range(4):
        forward = denunciate(forward)
    assert forward.endswith("waywaywayway")
    reduced = denunciation_reduce(den)
    assert reduced["door_open"] is True and reduced["steps"] == 1
    assert reduced["door_form"] == "cbbaaabcbaaabbc"
    print("  ok: t_denunciation_inflates_reduction_opens_door")


def t_combo_seated_and_report_entire():
    court_abc = abc_denunciation_court()
    assert court_abc["denunciation_alone_opens"] is False
    q = QvantvmPrimeRoot()
    report = q.report()
    assert report["status"] == "BUILT"
    assert report["combo_key_fingerprint"] == q.derive(
        court_abc["combo_context"], 32).hex()
    print("  ok: t_combo_seated_and_report_entire")


if __name__ == "__main__":
    count = 0
    for name, fn in sorted(dict(globals()).items()):
        if name.startswith("t_") and callable(fn):
            fn()
            count += 1
    print(f"{count} qvantvm-prime tests passed.")

# ── Colophon ───────────────────────────────────────────────────────
# Struck 2026-12-16, same way entire. Method of Science.
# Aim of Religion. 93 — Live, Love, and let Love, Live.

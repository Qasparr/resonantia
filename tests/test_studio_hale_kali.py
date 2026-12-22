#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  TEST_STUDIO_HALE_KALI.PY — Vestigator for the 44/61/105 mirror.
#  "Method of Science, Aim of Religion." XXI day of December,
#  Dies Lunae, Sol in Sagittario, Anno V:xii e.n. (2026 e.v.) — 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#  MECHANISM: every number recomputed; mirror involution and
#  refusal; structure sums/durations; hook checker rejects a
#  swapped bar; exporter preserves originals and adds 432 + ARR.
#  DOCTRINE: Punjabi/Swahili seats assert attested=False — a test
#  that let them print attested would break the court's gate.
# ═══════════════════════════════════════════════════════════════════

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from resonance.studio import hale_kali as hk  # noqa: E402


def _refuses(fn):
    try:
        fn()
    except hk.HaleKaliError as gate:
        assert gate.reasoning and gate.proof and gate.lift
        return True
    raise AssertionError("gate did not refuse")


def t_seal_recomputed_on_greek_bank():
    s = hk.seal()
    assert (s["hale"], s["kali"], s["whole"]) == (44, 61, 105)
    assert hk.isopsephy("ΗΑΛΕ") == 8 + 1 + 30 + 5 == 44
    assert hk.isopsephy("ΚΑΛΙ") == 20 + 1 + 30 + 10 == 61
    assert s["hal_greek_value"] == 39 and s["kal_greek_value"] == 51
    print("  ok: t_seal_recomputed_on_greek_bank")


def t_english_bank_never_conflated():
    assert hk.english_ordinal("HALE") == 26
    assert hk.english_ordinal("KALI") == 33
    assert hk.english_ordinal("HAL") == 21
    assert hk.seal()["english_bank"]["HALE"] != hk.seal()["hale"]
    print("  ok: t_english_bank_never_conflated")


def t_mirror_involution_and_fixed_points():
    assert hk.mirror("HALE") == "KALI"
    assert hk.mirror("KALI") == "HALE"
    assert hk.mirror("AL") == "AL"
    for word in ("HALE", "KALI", "HALE KALI", "KALE", "HILE"):
        assert hk.mirror(hk.mirror(word)) == word
    print("  ok: t_mirror_involution_and_fixed_points")


def t_mirror_refuses_outside_alphabet():
    assert _refuses(lambda: hk.mirror("HALEZ"))
    assert _refuses(lambda: hk.mirror("QVEEN"))
    assert _refuses(lambda: hk.mirror(""))
    assert _refuses(lambda: hk.isopsephy("HALE"))
    print("  ok: t_mirror_refuses_outside_alphabet")


def t_banks_joints_and_attestation_flags():
    banks = hk.banks()
    assert sorted(banks) == [44, 61, 93, 105, 113]
    for n, bank in banks.items():
        assert hk.isopsephy(bank["greek_numeral"]) == n
        assert bank["words"]["pun"]["attested"] is False
        assert bank["words"]["swa"]["attested"] is False
        assert bank["words"]["en"]["attested"] is True
        assert bank["words"]["gre"]["attested"] is True
        assert all(w["reasoning"] for w in bank["words"].values())
    assert 44 + 61 == 105 and 105 == 14 * 15 // 2  # T14
    assert 93 == 77 + 16 and 113 == 93 + 20
    print("  ok: t_banks_joints_and_attestation_flags")


def t_structures_sums_and_durations():
    rnb = hk.structure("rnb_full_length_single")
    house = hk.structure("detroit_house_version")
    orch = hk.structure("grand_orchestra_instrumental_masterpiece")
    assert [s["count"] for s in rnb["sections"]] == \
        [4, 8, 16, 4, 16, 8, 16, 8, 13]
    assert rnb["total_bars"] == orch["total_bars"] == 93
    assert house["total_bars"] == 113
    assert rnb["hook_bars"] == 16 and rnb["non_hook_remainder"] == 77
    assert abs(rnb["duration_s"] - 93 * 4 * 60 / 105) < 1e-12
    assert rnb["duration_mmss"] == orch["duration_mmss"] == "3:33"
    assert abs(house["duration_s"] - 113 * 4 * 60 / 124) < 1e-12
    assert house["duration_mmss"] == "3:39"
    assert rnb["bpm"] == 105 == hk.seal()["whole"]  # tempo seal
    print("  ok: t_structures_sums_and_durations")


def t_parted_and_not_seated_seats_printed():
    house = hk.structure("detroit_house_version")
    radio = house["seats"]["radio_house_edit_bars"]
    assert radio["bars"] == 77 and radio["tier"] == "NOT-SEATED"
    assert radio["lift"]
    orch = hk.structure("grand_orchestra_instrumental_masterpiece")
    assert orch["seats"]["instrumental_label"].startswith("FAILS")
    rnb = hk.structure("rnb_full_length_single")
    assert rnb["seats"]["without_hooks_wording"].startswith("PARTED")
    assert _refuses(lambda: hk.structure("no_such_version"))
    print("  ok: t_parted_and_not_seated_seats_printed")


def t_hook_map_rules_hold():
    rows = hk.hook_map()
    assert hk.check_hook_map(rows) == []
    assert hk.assert_hook_map(rows) is True
    for row in rows:
        if row["bar"] % 2 == 1:
            assert row["lead_language_class"] == "english"
            assert row["full_choir_27"] is None
            assert row["males_13"] and row["females_14"]
        else:
            assert row["lead_language_class"] == "punjabi"
            assert row["full_choir_27"]
    assert rows[7]["boundary"] is True
    assert all(not r["boundary"] for r in rows[:7])
    print("  ok: t_hook_map_rules_hold")


def t_hook_checker_rejects_swapped_bar():
    rows = hk.hook_map()
    rows[0], rows[1] = rows[1], rows[0]
    violations = hk.check_hook_map(rows)
    assert len(violations) >= 2, violations
    assert _refuses(lambda: hk.assert_hook_map(rows))
    # A language swap in place (bars renumbered) also fails:
    rows = hk.hook_map()
    rows[2]["lead_language_class"] = "punjabi"
    assert hk.check_hook_map(rows)
    rows = hk.hook_map()
    rows[7]["boundary"] = False
    assert any("boundary" in v for v in hk.check_hook_map(rows))
    print("  ok: t_hook_checker_rejects_swapped_bar")


def t_choir_and_chord_seats():
    assert hk.CHOIR["total"] == 27
    assert hk.CHOIR["female"] + hk.CHOIR["male"] == 27
    assert hk.CHOIR["voicing"] == {"S": 7, "A": 7, "T": 7, "B": 6}
    assert hk.CHORD_LOOP == ("Am9", "Fmaj7", "Cmaj7", "E7#5")
    assert hk.CHORD_NOTES["E7#5"] == ("E", "G#", "B#/C", "D")
    assert hk.LEAD["male_lead"] is False
    print("  ok: t_choir_and_chord_seats")


def t_prompt_exporter_preserves_and_completes():
    assert sorted(hk.ORIGINAL_PROMPTS) == sorted(hk.VERSIONS)
    for version_id in hk.VERSIONS:
        export = hk.export_prompt(version_id)
        # Original stands verbatim at the head of the desk form,
        # and carried no 432 seat, exactly as the court measured.
        assert export["original_has_432"] is False
        assert export["desk_completed_prompt"].startswith(
            export["original_prompt"])
        assert export["original_prompt"] == \
            hk.ORIGINAL_PROMPTS[version_id]["prompt"]
        completed = export["desk_completed_prompt"]
        assert "432 Hz" in completed and "A minor" in completed
        assert "DESK-COMPLETED" in completed
        assert "attestation" in completed.lower()
        for line in hk.ARR_LINES:
            assert line in completed
        assert export["render_claim"].startswith("none")
    assert hk.ARR_LINES == (
        "All Rights Reserved without Prejudice.",
        "Under the Authority of the Living Man, "
        "standing in his Reservation.")
    assert hk.RELATION_432_VS_440_CENTS == -31.77
    assert _refuses(lambda: hk.export_prompt("no_such_version"))
    print("  ok: t_prompt_exporter_preserves_and_completes")


def t_diagnostics_entire():
    d = hk.diagnostics()
    assert d["all_pass"] is True and d["passed"] == d["total"] == 12
    assert hk.report()["hook_violations"] == []
    print("  ok: t_diagnostics_entire")


if __name__ == "__main__":
    count = 0
    for name, fn in sorted(dict(globals()).items()):
        if name.startswith("t_") and callable(fn):
            fn()
            count += 1
    print(f"hale_kali: {count}/{count} tests green — 93")

# ── Colophon ───────────────────────────────────────────────────────────────
# Struck 2026-12-21, COURT-A §V.1. Method of Science.
# Aim of Religion. 93 — Live, Love, and let Love, Live.

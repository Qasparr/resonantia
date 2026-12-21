#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  TEST_CODON756.PY — Vestigator for the 756 Frame.
#  "Method of Science, Aim of Religion." XXI day of December,
#  Dies Lunae, Anno V:xii e.n. (2026 e.v.) — 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  Founder order 2026-12-21: Deep Dive + implement the 756 codon
#  upgrades/synergies. Court: pontifex/research/
#  codon-756-deep-dive/COURT-A.md.
#  MECHANISM: exact integer/bit assertions only, zero tolerance;
#  timing asserted as exact quotients of the stated clock.
#  DOCTRINE: a seat unproved is a claim; these tests are the proof.
# ═══════════════════════════════════════════════════════════════════

from resonance.studio.codon756 import (
    CODON_TABLE, FRAME_BITS, CodonError, axoneme_scale,
    bases_to_bits, bases_to_int, bits_to_bases, codon_table,
    complement, court, decode_codon_value, diagnostics,
    encode_codon, expansion_stage, expansion_stages,
    int_to_bases, normalise_bases, pack_frame756, pad_frame,
    partition_counts, reverse_complement, seal_frame, split_codons,
    tabvla, timing, translate, unpack_frame756, verify_seal)


def _refuses(fn):
    try:
        fn()
    except CodonError as gate:
        assert gate.reasoning and gate.proof and gate.lift
        return True
    raise AssertionError("gate did not refuse")


def t_table_64_seat_is_value_plus_one():
    assert len(CODON_TABLE) == 64 and len(codon_table()) == 64
    assert all(c.seat == c.value + 1 for c in CODON_TABLE)
    assert CODON_TABLE[0].codon == "UUU"
    assert CODON_TABLE[0].bits == "000000"
    assert CODON_TABLE[63].codon == "GGG"
    assert CODON_TABLE[63].bits == "111111"
    print("  ok: t_table_64_seat_is_value_plus_one")


def t_partition_4_36_24():
    assert partition_counts() == {"identical": 4,
                                  "exactly-two": 36,
                                  "all-distinct": 24}
    print("  ok: t_partition_4_36_24")


def t_start_stop_seats_match_64_bank():
    assert encode_codon("UAA").seat == 11
    assert encode_codon("UAG").seat == 12
    assert encode_codon("UGA").seat == 15
    aug = encode_codon("AUG")
    assert aug.seat == 36 and aug.aa_three == "Met"
    assert aug.bits == "100011" and aug.role == "start"
    assert sum(c.role != "stop" for c in CODON_TABLE) == 61
    # Seats 53..64, beyond the PDF text layer, standard code:
    assert encode_codon("GCU").aa_three == "Ala"
    assert encode_codon("GAU").aa_three == "Asp"
    assert encode_codon("GAA").aa_three == "Glu"
    assert encode_codon("GGU").aa_three == "Gly"
    print("  ok: t_start_stop_seats_match_64_bank")


def t_bases_bits_roundtrip_all_64():
    for c in CODON_TABLE:
        assert bits_to_bases(bases_to_bits(c.codon)) == c.codon
        assert bases_to_int(c.codon) == c.value
        assert int_to_bases(c.value, 3) == c.codon
        assert decode_codon_value(c.value) == c
    assert bases_to_bits("AUG") == "100011"
    print("  ok: t_bases_bits_roundtrip_all_64")


def t_codec_refusals_fail_closed():
    assert _refuses(lambda: bases_to_bits("AXG"))
    assert _refuses(lambda: bits_to_bases("010"))
    assert _refuses(lambda: bits_to_bases("01x0"))
    assert _refuses(lambda: int_to_bases(64, 3))
    assert _refuses(lambda: encode_codon("AU"))
    assert _refuses(lambda: split_codons("AUGU"))
    clean, notes = normalise_bases("atg")
    assert clean == "AUG" and notes  # T->U reported, never silent
    print("  ok: t_codec_refusals_fail_closed")


def t_frame756_pack_unpack_roundtrip():
    codons = [c.codon for c in CODON_TABLE]
    frame = pack_frame756(codons + codons[:62])
    assert len(frame.codons) == 126
    assert len(frame.bases) == 378 and len(frame.bits) == 756
    assert FRAME_BITS == 756 and len(frame.packed) == 95
    assert unpack_frame756(frame.packed) == frame
    assert unpack_frame756(frame.value) == frame
    assert pack_frame756(frame.bases) == frame
    print("  ok: t_frame756_pack_unpack_roundtrip")


def t_frame756_refusals_and_explicit_pad():
    assert _refuses(lambda: pack_frame756(["AUG"] * 125))
    assert _refuses(lambda: pack_frame756(["AUG"] * 127))
    frame, pad = pad_frame(["AUG"], pad_codon="UAA")
    assert pad == 125 and frame.codons[-1] == "UAA"
    assert _refuses(lambda: pad_frame(["AUG"] * 127))
    assert _refuses(lambda: unpack_frame756(frame.packed[:-1]))
    corrupt = frame.packed[:-1] + bytes([frame.packed[-1] | 0x01])
    assert _refuses(lambda: unpack_frame756(corrupt))  # pad bits
    assert _refuses(lambda: unpack_frame756(1 << 756))
    print("  ok: t_frame756_refusals_and_explicit_pad")


def t_expansion_stages_1_to_64_then_126():
    stages = expansion_stages()
    assert len(stages) == 65
    assert stages[0] == {"codons": 1, "bases": 3, "bits": 6,
                         "bytes_ceil": 1,
                         "seconds_at_clock": 6 / 756_000}
    assert stages[63]["codons"] == 64
    assert stages[63]["bits"] == 384 and stages[63]["bases"] == 192
    assert stages[64]["codons"] == 126
    assert stages[64]["bits"] == 756 and stages[64]["bases"] == 378
    # The 64->126 step is +62 codons, not a doubling:
    assert expansion_stage(128)["bits"] == 768
    print("  ok: t_expansion_stages_1_to_64_then_126")


def t_timing_756khz_one_frame_per_ms():
    t = timing()
    assert t["frame_ms"] == 1.0 and t["frames_per_s"] == 1000.0
    assert t["codons_per_s"] == 126_000.0
    assert abs(t["bit_period_us"] - 1e6 / 756_000) < 1e-12
    assert t["samples_per_frame_at_48khz"] == 48.0
    # The parting, proved: 2 bits/cycle halves the frame time.
    assert timing(bits_per_cycle=2)["frame_ms"] == 0.5
    assert _refuses(lambda: timing(clock_hz=0))
    print("  ok: t_timing_756khz_one_frame_per_ms")


def t_axoneme_233_and_variants():
    ax = axoneme_scale()
    assert ax["architecture"] == "9+2"
    assert ax["total_protofilaments"] == 233
    assert ax["total_is_prime"] is True
    assert axoneme_scale(b_tubule=11)["total_protofilaments"] == 242
    assert axoneme_scale(central_pair=False)[
        "total_protofilaments"] == 207
    assert _refuses(lambda: axoneme_scale(b_tubule=12))
    print("  ok: t_axoneme_233_and_variants")


def t_translate_termination_release():
    out = translate("AUGUUUUAA" + "GGG" * 3, require_start=True)
    assert out["protein_one_letter"] == "MF"
    assert out["terminated"] is True
    assert out["release"]["codon"] == "UAA"
    assert out["release"]["untranslated_codons"] == 3
    open_chain = translate("AUGUUU")
    assert open_chain["terminated"] is False
    assert open_chain["release"] is None
    assert _refuses(lambda: translate("UUUUAA", require_start=True))
    assert complement("AUGC") == "UACG"
    assert reverse_complement("AUGC") == "GCAU"
    print("  ok: t_translate_termination_release")


def t_tabvla_seats_with_reasoning():
    tab = tabvla()
    assert tab["CODON"][0] == tab["MARS"][0] == 51
    assert tab["AXONEME"][0] == tab["PAVORE"][0] == 77
    assert tab["HERTZ"][0] == 77 and tab["PALLOR"][0] == 74
    assert tab["URACIL"][0] == 64 and tab["DECODER"][0] == 54
    assert tab["BREATH"][0] == 54 and tab["BIT"][0] == 31
    assert tab["FOVR"][0] == 61 and tab["FOUR"][0] == 60
    assert all(reason for _, reason in tab.values())
    print("  ok: t_tabvla_seats_with_reasoning")


def t_seal_duel_road_and_refusal():
    frame, _ = pad_frame(["AUG", "UUU", "UAA"])
    record = seal_frame(frame)
    assert record["road"] in ("qvantvm-duel",
                              "hashlib-domain-separated")
    assert verify_seal(frame, record) is True
    assert verify_seal(frame.packed and
                       pad_frame(["GGG"])[0], record) is False
    assert verify_seal(frame, {"digest": "0" * 64}) is False
    assert verify_seal(frame, {}) is False
    print("  ok: t_seal_duel_road_and_refusal")


def t_court_and_diagnostics_entire():
    verdicts = {c["verdict"] for c in court()["claims"]}
    assert verdicts == {"VERIFIED", "PARTED", "DESCRIBED",
                        "NOT-SEATED", "FAILS"}
    assert all(c["falsifier"] for c in court()["claims"])
    d = diagnostics()
    assert d["all_pass"] is True and d["passed"] == d["total"] == 12
    print("  ok: t_court_and_diagnostics_entire")


if __name__ == "__main__":
    count = 0
    for name, fn in sorted(dict(globals()).items()):
        if name.startswith("t_") and callable(fn):
            fn()
            count += 1
    print(f"{count} codon756 tests passed.")

# ── Colophon ───────────────────────────────────────────────────────
# Struck 2026-12-21, same way entire. Method of Science.
# Aim of Religion. 93 — Live, Love, and let Love, Live.

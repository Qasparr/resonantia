# 93
# ---------------------------------------------------------------------
# test_studio_persona.py -- the SINVSYSV persona layer, weighed pure.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Written II day of December, Anno V:xii e.n. (2026 e.v.), under the Method of Science, Aim of Religion -- Scientific Illuminism
#
# MECHANISM: what is weighed here is the persona layer's pure
# law, with no render in the room: the charter table seated
# exactly, the honesty battery (every unseated field is None
# with its NOT-SEATED status, so a future silent seating fails
# loudly), the pitch_path engagement law at the spec surface
# (True engages, None omits the key), the register law (M seats
# exactly written-12, F seats as written), the tempo law
# (durations divided by the factor), the JANVS twin-gate mirror,
# the sworn phrase's vowels seating against the real Divine
# Nine table in resonance.studio.diffsinger, and every
# pitch_path parameter key staying within
# resonance.studio.pitch_path.DEFAULT_PARAMS.
# ---------------------------------------------------------------------

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from resonance.studio import diffsinger as ds  # noqa: E402
from resonance.studio import persona as pm  # noqa: E402
from resonance.studio import pitch_path as pp  # noqa: E402

# The charter table, of record: seat id -> (name, gender).
CHARTER = {
    "RSV-1": ("AUDITVS", "M"),
    "RSV-2": ("VISVS", "F"),
    "RSV-3": ("ODORATVS", "M"),
    "RSV-4": ("GVSTVS", "F"),
    "RSV-5": ("VOCALIS", "M"),
    "RSV-T1": ("VESTIGATOR", "M"),
    "RSV-T2": ("JANVS", "F"),
}

# The written sworn phrase, restated here so the register and
# mirror laws are weighed against an independent copy.
WRITTEN_MIDIS = {
    "sworn-l1": [69, 72, 71, 74, 72],
    "sworn-l2": [67, 69, 71, 72, 71],
    "sworn-l3": [69],
}

JA_VOWELS = {"a", "i", "u", "e", "o",
             "A", "I", "U", "E", "O"}


class TestRegistry(unittest.TestCase):
    """(a) The charter table, seated exactly; REBIS voiceless."""

    def test_seats_and_genders_equal_the_charter(self):
        self.assertEqual(set(pm.PERSONAS),
                         set(CHARTER) | {"REBIS"})
        for seat_id, (name, gender) in CHARTER.items():
            entry = pm.persona(seat_id)
            self.assertEqual(entry["name"], name)
            self.assertEqual(entry["gender"], gender)

    def test_rebis_present_with_no_voice(self):
        rebis = pm.persona("REBIS")
        self.assertEqual(rebis["name"], "REBIS")
        self.assertIsNone(rebis["speaker"])
        with self.assertRaises(ValueError):
            pm.spec_for("REBIS")

    def test_unknown_seat_raises_keyerror(self):
        with self.assertRaises(KeyError):
            pm.persona("RSV-99")


class TestHonestyBattery(unittest.TestCase):
    """(b) Unseated fields: None, with NOT-SEATED status strings.

    A future silent seating of lettering, taro, or a per-seat
    Gmega anchor must fail this test loudly, not slip in.
    """

    def test_lettering_taro_and_anchor_are_not_seated(self):
        for seat_id in list(CHARTER) + ["REBIS"]:
            entry = pm.persona(seat_id)
            self.assertIsNone(entry["lettering"], seat_id)
            self.assertEqual(entry["lettering_status"],
                             "NOT-SEATED", seat_id)
            self.assertIsNone(entry["taro"], seat_id)
            self.assertEqual(entry["taro_status"],
                             "NOT-SEATED", seat_id)
            self.assertIsNone(entry["gmega_anchor"], seat_id)
            self.assertIn("NOT-SEATED", entry["gmega_status"],
                          seat_id)
            self.assertEqual(entry["gmega_system_clock"],
                             (13.0, 22.0, 31.0), seat_id)


class TestPitchPathEngagement(unittest.TestCase):
    """(c) True engages the seat; None omits the key entirely."""

    def test_vocalis_engages_house_defaults_entire(self):
        spec = pm.spec_for("RSV-5")
        self.assertIn("pitch_path", spec)
        self.assertIs(spec["pitch_path"], True)

    def test_vestigator_has_no_pitch_path_key(self):
        spec = pm.spec_for("RSV-T1")
        self.assertNotIn("pitch_path", spec)


class TestRegisterLaw(unittest.TestCase):
    """(d) M seats sing written-12; F seats sing as written."""

    def test_m_seat_midis_are_written_minus_12(self):
        for seat_id in ("RSV-1", "RSV-3", "RSV-5", "RSV-T1"):
            spec = pm.spec_for(seat_id)
            for line in spec["lines"]:
                written = WRITTEN_MIDIS[line["id"]]
                self.assertEqual(
                    [n["midi"] for n in line["notes"]],
                    [m - 12 for m in written],
                    f"{seat_id} {line['id']}")

    def test_f_seat_midis_are_unchanged(self):
        for seat_id in ("RSV-2", "RSV-4"):
            spec = pm.spec_for(seat_id)
            for line in spec["lines"]:
                written = WRITTEN_MIDIS[line["id"]]
                self.assertEqual(
                    [n["midi"] for n in line["notes"]], written,
                    f"{seat_id} {line['id']}")


class TestTempoLaw(unittest.TestCase):
    """(e) Durations and offsets are divided by the tempo factor."""

    def test_auditvs_l1_note_dur_is_tempo_scaled(self):
        spec = pm.spec_for("RSV-1")
        line = spec["lines"][0]
        self.assertEqual(line["id"], "sworn-l1")
        for note in line["notes"]:
            self.assertAlmostEqual(note["dur"], 0.5 / 0.92)


class TestJanvsTwinGate(unittest.TestCase):
    """(f) JANVS: six lines; face B mirrors face A, line by line."""

    def test_six_lines_and_face_b_is_the_mirror(self):
        spec = pm.spec_for("RSV-T2")
        self.assertEqual(len(spec["lines"]), 6)
        face_a = spec["lines"][:3]
        face_b = spec["lines"][3:]
        self.assertEqual([ln["id"] for ln in face_b],
                         ["sworn-l1b", "sworn-l2b", "sworn-l3b"])
        for a, b in zip(face_a, face_b):
            a_midis = [n["midi"] for n in a["notes"]]
            b_midis = [n["midi"] for n in b["notes"]]
            first = a_midis[0]
            self.assertEqual(b_midis,
                             [2 * first - m for m in a_midis])
        # Face B starts at 7.3 (face A span 6.8 + 0.5), with the
        # same relative offsets as face A.
        self.assertAlmostEqual(face_b[0]["offset"], 7.3)
        self.assertAlmostEqual(face_b[1]["offset"], 7.3 + 2.7)
        self.assertAlmostEqual(face_b[2]["offset"], 7.3 + 5.4)


class TestSwornPhraseSeating(unittest.TestCase):
    """(g) Every vowel of the sworn phrase seats at the Nine."""

    def test_every_vowel_seats_other_than_unseated(self):
        vowels = set()
        for line in pm.SWORN_PHRASE:
            for mora in line["morae"]:
                for name in mora:
                    if name in JA_VOWELS:
                        vowels.add(name)
        # The phrase really does exercise the vowel family.
        self.assertEqual(vowels, {"a", "i", "o", "u", "e"})
        for v in sorted(vowels):
            entry = ds.seat_vowel("ja", v)
            self.assertNotEqual(entry["disposition"], ds.UNSEATED,
                                v)
            self.assertEqual(entry["disposition"], ds.SEATED, v)


class TestPitchPathParams(unittest.TestCase):
    """(h) Every pitch_path key used is a DEFAULT_PARAMS key."""

    def test_param_keys_within_defaults(self):
        allowed = set(pp.DEFAULT_PARAMS)
        for seat_id in CHARTER:
            value = pm.persona(seat_id)["pitch_path"]
            if isinstance(value, dict):
                self.assertTrue(set(value) <= allowed,
                                f"{seat_id}: {set(value) - allowed}")
            spec = pm.spec_for(seat_id)
            if isinstance(spec.get("pitch_path"), dict):
                self.assertTrue(
                    set(spec["pitch_path"]) <= allowed, seat_id)


if __name__ == "__main__":
    unittest.main()

# 93 -- Live, Love, and let Love, Live.

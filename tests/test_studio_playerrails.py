# 93
# ---------------------------------------------------------------------
# test_studio_playerrails.py -- The Player Rails mirror: the
# phone's Stage D Twin Rails port, weighed against the studio.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe,
# ARR, All Rights Reserved, Without Prejudice.
# Written II day of December, Anno V:xii e.n. (2026 e.v.), under
# the Method of Science, Aim of Religion -- Scientific
# Illuminism.
#
# MECHANISM: the phone carries the Twin Rails figure as a pure
# Java port (android/playerapp .../TwinRailsFigure.java), held
# on the host by host/RailsHostTest.java against the studio's
# sworn numbers. This mirror weighs the seam from the studio
# side: the constants printed in the Java source are read out
# of the file and held against twinrails.py's own — the filed
# fractions, the grand cycle, the forced turns, the gem counts,
# the slides, the radii ratios, the tilts, the view elevation —
# so a drift on either side of the port fails a test somewhere,
# never silently. The geometry itself is weighed twice already
# (the studio battery on the Python, the host battery on the
# Java); what is weighed HERE is that the two are the same
# figure.
# ---------------------------------------------------------------------

import re
import sys
import unittest
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from resonance.studio import twinrails as tr

JAVA_SRC = (Path(__file__).resolve().parents[1]
            / "android" / "playerapp" / "src" / "main" / "java"
            / "com" / "qasparr" / "resonantia" / "player"
            / "TwinRailsFigure.java")


def _consts(text):
    out = {}
    for name, val in re.findall(
            r"(\w+) = (-?[0-9][0-9. /]*?)(?:,|;)",
            text):
        out[name] = val.replace(" ", "")
    return out


class PortParityTests(unittest.TestCase):
    """The Java port's printed constants are the studio's own."""

    @classmethod
    def setUpClass(cls):
        cls.text = JAVA_SRC.read_text(encoding="utf-8")
        cls.c = _consts(cls.text)

    def test_filed_fractions(self):
        c = self.c
        self.assertEqual(
            Fraction(int(c["FILED_OUTER_NUM"]), int(c["FILED_OUTER_DEN"])),
            tr.FRACTION_OUTER)
        self.assertEqual(
            Fraction(int(c["FILED_INNER_NUM"]), int(c["FILED_INNER_DEN"])),
            tr.FRACTION_INNER)
        self.assertEqual(
            Fraction(int(c["FILED_KEY_NUM"]), int(c["FILED_KEY_DEN"])),
            tr.FRACTION_KEY)

    def test_cycle_and_turns(self):
        c = self.c
        self.assertEqual(int(c["GRAND_CYCLE_UNITS"]), tr.GRAND_CYCLE_UNITS)
        self.assertEqual(int(c["TURNS_OUTER"]), tr.TURNS_OUTER)
        self.assertEqual(int(c["TURNS_INNER"]), tr.TURNS_INNER)
        self.assertEqual(int(c["TURNS_KEY"]), tr.TURNS_KEY)

    def test_gems_and_slides(self):
        c = self.c
        self.assertEqual(int(c["GEMS_OUTER"]), tr.GEMS_OUTER)
        self.assertEqual(int(c["GEMS_INNER"]), tr.GEMS_INNER)
        self.assertEqual(int(c["SLIDES_PER_CYCLE"]), tr.SLIDES_PER_CYCLE)
        self.assertEqual(int(c["KEY_CIRCUITS_PER_SLIDE"]),
                         tr.KEY_CIRCUITS_PER_SLIDE)

    def test_radii_ratios(self):
        c = self.c
        self.assertAlmostEqual(float(c["R_EQ_RATIO"]), tr.R_EQ_RATIO)
        self.assertAlmostEqual(float(c["R_IN_RATIO"]), tr.R_IN_RATIO)
        num, den = c["RAIL_RATIO"].split("/")
        self.assertAlmostEqual(float(num) / float(den), 404.0 / 356.0)

    def test_tilts_and_elevation(self):
        c = self.c
        self.assertAlmostEqual(float(c["TILT_OUTER_Y_DEG"]),
                               tr.TILT_OUTER_Y_DEG)
        self.assertAlmostEqual(float(c["TILT_OUTER_X_DEG"]),
                               tr.TILT_OUTER_X_DEG)
        self.assertAlmostEqual(float(c["TILT_INNER_Y_DEG"]),
                               tr.TILT_INNER_Y_DEG)
        self.assertAlmostEqual(float(c["TILT_INNER_X_DEG"]),
                               tr.TILT_INNER_X_DEG)
        self.assertAlmostEqual(float(c["VIEW_ELEV_DEG"]), tr.VIEW_ELEV_DEG)


if __name__ == "__main__":
    unittest.main()

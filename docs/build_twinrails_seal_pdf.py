# 93
# ---------------------------------------------------------------------
# build_twinrails_seal_pdf.py -- The MAGVS PDF of the Seal of
# the Twin Rails (the independent proof + the founder's
# sealing of the guard-rails build).
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe, ARR,
# All Rights Reserved, Without Prejudice.
# Written I day of December, Anno V:xii e.n. (2026 e.v.), under the
# Method of Science, Aim of Religion -- Scientific Illuminism.
#
# MECHANISM: renders docs/THE-TWIN-RAILS-SEAL.md into the
# Teacher's Edition MAGVS PDF beside it -- the Doctrine logo
# at the head, the body set in the Lex Stellarrvm Familia as
# developed (Family-66): the master face in the body, the
# notation face LexStellarrvm-ABC at the titles and at emphasis
# runs (the seat where the ABC face appears in the house
# renders; the Familia seats no bold cut, and that composition
# is printed here rather than hidden), directive page footers,
# and the render's three stills appended as plates. The
# renderer is the Stage C seal's, carried over whole: a line
# renderer that knows the seal's own furniture (#, ##, -, ---,
# **runs**) and nothing else.
# ---------------------------------------------------------------------

import re
import sys
from pathlib import Path

from fpdf import FPDF, XPos, YPos

DOCS = Path(__file__).resolve().parent
SRC = DOCS / "THE-TWIN-RAILS-SEAL.md"
OUT = DOCS / "THE-TWIN-RAILS-SEAL-MAGVS.pdf"
RUN = (DOCS.parent / "studio-runs" / "twinrails-study" / "stills")
FAMILIA = (Path.home() / "workspace" / "pontifex" / "fonts"
           / "lex-stellarrvm-family-66")
LOGO = Path.home() / "workspace" / "templates" / "doctrine-logo.png"

PLATES = (("PLATE I -- THE KEY AT THE OUTER RAIL (cycle t = 0)",
           RUN / "still-key-at-outer-rail.png"),
          ("PLATE II -- THE KEY AT THE INNER RAIL (cycle t = 1/6)",
           RUN / "still-key-at-inner-rail.png"),
          ("PLATE III -- THE GRAND CYCLE AT HALF (cycle t = 0.5)",
           RUN / "still-cycle-half.png"))


class Report(FPDF):
    def footer(self):
        self.set_y(-14)
        self.set_font("master", "", 8)
        self.cell(0, 8,
                  f"-- {self.page_no()} of {{nb}} -- | All Rights "
                  f"Reserved, Without Prejudice | Flagpole of Claim "
                  f"and Coinage reserved",
                  align="C")


def runs(pdf, text, size, lh, indent=0):
    """One paragraph, flowing: **emphasis** and `code` runs ride
    the notation face, the rest the master -- written with
    write() so the line flow never breaks at a run boundary."""
    pdf.set_x(pdf.l_margin + indent)
    parts = re.split(r"(\*\*.+?\*\*|`.+?`)", text)
    for part in parts:
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            pdf.set_font("abc", "", size)
            body = part[2:-2]
        elif part.startswith("`") and part.endswith("`"):
            pdf.set_font("abc", "", size)
            body = part[1:-1]
        else:
            pdf.set_font("master", "", size)
            body = part
        pdf.write(lh, body)
    pdf.ln(lh + 1.2)


def main():
    pdf = Report("P", "mm", "A4")
    pdf.set_auto_page_break(True, margin=18)
    pdf.add_font("master", "", FAMILIA / "LexStellarrvm.ttf")
    pdf.add_font("abc", "", FAMILIA / "LexStellarrvm-ABC.ttf")
    pdf.add_page()

    if LOGO.exists():
        w = 26
        pdf.image(str(LOGO), x=(210 - w) / 2, y=10, w=w)
        pdf.set_y(10 + w * 0.9 + 4)

    lines = SRC.read_text(encoding="utf-8").splitlines()
    for raw in lines:
        line = raw.rstrip()
        if not line.strip():
            pdf.ln(1.5)
            continue
        if line.startswith("# "):
            pdf.set_font("abc", "", 17)
            pdf.multi_cell(0, 8.5, line[2:], align="C",
                           new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            pdf.ln(2)
        elif line.startswith("## "):
            pdf.ln(3)
            pdf.set_font("abc", "", 12.5)
            pdf.multi_cell(0, 6.5, line[3:],
                           new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            pdf.ln(1.5)
        elif line.strip() == "---":
            y = pdf.get_y()
            pdf.line(pdf.l_margin, y, 210 - pdf.r_margin, y)
            pdf.ln(3)
        elif line.startswith("- "):
            runs(pdf, line[2:], 10.5, 5.2, indent=6)
        elif line.startswith("*Subtitle:*"):
            pdf.set_font("master", "", 11)
            pdf.multi_cell(0, 5.8, line.replace("*", ""), align="C",
                           new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            pdf.ln(2)
        else:
            runs(pdf, line, 10.5, 5.2)

    for caption, path in PLATES:
        if not path.exists():
            continue
        pdf.add_page("L")
        pdf.set_font("abc", "", 13)
        pdf.cell(0, 10, caption, align="C",
                 new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.image(str(path), x=15, y=24, w=267)

    pdf.output(str(OUT))
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes, "
          f"{pdf.pages_count} pages)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

# 93 -- Live, Love, and let Love, Live.

#!/usr/bin/env python3
# ===============================================================
#  build_tritone_audit_pdf.py — strike the MAGVS PDF of the
#  Tritone Audit from its markdown.
#
#  Epigraph: "...The tritone is the most symmetrical interval
#  in music... A symmetry that never resolves..."
#  — the caption of the found exhibit, the SACRED GEOMETRY
#    tritone plate (Facebook, 2026-11-30), whose audit this
#    document is; the exhibit's source link is its credit.
#  Authorship attributed exclusively to Johnathan 'Qasparr'
#  Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
#  Sol in 9° 23' Sagittarius (249° 23'), Luna in 13° 27' Virgo
#  (163° 27'), dies Martis, Moon 10 / Day 5 of 28,
#  Anno V:xii e.n. — 93
#  Method of Science, Aim of Religion.
# ===============================================================
# MECHANISM: a line state-machine over the audit's disciplined
#   markdown subset (headings, rules, bullets, tables,
#   paragraphs with **bold** / *italic* / `code` spans),
#   rendered with fpdf2 in the Lex Stellarrvm family — the one
#   family for every MAGVS (his directive, 2026-11-24). The
#   family's script faces are switched in by Unicode block,
#   run by run; Hebrew and Arabic runs are reversed to visual
#   order before writing (fpdf2 has no bidi). multi_cell is
#   always followed by ln() or given explicit new_x/new_y
#   (the fpdf2 pen gotcha, AGENTS.md). Sibling of
#   build_12_tongues_scope_pdf.py; the table-width special
#   cases are this document's own (Claim and Function lead
#   columns).
# DOCTRINE:  the PDF is the presentation; the markdown remains
#   the source of truth. Never edit the PDF — red-pen the
#   markdown and rebuild. Font audit before build (run with
#   fontTools over the source): all 14 non-ASCII codepoints of
#   the audit source are held by at least one face of the
#   family — coverage complete, no silent glyph drops, no
#   codepoint tokens owed. Composition printed honestly: body
#   in the Serif/Sans/Oblique faces of the family.
# 93 — Live, Love, and let Love, Live.

"""Strike THE-TRITONE-AUDIT-MAGVS.pdf from the .md."""

import re
from pathlib import Path

from fpdf import FPDF, XPos, YPos

HERE = Path(__file__).resolve().parent
SRC = HERE / "THE-TRITONE-AUDIT.md"
OUT = HERE / "THE-TRITONE-AUDIT-MAGVS.pdf"
FONTS = Path.home() / "workspace/pontifex/fonts/lex-stellarrvm"
LOGO = Path.home() / "workspace/templates/doctrine-logo.png"

PURPLE = (43, 16, 84)      # the house field colour, deep
GOLD = (184, 148, 32)      # the house furniture colour
INK = (26, 22, 30)
MUTED = (104, 96, 116)

# Unicode blocks the family's script faces carry, and the
# fpdf family name each block is written in. RTL blocks are
# reversed to visual order at write time (see runs()).
BLOCKS = [
    (0x0590, 0x05FF, "hebrew", True),
    (0x0600, 0x06FF, "arabic", True),
    (0x1200, 0x137F, "ethiopic", False),
    (0x2C00, 0x2C5F, "glagolitic", False),
    (0x2C80, 0x2CFF, "coptic", False),
    (0x3040, 0x30FF, "japanese", False),
    (0x4E00, 0x9FFF, "japanese", False),
    (0xAC00, 0xD7AF, "korean", False),
]


def runs(text):
    """Split text into (family, segment) runs by Unicode block.

    MECHANISM: walk codepoints; a codepoint inside a BLOCKS
    range joins that block's run, everything else joins the
    base run. RTL runs are returned reversed (visual order).
    """
    out = []
    cur_family, cur = None, ""
    for ch in text:
        fam = None
        for lo, hi, name, _rtl in BLOCKS:
            if lo <= ord(ch) <= hi:
                fam = name
                break
        if fam == cur_family:
            cur += ch
        else:
            if cur:
                out.append((cur_family, cur))
            cur_family, cur = fam, ch
    if cur:
        out.append((cur_family, cur))
    rtl = {name for _lo, _hi, name, is_rtl in BLOCKS if is_rtl}
    return [(fam, seg[::-1] if fam in rtl else seg) for fam, seg in out]


class Audit(FPDF):
    """The MAGVS dress: logo head on page 1, resolving footers."""

    def footer(self):
        # MECHANISM: {nb} resolves via alias_nb_pages, so the
        # "— N of M —" numbers resolve true on every page.
        self.set_y(-14)
        self.set_font("sans", "", 7.5)
        self.set_text_color(*MUTED)
        self.cell(0, 8,
                  f"— {self.page_no()} of {{nb}} — | All Rights Reserved, "
                  "Without Prejudice | Flagpole of Claim and Coinage reserved",
                  align="C")


def write_runs(pdf, text, base, style, size, lh):
    """Write one text flow, switching script faces by run.

    MECHANISM: base runs take the caller's face and style;
    script runs take their script face at regular weight (the
    script faces carry no bold), same size. DOCTRINE: the one
    family sets every glyph — a script face is a member of the
    family, not a foreign font.
    """
    for fam, seg in runs(text):
        if fam is None:
            pdf.set_font(base, style, size)
        else:
            pdf.set_font(fam, "", size)
        pdf.write(lh, seg)


def spans(pdf, text, size=10.5, lh=5.4):
    """Render one paragraph with **bold** / *italic* / `code` spans."""
    parts = re.split(r"(\*\*.+?\*\*|\*[^*]+?\*|`[^`]+?`)", text)
    for part in parts:
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            write_runs(pdf, part[2:-2], "serif", "B", size, lh)
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            write_runs(pdf, part[1:-1], "serif", "I", size, lh)
        elif part.startswith("`") and part.endswith("`"):
            write_runs(pdf, part[1:-1], "sans", "", size - 0.5, lh)
        else:
            write_runs(pdf, part, "serif", "", size, lh)
    pdf.ln(lh + 1.6)


def main():
    pdf = Audit("P", "mm", "A4")
    pdf.alias_nb_pages("{nb}")
    pdf.set_auto_page_break(True, margin=18)
    pdf.set_margins(20, 16, 20)
    pdf.add_font("serif", "", FONTS / "LexStellarrvm-Serif.ttf")
    pdf.add_font("serif", "B", FONTS / "LexStellarrvm-SerifBold.ttf")
    pdf.add_font("serif", "I", FONTS / "LexStellarrvm-Oblique.ttf")
    pdf.add_font("sans", "", FONTS / "LexStellarrvm-Sans.ttf")
    for fam, face in [("hebrew", "LexStellarrvm-Hebrew.ttf"),
                      ("arabic", "LexStellarrvm-Arabic.ttf"),
                      ("coptic", "LexStellarrvm-Coptic.ttf"),
                      ("ethiopic", "LexStellarrvm-Ethiopic.ttf"),
                      ("glagolitic", "LexStellarrvm-Glagolitic.ttf"),
                      ("japanese", "LexStellarrvm-Japanese.ttf"),
                      ("korean", "LexStellarrvm-Korean.ttf")]:
        pdf.add_font(fam, "", FONTS / face)
    pdf.add_page()

    # The Doctrine logo heads the document (Teacher's Edition format).
    if LOGO.exists():
        pdf.image(str(LOGO), x=(210 - 34) / 2, w=34)
        pdf.ln(4)

    lines = SRC.read_text(encoding="utf-8").splitlines()
    numbered = re.compile(r"^\d+\.\s")
    i = 0
    first_title = True
    while i < len(lines):
        line = lines[i]
        i += 1
        if line.strip() == "---":
            pdf.ln(2)
            pdf.set_draw_color(*GOLD)
            pdf.set_line_width(0.35)
            pdf.line(20, pdf.get_y(), 190, pdf.get_y())
            pdf.ln(4)
            continue
        if line.startswith("|") and i < len(lines) and \
                re.match(r"^\|[\s:|-]+\|$", lines[i].strip()):
            # A table: header row in hand, separator next, body follows.
            rows = [[c.strip() for c in line.strip().strip("|").split("|")]]
            i += 1  # the separator
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in
                             lines[i].strip().strip("|").split("|")])
                i += 1
            ncols = len(rows[0])
            width = 170.0
            # MECHANISM: the claim table gives its Evidence
            # column the room; the API table gives its
            # description column the room; all other tables
            # split equally.
            if rows[0][0] == "Claim":
                widths = [60.0, 27.0, 83.0]
            elif rows[0][0] == "Function":
                widths = [58.0, 112.0]
            else:
                widths = [width / ncols] * ncols
            from fpdf.fonts import FontFace
            heading = FontFace(emphasis="BOLD", color=(255, 255, 255),
                               fill_color=PURPLE)
            with pdf.table(width=width, col_widths=tuple(
                    w / width * 100 for w in widths),
                    text_align="LEFT", line_height=4.6, markdown=True,
                    cell_fill_color=(243, 238, 250),
                    cell_fill_mode="ROWS",
                    headings_style=heading) as table:
                for row in rows:
                    trow = table.row()
                    for cell_text in row:
                        # markdown=True renders **bold** natively;
                        # backticks have no table face, so they go.
                        trow.cell(cell_text.replace("`", ""))
            pdf.ln(3)
            continue
        if line.startswith("# "):
            pdf.set_text_color(*PURPLE)
            if first_title:
                pdf.set_font("serif", "B", 19)
                pdf.multi_cell(0, 9, line[2:].strip(), align="C",
                               new_x=XPos.LMARGIN, new_y=YPos.NEXT)
                first_title = False
            else:
                pdf.set_font("serif", "B", 15)
                pdf.multi_cell(0, 8, line[2:].strip(),
                               new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            pdf.set_text_color(*INK)
            pdf.ln(2)
            continue
        if line.startswith("## "):
            pdf.ln(2)
            pdf.set_text_color(*PURPLE)
            write_runs(pdf, line[3:].strip(), "serif", "B", 13, 7)
            pdf.set_text_color(*INK)
            pdf.ln(8)
            continue
        if line.startswith("### "):
            pdf.ln(1)
            write_runs(pdf, line[4:].strip(), "serif", "B", 11.5, 6.4)
            pdf.ln(7.4)
            continue
        if line.startswith("- "):
            # Bullet: gather wrapped continuations, set plain
            # (the house pattern of the sibling builders), but
            # run-aware so no script glyph is dropped.
            text = line[2:].strip()
            while i < len(lines) and lines[i].startswith("  ") and \
                    lines[i].strip():
                text += " " + lines[i].strip()
                i += 1
            plain = re.sub(r"(\*\*|\*|`)", "", text)
            pdf.set_font("serif", "", 10.5)
            pdf.set_text_color(*INK)
            pdf.cell(4, 5.4, "•")
            write_runs(pdf, plain, "serif", "", 10.5, 5.4)
            pdf.ln(7)
            continue
        if not line.strip():
            pdf.ln(1.6)
            continue
        # A paragraph (numbered items included): gather soft wraps.
        text = line.strip()
        while i < len(lines) and lines[i].strip() and \
                not lines[i].startswith(("#", "- ", "|", "```", "---")) and \
                not numbered.match(lines[i]):
            text += " " + lines[i].strip()
            i += 1
        pdf.set_text_color(*INK)
        spans(pdf, text)

    pdf.output(str(OUT))
    print(f"struck {OUT.name}: {OUT.stat().st_size} bytes, "
          f"{pdf.pages_count} pages")


if __name__ == "__main__":
    main()

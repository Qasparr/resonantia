#!/usr/bin/env python3
# ===============================================================
#  build_euler_helix_annex_pdf.py — strike the Teacher's
#  Edition MAGVS PDF of THE-EULER-HELIX-ANNEX-OF-THE-TWELVE-
#  TONGUES from its markdown.
#
#  Epigraph: "From Cotes's formula … to Euler's exponential
#  form is an easy step, yet over a third of a century
#  intervened." — F. Cajori, American Mathematical Monthly
#  20 (1913), as seated in the base audit's W3. The annex it
#  prefaces weighs the exhibit's concepts in twelve tongues;
#  the weighing script is pontifex/research/euler-helix-
#  annex/weigh_annex.py, and no number stands in the annex
#  that the script does not print.
#  Authorship attributed exclusively to Johnathan 'Qasparr'
#  Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
#  Sol in 9° 45' Sagittarius (249° 45'), Luna in 18° 27' Virgo
#  (168° 27'), dies Martis, Moon 10 / Day 5 of 28,
#  Anno V:xii e.n. — 93
#  Method of Science, Aim of Religion.
# ===============================================================
# MECHANISM: a line state-machine over the annex's disciplined
#   markdown subset (headings, rules, bullets, tables,
#   paragraphs with **bold** / *italic* / `code` spans),
#   rendered with fpdf2, on the pattern of the base audit's
#   builder. Faces, per the founder's font directive: the Lex
#   Stellarrvm Familia — the master face for the body, and the
#   Familia's own tongue members for the words of §IV, routed
#   by Unicode block at every write (the route table stands in
#   face_for() below; the Coptic letters that live inside the
#   Greek block, U+03E2–U+03EF, route to the Coptic member
#   before the Greek range is consulted; the Hangul
#   compatibility jamo route to the Korean member; kanji
#   glosses ride the Japanese member). The font audit was
#   struck before this build (fontTools over all fourteen
#   members): 245 non-ASCII codepoints spent, 0 missing at
#   their routed faces. Emphasis is typographic, as in the
#   base builder: **bold** spans render in the house purple —
#   the Familia seats one weight per member, and no faux bold
#   is struck or claimed. multi_cell is always given explicit
#   new_x/new_y (the fpdf2 pen gotcha, AGENTS.md).
# DOCTRINE:  the PDF is the presentation; the markdown remains
#   the source of truth. Never edit the PDF — red-pen the
#   markdown and rebuild. One rendering limit is marked in the
#   annex's colophon, not hidden: Arabic is written in its
#   Familia member in logical order without ligature shaping;
#   the §IV breakdowns are the audit trail of record.
# 93 — Live, Love, and let Love, Live.

"""Strike THE-EULER-HELIX-ANNEX-OF-THE-TWELVE-TONGUES-MAGVS.pdf."""

import re
from pathlib import Path

from fpdf import FPDF, XPos, YPos

HERE = Path(__file__).resolve().parent
SRC = HERE / "THE-EULER-HELIX-ANNEX-OF-THE-TWELVE-TONGUES.md"
OUT = HERE / "THE-EULER-HELIX-ANNEX-OF-THE-TWELVE-TONGUES-MAGVS.pdf"
FONTS = (Path.home() / "workspace/pontifex/fonts/"
         "lex-stellarrvm-family-66")
LOGO = Path.home() / "workspace/templates/doctrine-logo.png"

PURPLE = (43, 16, 84)
GOLD = (150, 112, 20)
INK = (26, 22, 30)
MUTED = (104, 96, 116)
RULE = (184, 148, 32)

PAGE_W = 210.0
MARGIN = 18.0
TEXT_W = PAGE_W - 2 * MARGIN

# MECHANISM: face registry — fpdf family name -> Familia file.
FACES = {
    "lex": "LexStellarrvm.ttf",
    "greek": "LexStellarrvm-Greek.ttf",
    "hebrew": "LexStellarrvm-Hebrew.ttf",
    "arabic": "LexStellarrvm-Arabic.ttf",
    "geez": "LexStellarrvm-Geez.ttf",
    "armenian": "LexStellarrvm-Armenian.ttf",
    "coptic": "LexStellarrvm-Coptic.ttf",
    "georgian": "LexStellarrvm-Georgian.ttf",
    "glagolitic": "LexStellarrvm-Glagolitic.ttf",
    "cyrillic": "LexStellarrvm-Cyrillic.ttf",
    "japanese": "LexStellarrvm-Japanese.ttf",
    "korean": "LexStellarrvm-Korean.ttf",
}


def face_for(ch):
    """Route one character to its Familia member's family name.

    MECHANISM: block boundaries in consultation order — the
    Coptic letters inside the Greek block first, then the
    Hangul compatibility jamo and CJK glosses, then the
    script blocks, Greek last among the routed ranges (its
    extended range would otherwise swallow its neighbours).
    Anything unrouted rides the master face.
    """
    cp = ord(ch)
    if 0x03E2 <= cp <= 0x03EF:
        return "coptic"
    if 0x3130 <= cp <= 0x318F:
        return "korean"
    if 0x4E00 <= cp <= 0x9FFF:
        return "japanese"
    if 0x0590 <= cp <= 0x05FF:
        return "hebrew"
    if 0x0600 <= cp <= 0x06FF:
        return "arabic"
    if 0x1200 <= cp <= 0x137F:
        return "geez"
    if 0x0530 <= cp <= 0x058F:
        return "armenian"
    if 0x10A0 <= cp <= 0x10FF:
        return "georgian"
    if 0x2C00 <= cp <= 0x2C5F:
        return "glagolitic"
    if 0x2C80 <= cp <= 0x2CFF:
        return "coptic"
    if 0x0400 <= cp <= 0x04FF:
        return "cyrillic"
    if 0x3040 <= cp <= 0x30FF:
        return "japanese"
    if 0xAC00 <= cp <= 0xD7AF or 0x1100 <= cp <= 0x11FF:
        return "korean"
    if 0x0370 <= cp <= 0x03FF or 0x1F00 <= cp <= 0x1FFF:
        return "greek"
    return "lex"


def runs(text):
    """Split a string into (face, piece) runs by face_for()."""
    out = []
    cur, buf = None, ""
    for ch in text:
        f = face_for(ch)
        if f == cur:
            buf += ch
        else:
            if buf:
                out.append((cur, buf))
            cur, buf = f, ch
    if buf:
        out.append((cur, buf))
    return out


class Annex(FPDF):
    """The MAGVS dress: logo head on page 1, resolving footers."""

    def footer(self):
        self.set_y(-14)
        self.set_font("lex", "", 7.5)
        self.set_text_color(*MUTED)
        self.cell(0, 8,
                  f"— {self.page_no()} of {{nb}} — | All Rights "
                  "Reserved, Without Prejudice | Flagpole of Claim "
                  "and Coinage reserved", align="C")


def spans(text):
    """Split a markdown line into (kind, segment) spans."""
    out = []
    pos = 0
    for m in re.finditer(r"(\*\*.+?\*\*|\*[^*]+?\*|`[^`]+?`)", text):
        if m.start() > pos:
            out.append(("plain", text[pos:m.start()]))
        tok = m.group(0)
        if tok.startswith("**"):
            out.append(("bold", tok[2:-2]))
        elif tok.startswith("`"):
            out.append(("code", tok[1:-1]))
        else:
            out.append(("italic", tok[1:-1]))
        pos = m.end()
    if pos < len(text):
        out.append(("plain", text[pos:]))
    return out


def write_mixed(pdf, text, lh):
    """Write text, switching faces per script run.

    MECHANISM: pdf.write() honours the currently set face; the
    helper walks the runs, sets each run's face at the caller's
    size, writes it, and restores the caller's face at the end.
    """
    fam, size = pdf.font_family, pdf.font_size_pt
    for face, piece in runs(text):
        if piece:
            pdf.set_font(face, "", size)
            pdf.write(lh, piece)
    pdf.set_font(fam, "", size)


def write_flow(pdf, text, size=10.5, lh=5.6, indent=0.0):
    """Write one paragraph, span by span, as a single flow."""
    pdf.set_font("lex", "", size)
    first = True
    for kind, seg in spans(text):
        if kind == "bold":
            pdf.set_text_color(*PURPLE)
        elif kind == "code":
            pdf.set_text_color(90, 40, 130)
        elif kind == "italic":
            pdf.set_text_color(*MUTED)
        else:
            pdf.set_text_color(*INK)
        if first and indent:
            pdf.set_x(MARGIN + indent)
        write_mixed(pdf, seg, lh)
        first = False
    pdf.set_text_color(*INK)
    pdf.ln(lh + 1.6)


def para(pdf, text, **kw):
    pdf.set_x(MARGIN)
    write_flow(pdf, text, **kw)


def heading(pdf, text, level):
    if level == 2:
        pdf.ln(4)
        pdf.set_font("lex", "", 15)
        pdf.set_text_color(*PURPLE)
        pdf.multi_cell(0, 7.5, text, new_x=XPos.LMARGIN,
                       new_y=YPos.NEXT)
        pdf.set_draw_color(*RULE)
        pdf.set_line_width(0.5)
        y = pdf.get_y() + 0.8
        pdf.line(MARGIN, y, PAGE_W - MARGIN, y)
        pdf.ln(3.4)
    else:
        pdf.ln(2.5)
        pdf.set_font("lex", "", 12)
        pdf.set_text_color(*PURPLE)
        pdf.multi_cell(0, 6.5, text, new_x=XPos.LMARGIN,
                       new_y=YPos.NEXT)
        pdf.ln(1.2)
    pdf.set_text_color(*INK)


def table_widths(head):
    """Per-table column widths, keyed by the first header cell."""
    key = head[0].strip()
    n = len(head)
    if key == "Concept" and n == 5:
        return [21.0, 30.0, 15.0, 27.0, TEXT_W - 93.0]
    if key == "Concept" and n == 6:  # the Latin tables carry two banks
        return [21.0, 24.0, 13.0, 13.0, 27.0, TEXT_W - 98.0]
    if key == "Value":   # the bridges table
        return [13.0, 42.0, 42.0, TEXT_W - 97.0]
    if key == "Word":    # the partings table
        return [26.0, 30.0, 13.0, 22.0, TEXT_W - 91.0]
    return [TEXT_W / n] * n


def table(pdf, rows):
    """Render a markdown table; row height measured, never estimated.

    MECHANISM: each cell is dry-run through multi_cell itself for
    its line count; the row height is the tallest cell's. Cell
    lines are then drawn directly so script faces can switch
    mid-line (multi_cell cannot switch faces inside a string).
    """
    widths = table_widths(rows[0])
    pdf.set_font("lex", "", 8.6)
    for ri, row in enumerate(rows):
        lines_max = 1
        cell_lines = []
        for ci, cell in enumerate(row):
            txt = re.sub(r"[*`]", "", cell.strip())
            got = pdf.multi_cell(widths[ci] - 1.5, 4.4, txt,
                                 dry_run=True, output="LINES")
            cell_lines.append((txt, got))
            lines_max = max(lines_max, len(got))
        rh = lines_max * 4.4 + 1.6
        if pdf.get_y() + rh > 297 - 20:
            pdf.add_page()
        x = MARGIN
        y0 = pdf.get_y()
        for ci, (txt, cell_got) in enumerate(cell_lines):
            if ri == 0:
                pdf.set_text_color(*PURPLE)
            else:
                pdf.set_text_color(*INK)
            for li, line_txt in enumerate(cell_got):
                cx = x
                cy = y0 + li * 4.4 + 4.0
                for face, piece in runs(line_txt):
                    pdf.set_font(face, "", 8.6)
                    w = pdf.get_string_width(piece)
                    pdf.text(cx, cy, piece)
                    cx += w
            x += widths[ci]
        pdf.set_xy(MARGIN, y0 + rh)
        pdf.set_draw_color(200, 190, 220)
        pdf.set_line_width(0.2)
        pdf.line(MARGIN, y0 + rh - 0.8, PAGE_W - MARGIN,
                 y0 + rh - 0.8)
    pdf.set_font("lex", "", 10.5)
    pdf.ln(2.5)


def main():
    lines = SRC.read_text(encoding="utf-8").splitlines()
    pdf = Annex("P", "mm", "A4")
    pdf.set_margins(MARGIN, 16, MARGIN)
    pdf.set_auto_page_break(True, 20)
    pdf.alias_nb_pages()
    for fam, fn in FACES.items():
        pdf.add_font(fam, "", str(FONTS / fn))
    pdf.add_page()

    i = 0
    # --- the header block: logo, title, subtitle, authorship ---
    if LOGO.exists():
        pdf.image(str(LOGO), x=(PAGE_W - 34) / 2, w=34)
        pdf.ln(3)
    while i < len(lines):
        ln = lines[i]
        i += 1
        if ln.startswith("# "):
            pdf.set_font("lex", "", 23)
            pdf.set_text_color(*PURPLE)
            pdf.multi_cell(0, 10.5, ln[2:].strip(), align="C",
                           new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            pdf.ln(1.5)
        elif ln.startswith("*Subtitle:*"):
            pdf.set_font("lex", "", 11.5)
            pdf.set_text_color(*MUTED)
            pdf.multi_cell(0, 6.2, ln.replace("*", ""), align="C",
                           new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            pdf.ln(2.5)
        elif ln.strip() == "---":
            pdf.set_draw_color(*RULE)
            pdf.set_line_width(0.6)
            y = pdf.get_y() + 1
            pdf.line(MARGIN, y, PAGE_W - MARGIN, y)
            pdf.ln(5)
            break
        elif ln.strip():
            pdf.set_font("lex", "", 10.5)
            pdf.set_text_color(*INK)
            pdf.multi_cell(0, 5.8, ln.strip(), align="C",
                           new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_text_color(*INK)

    # --- the body ---
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("## "):
            heading(pdf, ln[3:].strip(), 2)
            i += 1
        elif ln.startswith("### "):
            heading(pdf, ln[4:].strip(), 3)
            i += 1
        elif ln.strip() == "---":
            pdf.ln(2)
            pdf.set_draw_color(*RULE)
            pdf.set_line_width(0.4)
            y = pdf.get_y()
            pdf.line(MARGIN, y, PAGE_W - MARGIN, y)
            pdf.ln(4)
            i += 1
        elif ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c for c in lines[i].strip().strip("|")
                         .split("|")]
                if not all(set(c.strip()) <= set("-: ")
                           for c in cells):
                    rows.append(cells)
                i += 1
            table(pdf, rows)
        elif ln.startswith("- "):
            pdf.set_x(MARGIN)
            pdf.set_font("lex", "", 10.5)
            pdf.set_text_color(*GOLD)
            pdf.cell(5, 5.6, "•")
            pdf.set_text_color(*INK)
            write_flow(pdf, ln[2:].strip())
            i += 1
        elif ln.strip():
            buf = [ln.strip()]
            i += 1
            while (i < len(lines) and lines[i].strip()
                   and not lines[i].startswith(("#", "- ", "|"))):
                buf.append(lines[i].strip())
                i += 1
            para(pdf, " ".join(buf))
        else:
            i += 1

    pdf.output(str(OUT))
    print("struck", OUT, OUT.stat().st_size, "bytes,",
          pdf.pages_count, "pages")


if __name__ == "__main__":
    main()

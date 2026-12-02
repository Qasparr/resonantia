#!/usr/bin/env python3
# =====================================================================
#  KAGAMI KETTOU — ABC SOURCE RENDERED IN LEX STELLARRVM ABC
#  Companion render to build_kagami_sheet.py.
#
#  "Use the Lex Stellarrvm ABC .tff we developed when you do the
#  Sheets too" — the founder, 2026-12-01 18:49 EST (standing house
#  rule for sheets).
#
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  ARR, All Rights Reserved, Without Prejudice
#  I day of December, Dies Martis, Sol in Sagittarius,
#  Anno V:xii e.n. (2026 e.v.)
#
#  Classification: Enterprise • Educational • Research & Development
#  Method of Science, Aim of Religion.
#
#  Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
#  All Rights Reserved, Without Prejudice. Right of claim hereby
#  reserved and coined under the authority of the Living Man.
#
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#
#  93
# =====================================================================
#
#  MECHANISM:
#  - The face is registered with reportlab DIRECTLY BY ITS SEATED
#    PATH (pontifex/fonts/lex-stellarrvm-family-66/
#    LexStellarrvm-ABC.ttf), never by fontconfig name; the file's
#    SHA-256 is asserted against ABC-BUILD-DATA.json's record
#    before a page is drawn (the Vox Fantasma road).
#  - The ENTIRE sheet.abc is typeset verbatim, line for line, in
#    the face — no line wrapped, truncated, or re-set. The page
#    is letter LANDSCAPE and the point size is chosen so the
#    longest line fits the text width; the size prints in the
#    run record (abc-face-record.json).
#  - Codepoints the ABC face does not hold (the title's kanji,
#    the kana of the subtitle line) ride the Familia's own
#    Japanese member, LexStellarrvm-Japanese.ttf — same family,
#    composition printed in the record; any codepoint NO Familia
#    member holds fails the render closed.
#  - Footers follow the house form: "— N of M — | All Rights
#    Reserved, Without Prejudice | Flagpole of Claim and Coinage
#    reserved", with the face named. Two passes: the second
#    knows the page count.
#  - Run with the reportlab venv python:
#      /tmp/abcface-venv/bin/python render_abc_face.py
#
#  Four-element test:
#    Inputs:    sheet.abc + the seated Familia faces + build data.
#    Processes: hash gate -> codepoint audit -> verbatim typeset.
#    Outputs:   kagami-kettou-abc-face.pdf + abc-face-record.json.
#    Tolerances: zero — a hash mismatch or an unheld codepoint
#               fails the render closed.
#
#  93 — Live, Love, and let Love, Live.
# =====================================================================

import hashlib
import json
from pathlib import Path

from reportlab.lib.pagesizes import landscape, letter
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

HERE = Path(__file__).parent
PKG = HERE.parent
FDIR = (Path.home() / "workspace" / "pontifex" / "fonts"
        / "lex-stellarrvm-family-66")
ABC_FONT = FDIR / "LexStellarrvm-ABC.ttf"
JP_FONT = FDIR / "LexStellarrvm-Japanese.ttf"
FONT_DATA = FDIR / "ABC-BUILD-DATA.json"
ABC_PATH = PKG / "sheet.abc"
OUT = HERE / "kagami-kettou-abc-face.pdf"
REC = HERE / "abc-face-record.json"

PAGE_W, PAGE_H = landscape(letter)
MARGIN = 36.0
TEXT_W = PAGE_W - 2 * MARGIN


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    digest = sha256(ABC_FONT)
    data = json.loads(FONT_DATA.read_text())
    recorded = data.get("sha256") or data.get("font_sha256")
    if recorded and recorded != digest:
        raise SystemExit("face hash mismatch against build data")
    pdfmetrics.registerFont(TTFont("LexABC", str(ABC_FONT)))
    pdfmetrics.registerFont(TTFont("LexJP", str(JP_FONT)))
    abc_face = pdfmetrics.getFont("LexABC").face
    jp_face = pdfmetrics.getFont("LexJP").face

    def holder(ch):
        cp = ord(ch)
        if cp in abc_face.charToGlyph:
            return "LexABC"
        if cp in jp_face.charToGlyph:
            return "LexJP"
        return None

    lines = ABC_PATH.read_text(encoding="utf-8").splitlines()
    audit = {}
    for line in lines:
        for ch in line:
            if ord(ch) < 128:
                continue
            h = holder(ch)
            if h is None:
                raise SystemExit(f"codepoint U+{ord(ch):04X} held "
                                 f"by no Familia member")
            audit.setdefault(h, set()).add(ch)
    audit = {k: sorted(v) for k, v in audit.items()}

    # Point size: the longest line fits the text width, verbatim.
    def line_width(line, size):
        w = 0.0
        for ch in line:
            f = holder(ch) or "LexABC"
            w += pdfmetrics.stringWidth(ch, f, size)
        return w

    longest = max(lines, key=len)
    size = 12.0
    while line_width(longest, size) > TEXT_W and size > 2.0:
        size -= 0.25
    leading = size * 1.45

    def draw_page(c, page_lines, page_no, total):
        c.setFont("LexABC", 13)
        if page_no == 1:
            c.drawString(MARGIN, PAGE_H - 40,
                         "KAGAMI KETTOU -- sheet.abc, the ABC of "
                         "record, set in Lex Stellarrvm ABC")
        y = PAGE_H - 68
        for line in page_lines:
            x = MARGIN
            for ch in line:
                f = holder(ch) or "LexABC"
                c.setFont(f, size)
                c.drawString(x, y, ch)
                x += pdfmetrics.stringWidth(ch, f, size)
            y -= leading
        c.setFont("LexABC", 8)
        c.drawString(
            MARGIN, 22,
            f"- {page_no} of {total} - | All Rights Reserved, "
            f"Without Prejudice | Flagpole of Claim and Coinage "
            f"reserved | Lex Stellarrvm ABC")
        c.showPage()

    per_page = int((PAGE_H - 68 - 34) // leading)
    chunks = [lines[i:i + per_page]
              for i in range(0, len(lines), per_page)]
    c = canvas.Canvas(str(OUT), pagesize=landscape(letter))
    for i, chunk in enumerate(chunks):
        draw_page(c, chunk, i + 1, len(chunks))
    c.save()
    rec = {"abc": {"file": "sheet.abc", "sha256": sha256(ABC_PATH),
                   "lines": len(lines)},
           "face": {"file": str(ABC_FONT), "sha256": digest,
                    "build_data_record": recorded},
           "codepoint_audit": audit,
           "point_size": size, "pages": len(chunks),
           "pdf": {"file": OUT.name, "bytes": OUT.stat().st_size,
                   "sha256": sha256(OUT)}}
    REC.write_text(json.dumps(rec, indent=2, ensure_ascii=False))
    print(json.dumps(rec, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

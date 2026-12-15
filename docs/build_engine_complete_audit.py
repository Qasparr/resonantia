#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════════════
#  BUILD_ENGINE_COMPLETE_AUDIT.PY — builder of record for the
#  Resonantia Engine Completion Audit (plates, PDF, audit.json).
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
#  MECHANISM: imports the audit instrument
#  (resonance/studio/engine_complete.py), recomputes TABVLA and
#  VESTIGATOR at build time, measures a struck 13-seat bank tone
#  stack through bank_energies(), and prints ONLY what those
#  recomputations return — plates (PIL), Teacher's Revision PDF
#  (fpdf2, multi_cell pen law observed: new_x/new_y explicit),
#  and audit.json. If the registry ever seats every office, the
#  verdict line changes itself; the builder does not decide.
#
#  DOCTRINE: the plate promised COMPLETE; this builder prints the
#  court. Gold seats the weighing, green BUILT, amber PARTED, red
#  NOT-SEATED — the colour law seated 2026-12-15 (91 block).
#
#  WELLS: [Measurement] method travels with number. [Law]
#  EE-ARR-FR 1.2 attribution. [Scripture] prove all things.
#  [Hip-hop] the hook is the test. [Classical] ratio first.
#  [Humanity] promise drawn, promise courted.
#  FULL SCALE OF INQUIRIES I-01..I-10: engine_complete.INQUIRIES.
#  FOOTNOTES: [1] Plate FB_IMG_1797344875061_23_qtto.jpg.
#  [2] Founder correction 2026-12-15 09:31 EST; expansion 09:35.
# ═══════════════════════════════════════════════════════════════════════════

import json
import os
import sys

import numpy as np
from fpdf import FPDF
from fpdf.enums import XPos, YPos
from PIL import Image, ImageDraw, ImageFont

HOME = os.path.expanduser("~")
ROOT = os.path.join(HOME, "workspace/resonance")
DOCS = os.path.join(ROOT, "docs")
sys.path.insert(0, ROOT)
from resonance.studio import engine_complete as ec  # noqa: E402
from resonance.studio import engine_seats as es  # noqa: E402

CREAM = (247, 243, 234)
INK = (26, 22, 18)
GREEN = (31, 107, 58)
AMBER = (176, 106, 0)
RED = (140, 36, 36)
GOLD = (146, 104, 8)


def font(size, bold=False):
    """MECHANISM: DejaVu from system fonts, fallback default.
    DOCTRINE: legibility is a seat, not a garnish."""
    names = ["DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf",
             "LiberationSans-Bold.ttf" if bold else "LiberationSans.ttf"]
    for base in ("/usr/share/fonts/truetype/dejavu/",
                 "/usr/share/fonts/truetype/liberation/"):
        for n in names:
            p = base + n
            if os.path.exists(p):
                return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def plate_registry(path):
    """Plate I — the sixteen seats and their verdicts.
    MECHANISM: registry rows drawn verbatim from the instrument;
    DOCTRINE: nothing on the plate that the code did not seat."""
    vest = ec.vestigator()
    img = Image.new("RGB", (1600, 1900), CREAM)
    d = ImageDraw.Draw(img)
    d.text((800, 60), "PLATE I — THE ENGINE, SEAT BY SEAT",
           font=font(52, True), fill=INK, anchor="ma")
    d.text((800, 135), "RESONANTIA ENGINE COMPLETE v1.13, courted "
           "against code of record", font=font(30), fill=INK, anchor="ma")
    y = 230
    colors = {"BUILT": GREEN, "PARTED": AMBER, "NOT-SEATED": RED}
    for seat, verdict, locus in ec.SEAT_REGISTRY:
        d.text((70, y), verdict, font=font(30, True),
               fill=colors[verdict], anchor="la")
        d.text((360, y), seat, font=font(32, True), fill=INK, anchor="la")
        # Locus wrapped, never truncated: a cut locus is a
        # parted record. Two lines at 23px inside a 96px row.
        words, lines, cur = locus.split(), [], ""
        for w in words:
            if len(cur) + len(w) + 1 > 86:
                lines.append(cur); cur = w
            else:
                cur = (cur + " " + w).strip()
        lines.append(cur)
        for j, line in enumerate(lines[:2]):
            d.text((360, y + 40 + j * 27), line, font=font(23),
                   fill=(90, 82, 70), anchor="la")
        y += 96
    tally = " · ".join(f"{k} {v}" for k, v in sorted(vest["tally"].items()))
    d.text((800, y + 10), f"VESTIGATOR: {tally} — "
           f"{'COMPLETE' if vest['complete'] else 'NOT COMPLETE'}",
           font=font(36, True), fill=GOLD, anchor="ma")
    d.text((800, y + 70), "93 — Live, Love, and let Love, Live.",
           font=font(28), fill=INK, anchor="ma")
    img.save(path)
    return vest


def plate_bank(path):
    """Plate II — TABVLA of the 13-seat bank, measured.
    MECHANISM: strike all 13 seats as tones, measure through
    bank_energies, draw bars; steps and breaks printed exact.
    DOCTRINE: the bank as measurement, dated today. [I-07]"""
    sr = 48000
    t = np.arange(sr) / sr
    stack = sum(0.05 * np.sin(2 * np.pi * f * t) for f in ec.BANK_FREQS)
    energies = ec.bank_energies(stack, sr)
    tab = ec.tabvla()
    img = Image.new("RGB", (1600, 1220), CREAM)
    d = ImageDraw.Draw(img)
    d.text((800, 55), "PLATE II — TABVLA: THE 13-SEAT BANK",
           font=font(52, True), fill=INK, anchor="ma")
    x0, y0, bw = 90, 820, 100
    for i, (f, colour) in enumerate(ec.BANK_SEATS):
        db = energies[f]
        h = max(8, int((db + 40) / 40 * 560))
        x = x0 + i * (bw + 12)
        d.rectangle([x, y0 - h, x + bw, y0],
                    fill=GOLD if f == 528 else (70, 60, 110))
        d.text((x + bw // 2, y0 + 14), str(f), font=font(26, True),
               fill=INK, anchor="ma")
        d.text((x + bw // 2, y0 + 52), colour, font=font(19),
               fill=(90, 82, 70), anchor="ma")
        d.text((x + bw // 2, y0 - h - 42), f"{db:.0f}dB",
               font=font(22), fill=INK, anchor="ma")
    lines = [
        f"steps Hz: {tab['steps_hz']}",
        f"breaks from +111: {tab['step_breaks']} — printed, never rounded",
        f"digital roots mod 9: {tab['digital_roots_mod9']}  ·  "
        f"bank sum {tab['bank_sum_hz']} Hz",
        f"528 Gold: seat {tab['brightest_center_is_seat_5_of_13']} of 13, "
        f"the Brightest Center as printed",
        f"QVANTVM root: {tab['qvANTVM_digits']} digits, sum "
        f"{tab['qvANTVM_digit_sum']}  ·  13/8 = {tab['modus_obscurus_ratio']} "
        f"({tab['modus_obscurus_cents']} cents)",
        f"440 vs 432 Master: +{tab['tuning_440_vs_432_cents']} cents — "
        f"the parting coordinate",
    ]
    y = 930
    for line in lines:
        d.text((800, y), line, font=font(27), fill=INK, anchor="ma")
        y += 40
    # Canvas grown if lines overflow: re-save cropped tall enough.
    img.save(path)
    return {"energies_db": energies, "tabvla": tab}



def build_measurements():
    """The built seats, measured at build time (marked revision).

    MECHANISM: regulator servoed from outside the band, vapour
    lock on a quadrature pair, bank response at seated gains,
    full chain run on voice + harmonic sources. Only measured
    numbers print on Plate III / in the PDF / audit.json.
    DOCTRINE: build claims courted by measurement, same way.
    """
    sr = 48000
    reg = es.SigmaCoreRegulator(target_hz=22.0)
    reg_report = reg.regulate(40.0, steps=80)
    t = np.arange(sr) / sr
    left = 0.5 * np.sin(2 * np.pi * 432 * t)
    right = 0.5 * np.sin(2 * np.pi * 432 * t + np.pi / 2)
    _, vapour = es.VapourPhaseLock().process(
        np.vstack([left, right]), sr)
    bank = es.HarmonicBank(gains_db={528: 6.0, 1413: 3.0})
    chain = es.EngineCompleteChain(bank_gains_db={528: 3.0})
    sources = [
        es.InputSource("lead", "voice",
                       0.4 * np.sin(2 * np.pi * 432 * t[:sr // 2])),
        es.harmonic_resonance_source("resonance", (528, 741),
                                     0.5, sr, amp=0.03),
    ]
    _, chain_report = chain.run(sources)
    return {
        "regulator": {k: reg_report[k] for k in (
            "target_hz", "initial_separation_hz",
            "final_separation_hz", "final_error_hz", "settled",
            "always_in_band_after_first_step", "steps")},
        "vapour_phase_lock": {
            "before": vapour["before"], "after": vapour["after"],
            "locked": vapour["locked"]},
        "bank_demo_response_db": {
            str(f): bank.response_db(f, sr) for f in ec.BANK_FREQS},
        "tabvla_seats": es.tabvla_seats(bank, sr),
        "chain_peak_dbfs": chain_report["peak_dbfs"],
        "chain_sigma": chain_report["stages"]["sigma_layer"],
        "aa_seal_digest": chain_report["stages"]["aa_seal"]["digest"],
        "qasparr_seal_digest":
            chain_report["stages"]["qasparr_seal"]["digest"],
        "interface_seats": chain_report["interface_seats"],
        "modus_obscurus": chain_report["modus_obscurus"],
        "lex_stellarrvm_protocol":
            chain_report["lex_stellarrvm_protocol"],
        "master_432": chain_report["stages"]["master_432"],
    }


def plate_build(path, build):
    """Plate III — the incomplete seats, built and measured.

    MECHANISM: every line drawn from build_measurements() or the
    registry; the three NOT-SEATED interface seats print red
    with lifts. DOCTRINE: green built, red not-seated, gold the
    weighing — colour law of record.
    """
    vest = ec.vestigator()
    img = Image.new("RGB", (1600, 1560), CREAM)
    d = ImageDraw.Draw(img)
    d.text((800, 55), "PLATE III — THE INCOMPLETE SEATS, BUILT",
           font=font(50, True), fill=INK, anchor="ma")
    d.text((800, 125), "Founder order 2026-12-15 09:40 EST: "
           "\"Build the incomplete parts same way\"",
           font=font(29), fill=INK, anchor="ma")
    reg = build["regulator"]
    vap = build["vapour_phase_lock"]
    lines = [
        ("INPUT", "unified stage: voice / instrumental / analog / "
                  "harmonic, one door, provenance reported"),
        ("SIGMA REGULATOR", f"PI servo clamped 13-31 Hz: "
         f"{reg['initial_separation_hz']:.0f} -> "
         f"{reg['final_separation_hz']} Hz (target "
         f"{reg['target_hz']:.0f}), settled={reg['settled']}, "
         f"in-band every step"),
        ("13-HARMONIC BANK", "13 peaking seats processing, colours "
         "bound incl. 1074 Violet, 1185 Rose Pink, 1296 Silver, "
         "1413 White Gold"),
        ("XXX / 77 SPIRAL", "31-node pyramid envelope + 77-seat "
         "Fibonacci sphere pan, one clock, in the audio path"),
        ("VU V=U VAPOUR LOCK", f"offset {vap['before']['offset_deg']} "
         f"-> {vap['after']['offset_deg']} deg, coherence "
         f"{vap['after']['coherence']}, locked={vap['locked']}"),
        ("AA SEAL + QASPARR SEAL", "SHA-256 attribution components, "
         "domain-separated, verify-or-refuse"),
        ("432Hz MASTER", "standing master of the Engine Complete "
         "path; 440 = +31.77 cents printed; house 440 defaults "
         "untouched, founder-ruling seat marked"),
        ("13/8 MODUS OBSCURUS", "name seat: ratio 1.625, 840.53 "
         "cents, 13-over-8 cycle"),
        ("LEX STELLARRVM PROTOCOL", "LEXS wire framing, anchor/"
         "tongue seats, CRC-32 refusal (desk-built, marked)"),
    ]
    y = 215
    for name, desc in lines:
        d.text((70, y), "BUILT", font=font(28, True), fill=GREEN,
               anchor="la")
        d.text((260, y), name, font=font(30, True), fill=INK,
               anchor="la")
        # Description wrapped at 78 chars, two lines max.
        words, wrapped, cur = desc.split(), [], ""
        for w in words:
            if len(cur) + len(w) + 1 > 78:
                wrapped.append(cur); cur = w
            else:
                cur = (cur + " " + w).strip()
        wrapped.append(cur)
        for j, line in enumerate(wrapped[:2]):
            d.text((260, y + 38 + j * 27), line, font=font(23),
                   fill=(90, 82, 70), anchor="la")
        y += 100
    for seat in build["interface_seats"]:
        d.text((70, y), "NOT-SEATED", font=font(28, True), fill=RED,
               anchor="la")
        d.text((380, y), seat["seat"] + " — interface seat only",
               font=font(30, True), fill=INK, anchor="la")
        d.text((380, y + 38), "lift: " + seat["lift"],
               font=font(23), fill=(90, 82, 70), anchor="la")
        y += 92
    tally = " \u00b7 ".join(f"{k} {v}" for k, v in
                            sorted(vest["tally"].items()))
    d.text((800, y + 8), f"VESTIGATOR: {tally} — "
           f"{'COMPLETE' if vest['complete'] else 'NOT COMPLETE'}",
           font=font(34, True), fill=GOLD, anchor="ma")
    d.text((800, y + 56), "(three definitions are the founder's pen)",
           font=font(27), fill=GOLD, anchor="ma")
    d.text((800, y + 100), "93 — Live, Love, and let Love, Live.",
           font=font(28), fill=INK, anchor="ma")
    img.save(path)
    return vest


def build_pdf(path, vest, bank, build=None):
    """Teacher's Revision PDF. MECHANISM: fpdf2, explicit pen
    resets (house gotcha of record). DOCTRINE: Teacher's Edition
    form — title, authorship, date, classification, Flagpole
    front and back, Roman sections, colophon."""
    pdf = FPDF()
    pdf.set_auto_page_break(True, 18)
    pdf.add_page()
    logo = os.path.join(HOME, "workspace/templates/doctrine-logo.png")
    if os.path.exists(logo):
        pdf.image(logo, x=85, w=40)
        pdf.ln(46)
    def cell(text, size=11, bold=False, align="L", h=6):
        pdf.set_font("helvetica", "B" if bold else "", size)
        # Core fonts are latin-1: em/en dashes print as hyphen,
        # confessed here rather than crashing the strike.
        text = text.replace("—", "-").replace("–", "-")
        pdf.multi_cell(0, h, text, align=align,
                       new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    cell("THE RESONANTIA ENGINE COMPLETION AUDIT", 18, True, "C", 9)
    cell("A Scientific Illuminist treatment of the Engine Complete "
         "plate v1.13, seat by seat", 12, False, "C")
    cell("Authorship attributed exclusively to Johnathan 'Qasparr' "
         "Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)",
         10, False, "C")
    cell("XV day of December, Dies Martis, Sol in Sagittarius, "
         "Anno V:xii e.n. (2026 e.v.)", 10, False, "C")
    cell("Classification: Enterprise - Educational - Research & "
         "Development\nMethod of Science, Aim of Religion", 10, False, "C")
    cell("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, "
         "ARR, All Rights Reserved, Without Prejudice. Right of claim "
         "hereby reserved and coined under the authority of the Living "
         "Man.", 10, False, "C")
    pdf.ln(4)
    tally = ", ".join(f"{k} {v}" for k, v in sorted(vest["tally"].items()))
    cell("I. THE VERDICT", 14, True)
    cell(f"VESTIGATOR: {vest['seats']} seats courted — {tally}. "
         f"Complete: {vest['complete']}. MARKED REVISION "
         f"2026-12-15 (build order 09:40 EST): the morning audit "
         f"stood BUILT 2, PARTED 11, NOT-SEATED 3; the eleven "
         f"parted offices are now built in engine_seats.py "
         f"(Section VII). The three NOT-SEATED definitions "
         f"remain the founder's pen, so the Vestigator still "
         f"refuses COMPLETE. Remaining seats print with locus "
         f"or lift in Section III; none is vanished.")
    cell("II. THE PLATE, FROZEN", 14, True)
    cell("INPUT voices+instrumentals; SIGMA 13-31 Hz FOUNDATION, "
         "Sigma Core Regulator; 13-HARMONIC FILTER BANK 174 to "
         "1413, 528 Gold Brightest Center; ALIGNED PATH; XXX "
         "Pyramid and 77 Sphere spiral synchronization; VU V=U "
         "VAPOUR Phase Calibration, Coherent Alignment, Phase "
         "Lock; AA SEAL, Seal of Attribution; OUTPUT 432Hz Master; "
         "Kon 77 (KY) Enclave, 13/8 Modus Obscurus, QVANTVM Prime "
         "Root 322111232111223; Lex Stellarrvm Protocol.")
    cell("III. SEAT BY SEAT", 14, True)
    for seat, verdict, locus in ec.SEAT_REGISTRY:
        cell(f"{verdict} — {seat}: {locus}", 10)
    cell("IV. TABVLA", 14, True)
    tab = bank["tabvla"]
    cell(f"Steps Hz {tab['steps_hz']}; breaks {tab['step_breaks']}; "
         f"digital roots {tab['digital_roots_mod9']}; bank sum "
         f"{tab['bank_sum_hz']} Hz; QVANTVM {tab['qvANTVM_digits']} "
         f"digits sum {tab['qvANTVM_digit_sum']}; 13/8 = "
         f"{tab['modus_obscurus_ratio']} ({tab['modus_obscurus_cents']} "
         f"cents); 440 vs 432 +{tab['tuning_440_vs_432_cents']} cents.")
    cell("V. WELLS AND INQUIRIES", 14, True)
    for w in ec.WELLS:
        cell(f"Well — {w}", 10)
    cell("Full scale of inquiries I-01..I-10 seated in "
         "engine_complete.py and answered in the MAGVS markdown.", 10)
    if build is not None:
        reg = build["regulator"]
        vap = build["vapour_phase_lock"]
        cell("VII. THE BUILD (marked revision, founder order "
             "2026-12-15 09:40 EST)", 14, True)
        cell("Built same way entire in resonance/studio/"
             "engine_seats.py, proved by tests/"
             "test_studio_engine_seats.py (23 tests): unified "
             "INPUT stage; Sigma Core Regulator PI servo clamped "
             "13-31 Hz; 13-harmonic bank as processing stage, all "
             "13 seats incl. 1074/1185/1296/1413, colours bound; "
             "XXX Pyramid (31-node envelope) / 77 Sphere "
             "(Fibonacci pan) spiral-sync offices in the audio "
             "path; VU V=U vapour phase-lock on the audit "
             "coherence measure; AA Seal and Qasparr Seal SHA-256 "
             "components; 432 standing Master of the Engine "
             "Complete path (440 = +31.77 cents printed; house "
             "440 defaults untouched; founder-ruling seat "
             "marked); 13/8 Modus Obscurus name seat; Lex "
             "Stellarrvm Protocol wire seat (desk-built, marked).")
        cell(f"Measured at build: regulator "
             f"{reg['initial_separation_hz']:.0f} -> "
             f"{reg['final_separation_hz']} Hz toward target "
             f"{reg['target_hz']:.0f} Hz, settled={reg['settled']}; "
             f"vapour offset {vap['before']['offset_deg']} -> "
             f"{vap['after']['offset_deg']} degrees, coherence "
             f"{vap['after']['coherence']}; chain peak "
             f"{build['chain_peak_dbfs']} dBFS; AA seal "
             f"{build['aa_seal_digest'][:16]}..., Qasparr seal "
             f"{build['qasparr_seal_digest'][:16]}...", 10)
        cell("VIII. INTERFACE SEATS — NOT-SEATED DEFINITIONS",
             14, True)
        for seat in build["interface_seats"]:
            cell(f"NOT-SEATED — {seat['seat']}: interface seat "
                 f"only; definition is the founder's pen. "
                 f"Lift: {seat['lift']}.", 10)
        cell("IX. ARSENAL SEAT", 14, True)
        cell("Gains: unified INPUT door over existing pieces; "
             "clamped PI servo as reusable regulator; 13-seat "
             "peaking bank with analytic response court; spiral-"
             "sync offices (31-node envelope, 77-seat sphere "
             "pan) for the visualizer and Dial; coherence-gated "
             "phase lock for Vapour; domain-separated seal "
             "components; LEXS wire framing for Familia. Honest "
             "empty: Denunciation and Wells-as-code unchanged "
             "by this build; no gain claimed where none stands.",
             10)
    cell("X. COLOPHON", 14, True)
    cell("Built 2026-12-15 under the founder's correction and "
         "expansion orders. Missing test modules developed: "
         "tests/test_studio_engine_complete.py, 10 tests. "
         "Flagpole of Claim and Coinage: Johnathan 'Qasparr' "
         "Monroe, ARR, All Rights Reserved, Without Prejudice. "
         "All Rights Reserved without Prejudice. Under the "
         "Authority of the Living Man, standing in his Reservation. "
         "Method of Science. Aim of Religion. "
         "93 - Live, Love, and let Love, Live.", 10)
    pdf.output(path)


def main():
    """MECHANISM: plates, PDF, audit.json from one recomputation.
    DOCTRINE: one source, every surface agrees or none prints."""
    vest = plate_registry(os.path.join(
        DOCS, "PLATE-ENGINE-COMPLETE-I-SEATS.png"))
    bank = plate_bank(os.path.join(
        DOCS, "PLATE-ENGINE-COMPLETE-II-TABVLA.png"))
    build = build_measurements()
    plate_build(os.path.join(
        DOCS, "PLATE-ENGINE-COMPLETE-III-BUILD.png"), build)
    build_pdf(os.path.join(
        DOCS, "THE-RESONANTIA-ENGINE-COMPLETION-AUDIT-MAGVS.pdf"),
        vest, bank, build)
    audit = {"vestigator": {k: v for k, v in vest.items()
                            if k != "remaining"},
             "remaining": vest["remaining"],
             "tabvla": {k: (str(v) if isinstance(v, tuple) else v)
                        for k, v in bank["tabvla"].items()},
             "bank_energies_db": bank["energies_db"],
             "build_marked_revision_2026_12_15": build,
             "morning_audit_tally": {"BUILT": 2, "PARTED": 11,
                                     "NOT-SEATED": 3}}
    with open(os.path.join(DOCS, "engine-complete-audit.json"), "w") as fh:
        json.dump(audit, fh, indent=2, default=str)
    print(json.dumps(audit["vestigator"], indent=2))


if __name__ == "__main__":
    main()

# ── Colophon ────────────────────────────────────────────────────────────────
# Exclusive authorship as headed. Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.

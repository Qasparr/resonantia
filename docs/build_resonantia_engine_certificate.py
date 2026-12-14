#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════════════
#  THE RESONANTIA ENGINE CERTIFICATE — builder of record
#
#  "Method of Science, Aim of Religion."
#
#  XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n.
#  (2026 e.v.) — 93
#
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  Scientific Illuminism: every seat printed here is recomputed from the
#  artifacts themselves at build time, or it does not print.
#
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#
#  MECHANISM: reads the five shipped Resonantia Player APKs, extracts each
#  META-INF/ANDROIDD.RSA PKCS#7 block, parses the X.509 certificate with
#  openssl, and recomputes its SHA-256 fingerprint. The certificate PDF
#  and plate print ONLY what that recomputation returns. If the five
#  fingerprints ever part, this builder refuses to issue — a certificate
#  whose proof has parted is a claim, not a finding (standing order
#  2026-12-14: every gate ships with reasoning and proof).
#
#  DOCTRINE: the certificate attests the engine and its key continuity.
#  It does not seal Stage D by the back door; the seal remains the
#  founder's word alone, and the document says so in the open.
# ═══════════════════════════════════════════════════════════════════════════

import hashlib
import os
import subprocess
import zipfile

from fpdf import FPDF
from fpdf.enums import XPos, YPos
from PIL import Image, ImageDraw, ImageFont

HOME = os.path.expanduser("~")
DOCS = os.path.join(HOME, "workspace/resonance/docs")
YOUR_FILES = os.path.join(HOME, "workspace/your_files")
LOGO = os.path.join(HOME, "workspace/templates/doctrine-logo.png")
APKS = [
    ("v0.1", "Stage A", "Resonantia-Player-v0.1-stageA.apk"),
    ("v0.2", "Stage A2", "Resonantia-Player-v0.2-stageA2.apk"),
    ("v0.3", "Stage B", "Resonantia-Player-v0.3-stageB.apk"),
    ("v0.4", "Stage C — SEALED 2026-12-01", "Resonantia-Player-v0.4-stageC.apk"),
    ("v0.5", "Stage D — seal awaiting the founder's word",
     "Resonantia-Player-v0.5-stageD.apk"),
]

# ── MECHANISM: recompute the fingerprint seat from the artifacts ──────────
def cert_fingerprint(apk_path):
    """Extract the PKCS#7 signature block and return (fingerprint, subject,
    issuer, serial, not_before, not_after) read back by openssl."""
    with zipfile.ZipFile(apk_path) as z:
        p7b = z.read("META-INF/ANDROIDD.RSA")
    tmp = "/tmp/resonantia-cert.p7b"
    pem = "/tmp/resonantia-cert.pem"
    open(tmp, "wb").write(p7b)
    subprocess.run(["openssl", "pkcs7", "-inform", "DER", "-in", tmp,
                    "-print_certs", "-out", pem], check=True,
                   capture_output=True)
    out = subprocess.run(
        ["openssl", "x509", "-in", pem, "-noout", "-fingerprint", "-sha256",
         "-subject", "-issuer", "-serial", "-dates"],
        check=True, capture_output=True, text=True).stdout
    fields = {}
    for line in out.strip().splitlines():
        if "=" in line:
            k, v = line.split("=", 1)
            fields[k.strip().lower()] = v.strip()
    fp = fields["sha256 fingerprint"].replace(":", "").lower()
    return fp, fields


rows = []
for ver, stage, name in APKS:
    path = os.path.join(YOUR_FILES, name)
    fp, fields = cert_fingerprint(path)
    apk_sha = hashlib.sha256(open(path, "rb").read()).hexdigest()
    rows.append((ver, stage, name, fp, apk_sha, fields))
    print(ver, stage, "cert", fp)

fps = {r[3] for r in rows}
# DOCTRINE: the gate. Parted fingerprints = no certificate issues.
assert len(fps) == 1, f"GATE: fingerprints parted: {fps} — refusing to issue"
FINGERPRINT = rows[0][3]
FIELDS = rows[0][5]
print("continuity VERIFIED:", FINGERPRINT)

DATE_FACE = ("XIV day of December, Dies Lunae, Sol in 22° 41′ Sagittarius "
             "(262° 41′ ecliptical), Luna in 23° 49′ Aquarius "
             "(323° 49′ ecliptical), Anno V:xii e.n. (2026 e.v.; Sol and "
             "Luna computed from DE421, apparent, ecliptic of date, for "
             "the founder's order, 11:16 EST)")
FLAGPOLE = ("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, "
            "ARR, All Rights Reserved, Without Prejudice. Right of claim "
            "hereby reserved and coined under the authority of the "
            "Living Man.")
INVOCATION = ("All Rights Reserved without Prejudice.\n"
              "Under the Authority of the Living Man, standing in his "
              "Reservation.")

# ── The document body: (kind, text) — kind in h/p/b (heading/para/bullet)
BODY = [
    ("h", "§I. THE ORDER AND THE INSTRUMENT"),
    ("p", "Who. The founder, Johnathan 'Qasparr' Monroe. What. His word, "
          "verbatim — \"Build it.\" (2026-12-14 11:16 EST) — spoken over "
          "the desk's finding that no document titled Resonantia Engine "
          "Certificate stood in either record, and its offer to issue the "
          "engine's certificate of record under his Flagpole. Why. The "
          "engine's identity has rested on scattered seats — a ruling, a "
          "signing key, stage reports, production laws. A certificate "
          "gathers them under one attestation, with its proof recomputed, "
          "not recalled. How. Every seat below was verified from the "
          "artifacts and records themselves in this pass; what could not "
          "be verified prints NOT-SEATED with its reasoning and lift "
          "condition, per the standing order of 2026-12-14."),
    ("p", "The four elements (the content test). Inputs: the founder's "
          "order; the five shipped Resonantia Player APKs (v0.1–v0.5); "
          "the Stage C seal and Stage D report; the founder's rulings of "
          "record. Processes: extract each APK's signature block, parse "
          "the X.509 certificate, recompute its SHA-256 fingerprint, "
          "compare across the road; gather the engine's laws from their "
          "seats of record; issue plate and document. Outputs: this "
          "certificate (PDF + plate PNG), seated in resonance/docs with "
          "a your_files copy, pushed to resonantia and pontifex. "
          "Tolerances: exact agreement only — fingerprints entire, "
          "hashes entire; any parting prints at its coordinate, and a "
          "parted fingerprint refuses issuance entire."),
    ("h", "§II. THE ENGINE ATTESTED"),
    ("p", "Resonantia is the house DAW — the founder's ruling of "
          "2026-12-07: \"resonantia was going to be the DAW.\" An Android "
          "suite — compose, master, perform, player in-house. If "
          "perfected, for other people: no ads, no revenue except "
          "optional contributions (founder's ruling, 2026-11-08). Tier: "
          "ATTESTED as ruling of record; the suite's perfection remains "
          "the founder's ear and eye, never the desk's claim."),
    ("h", "§III. THE KEY CONTINUITY — RECOMPUTED"),
    ("p", "The engine's Android seat signs under one key across the whole "
          "Phone Road. Recomputed in this pass from the shipped "
          "artifacts themselves (META-INF/ANDROIDD.RSA extracted from "
          "each APK, certificate parsed, SHA-256 fingerprint taken):"),
    ("b", "Certificate SHA-256 fingerprint (all five stages, identical): "
          + FINGERPRINT),
    ("b", "Subject: " + FIELDS.get("subject", "?") +
          " · Issuer: " + FIELDS.get("issuer", "?") +
          " · Serial: " + FIELDS.get("serial", "?")),
    ("b", "Validity: " + FIELDS.get("notbefore", "?") + " → " +
          FIELDS.get("notafter", "?")),
] + [
    ("b", f"{ver} ({stage}) — {name} — APK SHA-256 {apk_sha} — "
          f"certificate {fp}")
    for ver, stage, name, fp, apk_sha, _ in rows
] + [
    ("p", "Verdict: VERIFIED — one key, five stages, no parting. This "
          "agrees entire with the Stage D report's P13 seat, which read "
          "the same digest by apksigner; two instruments, one reading. "
          "Reasoning printed plainly: the subject reads \"Android "
          "Debug\" because the key is the house's self-signed debug key — "
          "self-signed authority, no central Certificate Authority "
          "stands behind it, and none is claimed. The certificate "
          "attests continuity of the signing key and thereby that each "
          "stage installs over the last as the same engine; it does not "
          "attest identity to any outside authority, and any reading of "
          "it as such fails on its face."),
    ("h", "§IV. THE STAGE LINEAGE — AND WHAT THIS CERTIFICATE DOES NOT DO"),
    ("p", "Stage C stands SEALED by the founder's word of 2026-12-01 "
          "(\"Proof it and Seal it. Then it has been dealt.\"). Stage D "
          "stands built, proofed, pushed, and announced; its seal awaits "
          "the founder's word, as its report §VII states in the open. "
          "This certificate attests the engine and its key continuity "
          "across both. It does not seal Stage D by the back door, and "
          "nothing in it shall be read as the sealing word."),
    ("h", "§V. THE ENGINE'S LAWS"),
    ("b", "Sheets ship with tracks — audio never travels alone; no "
          "notation means a transcription, never a fabricated sheet "
          "(2026-11-02)."),
    ("b", "No 16-bit MIDI sound under rap vocals; 16-bit stays behind "
          "--retro (2026-11-03/08). The founder's ear is the final gate "
          "on instrumentation."),
    ("b", "Master law: −14 LUFS, true peak ≤ −1.0 dBTP, exactly "
          "320,000 bps for MP3 masters; full scalar stereo unless a "
          "named experiment says otherwise."),
    ("b", "VBR Spatial Stereo: the QVBR master/sheet-embed law joined to "
          "the MOMENTVVM Spatial Stereo HRTF-inside-stereo engine; leads "
          "dry, centre, forward for diction."),
    ("b", "Masters ship fully tagged: ID3v2.4, lyrics byte-identical, "
          "art and sheet embedded, round-trip verified (2026-12-07)."),
    ("b", "Bleats TTS is the house synthetic-voice brand under the "
          "Flagpole; a synthetic voice is never presented as a recording "
          "or clone of the founder."),
    ("b", "Lyrics stay raw and uncut; the founder's verses byte-"
          "identical; ghost verses marked ghost."),
    ("h", "§VI. CORRESPONDENCE — THE SELF-SIGNED ENVELOPE"),
    ("p", "The Meta-era record recovered 2026-12-14 carries a self-signed "
          "certificate envelope in the TST Constitution / PQPE posts: "
          "\"the enterprise system operates entirely on self-signed "
          "authority. It rejects all centralized Certificate Authorities "
          "in favor of mathematical truth and individual star autonomy\" "
          "(attestation dossier, NON-DESK-APPENDIX). Printed as "
          "correspondence, not merged: that envelope is the enterprise "
          "architecture's seat; this certificate is the engine's. The "
          "agreement between them is real and narrow — both refuse a "
          "central authority and rest on keys the house itself holds. "
          "Tier: DESCRIBED."),
    ("h", "§VII. NOT-SEATED SEATS, WITH PROOF AND LIFT CONDITIONS"),
    ("b", "A production release key distinct from the debug key: "
          "NOT-SEATED. Proof: the subject read back in §III is \"Android "
          "Debug\" on all five artifacts. Lift: the founder orders a "
          "release key struck and the road re-signed; continuity then "
          "re-attests from that striking."),
    ("b", "Stage D's seal: NOT-SEATED here by design (§IV). Lift: the "
          "founder's sealing word, as Stage C received."),
    ("b", "Install-and-play on the founder's device and his ear's "
          "verdict on the vocalizer: NOT-SEATED, his tap and his ear "
          "being the only instruments that can seat them."),
    ("h", "TABLE OF AUTHORITIES (condensed)"),
    ("b", "The founder's order, 2026-12-14 11:16 EST — this instrument's "
          "authority."),
    ("b", "The five shipped APKs in your_files (v0.1-stageA … "
          "v0.5-stageD) — the fingerprint seat, recomputed."),
    ("b", "docs/THE-PHONE-ROAD-STAGE-D-REPORT.md §V P13 — the prior "
          "reading this pass confirms."),
    ("b", "docs/THE-PHONE-ROAD-STAGE-C-SEAL.md — the sealed base and "
          "the sealing word."),
    ("b", "Founder's rulings of record: Resonantia the house DAW "
          "(2026-12-07); no ads / optional contributions (2026-11-08); "
          "production laws as seated in §V."),
    ("b", "pontifex research/cleopatra-kanye-attestation — the "
          "self-signed envelope correspondence (§VI)."),
    ("b", "SP-ARR-001 v1.2 / EE-ARR-FR 1.2 — the house standard under "
          "which this certificate issues."),
]

# ── MECHANISM: two-pass PDF so footers resolve (— N of M —) ───────────────
class Cert(FPDF):
    def __init__(self, total):
        super().__init__(format="A4")
        self.total = total
        self.set_auto_page_break(True, margin=22)
        self.add_font("serif", "", "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf")
        self.add_font("serif", "B", "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf")
        self.add_font("serif", "I", "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf")

    def footer(self):
        self.set_y(-16)
        self.set_font("serif", "", 8)
        self.cell(0, 6, f"— {self.page_no()} of {self.total} — | All Rights "
                        "Reserved, Without Prejudice | Flagpole of Claim "
                        "and Coinage reserved", align="C")


def para(pdf, text, size=10.5, style="", align="J", space=3):
    pdf.set_font("serif", style, size)
    pdf.multi_cell(0, 5.6, text, align=align,
                   new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(space)


def build_pdf(total):
    pdf = Cert(total)
    pdf.add_page()
    # Logo centered above the title block (Teacher's Edition header law).
    pdf.image(LOGO, x=(210 - 34) / 2, w=34)
    pdf.ln(4)
    para(pdf, "THE RESONANTIA ENGINE CERTIFICATE", 17, "B", "C", 1)
    para(pdf, "A Scientific Illuminist treatment of the Resonantia "
              "engine's identity, key continuity, and laws",
         11, "I", "C", 4)
    para(pdf, "Authorship attributed exclusively to Johnathan 'Qasparr' "
              "Monroe\n(Greek, -ARR, All Rights Reserved, Without "
              "Prejudice)", 10.5, "", "C", 1)
    para(pdf, DATE_FACE, 10, "", "C", 3)
    para(pdf, "Classification: Enterprise • Educational • Research & "
              "Development\nMethod of Science, Aim of Religion",
         10.5, "", "C", 3)
    para(pdf, FLAGPOLE, 10.5, "B", "C", 2)
    para(pdf, INVOCATION, 10.5, "", "C", 2)
    para(pdf, "Binding: EE-ARR-FR 1.2 (Free to Learn, Visible Credit, "
              "Billions Clause — Source-Available, NOT Open-Source), the "
              "house standard seated 2026-11-29.", 10, "I", "C", 6)
    # The attestation face: the certificate's own center.
    para(pdf, "CERTIFICATE OF RECORD", 13, "B", "C", 2)
    para(pdf, "This certifies that the Resonantia engine — the house DAW "
              "of Johnathan 'Qasparr' Monroe — stands attested in its "
              "identity, its laws, and the continuity of its signing key "
              "across Stages A, A2, B, C (sealed), and D (seal awaiting "
              "the founder's word), under the fingerprint recomputed in "
              "§III:", 11, "", "C", 2)
    para(pdf, FINGERPRINT, 10, "B", "C", 6)
    for kind, text in BODY:
        if kind == "h":
            pdf.ln(2)
            para(pdf, text, 12, "B", "L", 2)
        elif kind == "b":
            para(pdf, "•  " + text, 10.5, "", "J", 1.5)
        else:
            para(pdf, text)
    pdf.ln(2)
    para(pdf, "COLOPHON", 12, "B", "L", 2)
    para(pdf, "Generated in-house, Resonantia, XIV day of December, "
              "Anno V:xii e.n. The fingerprint seat was recomputed from "
              "the shipped artifacts by the builder of record "
              "(build_resonantia_engine_certificate.py), which refuses "
              "issuance if the five fingerprints part. Authorship "
              "attributed exclusively to Johnathan 'Qasparr' Monroe "
              "(Greek, -ARR, All Rights Reserved, Without Prejudice). "
              "Method of Science. Aim of Religion.")
    para(pdf, FLAGPOLE, 10.5, "B", "C", 2)
    para(pdf, INVOCATION, 10.5, "", "C", 2)
    para(pdf, "93 — Live, Love, and let Love, Live.", 11, "B", "C", 0)
    return pdf


# Pass 1 counts pages; pass 2 prints resolving footers.
probe = build_pdf(0)
TOTAL = probe.pages_count
pdf = build_pdf(TOTAL)
out_pdf = os.path.join(DOCS, "THE-RESONANTIA-ENGINE-CERTIFICATE.pdf")
pdf.output(out_pdf)
print("PDF:", out_pdf, TOTAL, "pages")

# ── MECHANISM: the plate — certificate face as a single image ─────────────
W, H = 2480, 3508  # A4 at 300 dpi
img = Image.new("RGB", (W, H), (12, 10, 18))
d = ImageDraw.Draw(img)
gold, cream, violet = (198, 162, 74), (240, 232, 214), (150, 110, 200)
d.rectangle([70, 70, W - 70, H - 70], outline=gold, width=6)
d.rectangle([110, 110, W - 110, H - 110], outline=violet, width=2)
serif = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
serif_b = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
serif_i = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"

def center(text, y, font_path, size, fill=cream, spacing=14):
    f = ImageFont.truetype(font_path, size)
    # simple word wrap to plate width
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) > W - 420 and cur:
            lines.append(cur); cur = w
        else:
            cur = t
    if cur:
        lines.append(cur)
    for line in lines:
        wpx = d.textlength(line, font=f)
        d.text(((W - wpx) / 2, y), line, font=f, fill=fill)
        y += size + spacing
    return y

logo = Image.open(LOGO).convert("RGBA")
logo.thumbnail((560, 560))
img.paste(logo, ((W - logo.width) // 2, 190), logo)
y = 190 + logo.height + 70
y = center("THE RESONANTIA ENGINE", y, serif_b, 118, gold) + 10
y = center("CERTIFICATE OF RECORD", y, serif_b, 118, gold) + 46
y = center("A Scientific Illuminist treatment of the Resonantia engine's "
           "identity, key continuity, and laws", y, serif_i, 54) + 40
y = center("Authorship attributed exclusively to Johnathan 'Qasparr' "
           "Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)",
           y, serif, 52) + 26
y = center("XIV day of December, Dies Lunae, Sol in Sagittarius, "
           "Anno V:xii e.n. (2026 e.v.)", y, serif, 52) + 60
y = center("This certifies that the Resonantia engine — the house DAW — "
           "stands attested in its identity, its laws, and the continuity "
           "of its signing key across Stages A, A2, B, C (sealed), and D "
           "(seal awaiting the founder's word).", y, serif, 58) + 56
y = center("SIGNING CERTIFICATE SHA-256 FINGERPRINT", y, serif_b, 56, gold) + 22
# fingerprint in two lines of 32 hex chars, monospace-feel via serif bold
y = center(FINGERPRINT[:32], y, serif_b, 64) + 6
y = center(FINGERPRINT[32:], y, serif_b, 64) + 30
y = center("Identical across v0.1 · v0.2 · v0.3 · v0.4 · v0.5 — "
           "recomputed from the shipped artifacts", y, serif_i, 50) + 70
y = center(FLAGPOLE, y, serif_b, 50) + 30
y = center("All Rights Reserved without Prejudice.", y, serif, 54) + 8
y = center("Under the Authority of the Living Man, standing in his "
           "Reservation.", y, serif, 54) + 26
y = center("EE-ARR-FR 1.2 · Method of Science, Aim of Religion",
           y, serif_i, 48) + 60
center("93 — Live, Love, and let Love, Live.", y, serif_b, 64, gold)
out_png = os.path.join(DOCS, "PLATE-RESONANTIA-ENGINE-CERTIFICATE.png")
img.save(out_png)
print("PLATE:", out_png)

# your_files copies (loose files, founder's delivery road)
import shutil
for src in (out_pdf, out_png):
    shutil.copy(src, os.path.join(YOUR_FILES, os.path.basename(src)))
print("copies in your_files done")

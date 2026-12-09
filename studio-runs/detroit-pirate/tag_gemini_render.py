#!/usr/bin/env python3
"""
93

    "Mais la dame revient" — but the lady returns.

THE GEMINI RENDER — TAG AND VERIFY (founder's order, 2026-12-08
21:18 EST). The founder hand-fed the house lyric sheet to Gemini;
Gemini rendered the track; the founder's ear selected it ("It
does in quality just not the flow"); the desk mastered it to
house law WITHOUT touching the performance — level, ceiling and
codec only:

    source decode (WAV):  -12.44 LUFS · +0.24 dBTP · ~194 kbps VBR
    linear gain:          -1.56 dB (no limiter, no dynamics)
    mastered WAV:         -14.00 LUFS · -1.32 dBTP
    MP3 (ffmpeg lame, CBR 320k, joint stereo OFF):
                          stream 320,000 bps · decoded -14.00 LUFS
                          · -1.11 dBTP · frame census LR 6,490 · MS 0

This script seats the ID3v2.4 tags on the mastered file and reads
them back for proof. PROVENANCE LAW: everywhere this ship is
printed it is the GEMINI RENDER, selected by the founder,
mastered by the house — never dressed as a house render. No
album art is seated: none exists for this track, and none is
invented.

    Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
    (Greek, -ARR, All Rights Reserved, Without Prejudice)
    VIII day of December, Dies Martis, Sol in Sagittarius,
    Anno V:xii e.n. (2026 e.v.)

    Classification: Enterprise • Educational • Research & Development
    Method of Science, Aim of Religion.

    Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
    All Rights Reserved, Without Prejudice. Right of claim hereby
    reserved and coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.
"""

import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
MASTER = HERE / "detroit-pirate-gemini-render-mastered.mp3"

# MECHANISM: the provenance comment — the render's birth printed
# on its face, the founder's verdict quoted byte-exact, the
# -ARRMOOR seat and the SP-ARR-001 v1.2 invocation lines as they
# ride on house masters, and the master measurements of record.
COMMENT = (
    "THE GEMINI RENDER — rendered by Gemini at the founder's hand "
    "from the house lyric sheet, selected by the founder, mastered "
    "to house law by the desk. Not a house render. Founder's ear "
    "verdict: \"It does in quality just not the flow.\" Rendered by "
    "Gemini at the founder's hand · Mastered to house law by the "
    "desk · 2026-12-08. Master: -14.0 LUFS · -1.11 dBTP · exactly "
    "320,000 bps · frame census LR 6,490, MS 0 — true stereo. "
    "Ghostwritten by Lilith (GHOST bars). The 77 Pirate Trinity: "
    "LOOT (Noun) · TWERK (Adverb) · BOOTY (Verb), seal 77. Under "
    "the TST Constitution, wearing -ARRMOOR. All Rights Reserved "
    "without Prejudice. Under the Authority of the Living Man, "
    "standing in his Reservation. Flagpole of Claim and Coinage: "
    "Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, "
    "Without Prejudice."
)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    from mutagen.id3 import (ID3, COMM, TCON, TDRC, TIT2, TPE1,
                             USLT)

    # DOCTRINE: a fresh tag set — the encoder's empty header is
    # removed first so the read-back proves exactly these frames.
    try:
        ID3(str(MASTER)).delete(str(MASTER))
    except Exception:
        pass
    tags = ID3()
    tags.add(TIT2(encoding=3,
                  text="A Detroit Pirate [Booty Twerk Mix]"))
    tags.add(TPE1(encoding=3,
                  text="Qasparr feat. Qveen Bee & Sage Archer"))
    tags.add(TCON(encoding=3, text="Detroit Bounce"))
    tags.add(TDRC(encoding=3, text="2026"))
    # MECHANISM: USLT byte-identical to the lyric sheet entire,
    # the house practice of record on every Pirate master.
    lyr = (HERE / "LYRIC-SHEET.md").read_text()
    tags.add(USLT(encoding=3, lang="eng", desc="", text=lyr))
    tags.add(COMM(encoding=3, lang="eng", desc="", text=COMMENT))
    tags.save(str(MASTER), v2_version=4)

    # PROOF: read back cold and compare every seat.
    id3 = ID3(str(MASTER))
    uslt = id3.getall("USLT")
    report = {
        "file": MASTER.name,
        "sha256_after_tag": sha(MASTER),
        "frames": sorted({fr.FrameID for fr in id3.values()}),
        "TIT2": str(id3["TIT2"].text[0]),
        "TPE1": str(id3["TPE1"].text[0]),
        "TCON": str(id3["TCON"].text[0]),
        "TDRC": str(id3["TDRC"].text[0]),
        "USLT_byte_identical_to_lyric_sheet":
            bool(uslt) and uslt[0].text == lyr,
        "COMM": str(id3.getall("COMM")[0].text[0]),
        "APIC_present": bool(id3.getall("APIC")),
    }
    print(json.dumps(report, indent=2, ensure_ascii=False))
    (HERE / "gemini-render-tag-report.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()

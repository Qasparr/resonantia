#!/usr/bin/env python3
"""
93

    "Loot, Twerk, and Booty — Noun, Adverb, verb — seal as 77."

A DETROIT PIRATE — THE JOINT-STEREO A/B TEST (founder's tap,
2026-12-08 18:15 EST, an EXPERIMENT seat): the identical V1
mix encoded JOINT STEREO at exactly 320,000 bps beside the
full-scalar-stereo master of record (which is UNCHANGED).
This file is never a master; it is labeled EXPERIMENT on its
face and in its tags. The encoder's own frame accounting
(M/S vs LR frame share) is captured into abtest.json where
the encoder reports it. Whether the full-stereo law amends
is the founder's call on hearing — the desk seats no
conclusion.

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
import shutil
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC_WAV = HERE / "detroit-pirate-v1-qasparr-lead-master.wav"
MASTER = HERE / "detroit-pirate-v1-qasparr-lead.mp3"
OUT = HERE / "detroit-pirate-v1-joint-stereo-ABTEST.mp3"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    report = {"experiment": "joint-stereo A/B (18:15 EST tap)",
              "master_of_record": MASTER.name,
              "master_sha256": sha(MASTER)}
    lame = shutil.which("lame")
    if lame:
        r = subprocess.run([lame, "--verbose", "-b", "320", "-m", "j",
                            str(SRC_WAV), str(OUT)],
                           capture_output=True, text=True)
        report["encoder"] = "lame " + subprocess.run(
            [lame, "--version"], capture_output=True,
            text=True).stdout.splitlines()[0]
        report["mode"] = "joint stereo (-m j), 320 kbps CBR"
        tail = (r.stderr or r.stdout)[-2000:]
        report["encoder_frame_accounting_raw"] = tail
    else:
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i",
                        str(SRC_WAV), "-codec:a", "libmp3lame",
                        "-b:a", "320k", "-ar", "48000",
                        "-joint_stereo", "1", str(OUT)], check=True)
        report["encoder"] = "ffmpeg libmp3lame (lame CLI not on host)"
        report["mode"] = "joint_stereo 1, 320 kbps CBR"
        report["encoder_frame_accounting_raw"] = (
            "NOT REPORTED by this encoder road — printed as the "
            "coordinate; ffprobe frame census stands in MEASURES")
    # tag it EXPERIMENT on its face
    from mutagen.id3 import ID3, COMM, TIT2, TPE1
    tags = ID3()
    tags.add(TIT2(encoding=3, text="A Detroit Pirate [Booty Twerk "
                                   "Mix] — JOINT-STEREO A/B TEST "
                                   "(EXPERIMENT, not a master)"))
    tags.add(TPE1(encoding=3, text="Qasparr feat. Qveen Bee & "
                                   "Sage Archer"))
    tags.add(COMM(encoding=3, lang="eng",
                  text="EXPERIMENT — joint-stereo A/B test of "
                       "Version 1 (founder's tap, 2026-12-08 "
                       "18:15 EST). The master of record is full "
                       "scalar stereo: detroit-pirate-v1-"
                       "qasparr-lead.mp3. Wearing -ARRMOOR."))
    tags.save(str(OUT), v2_version=4)
    report["abtest_file"] = OUT.name
    report["abtest_sha256"] = sha(OUT)
    report["abtest_bytes"] = OUT.stat().st_size
    (HERE / "abtest.json").write_text(json.dumps(report, indent=1))
    print(json.dumps(report, indent=1)[:1200])


if __name__ == "__main__":
    main()

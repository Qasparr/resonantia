#!/usr/bin/env python3
"""
93

    "Detroit ninety-one — Liberty ninety-one — same lady."

A DETROIT PIRATE [BOOTY TWERK MIX] — THE TWO VERSIONS' MIX
AND MASTER (2026-12-08). Version 1 as commissioned (Qasparr
lead); Version 2 with leads swapped to opposite (founder's
addendum, 18:07 EST); and the Version 1 trinity variant (the
77 Pirate Trinity chant at the hook heads — the candidate of
17:51 EST). Every master: house master law (-14.0 LUFS,
-1.0 dBTP ceiling) via pipeline.master_signal, exactly
320,000 bps, ID3v2.4 with the ghost-marked lyric sheet
embedded, the sheet embedded by the QVBR road, album art
unset (none of record). The shipped files carry the
founder's filenames: detroit-pirate-v1-qasparr-lead.mp3 and
detroit-pirate-v2-qveenbee-lead.mp3. Verified by read-back.

    Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
    (Greek, -ARR, All Rights Reserved, Without Prejudice)
    VIII day of December, Dies Martis, Sol in Sagittarius,
    Anno V:xii e.n. (2026 e.v.)

    Classification: Enterprise • Educational • Research & Development
    Method of Science, Aim of Religion.

    Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
    All Rights Reserved, Without Prejudice. Right of claim hereby
    reserved and coined under the authority of the Living Man.
    Built under the TST Constitution, wearing -ARRMOOR.

93 — Live, Love, and let Love, Live.
"""

import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from resonance.studio import pipeline, sheetembed  # noqa: E402

import lyrics  # noqa: E402
from mix_master import load_mono, rms_db  # noqa: E402
from render_vocals import unique_bars  # noqa: E402
from render_vocals2 import unique_bars2  # noqa: E402

HERE = Path(__file__).resolve().parent
SR = 48000
N = int(round(93 * lyrics.BAR_S * SR))


def build(seen, line_root, voice_of, with_trinity=False):
    bed, sr = sf.read(str(HERE / "bed" / "bed.wav"), dtype="float64")
    assert sr == SR
    mix = np.zeros((N, 2))
    bed = bed[:N] if len(bed) >= N else np.pad(
        bed, ((0, N - len(bed)), (0, 0)))
    mix += bed * 10 ** ((-21.5 - rms_db(bed)) / 20)
    placements = []
    for bar in lyrics.BARS:
        no = bar[0]
        if 77 <= no <= 88:
            continue  # the last verse is placed phrase-by-phrase below
        voice = voice_of(bar)
        src = seen[lyrics.bar_text(bar) + "|" + voice]
        wav = HERE / line_root / f"bar{src:02d}" / "line.wav"
        if not wav.exists():
            raise SystemExit(f"missing render {wav}")
        x = load_mono(wav)
        target = -26.0 if voice == "WHISPER" else -20.0
        x = x * 10 ** ((target - rms_db(x)) / 20)
        i0 = int(round((no - 1) * lyrics.BAR_S * SR))
        i1 = min(N, i0 + len(x))
        seg = x[:i1 - i0]
        pan = {"QVEEN": -0.25 if no % 4 == 2 else 0.25,
               "ARCHER": 0.2, "WHISPER": 0.0, "QASPARR": 0.0}[voice]
        mix[i0:i1, 0] += seg * np.cos((pan + 1) * np.pi / 4)
        mix[i0:i1, 1] += seg * np.sin((pan + 1) * np.pi / 4)
        placements.append({"bar": no, "source_bar": src, "voice": voice})
    # --- the last verse (Addendum 2): the two leads trade
    # phrase-by-phrase through the Trinity's four tongues;
    # Archer's ad-libs ride the answer seat, low.
    for bar_no, _cyc, phrases in lyrics.LV_BARS:
        for idx, (voice, _segs) in enumerate(phrases):
            wav = (HERE / "lines_lv" /
                   f"bar{bar_no:02d}{'AB'[idx]}" / "line.wav")
            if not wav.exists():
                raise SystemExit(f"missing LV render {wav}")
            x = load_mono(wav)
            x = x * 10 ** ((-20.0 - rms_db(x)) / 20)
            i0 = int(round(((bar_no - 1) * lyrics.BAR_S
                             + idx * lyrics.BAR_S / 2) * SR))
            i1 = min(N, i0 + len(x))
            seg = x[:i1 - i0]
            pan = -0.25 if voice == "QVEEN" else 0.0
            mix[i0:i1, 0] += seg * np.cos((pan + 1) * np.pi / 4)
            mix[i0:i1, 1] += seg * np.sin((pan + 1) * np.pi / 4)
            placements.append({"bar": bar_no,
                               "source_bar": f"LV{bar_no}{'AB'[idx]}",
                               "voice": voice})
    for name, bar_no, beat in (("adlib77", 77, 0.0),
                               ("adlib88", 88, 3.0)):
        wav = HERE / "lines_lv" / name / "line.wav"
        if not wav.exists():
            raise SystemExit(f"missing ad-lib render {wav}")
        x = load_mono(wav)
        x = x * 10 ** ((-26.0 - rms_db(x)) / 20)
        i0 = int(round(((bar_no - 1) * lyrics.BAR_S
                        + beat * lyrics.BEAT) * SR))
        i1 = min(N, i0 + len(x))
        mix[i0:i1, 0] += x[:i1 - i0] * 0.6
        mix[i0:i1, 1] += x[:i1 - i0] * 0.8
        placements.append({"bar": bar_no, "source_bar": name,
                           "voice": "ARCHER-ADLIB"})
    if with_trinity:
        for hook_bar in (21, 45, 69):
            for folder, tgt in (("trinity", -21.0),
                                ("trinity-alto", -23.0)):
                x = load_mono(HERE / "lines" / folder / "line.wav")
                x = x * 10 ** ((tgt - rms_db(x)) / 20)
                i0 = int(round((hook_bar - 1) * lyrics.BAR_S * SR))
                i1 = min(N, i0 + len(x))
                mix[i0:i1, 0] += x[:i1 - i0] * 0.7071
                mix[i0:i1, 1] += x[:i1 - i0] * 0.7071
                placements.append({"bar": hook_bar, "source_bar": folder,
                                    "voice": "TRINITY-CHANT"})
    return mix, placements


def ship(mix, placements, ship_name, artist, note):
    y, report = pipeline.master_signal(mix.T.copy(), SR, -14.0, -1.0)
    y = y.T
    stem = ship_name.replace(".mp3", "")
    sf.write(str(HERE / f"{stem}-master.wav"), y.astype(np.float32),
             SR, subtype="FLOAT")
    plain = HERE / f"{stem}-plain.mp3"
    # full scalar stereo (house law): libmp3lame defaults to
    # joint stereo at 320k — the first ships rode the default
    # and their frame census read joint (MS 6,224 / LR 1),
    # caught by the A/B census (measures.py). joint_stereo 0
    # forces discrete L/R frames; the earlier ships stand in
    # the run record, marked, superseded by these.
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i",
                    str(HERE / f"{stem}-master.wav"),
                    "-codec:a", "libmp3lame", "-b:a", "320k",
                    "-joint_stereo", "0",
                    "-ar", "48000", str(plain)], check=True)
    from mutagen.id3 import (ID3, COMM, TCON, TDRC, TIT2, TPE1,
                             TRCK, USLT)
    from mutagen.mp3 import MP3
    tags = ID3()
    tags.add(TIT2(encoding=3, text="A Detroit Pirate [Booty Twerk Mix]"))
    tags.add(TPE1(encoding=3, text=artist))
    tags.add(TCON(encoding=3, text="Detroit Bounce"))
    tags.add(TDRC(encoding=3, text="2026"))
    tags.add(TRCK(encoding=3, text="1"))
    lyr = (HERE / "LYRIC-SHEET.md").read_text()
    tags.add(USLT(encoding=3, lang="eng", desc="", text=lyr))
    tags.add(COMM(encoding=3, lang="eng", desc="",
                  text=f"{note} Ghostwritten by Lilith (GHOST bars). "
                       "Bleats TTS — imagined synthetic voices, never "
                       "recordings. The 77 Pirate Trinity: LOOT "
                       "(Noun) · TWERK (Adverb) · BOOTY (Verb), seal "
                       "77. Under the TST Constitution, wearing "
                       "-ARRMOOR. Credit: KRS-One, the Battle "
                       "Blueprint. Flagpole of Claim and Coinage: "
                       "Johnathan 'Qasparr' Monroe, ARR, All Rights "
                       "Reserved, Without Prejudice."))
    tags.save(str(plain), v2_version=4)
    abc = (HERE / "detroit-pirate-vocal-score.abc").read_bytes()
    plate = (HERE / "score-plate.png").read_bytes()
    shipped = HERE / ship_name
    sheetembed.embed_sheet(str(plain), abc, plate, out=str(shipped))
    audio = MP3(str(shipped))
    id3 = ID3(str(shipped))
    uslt = id3.getall("USLT")
    report.update({
        "ship": ship_name,
        "mp3_bitrate": audio.info.bitrate,
        "mp3_seconds": round(audio.info.length, 3),
        "id3_frames": sorted({f.FrameID for f in id3.values()}),
        "uslt_byte_identical": bool(uslt) and uslt[0].text == lyr,
        "placements": len(placements)})
    (HERE / f"{stem}-mix_report.json").write_text(json.dumps(
        {"master": report, "placements": placements}, indent=1))
    print(ship_name, json.dumps(report))
    return report


def main():
    _t, seen1 = unique_bars()
    _t2, seen2 = unique_bars2()
    v1 = lambda b: b[2]                     # noqa: E731
    v2 = lambda b: lyrics.v2_voice(b)       # noqa: E731
    mix, pl = build(seen1, "lines", v1)
    ship(mix, pl, "detroit-pirate-v1-qasparr-lead.mp3",
         "Qasparr feat. Qveen Bee & Sage Archer",
         "VERSION 1 — Qasparr lead, as commissioned.")
    mix, pl = build(seen1, "lines", v1, with_trinity=True)
    ship(mix, pl, "detroit-pirate-v1-trinity.mp3",
         "Qasparr feat. Qveen Bee & Sage Archer",
         "VERSION 1, TRINITY VARIANT — the 77 Pirate Trinity "
         "chant carries the hook heads; candidate for the "
         "founder's ear.")
    mix, pl = build(seen2, "lines2", v2)
    ship(mix, pl, "detroit-pirate-v2-qveenbee-lead.mp3",
         "Qveen Bee feat. Sage Archer & Qasparr",
         "VERSION 2 — leads swapped to opposite: Qveen Bee "
         "lead, Archer second lead, Qasparr feature seat.")


if __name__ == "__main__":
    main()

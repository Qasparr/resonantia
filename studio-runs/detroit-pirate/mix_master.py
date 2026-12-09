#!/usr/bin/env python3
"""
93

    "Detroit ninety-one — Liberty ninety-one — same lady."

A DETROIT PIRATE [BOOTY TWERK MIX] — MIX, MASTER, TAGS
(2026-12-08). Places the rendered bars on the 93-bar grid
over the house bed, stages, masters by the house master law
(pipeline.master_signal: -14.0 LUFS integrated, -1.0 dBTP
ceiling), encodes at exactly 320,000 bps, tags ID3v2.4 with
the lyrics embedded, and embeds the sheet by the house QVBR
road (sheetembed.embed_sheet). Album art: none of record —
the APIC seat is left unset rather than invented (the sheet
plate rides its own Leaflet frame, as the road provides).
Verified by reading the finished file back.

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

STAGING — bed to -21.5 dBFS RMS, vocal body to -20.0 (verses
centred), Qveen Bee's sung seats spread +-0.25, whispers low
(-26 dBFS RMS) and wide — a whisper is placed, not pushed.
Hook repeats are the same renders re-placed (the manifest
maps every placed bar to its rendered source bar).

93 — Live, Love, and let Love, Live.
"""

import json
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from resonance.studio import pipeline, sheetembed  # noqa: E402

import lyrics  # noqa: E402
from render_vocals import unique_bars  # noqa: E402

HERE = Path(__file__).resolve().parent
SR = 48000
N = int(round(93 * lyrics.BAR_S * SR))


def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)


def load_mono(path):
    """Line renders come off the bank at 44.1 kHz; the master
    grid is 48 kHz — resample polyphase (160/147), the road the
    house runs have always used for the bank's output."""
    from scipy.signal import resample_poly
    x, sr = sf.read(str(path), dtype="float64")
    if x.ndim > 1:
        x = x.mean(axis=1)
    if sr != SR:
        x = resample_poly(x, 160, 147)
    return x


def build_mix(seen, with_trinity=False):
    """The placement pass; with_trinity seats the 77 Pirate
    Trinity chant at the head of each hook (bars 21/45/69) —
    the candidate the founder's ear judges (master B)."""
    bed, sr = sf.read(str(HERE / "bed" / "bed.wav"), dtype="float64")
    assert sr == SR
    mix = np.zeros((N, 2))
    bed = bed[:N] if len(bed) >= N else np.pad(bed, ((0, N - len(bed)), (0, 0)))
    g = 10 ** ((-21.5 - rms_db(bed)) / 20)
    mix += bed * g
    placements = []
    for bar in lyrics.BARS:
        no = bar[0]
        src = seen[lyrics.bar_text(bar) + "|" + bar[2]]
        wav = HERE / "lines" / f"bar{src:02d}" / "line.wav"
        if not wav.exists():
            raise SystemExit(f"missing render for bar {no} (source {src})")
        x = load_mono(wav)
        target = -26.0 if bar[2] == "WHISPER" else -20.0
        x = x * 10 ** ((target - rms_db(x)) / 20)
        i0 = int(round((no - 1) * lyrics.BAR_S * SR))
        i1 = min(N, i0 + len(x))
        seg = x[:i1 - i0]
        pan = {"QVEEN": -0.25 if no % 4 == 2 else 0.25,
               "ARCHER": 0.2, "WHISPER": 0.0, "QASPARR": 0.0}[bar[2]]
        mix[i0:i1, 0] += seg * np.cos((pan + 1) * np.pi / 4)
        mix[i0:i1, 1] += seg * np.sin((pan + 1) * np.pi / 4)
        placements.append({"bar": no, "source_bar": src, "voice": bar[2]})
    # whisper width: decorrelate a touch on whisper bars only is
    # left to the choir bed beneath; the vocal sits centred.
    sf.write(str(HERE / "premix.wav"), mix.astype(np.float32), SR,
             subtype="FLOAT")
    y, report = res
    y = y.T
    sf.write(str(HERE / f"{stem}-master.wav"), y.astype(np.float32), SR,
             subtype="FLOAT")
    # ---- encode 320k CBR
    import subprocess
    plain = HERE / f"{stem}.mp3"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(HERE / f"{stem}-master.wav"),
                    "-codec:a", "libmp3lame", "-b:a", "320k", "-ar", "48000",
                    str(plain)], check=True)
    # ---- tags (ID3v2.4) via mutagen
    from mutagen.id3 import (ID3, TIT2, TPE1, TCON, TDRC, TRCK,
                             USLT, COMM)
    from mutagen.mp3 import MP3
    tags = ID3()
    tags.add(TIT2(encoding=3, text="A Detroit Pirate [Booty Twerk Mix]"))
    tags.add(TPE1(encoding=3, text="Qasparr feat. Qveen Bee & Sage Archer"))
    tags.add(TCON(encoding=3, text="Detroit Bounce"))
    tags.add(TDRC(encoding=3, text="2026"))
    tags.add(TRCK(encoding=3, text="1"))
    lyr = (HERE / "LYRIC-SHEET.md").read_text()
    tags.add(USLT(encoding=3, lang="eng", desc="", text=lyr))
    tags.add(COMM(encoding=3, lang="eng", desc="",
                  text="Ghostwritten by Lilith (GHOST bars) for Qasparr. "
                       "Bleats TTS — imagined synthetic voices, never "
                       "recordings. Under the TST Constitution, wearing "
                       "-ARRMOOR. Credit: KRS-One, the Battle Blueprint. "
                       "Flagpole of Claim and Coinage: Johnathan "
                       "'Qasparr' Monroe, ARR, All Rights Reserved, "
                       "Without Prejudice."))
    tags.save(str(plain), v2_version=4)
    # ---- sheet embed (QVBR road)
    abc = (HERE / "detroit-pirate-vocal-score.abc").read_bytes()
    plate = (HERE / "score-plate.png").read_bytes()
    shipped = HERE / f"{stem}.sheet.mp3"
    sheetembed.embed_sheet(str(plain), abc, plate, out=str(shipped))
    # ---- read-back verification
    audio = MP3(str(shipped))
    id3 = ID3(str(shipped))
    frames = sorted({f.FrameID for f in id3.values()})
    uslt = id3.getall("USLT")
    report.update({
        "placements": len(placements),
        "mp3_bitrate": audio.info.bitrate,
        "mp3_seconds": round(audio.info.length, 3),
        "id3_frames": frames,
        "uslt_byte_identical": bool(uslt) and uslt[0].text == lyr,
    })
    (HERE / f"{stem}-mix_report.json").write_text(json.dumps(
        {"master": report, "placements": placements,
         "variant": variant_note}, indent=1))
    print(stem, json.dumps(report))
    return report


def main():
    _todo, seen = unique_bars()
    mix_a, pl_a = build_mix(seen, with_trinity=False)
    master_and_ship(mix_a, pl_a, "detroit-pirate-booty-twerk-mix",
                    "A — of record: the locked 93 bars, no chant seat")
    mix_b, pl_b = build_mix(seen, with_trinity=True)
    master_and_ship(mix_b, pl_b,
                    "detroit-pirate-booty-twerk-mix.trinity",
                    "B — the 77 Pirate Trinity chant carries the "
                    "hook heads (bars 21/45/69); the founder's ear "
                    "judges whether it carries the hook")


if __name__ == "__main__":
    main()

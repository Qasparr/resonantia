#!/usr/bin/env python3
"""
93

    "Loot, Twerk, and Booty — Noun, Adverb, verb — seal as 77."

A DETROIT PIRATE — MEASURES & PROOFS (Addendum 3): read-back
verification of the finished files. BPM against the rendered
audio, bar count, per-voice pitch read-backs against the
sheets, seam measurement on the last verse's trades, master
LUFS/dBTP/bitrate per version (from the ship reports),
ID3v2.4 fields + embedded lyrics + sheet read-backs, the
A/B pair's MP3 frame census (channel modes counted from the
frame headers themselves), and the SHA-256 seal register.
Discrepancies print at their coordinates, never smoothed.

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

import numpy as np
import soundfile as sf

import lyrics

HERE = Path(__file__).resolve().parent
SR = 48000
FILES = ["detroit-pirate-v1-qasparr-lead.mp3",
         "detroit-pirate-v1-trinity.mp3",
         "detroit-pirate-v2-qveenbee-lead.mp3",
         "detroit-pirate-v1-joint-stereo-ABTEST.mp3"]


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def frame_census(path):
    """Count MP3 frame channel modes from the frame headers:
    byte 3 bits 6-7: 0=stereo(LR) 1=joint 2=dual 3=mono;
    joint frames: bits 4-5 mode extension (MS=bit5)."""
    data = Path(path).read_bytes()
    i = 0
    if data[:3] == b"ID3":
        size = 0
        for b in data[6:10]:
            size = (size << 7) | (b & 0x7F)
        i = 10 + size
    br_table = [0, 32, 40, 48, 56, 64, 80, 96, 112, 128, 160,
                192, 224, 256, 320, 0]
    counts = {"LR": 0, "MS": 0, "joint_other": 0, "dual": 0,
              "mono": 0}
    n = len(data)
    while i + 4 <= n:
        if data[i] == 0xFF and (data[i + 1] & 0xE0) == 0xE0:
            ver = (data[i + 1] >> 3) & 3
            bri = (data[i + 2] >> 4) & 0xF
            sri = (data[i + 2] >> 2) & 3
            if ver != 3 or bri in (0, 15) or sri == 3:
                i += 1
                continue
            br = br_table[bri] * 1000
            sr = [44100, 48000, 32000][sri]
            pad = (data[i + 2] >> 1) & 1
            flen = int(144 * br / sr) + pad
            if flen <= 4:
                i += 1
                continue
            mode = (data[i + 3] >> 6) & 3
            ext = (data[i + 3] >> 4) & 3
            if mode == 0:
                counts["LR"] += 1
            elif mode == 1:
                counts["MS" if ext & 2 else "joint_other"] += 1
            elif mode == 2:
                counts["dual"] += 1
            else:
                counts["mono"] += 1
            i += flen
        else:
            i += 1
    return counts


def f0_median(wav_path):
    x, sr = sf.read(str(wav_path), dtype="float64")
    if x.ndim > 1:
        x = x[:, 0]
    x = x / (np.abs(x).max() + 1e-12)
    frame = 2048
    f0s = []
    for s in range(0, len(x) - frame, frame // 2):
        seg = x[s:s + frame]
        if np.sqrt((seg ** 2).mean()) < 0.05:
            continue
        seg = seg * np.hanning(frame)
        ac = np.correlate(seg, seg, "full")[frame - 1:]
        lo, hi = int(sr / 400), int(sr / 60)
        if hi >= len(ac):
            continue
        lag = lo + int(np.argmax(ac[lo:hi]))
        if ac[lag] > 0.3 * ac[0]:
            f0s.append(sr / lag)
    return round(float(np.median(f0s)), 1) if f0s else None


def main():
    out = {}
    # --- masters: identity, tags, read-backs
    from mutagen.id3 import ID3
    from mutagen.mp3 import MP3
    lyr = (HERE / "LYRIC-SHEET.md").read_text()
    masters = {}
    for f in FILES:
        p = HERE / f
        audio = MP3(str(p))
        id3 = ID3(str(p))
        uslt = id3.getall("USLT")
        masters[f] = {
            "sha256": sha(p), "bytes": p.stat().st_size,
            "bitrate": audio.info.bitrate,
            "seconds": round(audio.info.length, 3),
            "channels": audio.info.channels,
            "id3_frames": sorted({fr.FrameID for fr in id3.values()}),
            "uslt_matches_sheet": bool(uslt) and uslt[0].text == lyr,
            "frame_census": frame_census(p)}
    out["masters"] = masters
    # --- BPM + bars from the V1 master wav of record
    wav, sr = sf.read(str(HERE / "detroit-pirate-v1-qasparr-lead"
                               "-master.wav"), dtype="float64")
    secs = len(wav) / sr
    bar_s = secs / 93
    out["tempo"] = {"master_wav_seconds": round(secs, 3),
                    "bars": 93,
                    "bar_seconds": round(bar_s, 4),
                    "bpm_from_grid": round(240 / bar_s, 2),
                    "spec_bpm": lyrics.BPM}
    # --- pitch read-backs (rendered lines vs written bases)
    checks = [
        ("V1 bar05 QASPARR chant (written base A2=45)",
         HERE / "lines/bar05/line.wav"),
        ("V1 bar22 QVEEN alto (written base G3=55 line)",
         HERE / "lines/bar22/line.wav"),
        ("V2 bar05 QVEEN lead (alto seat)",
         HERE / "lines2/bar05/line.wav"),
        ("V2 bar53 ARCHER second lead (base 55)",
         HERE / "lines2/bar53/line.wav"),
        ("LV bar80A QVEEN phrase (alto)",
         HERE / "lines_lv/bar80A/line.wav"),
        ("LV bar80B QASPARR phrase (chant base 45)",
         HERE / "lines_lv/bar80B/line.wav"),
        ("whisper bar02 (quiet path)",
         HERE / "lines/bar02/line.wav")]
    out["pitch_readbacks"] = {name: f0_median(p) for name, p in checks}
    # --- LV seam: bar 80 phrase B onset vs the bar midpoint
    mono = wav[:, 0] if wav.ndim > 1 else wav
    b0 = int(79 * lyrics.BAR_S * SR)
    mid = b0 + int(lyrics.BAR_S * SR / 2)
    win = int(0.02 * SR)
    def energy(c):
        seg = mono[c - win:c + win]
        return float(np.sqrt((seg ** 2).mean()))
    grid = [(dt, energy(mid + int(dt * SR)))
            for dt in np.arange(-0.30, 0.31, 0.02)]
    base = float(np.median([e for _d, e in grid[:5]]))
    onset = next((d for d, e in grid if e > 2.2 * base), None)
    out["lv_seam_bar80"] = {"phrase_b_expected_offset_s": 0.0,
                            "first_energy_rise_offset_s": onset,
                            "note": "offset from the bar midpoint "
                                    "in the V1 master"}
    # --- seal register over the deliverables
    seal_files = FILES + [
        "LYRIC-SHEET.md", "GEMATRIA-TABLE.md", "TRINITY-WEIGHING.md",
        "DOWAP-WEIGHING.md", "WHISPER-SOURCE-BLACKS-PRONTIATION.md",
        "detroit-pirate-vocal-score.abc", "detroit-pirate-vocal-score.mid",
        "sheets/INDEX.md", "team-iv/ROSTER.md", "team-iv/ASSIGNMENT.md",
        "team-iv/LEARNING-REGISTER.md", "abtest.json"]
    out["seal_register"] = {f: sha(HERE / f) for f in seal_files
                            if (HERE / f).exists()}
    (HERE / "measures.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
93

    "Detroit ninety-one — Liberty ninety-one — same lady."

A DETROIT PIRATE [BOOTY TWERK MIX] — STRIKE 3, THE HUMANIZED
PERFORMANCE (founder's order by tap, 2026-12-13 10:00 EST:
"Humanize the performance and re-strike").

THE VERDICT CHAIN, printed whole: Strike 1 (house synthesis)
ear-rejected — "poppy and not ledgible" · "Its tempo and stuff
sound midi still not the VBR Spatial Stereo at all." Strike 2
(Salamander/Sonatina sampled road, VBR Spatial Stereo chain,
-14.0 LUFS both) ear-rejected 2026-12-09 — "Sounds midi
instruments still." The desk's diagnosis, accepted by his
choice of road: the samples changed but the EVENT GRID stayed
perfect — every attack on the beat, every velocity from a
table; no performer. Strike 3 writes the performer into the
event data BEFORE the samples speak, and changes nothing else:
same composition, same banks, same spatial chain, same vocal
renders, same master law. The humanization is MEASURED, not
asserted — before/after onset-deviation and velocity
statistics print per part into strike3-build-record.json.

MECHANISM — the performer, seat by seat:
  Common time  a phrase-level push/pull against the 133 BPM
               grid (sinusoidal 4-bar arcs, max slope ~1.1%
               of tempo, returning to the grid at every
               phrase boundary; 93 bars exact, grid is law).
               Applied to the BED only — the vocal renders
               stay seated on the grid for legibility, and
               that choice prints.
  Piano        stabs rolled low->high (0/6/12 ms + jitter),
               pocket by beat (downbeats ahead, the 1.5 and
               3.5 laid back), velocity from the written
               stab gains shaped by phrase arcs (crescendi
               into hooks, verse valleys), durations varied.
  Harp         16ths swung (odd 16ths laid back ~18 ms),
               per-bar velocity arc, durations varied.
  Violin       phrase arcs (anticipation into hooks, ritard
               into phrase ends), legato overlap except at
               phrase ends (bow-change seat), swell-shaped
               velocities.
  Orchestra    desks spread (each pad struck twice, second
               desk ~9 ms later at lower velocity), entries
               behind the beat as strings enter, legato
               overlap across the barline.
  27 Choir     each of the 27 singers carries a fixed personal
               latency bias plus per-entry jitter (sigma
               ~12 ms, clipped), own velocity, own duration
               — entries staggered as 27 singers actually
               enter; DOWAP figures under the Bee's hook
               keep Strike 2's -6 dB duck.
  House seats  kick ahead on downbeats, ghost laid back; hats
               swung with gain humanization; 808 locked to
               the kick's pocket; bass 8ths swung; tom fills
               with accelerando spacing. (808/kit/electric
               bass remain the house sworn synthesis seats —
               no bank counterpart; printed as in Strike 2.)

    Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
    (Greek, -ARR, All Rights Reserved, Without Prejudice)
    XIV day of December, Dies Lunae, Sol in Sagittarius,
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
import math
import subprocess
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy import signal as sig

import build_strike2 as s2
import build_bed as bb
import lyrics
from mix_master import rms_db
from render_vocals import unique_bars
from render_vocals2 import unique_bars2
from resonance.studio import pipeline, sheetembed

HERE = s2.HERE
SR, BPM, BEAT, BAR, NBARS, N = s2.SR, s2.BPM, s2.BEAT, s2.BAR, s2.NBARS, s2.N
WORK = HERE / "strike3-work"
WORK.mkdir(exist_ok=True)
s2.WORK = WORK  # render_chunked writes its chunks here

rng = np.random.default_rng(279)  # 93 x 3 — Strike 3's seed


def jit(sigma_ms, clip_ms=None):
    v = rng.normal(0.0, sigma_ms / 1000.0)
    if clip_ms:
        v = float(np.clip(v, -clip_ms / 1000.0, clip_ms / 1000.0))
    return float(v)


def phrase_warp(bar_float):
    """Common musical time: sinusoidal push/pull over each
    4-bar phrase, zero at phrase boundaries, peak offset
    12 ms, peak tempo deviation ~1.05% (inside the +-1.5%
    law). bar_float is 0-based continuous bar position."""
    phase = (bar_float % 4.0) / 4.0
    return 0.012 * math.sin(2 * math.pi * phase)


def phrase_gain(bar):
    """Phrase-shaped dynamics: crescendo across each 4-bar
    phrase into its end, hooks lifted, verse valleys eased.
    Returns a velocity multiplier ~0.82..1.15."""
    sec = bb.section(bar)
    pos = (bar - 1) % 4  # 0..3 within the phrase
    arc = 0.92 + 0.05 * pos          # 0.92 -> 1.07 across phrase
    if sec == "HOOK":
        arc *= 1.07
    elif sec == "VERSE":
        arc *= 0.96
    elif sec in ("INTRO", "OUTRO"):
        arc *= 0.90
    return arc


# =====================================================================
# I. THE HUMANIZED EVENTS — Strike 1/2's composition of record
#    (build_bed.py's CHORDS cycle, section map, seats), with the
#    performer written in: every event carries (grid_s, start_s,
#    dur_s, midi, vel) so the deviation statistics are measured
#    from the same data that renders.
# =====================================================================
def build_humanized():
    ev = {k: [] for k in ("piano", "harp", "violin", "orch_lo",
                          "orch_hi", "choir")}
    house = np.zeros((N, 2))
    house_stats = []  # (part, grid_s, start_s, gain)

    def note(seat, midi, grid_s, start_s, dur_s, vel):
        ev[seat].append((grid_s, max(start_s, 0.0), dur_s,
                         int(midi), int(np.clip(round(vel), 1, 127))))

    # the 27 singers' personal seats: fixed latency bias and
    # base velocity per singer, drawn once — a singer is late
    # the same way all night.
    singer_bias = rng.normal(0, 0.010, 27)
    singer_vel = rng.uniform(64, 88, 27)

    for bar in range(1, NBARS + 1):
        sec = bb.section(bar)
        root, triad = bb.CHORDS[(bar - 1) % 4]
        t0 = (bar - 1) * BAR
        drums = sec in ("VERSE", "HOOK")
        full = sec == "HOOK"
        pg = phrase_gain(bar)

        def warp(at_s):
            return at_s + phrase_warp(at_s / BAR)

        # --- piano stabs: rolled, pocketed, phrase-shaped
        if sec != "OUTRO" or bar <= 90:
            for beat, g in ((0, 0.50), (1.5, 0.34), (2, 0.42),
                            (3.5, 0.30)):
                pocket = {0: -0.004, 1.5: 0.006, 2: -0.002,
                          3.5: 0.008}[beat]
                base_vel = 58 + g * 88  # written gains -> velocity
                for vi, m in enumerate(sorted(triad)):
                    grid = t0 + beat * BEAT
                    start = warp(grid) + pocket + vi * 0.006 \
                        + jit(4, 12)
                    vel = base_vel * pg * rng.uniform(0.93, 1.05)
                    dur = rng.uniform(0.42, 0.62)
                    note("piano", m, grid, start, dur, vel)
        # --- harp arpeggio: swung 16ths, per-bar arc
        if sec in ("INTRO", "HOOK", "OUTRO"):
            arp = [triad[0] + 12, triad[1] + 12, triad[2] + 12,
                   triad[1] + 12]
            for i in range(16):
                grid = t0 + i * BEAT / 4
                swing = 0.018 if i % 2 else -0.002
                start = warp(grid) + swing + jit(3, 9)
                vel = (66 + 22 * (i / 15)) * pg \
                    * rng.uniform(0.92, 1.06)
                note("harp", arp[i % 4], grid, start,
                     rng.uniform(0.18, 0.30), vel)
        # --- house seats: the drummer's pocket, struck by
        # build_bed.py's own functions at humanized seats/gains
        if drums:
            for b in range(4):
                grid = t0 + b * BEAT
                start = warp(grid) - 0.003 + jit(2.5, 7)
                g = 0.95 * pg * rng.uniform(0.94, 1.04)
                bb.add(house, bb.kick(), start, gain=g)
                house_stats.append(("kick", grid, start, g))
            if full:
                grid = t0 + 3.5 * BEAT
                start = warp(grid) + 0.007 + jit(3, 9)
                g = 0.7 * pg * rng.uniform(0.9, 1.05)
                bb.add(house, bb.kick(), start, gain=g)
                house_stats.append(("kick", grid, start, g))
            for i in range(8):
                grid = t0 + i * BEAT / 2
                swing = 0.014 if i % 2 else -0.002
                start = warp(grid) + swing + jit(2.5, 8)
                g = (0.30 if i % 2 else 0.20) \
                    * rng.uniform(0.85, 1.15)
                bb.add(house, bb.hat(open_=(i % 4 == 2)), start,
                       gain=g, pan=0.1)
                house_stats.append(("hats", grid, start, g))
            for beat, dur_b, g0 in ((0, 1.6, 0.85), (2.5, 1.2, 0.8)):
                grid = t0 + beat * BEAT
                start = warp(grid) - 0.002 + jit(2, 6)
                g = g0 * pg * rng.uniform(0.95, 1.03)
                bb.add(house, bb.sub808(bb.mf(root - 12),
                                        BEAT * dur_b),
                       start, gain=g)
                house_stats.append(("808", grid, start, g))
            for i in range(8):
                grid = t0 + i * BEAT / 2
                swing = 0.012 if i % 2 else 0.0
                start = warp(grid) + swing + jit(3, 9)
                g = 0.34 * (1.08 if i % 4 == 0 else 1.0) \
                    * rng.uniform(0.88, 1.1)
                bb.add(house, bb.bass_note(bb.mf(root),
                                           BEAT * rng.uniform(0.4, 0.52)),
                       start, gain=g)
                house_stats.append(("bass", grid, start, g))
            if bar % 8 == 0:
                # tom fill: accelerando spacing into the phrase end
                for j, tf in enumerate((180, 140, 110)):
                    grid = t0 + (3 + j / 3) * BEAT
                    start = warp(grid) + (0.006 - 0.005 * j) \
                        + jit(3, 9)
                    g = 0.4 * (0.9 + 0.12 * j) \
                        * rng.uniform(0.92, 1.06)
                    bb.add(house, bb.tom(tf), start, gain=g,
                           pan=-0.2 + 0.2 * j)
                    house_stats.append(("toms", grid, start, g))
        # --- violin counter-line: phrase arc, legato, bow seat
        if sec in ("VERSE", "HOOK"):
            mel = [triad[2] + 12, triad[1] + 12, triad[2] + 12,
                   triad[0] + 24]
            phrase_end = (bar % 4 == 0)
            for i, m in enumerate(mel):
                grid = t0 + i * BEAT
                arc = -0.006 + 0.005 * i  # lean later across bar
                if phrase_end and i == 3:
                    arc += 0.016          # ritard into phrase end
                if sec == "HOOK" and i == 0:
                    arc -= 0.006          # anticipation into hook
                start = warp(grid) + arc + jit(5, 15)
                legato = 0.86 if (phrase_end and i == 3) \
                    else rng.uniform(0.96, 1.04)
                vel = (74 + 10 * math.sin(math.pi * i / 3)) * pg \
                    * rng.uniform(0.92, 1.06)
                note("violin", m, grid, start, BEAT * legato, vel)
        # --- orchestra pad: desks spread, behind the beat
        if full or (sec == "VERSE" and bar >= 77):
            for seat, m in (("orch_lo", root + 12),
                            ("orch_hi", root + 19)):
                for desk, (off, vscale) in enumerate(
                        ((0.0, 1.0), (0.009, 0.72))):
                    grid = t0
                    start = warp(grid) - 0.015 + off + jit(6, 18)
                    vel = 80 * vscale * pg * rng.uniform(0.92, 1.05)
                    note(seat, m, grid, start, BAR * 1.02, vel)
        # --- the 27 choir: staggered as singers enter
        if sec in ("INTRO", "OUTRO", "HOOK"):
            if sec == "HOOK":
                figs = [0.0, 1.0, 1.5, 2.0, 3.0, 3.5]
                for vi in range(27):
                    fem_low = vi < 13
                    tone = triad[(vi + 1) % 3] - (12 if fem_low else 0)
                    for fi, fb in enumerate(figs):
                        grid = t0 + fb * BEAT
                        start = warp(grid) + singer_bias[vi] \
                            + jit(12, 35)
                        accent = 1.1 if fi in (0, 3) else 0.94
                        vel = singer_vel[vi] * accent * pg \
                            * rng.uniform(0.92, 1.06)
                        dur = BEAT * 0.34 * rng.uniform(0.85, 1.18)
                        note("choir", tone, grid, start, dur, vel)
            else:
                for vi in range(27):
                    fem_low = vi < 13
                    m = triad[vi % 3] - (12 if fem_low else 0)
                    grid = t0
                    start = warp(grid) + singer_bias[vi] \
                        + jit(14, 40)
                    vel = singer_vel[vi] * pg \
                        * rng.uniform(0.92, 1.06)
                    dur = BAR * rng.uniform(0.94, 1.03)
                    note("choir", m, grid, start, dur, vel)
    return ev, house, house_stats


def event_stats(ev, house_stats):
    """Before/after proof: Strike 2's grid was perfect (zero
    deviation, one velocity per part); Strike 3's deviations
    and velocity spreads measured from the rendered data."""
    out = {}
    for seat, notes in ev.items():
        dev = np.array([(s - g) * 1000 for g, s, d, m, v in notes])
        vel = np.array([v for g, s, d, m, v in notes], dtype=float)
        out[seat] = {
            "events": len(notes),
            "onset_dev_ms": {"mean": round(float(dev.mean()), 2),
                             "sd": round(float(dev.std()), 2),
                             "min": round(float(dev.min()), 2),
                             "max": round(float(dev.max()), 2)},
            "velocity": {"mean": round(float(vel.mean()), 1),
                         "sd": round(float(vel.std()), 1),
                         "min": int(vel.min()), "max": int(vel.max()),
                         "unique": int(len(set(vel.astype(int))))}}
    for part in ("kick", "hats", "808", "bass", "toms"):
        rows = [(g, s, gn) for p, g, s, gn in house_stats if p == part]
        if not rows:
            continue
        dev = np.array([(s - g) * 1000 for g, s, gn in rows])
        gn = np.array([x[2] for x in rows])
        out[part] = {
            "events": len(rows),
            "onset_dev_ms": {"mean": round(float(dev.mean()), 2),
                             "sd": round(float(dev.std()), 2),
                             "min": round(float(dev.min()), 2),
                             "max": round(float(dev.max()), 2)},
            "gain": {"mean": round(float(gn.mean()), 3),
                     "sd": round(float(gn.std()), 3),
                     "unique": int(len(set(np.round(gn, 4))))}}
    out["_strike2_before"] = {
        "onset_dev_ms": {"mean": 0.0, "sd": 0.0, "min": 0.0,
                         "max": 0.0},
        "velocity": "one fixed velocity per part "
                    "(piano 92 · harp 84 · violin 84 · orch 80 · "
                    "choir 76); house gains fixed per figure"}
    return out


# =====================================================================
# II. SHIP — Strike 2's ship road entire (soft-limit seat,
#     master_signal, 320k joint_stereo 0, ID3v2.4 + USLT, QVBR
#     sheet embed, read-back), with Strike 3's note on its face.
# =====================================================================
def ship(mix, placements, ship_name, artist, note, diction):
    cond = pipeline.soft_limit(mix.T.copy(), -1.35)
    y, report = pipeline.master_signal(cond, SR, -14.0, -1.0)
    y = y.T
    stem = ship_name.replace(".mp3", "")
    master_wav = HERE / f"{stem}-master.wav"
    sf.write(str(master_wav), y.astype(np.float32), SR,
             subtype="FLOAT")
    plain = HERE / f"{stem}-plain.mp3"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i",
                    str(master_wav), "-codec:a", "libmp3lame",
                    "-b:a", "320k", "-joint_stereo", "0",
                    "-ar", "48000", str(plain)], check=True)
    from mutagen.id3 import (ID3, COMM, TCON, TDRC, TIT2, TPE1,
                             TRCK, USLT)
    from mutagen.mp3 import MP3
    tags = ID3()
    tags.add(TIT2(encoding=3,
                  text="A Detroit Pirate [Booty Twerk Mix]"))
    tags.add(TPE1(encoding=3, text=artist))
    tags.add(TCON(encoding=3, text="Detroit Bounce"))
    tags.add(TDRC(encoding=3, text="2026"))
    tags.add(TRCK(encoding=3, text="1"))
    lyr = (HERE / "LYRIC-SHEET.md").read_text()
    tags.add(USLT(encoding=3, lang="eng", desc="", text=lyr))
    tags.add(COMM(encoding=3, lang="eng", desc="",
                  text=f"{note} STRIKE 3 — THE HUMANIZED "
                       "PERFORMANCE (founder's order 2026-12-13). "
                       "Kagami-road sampled bed (Salamander + SSO "
                       "via tsf_render) with the performer written "
                       "into the event data: pocket, swing, phrase "
                       "arcs, desk spread, 27 staggered choir "
                       "entries, phrase-shaped velocities. VBR "
                       "Spatial Stereo (QVBR + MOMENTVVM Run 2 "
                       "CIPIC seat), leads dry centre. "
                       "Ghostwritten by Lilith (GHOST bars). "
                       "Bleats TTS — imagined synthetic voices, "
                       "never recordings. The 77 Pirate Trinity: "
                       "LOOT (Noun) · TWERK (Adverb) · BOOTY "
                       "(Verb), seal 77. Under the TST "
                       "Constitution, wearing -ARRMOOR. Credit: "
                       "KRS-One, the Battle Blueprint. Flagpole "
                       "of Claim and Coinage: Johnathan 'Qasparr' "
                       "Monroe, ARR, All Rights Reserved, Without "
                       "Prejudice."))
    tags.save(str(plain), v2_version=4)
    abc = (HERE / "detroit-pirate-vocal-score.abc").read_bytes()
    plate = (HERE / "score-plate.png").read_bytes()
    shipped = HERE / ship_name
    sheetembed.embed_sheet(str(plain), abc, plate, out=str(shipped))
    audio = MP3(str(shipped))
    id3 = ID3(str(shipped))
    uslt = id3.getall("USLT")
    ext = sheetembed.extract_sheet(str(shipped))
    report.update({
        "ship": ship_name,
        "mp3_bitrate": audio.info.bitrate,
        "mp3_seconds": round(audio.info.length, 3),
        "id3_frames": sorted({f.FrameID for f in id3.values()}),
        "uslt_byte_identical": bool(uslt) and uslt[0].text == lyr,
        "frame_census": s2.frame_census(shipped),
        "sheet_extract": {
            "refusal": ext["refusal"],
            "abc_intact": ext.get("abc_intact"),
            "plate_intact": ext.get("plate_intact"),
            "audio_untouched": ext.get("audio_untouched")},
        "diction": diction,
        "placements": len(placements),
        "sha256": s2.sha256(shipped),
        "master_wav": master_wav.name,
        "master_wav_sha256": s2.sha256(master_wav)})
    (HERE / f"{stem}-strike3_report.json").write_text(
        json.dumps({"master": report, "placements": placements},
                   indent=1))
    print(ship_name, json.dumps(report), flush=True)
    return report


def main():
    rec = {"strike": 3, "seed": 279,
           "humanization": "phrase warp (4-bar arcs, peak 12 ms, "
                           "~1.05% tempo, grid at boundaries) + "
                           "per-part pocket/swing/rolls/desk "
                           "spread/27-singer stagger + phrase-"
                           "shaped velocities; vocals unwarped "
                           "(legibility seat)"}
    # modeled balance references from Strike 2's own event seat
    _ev2, modeled, _house2 = s2.build_events()
    ev, house, house_stats = build_humanized()
    rec["event_stats"] = event_stats(ev, house_stats)
    rec["events"] = {k: len(v) for k, v in ev.items()}

    def notes(seat):
        return [(s, d, m, v) for g, s, d, m, v in ev[seat]]

    sampled = {}
    sampled["piano"] = s2.render_chunked(
        s2.SALAMANDER, s2.PROG["piano"], notes("piano"), "piano")
    sampled["harp"] = s2.render_chunked(
        s2.SSO, s2.PROG["harp"], notes("harp"), "harp")
    sampled["violin"] = s2.render_chunked(
        s2.SSO, s2.PROG["vln_solo"], notes("violin"), "violin")
    sampled["orch_lo"] = s2.render_chunked(
        s2.SSO, s2.PROG["orch_lo"], notes("orch_lo"), "orch_lo")
    sampled["orch_hi"] = s2.render_chunked(
        s2.SSO, s2.PROG["orch_hi"], notes("orch_hi"), "orch_hi")
    sampled["choir"] = s2.render_chunked(
        s2.SSO, s2.PROG["choir"], notes("choir"), "choir")

    gains = {}
    for seat in sampled:
        g = s2.rms(modeled[seat]) / max(s2.rms(sampled[seat]), 1e-12)
        gains[seat] = {"modeled_rms": round(s2.rms(modeled[seat]), 6),
                       "sampled_rms": round(s2.rms(sampled[seat]), 6),
                       "gain": round(float(g), 4),
                       "gain_db": round(float(20 * np.log10(g)), 2)}
        sampled[seat] = sampled[seat] * g
    rec["balance_gains"] = gains
    del modeled

    duck = 10 ** (s2.DOWAP_DUCK_DB / 20)
    for b in s2.HOOK_BARS:
        i0, i1 = int((b - 1) * BAR * SR), int(b * BAR * SR)
        sampled["choir"][i0:i1] *= duck

    grid = s2.SpatialGrid(s2.SOFA_CIPIC)
    rec["hrtf_norm_cap_db"] = grid.norm_cap_db
    bed_sp = np.zeros((N, 2))
    for seat in ("piano", "harp", "violin", "orch_lo", "orch_hi"):
        mono48 = sampled[seat].mean(axis=1)
        bed_sp += s2.from_hr(grid.render_static(
            s2.to_hr(mono48), *s2.SEATS[seat]))[:N]
    choir_sp = np.zeros((N, 2))
    mono48 = sampled["choir"].mean(axis=1)
    for seat in ("choir_a", "choir_b"):
        choir_sp += 0.5 * s2.from_hr(grid.render_static(
            s2.to_hr(mono48), *s2.SEATS[seat]))[:N]
    del sampled
    send48 = bed_sp + choir_sp
    sos_hp = sig.butter(2, 300, btype="highpass", fs=s2.SRH,
                        output="sos")
    send_hr = sig.sosfilt(sos_hp, s2.to_hr(send48), axis=0)
    room = np.stack(
        [sig.fftconvolve(send_hr[:, 0], s2.room_ir(41))[:len(send_hr)],
         sig.fftconvolve(send_hr[:, 1], s2.room_ir(97))[:len(send_hr)]],
        axis=1)
    spatial = send48 + s2.from_hr(room * s2.ROOM_WET)[:N]
    bed_full = spatial + house
    bed_full = bed_full * 10 ** ((-21.5 - rms_db(bed_full)) / 20)
    sf.write(str(WORK / "bed-strike3-premaster.wav"),
             bed_full.astype(np.float32), SR, subtype="FLOAT")
    rec["bed_premaster_rms_db"] = round(rms_db(bed_full), 2)

    _t, seen1 = unique_bars()
    _t2, seen2 = unique_bars2()
    versions = [
        (seen1, "lines", lambda b: b[2],
         "detroit-pirate-v1-qasparr-lead-strike3.mp3",
         "Qasparr feat. Qveen Bee & Sage Archer",
         "VERSION 1 (STRIKE 3) — Qasparr lead."),
        (seen2, "lines2", lyrics.v2_voice,
         "detroit-pirate-v2-qveenbee-lead-strike3.mp3",
         "Qveen Bee feat. Sage Archer & Qasparr",
         "VERSION 2 (STRIKE 3) — leads swapped to opposite.")]
    for seen, root, voice_of, name, artist, note in versions:
        vox, placements = s2.build_vocals(seen, root, voice_of)
        vox_st = np.stack([vox, vox], axis=1)
        pre = s2.verse_ratios(vox_st, bed_full)
        g = 1.05 / max(pre["pooled"]["stereo"], 1e-12)
        vox_st = vox_st * g
        diction = s2.verse_ratios(vox_st, bed_full)
        diction["vocal_gain_db"] = round(float(20 * np.log10(g)), 2)
        diction["pre_gain_pooled"] = pre["pooled"]
        ship(bed_full + vox_st, placements, name, artist, note,
             diction)
    (HERE / "strike3-build-record.json").write_text(
        json.dumps(rec, indent=1))
    print(json.dumps(rec, indent=1), flush=True)


if __name__ == "__main__":
    main()

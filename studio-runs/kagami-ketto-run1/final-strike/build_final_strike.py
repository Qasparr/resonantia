# 93
# ---------------------------------------------------------------------
# build_final_strike.py -- KAGAMI KETTOU, the final strike: the v3
# vocal stem over the FULL-TRACK real-instrument bed.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe, ARR,
# All Rights Reserved, Without Prejudice.
# Written I day of December, Dies Martis, Anno V:xii e.n. (2026 e.v.),
# under the Method of Science, Aim of Religion -- Scientific
# Illuminism.
#
# THE COMMISSION: the founder's tap, 2026-12-01 19:25 EST --
# "Commission the full-track Kagami bed render, then strike." The
# stop record it answers: FINAL-STRIKE-RECORD-2026-12-01.md, whose
# coordinates govern this build entire.
#
# MECHANISM, in the order struck:
#   1. THE BED'S EVENTS are the package's own ground truth --
#      build_kagami_ketto.build_instrument_events() (RH, LH, VLN,
#      B808 over all 93 bars), read-only. Nothing is composed here;
#      the modeled v2 bed's audio is never touched.
#   2. THE REAL-INSTRUMENT SEATS are translated to Standard MIDI
#      Files by the lab's proven pattern (16bit-remedy/make_midi.py:
#      hand-rolled SMF, the build's own Detroit Bounce swing applied
#      to onsets, durations as written) and rendered by the house
#      TinySoundFont renderer (lab/16bit-remedy/bin/tsf_render):
#        - Grand piano RH + LH -> Salamander Grand Piano (Alexander
#          Holm, CC BY 3.0), program 0.
#        - Violin melodic line -> SSO Violin Solo, program 12.
#        - Violin long tones (dur >= 13 eighths: the duel's held
#          tones, the reprise's four-bar tones, the close's tones)
#          -> SSO 1st Violins Sustain, program 2.
#      PROGRAM LAW: the lab receipt's parent correctio (2026-11-25)
#      proved by single-note probes that in the SSO bank on disk
#      program 42 is the XYLOPHONE and Violin Solo is program 12;
#      this build follows the correctio, never the receipt's first
#      text. (SSO: Mattias Westlund / Peter Eastman, CC Sampling
#      Plus 1.0. TinySoundFont: Bernhard Schelling, MIT.)
#   3. THE SEATS WITH NO REAL-INSTRUMENT COUNTERPART are rendered
#      by the house's existing sworn seats, exactly as the package's
#      own render_instrumental() strikes them, and the disposition
#      is printed in the strike record, never silently substituted:
#        - Super 808 line (B808) -> the studio's eightoeight kick
#          with the package's Super treatment (the 808 IS that
#          instrument; no SF2 seat is its counterpart).
#        - Kit (kick / snare / hats) -> eightoeight one-shots, the
#          package's own pattern law (kit_steps).
#        - Sigma bed (the four solfeggio carriers) + the per-bar
#          chord-root sub -> the package's synthesis, unchanged.
#        - Pads (Shion + reprise) -> the package's pad_note (a
#          detuned saw pad; no SF2 seat is its counterpart).
#   4. BALANCE OF THE SAMPLED SEATS: each sampled render is gained
#      so its RMS equals the RMS of the same events struck through
#      the package's modeled synth at the package's own gains
#      (piano vel .34/.30, violin vel .38, the record's pans) --
#      the package's balance law carries over; only the timbre
#      changes. The gains are measured and printed in the record.
#   5. THE STRIKE: vocal-stem-v3.wav (SHA-256 a90c7aa8..., verified
#      before a sample is touched) resampled 44.1 -> 48 kHz by the
#      exact rational 160/147, seated dual-mono, ONE gain, no ride
#      -- the v3 mix law of RECEIPT-V3, held ready by the stop
#      record. THE LAW AND ITS NUMBER, printed plainly: the law
#      is the verse ratio 1.05, and +13.29 dB was the gain that
#      law COMPUTED against the v2 mastered bed (pooled raw verse
#      ratio 0.227, re-measured at this desk: 0.2275). Against
#      this new bed the same law computes its own gain from the
#      verses themselves (the record prints the raw ratio, the
#      computed gain, and what flat +13.29 would have read). The
#      stem is used as it stands: no re-pitching, no re-timing.
#   6. PREMASTER CONDITIONING: the sampled piano's crest is the
#      one coordinate where the new bed parts from the modeled
#      record -- bed premaster true peak +12.36 dBTP against the
#      modeled premaster's +5.35 (both measured at this desk;
#      LUFS matched, -9.83 against -9.94). Struck raw, that crest
#      defeats master_signal's ceiling and the master lands at
#      -16.6 LUFS, outside the law. The premaster is therefore
#      conditioned with the house's own soft limiter
#      (pipeline.soft_limit) at the same float ceiling, -1.35
#      dBTP, BEFORE mastering -- the same seat, the same ceiling,
#      applied at premaster stage, where the modeled road met it
#      inside master_signal after gain staging. Every figure
#      before and after conditioning prints in the record.
#   7. THE MASTER: pipeline.master_signal to -14.0 LUFS with the
#      float ceiling at -1.35 dBTP (the package's own decoded-road
#      precedent), WAV 24-bit + MP3 at exactly 320k, judged by
#      vocal_exam.judge_masterlaw on the DECODED MP3 -- the same
#      master_and_judge seat the package itself uses.
#
# DOCTRINE: a remedy for a timbre defect is proven on the score
# itself, note for note, at full length this time. The excerpt
# proved the road on bars 57-72; this build walks the whole 93
# bars down it. The mastering of record remains the founder's to
# NAME on hearing the strike; nothing here names it.
#
# 93 -- Live, Love, and let Love, Live.
# ---------------------------------------------------------------------

import hashlib
import importlib.util
import json
import struct
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import resample_poly

HERE = Path(__file__).resolve().parent
PKG = HERE.parent
WORK = HERE / "work"
LAB = Path.home() / "workspace" / "lab" / "16bit-remedy"
TSF = LAB / "bin" / "tsf_render"
SAMPLES = Path.home() / "workspace" / "lab" / "samples"
SALAMANDER = (SAMPLES / "SalamanderGrandPiano-SF2-V3+20200602"
              / "SalamanderGrandPiano-V3+20200602.sf2")
SSO = SAMPLES / "sso-sf2" / "Sonatina_Symphonic_Orchestra.sf2"
STEM = PKG / "v3-render" / "vocal-stem-v3.wav"
STEM_SHA = ("a90c7aa8bedc9054a6b16cf0f87594cb53bba8bc28e153eab2b3"
            "82e61c61a5e0")
TARGET_VERSE_RATIO = 1.05      # the v3 mix law (RECEIPT-V3)
V3_GAIN_DB = 13.29             # its computed gain vs the v2 bed
LONG_TONE_EIGHTHS = 13         # >= one full bar -> section strings

TPQ = 480
TICKS_PER_EIGHTH = TPQ // 2
TEMPO_US = 416667              # 144 BPM
PAD_EIGHTHS = 15
TOTAL_EIGHTHS = 93 * 13
VEL = {"RH": 92, "LH": 80, "VLN": 98}


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load_package():
    """Import the package build module by path (read-only)."""
    spec = importlib.util.spec_from_file_location(
        "bk", PKG / "build_kagami_ketto.py")
    bk = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(PKG))
    spec.loader.exec_module(bk)
    return bk


# --- the SMF writer: the lab's proven pattern (make_midi.py) ------
def varlen(n):
    out = [n & 0x7F]
    n >>= 7
    while n:
        out.append(0x80 | (n & 0x7F))
        n >>= 7
    return bytes(reversed(out))


def track_bytes(events):
    raw = bytearray()
    last = 0
    for tick, status, d1, d2 in events:
        raw += varlen(tick - last)
        if d2 is None:
            raw += bytes([status, d1])
        else:
            raw += bytes([status, d1, d2])
        last = tick
    raw += varlen(0) + b"\xff\x2f\x00"
    return b"MTrk" + struct.pack(">I", len(raw)) + bytes(raw)


def write_smf(path, tracks):
    """tracks: list of (channel, program, notes) where notes are
    (start_tick, dur_tick, midi, vel). One tempo track + one track
    per entry, each entry's program struck at tick 0 on its own
    channel (a sampler voices no channel until a program change
    strikes it -- the lab receipt's first dead end)."""
    chunks = []
    tempo_body = (b"\x00\xff\x51\x03" + TEMPO_US.to_bytes(3, "big")
                  + b"\x00\xff\x2f\x00")
    chunks.append(b"MTrk" + struct.pack(">I", len(tempo_body))
                  + tempo_body)
    for channel, program, notes in tracks:
        evs = [(0, 0xC0 | channel, program, None)]
        for start, dur, midi, vel in notes:
            evs.append((start, 0x90 | channel, midi, vel))
            evs.append((start + dur, 0x80 | channel, midi, 0))
        evs.sort(key=lambda e: (e[0], e[1]))
        chunks.append(track_bytes(evs))
    data = (b"MThd" + struct.pack(">IHHH", 6, 1, len(chunks), TPQ)
            + b"".join(chunks))
    path.write_bytes(data)


def to_notes(bk, events, voices):
    """Package events -> SMF notes on the swung grid, full track."""
    total_ticks = TOTAL_EIGHTHS * TICKS_PER_EIGHTH
    notes = []
    for voice in voices:
        for ev in events[voice]:
            start = bk._swung(ev["start"])
            s_tick = round(start * TICKS_PER_EIGHTH)
            d_tick = round(ev["dur"] * TICKS_PER_EIGHTH)
            d_tick = min(d_tick, total_ticks - s_tick
                         + PAD_EIGHTHS * TICKS_PER_EIGHTH)
            notes.append((s_tick, max(d_tick, 30), ev["midi"],
                          VEL[voice]))
    return sorted(notes)


def tsf_render(bank, mid, out):
    subprocess.run([str(TSF), str(bank), str(mid), str(out)],
                   check=True, capture_output=True, text=True)
    data, sr = sf.read(str(out), dtype="float32", always_2d=True)
    assert sr == 48000, f"tsf_render wrote {sr} Hz, expected 48000"
    return data.T.copy()          # (2, n) float32


def rms(x):
    return float(np.sqrt(np.mean(np.asarray(x, dtype=np.float64) ** 2)))


def modeled_voice_sum(bk, events, kind):
    """The same events through the package's modeled synth at the
    package's own gains/pans -- the balance reference the sampled
    seats are gained against. Mirrors render_instrumental()."""
    SR = bk.SR
    n = int(round(93 * bk.BAR_S * SR))
    mix = np.zeros((2, n), dtype=np.float32)
    if kind == "piano":
        for ev in events["RH"]:
            note = bk.piano_note(bk.midi_to_freq(ev["midi"]),
                                 ev["dur"] * bk.EIGHTH_S, vel=0.34)
            bk._place(mix, note, bk._swung(ev["start"]) * bk.EIGHTH_S,
                      1.0, pan=0.12)
        for ev in events["LH"]:
            note = bk.piano_note(bk.midi_to_freq(ev["midi"]),
                                 ev["dur"] * bk.EIGHTH_S, vel=0.30)
            bk._place(mix, note, bk._swung(ev["start"]) * bk.EIGHTH_S,
                      1.0, pan=-0.12)
    elif kind == "violin":
        for ev in events["VLN"]:
            note = bk.violin_note(bk.midi_to_freq(ev["midi"]),
                                  ev["dur"] * bk.EIGHTH_S, vel=0.38)
            bk._place(mix, note, bk._swung(ev["start"]) * bk.EIGHTH_S,
                      1.0, pan=-0.08)
    return mix


def house_seats(bk, events):
    """The seats with no real-instrument counterpart, struck by the
    house's sworn seats exactly as render_instrumental() strikes
    them: Sigma bed + chord-root sub, the kit, the Super 808 line,
    the pads. Returns (2, n) float32 at the package's length."""
    SR = bk.SR
    e8 = bk.e8
    n = int(round(93 * bk.BAR_S * SR))
    mix = np.zeros((2, n), dtype=np.float32)
    t = np.arange(n) / SR
    bed = np.zeros(n, dtype=np.float32)
    for j, carrier in enumerate((174.0, 285.0, 396.0, 417.0)):
        trem = 0.85 + 0.15 * np.sin(2 * np.pi * 0.05 * (j + 1) * t
                                    + j)
        bed += (0.045 * trem
                * np.sin(2 * np.pi * carrier * t)).astype(np.float32)
    mix[0] += bed
    mix[1] += bed * 0.92
    for name, bars, _s in bk.SECTIONS:
        b0 = bk.SECTION_START[name] - 1
        for bi in range(bars):
            root_hz = bk.midi_to_freq(bk.ROOTS[name][bi] - 12)
            i0 = int((b0 + bi) * bk.BAR_S * SR)
            seg = (0.10 * np.sin(2 * np.pi * root_hz
                                 * np.arange(int(bk.BAR_S * SR)) / SR))
            mix[0, i0:i0 + len(seg)] += seg.astype(np.float32)
            mix[1, i0:i0 + len(seg)] += seg.astype(np.float32)
    shots = {"kick": e8.kick(tune="VV").astype(np.float32),
             "snare": e8.snare().astype(np.float32),
             "hat": e8.hihat(open_=False).astype(np.float32),
             "open": e8.hihat(open_=True).astype(np.float32)}
    gains = {"kick": 0.85, "snare": 0.50, "hat": 0.24, "open": 0.28}
    for name, bars, _s in bk.SECTIONS:
        b0 = bk.SECTION_START[name] - 1
        for bi in range(bars):
            for step, kind in bk.kit_steps(
                    name, last_bar=(name == "close"
                                    and bi == bars - 1)):
                at = (b0 + bi) * 13 + step
                at = bk._swung(at)
                bk._place(mix, shots[kind], at * bk.EIGHTH_S,
                          gains[kind], pan=0.0)
    super_params = {"decay_tau": 0.42, "drive": 0.45, "click": 0.15}
    for ev in events["B808"]:
        root_hz = bk.midi_to_freq(ev["midi"])
        hit = e8.kick(fundamental=root_hz,
                      sweep_start=root_hz * 2.5,
                      seconds=ev["dur"] * bk.EIGHTH_S + 0.25,
                      **super_params).astype(np.float32)
        bk._place(mix, hit, bk._swung(ev["start"]) * bk.EIGHTH_S,
                  0.80, pan=0.0)
    for name in ("shion", "reprise"):
        bars = dict((nm, b) for nm, b, _s in bk.SECTIONS)[name]
        b0 = bk.SECTION_START[name] - 1
        for bi in range(bars):
            root = bk.ROOTS[name][bi]
            for off in (12, 15, 19):
                note = bk.pad_note(bk.midi_to_freq(root + off),
                                   bk.BAR_S, vel=0.045)
                bk._place(mix, note, (b0 + bi) * bk.BAR_S, 1.0,
                          pan=0.0)
    return mix


def main():
    WORK.mkdir(parents=True, exist_ok=True)
    rec = {"commission": "founder's tap 2026-12-01 19:25 EST"}
    if sha256(STEM) != STEM_SHA:
        raise SystemExit("vocal stem hash mismatch -- refusing to "
                         "strike over an unverified stem")
    rec["vocal_stem"] = {"file": "v3-render/vocal-stem-v3.wav",
                         "sha256": STEM_SHA, "verified": True}

    bk = load_package()
    SR = bk.SR
    events = bk.build_instrument_events()
    rec["events"] = {v: len(events[v])
                     for v in ("VLN", "RH", "LH", "B808")}

    # --- the sampled seats, as MIDI --------------------------------
    piano_notes = to_notes(bk, events, ("RH", "LH"))
    vln = events["VLN"]
    solo_events = {"VLN": [e for e in vln
                           if e["dur"] < LONG_TONE_EIGHTHS]}
    long_events = {"VLN": [e for e in vln
                           if e["dur"] >= LONG_TONE_EIGHTHS]}
    solo_notes = to_notes(bk, solo_events, ("VLN",))
    long_notes = to_notes(bk, long_events, ("VLN",))
    write_smf(WORK / "piano_full.mid", [(0, 0, piano_notes)])
    write_smf(WORK / "violin_solo_full.mid", [(0, 12, solo_notes)])
    write_smf(WORK / "violin_section_full.mid", [(0, 2, long_notes)])
    rec["midi"] = {"piano_notes": len(piano_notes),
                   "violin_solo_notes": len(solo_notes),
                   "violin_long_tone_notes": len(long_notes)}

    # --- render the sampled seats ----------------------------------
    piano = tsf_render(SALAMANDER, WORK / "piano_full.mid",
                       WORK / "piano_full.wav")
    vsolo = tsf_render(SSO, WORK / "violin_solo_full.mid",
                       WORK / "violin_solo_full.wav")
    vlong = tsf_render(SSO, WORK / "violin_section_full.mid",
                       WORK / "violin_section_full.wav")

    # --- balance: sampled seats gained to the modeled references ---
    ref_piano = modeled_voice_sum(bk, events, "piano")
    ref_violin = modeled_voice_sum(bk, events, "violin")
    n_ref = ref_piano.shape[1]
    g_piano = rms(ref_piano) / rms(piano[:, :n_ref])
    violin_raw = np.zeros((2, max(vsolo.shape[1], vlong.shape[1])),
                          dtype=np.float32)
    violin_raw[:, :vsolo.shape[1]] += vsolo
    violin_raw[:, :vlong.shape[1]] += vlong
    g_violin = rms(ref_violin) / rms(violin_raw[:, :n_ref])
    rec["balance_gains"] = {
        "piano": {"modeled_rms": rms(ref_piano),
                  "sampled_rms": rms(piano[:, :n_ref]),
                  "gain": g_piano,
                  "gain_db": float(20 * np.log10(g_piano))},
        "violin": {"modeled_rms": rms(ref_violin),
                   "sampled_rms": rms(violin_raw[:, :n_ref]),
                   "gain": g_violin,
                   "gain_db": float(20 * np.log10(g_violin))}}

    # --- assemble the bed premaster --------------------------------
    house = house_seats(bk, events)
    n_bed = max(house.shape[1], piano.shape[1], violin_raw.shape[1])
    bed = np.zeros((2, n_bed), dtype=np.float32)
    bed[:, :house.shape[1]] += house
    bed[:, :piano.shape[1]] += (piano * g_piano).astype(np.float32)
    bed[:, :violin_raw.shape[1]] += (violin_raw
                                     * g_violin).astype(np.float32)
    rec["bed"] = {"duration_s": n_bed / SR,
                  "grid_s": 93 * bk.BAR_S,
                  "ring_out_tail_s": n_bed / SR - 93 * bk.BAR_S}
    sf.write(str(HERE / "bed-premaster.wav"), bed.T, SR,
             subtype="FLOAT")

    # --- the vocal, under the v3 mix law ---------------------------
    stem, stem_sr = sf.read(str(STEM), dtype="float32")
    assert stem_sr == 44100 and stem.ndim == 1, stem.shape
    voice48 = resample_poly(stem, 160, 147).astype(np.float32)

    # The law computes its gain from the verses themselves, against
    # THIS bed (RECEIPT-V3's own formula): gain = target / raw.
    import importlib
    sys.path.insert(0, str(PKG / "filo-render"))
    fv2 = importlib.import_module("build_filo_render_v2")
    raw_mono = np.zeros(n_bed, dtype=np.float64)
    raw_mono[:len(voice48)] = voice48.astype(np.float64)
    raw_bal = fv2.windowed_balance(raw_mono, bed)
    va, vb = (raw_bal["per_section"]["verse_a"],
              raw_bal["per_section"]["verse_b"])
    wsum = va["windows"] + vb["windows"]
    pooled_voice = float(np.sqrt(
        (va["voice_rms"] ** 2 * va["windows"]
         + vb["voice_rms"] ** 2 * vb["windows"]) / wsum))
    pooled_bed = float(np.sqrt(
        (va["bed_rms"] ** 2 * va["windows"]
         + vb["bed_rms"] ** 2 * vb["windows"]) / wsum))
    raw_ratio = pooled_voice / pooled_bed
    gain = TARGET_VERSE_RATIO / raw_ratio
    gain_db = float(20 * np.log10(gain))
    rec["vocal"] = {
        "resample": "44100 -> 48000 by 160/147",
        "seat": "dual-mono, one gain, no ride",
        "law": "verse ratio 1.05 (RECEIPT-V3); gain computed "
               "from the verses against this bed",
        "raw_verse_ratio_vs_this_bed": raw_ratio,
        "gain": float(gain), "gain_db": gain_db,
        "counterfactual_flat_v3_gain": {
            "gain_db": V3_GAIN_DB,
            "verse_ratio_it_would_read": raw_ratio
            * 10.0 ** (V3_GAIN_DB / 20.0),
            "note": "+13.29 dB was the law's computed gain "
                    "against the v2 mastered bed (raw 0.227); "
                    "against this bed it buries the voice at "
                    "half the law's seat"}}
    voice = np.zeros((2, n_bed), dtype=np.float32)
    voice[:, :len(voice48)] += (voice48 * gain).astype(np.float32)
    voice[1] = voice[0]

    mono = np.zeros(n_bed, dtype=np.float64)
    mono[:len(voice48)] = voice48.astype(np.float64) * gain
    bal = fv2.windowed_balance(mono, bed)
    rec["balance_premaster"] = bal
    va, vb = bal["per_section"]["verse_a"], bal["per_section"]["verse_b"]
    wsum = va["windows"] + vb["windows"]
    pooled_voice = float(np.sqrt(
        (va["voice_rms"] ** 2 * va["windows"]
         + vb["voice_rms"] ** 2 * vb["windows"]) / wsum))
    pooled_bed = float(np.sqrt(
        (va["bed_rms"] ** 2 * va["windows"]
         + vb["bed_rms"] ** 2 * vb["windows"]) / wsum))
    rec["verse_ratio_pooled"] = pooled_voice / pooled_bed

    # --- premaster conditioning (header, step 6) -------------------
    from resonance.studio import pipeline as _pl
    premaster_raw = bed + voice
    rec["premaster_raw"] = {
        "lufs": _pl.measure_loudness_lufs(
            premaster_raw.astype(np.float64), SR),
        "true_peak_dbtp": _pl.true_peak_dbtp(
            premaster_raw.astype(np.float64), SR)}
    premaster = _pl.soft_limit(premaster_raw, -1.35)
    rec["premaster_conditioned"] = {
        "seat": "pipeline.soft_limit at -1.35 dBTP, premaster "
                "stage",
        "lufs": _pl.measure_loudness_lufs(
            premaster.astype(np.float64), SR),
        "true_peak_dbtp": _pl.true_peak_dbtp(
            premaster.astype(np.float64), SR)}
    bed_cond = _pl.soft_limit(bed, -1.35)

    # --- master both renders through the package's own seat --------
    full = bk.master_and_judge(
        premaster, "kagami-final-strike",
        str(HERE / "01-full-render-kagami-kettou-final-strike"))
    bedm = bk.master_and_judge(
        bed_cond, "kagami-final-strike-bed",
        str(HERE / "02-instrumental-kagami-kettou-final-strike"))
    rec["full_render"] = full
    rec["bed_render"] = bedm

    # The delivered balance, read as RECEIPT-V3 reads it: the
    # voice is what the full master holds that the bed master
    # does not (master minus instrumental, sample for sample).
    fw, _ = sf.read(str(HERE / "01-full-render-kagami-kettou-"
                           "final-strike.wav"),
                    dtype="float64", always_2d=True)
    bw, _ = sf.read(str(HERE / "02-instrumental-kagami-kettou-"
                           "final-strike.wav"),
                    dtype="float64", always_2d=True)
    diff = (fw - bw).T
    rec["balance_delivered_diff"] = fv2.windowed_balance(
        diff[0], bw.T)

    for key in ("01-full-render-kagami-kettou-final-strike",
                "02-instrumental-kagami-kettou-final-strike"):
        for ext in ("wav", "mp3"):
            p = HERE / f"{key}.{ext}"
            rec.setdefault("files", {})[p.name] = {
                "bytes": p.stat().st_size, "sha256": sha256(p)}
    p = HERE / "bed-premaster.wav"
    rec["files"][p.name] = {"bytes": p.stat().st_size,
                            "sha256": sha256(p)}
    (HERE / "build-record.json").write_text(
        json.dumps(rec, indent=2, default=str))
    print(json.dumps(rec, indent=2, default=str))


if __name__ == "__main__":
    main()

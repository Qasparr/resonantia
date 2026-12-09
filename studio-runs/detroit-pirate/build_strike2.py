#!/usr/bin/env python3
"""
93

    "Detroit ninety-one — Liberty ninety-one — same lady."

A DETROIT PIRATE [BOOTY TWERK MIX] — STRIKE 2, THE REBUILD
(2026-12-08). Strike 1 was EAR-REJECTED by the founder
("poppy and not ledgible" · "Its tempo and stuff sound midi
still not the VBR Spatial Stereo at all."). This strike keeps
Strike 1's composition, sheets, weights and vocal renders
entire and rebuilds only the render road:

  THE BED — the Kagami Kettou road: the composition EVENT DATA
  of record (the event logic behind build_bed.py / score.json)
  re-rendered through the lab's TinySoundFont seat
  (~/workspace/lab/16bit-remedy/bin/tsf_render) from the
  credited banks — Salamander Grand Piano (program 0) and
  Sonatina Symphonic Orchestra. Seats with no bank counterpart
  (808, kick/hats/toms kit, electric bass) stand on the house's
  existing sworn seats — build_bed.py's own synthesis
  functions, imported, not re-implemented — and print as such.

  THE STEREO — VBR Spatial Stereo, as seated in the house
  record: QVBR (Quantum Variable Bitrate, REBIS Charter SSIV;
  the MP3 master law + the sheet-embed seat) conjoined with
  MOMENTVVM Spatial Stereo Run 2 — "a stereo master that is
  itself the spatial render": HRTF inside the stereo pair,
  CIPIC subject 003 conditioned (diffuse-field EQ at half
  power, per-position energy normalisation capped +-4 dB,
  mirror symmetrisation, 2.5-degree bilinear grid),
  decorrelated-impulse room, low foundation anchored centre.
  The conditioning/engine code below is REUSED from that run's
  build_spatial_stereo.py (copied seat-for-seat, not
  reinvented). BED and CHOIR are spatialised; the LEADS stay
  dry, dual-mono, anchored centre, NOT HRTF-processed —
  diction first: legibility outranks placement for the leads.

  THE MASTER — the package's own mastering seat
  (pipeline.master_signal): -14.0 LUFS, float ceiling, judged
  on the decoded MP3; exactly 320,000 bps; full scalar stereo
  (joint_stereo 0 forced; frame census printed).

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

import hashlib
import json
import math
import struct
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy import signal as sig
from scipy.signal import resample_poly

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(HERE))

from resonance.studio import pipeline, sheetembed  # noqa: E402
import build_bed as bb  # noqa: E402  Strike 1's event/synth seat
import lyrics  # noqa: E402
from mix_master import load_mono, rms_db  # noqa: E402
from render_vocals import unique_bars  # noqa: E402
from render_vocals2 import unique_bars2  # noqa: E402

SR = 48000
BPM = 133.0
BEAT = 60.0 / BPM
BAR = 4 * BEAT
NBARS = 93
N = int(round(NBARS * BAR * SR))
WORK = HERE / "strike2-work"
WORK.mkdir(exist_ok=True)

LAB = Path.home() / "workspace" / "lab"
TSF = LAB / "16bit-remedy" / "bin" / "tsf_render"
SALAMANDER = (LAB / "samples" / "SalamanderGrandPiano-SF2-V3+20200602"
              / "SalamanderGrandPiano-V3+20200602.sf2")
SSO = LAB / "samples" / "sso-sf2" / "Sonatina_Symphonic_Orchestra.sf2"
SPATIAL_RUN = (REPO / "studio-runs" / "momentvvm-spatial-stereo-run2")
SOFA_CIPIC = SPATIAL_RUN / "hrtf" / "cipic_subject_003.sofa"

# SSO program numbers, VERIFIED at this desk from the bank's own
# SF2 preset headers (phdr), 2026-12-08: 0 Steinway Concert Grand
# (the SSO bank's own piano — NOT used; the piano seat is
# Salamander's), 1 Concert Harp, 2 1st Violins Sustain,
# 4 2nd Violins Sustain, 8 Cello Section Sustain, 10 Basses
# Sustain, 12 Violin Solo, 35 Mixed Choir.
PROG = {"harp": 1, "vln_long": 2, "orch_hi": 4, "orch_lo": 8,
        "vln_solo": 12, "choir": 35, "piano": 0}
VEL = {"piano": 92, "harp": 84, "violin": 84, "orch": 80, "choir": 76}
LONG_TONE_EIGHTHS = 13  # Kagami's split law: >=13 eighths = long


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def rms(x):
    return float(np.sqrt(np.mean(np.asarray(x, dtype=np.float64) ** 2)))


# =====================================================================
# I. THE EVENTS — Strike 1's composition event data of record,
#    regenerated from build_bed.py's own logic (its CHORDS cycle,
#    section map, seats and written gains), split two ways at once:
#    (a) note-event lists for the sampled seats, (b) modeled renders
#    of the same events through build_bed.py's synthesis functions
#    (the balance reference), (c) the house-seat stem (the seats
#    with no bank counterpart, struck by the sworn functions
#    themselves — that audio IS the house seat, not a reference).
# =====================================================================
def build_events():
    ev = {k: [] for k in ("piano", "harp", "violin", "orch_lo",
                          "orch_hi", "choir")}
    modeled = {k: np.zeros((N, 2)) for k in ev}
    house = np.zeros((N, 2))
    rng = np.random.default_rng(93)  # build_bed.py's own seed

    def note(seat, midi, at_s, dur_s):
        ev[seat].append((at_s, dur_s, int(midi)))

    for bar in range(1, NBARS + 1):
        sec = bb.section(bar)
        root, triad = bb.CHORDS[(bar - 1) % 4]
        t0 = (bar - 1) * BAR
        drums = sec in ("VERSE", "HOOK")
        full = sec == "HOOK"
        # --- piano stabs (all sections but whispered-quiet outro)
        if sec != "OUTRO" or bar <= 90:
            for beat, g in ((0, 0.50), (1.5, 0.34), (2, 0.42),
                            (3.5, 0.30)):
                for m in triad:
                    note("piano", m, t0 + beat * BEAT, 0.5)
                    bb.add(modeled["piano"],
                           bb.pluck(bb.mf(m), 0.5, bright=6),
                           t0 + beat * BEAT, gain=g * 0.20,
                           pan=-0.15 + 0.1 * (m % 3))
        # --- harp arpeggio (intro / hook / outro)
        if sec in ("INTRO", "HOOK", "OUTRO"):
            arp = [triad[0] + 12, triad[1] + 12, triad[2] + 12,
                   triad[1] + 12]
            for i in range(16):
                note("harp", arp[i % 4], t0 + i * BEAT / 4, 0.22)
                bb.add(modeled["harp"],
                       bb.pluck(bb.mf(arp[i % 4]), 0.22, bright=4),
                       t0 + i * BEAT / 4, gain=0.10, pan=0.25)
        # --- drums + 808 + electric bass: THE HOUSE SEATS.
        # No bank counterpart (the SSO Basses Sustain at program
        # 10 is an orchestral double-bass section, not an electric
        # bass; the kit and the 808 have no seat in either bank).
        # Struck by build_bed.py's own functions, at its gains.
        if drums:
            for b in range(4):
                bb.add(house, bb.kick(), t0 + b * BEAT, gain=0.95)
            if full:
                bb.add(house, bb.kick(), t0 + 3.5 * BEAT, gain=0.7)
            for i in range(8):
                bb.add(house, bb.hat(open_=(i % 4 == 2)),
                       t0 + i * BEAT / 2,
                       gain=0.30 if i % 2 else 0.20, pan=0.1)
            bb.add(house, bb.sub808(bb.mf(root - 12), BEAT * 1.6),
                   t0, gain=0.85)
            bb.add(house, bb.sub808(bb.mf(root - 12), BEAT * 1.2),
                   t0 + 2.5 * BEAT, gain=0.8)
            for i in range(8):
                bb.add(house, bb.bass_note(bb.mf(root), BEAT * 0.46),
                       t0 + i * BEAT / 2, gain=0.34)
            if bar % 8 == 0:
                for j, tf in enumerate((180, 140, 110)):
                    bb.add(house, bb.tom(tf), t0 + (3 + j / 3) * BEAT,
                           gain=0.4, pan=-0.2 + 0.2 * j)
        # --- violin counter-line (verses + hooks)
        if sec in ("VERSE", "HOOK"):
            mel = [triad[2] + 12, triad[1] + 12, triad[2] + 12,
                   triad[0] + 24]
            for i, m in enumerate(mel):
                note("violin", m, t0 + i * BEAT, BEAT * 0.92)
                bb.add(modeled["violin"],
                       bb.violin_line(bb.mf(m), BEAT * 0.92),
                       t0 + i * BEAT, gain=0.16, pan=-0.3)
        # --- full orchestra pad (hooks; swell under Verse 4)
        if full or (sec == "VERSE" and bar >= 77):
            note("orch_lo", root + 12, t0, BAR)
            note("orch_hi", root + 19, t0, BAR)
            for seat, m in (("orch_lo", root + 12),
                            ("orch_hi", root + 19)):
                bb.add(modeled[seat], bb.saw_pad(bb.mf(m), BAR),
                       t0, gain=0.10, pan=0.05)
        # --- the 27 choir: chant intro/outro; DOWAP at the hooks
        if sec in ("INTRO", "OUTRO", "HOOK"):
            voices = [(i < 13, triad[i % 3] - (12 if i < 13 else 0))
                      for i in range(27)]  # 13 masc low, 14 fem
            if sec == "HOOK":
                figs = [0.0, 1.0, 1.5, 2.0, 3.0, 3.5]
                for vi, (fem_low, m) in enumerate(voices):
                    fem = not fem_low
                    tone = triad[(vi + 1) % 3] - (12 if fem_low else 0)
                    for fb in figs:
                        note("choir", tone, t0 + fb * BEAT,
                             BEAT * 0.34)
                        bb.add(modeled["choir"],
                               bb.choir_voice(bb.mf(tone),
                                              BEAT * 0.34, fem),
                               t0 + fb * BEAT, gain=0.030,
                               pan=rng.uniform(-0.5, 0.5))
            else:
                for fem_low, m in voices:
                    fem = not fem_low
                    note("choir", m, t0, BAR)
                    bb.add(modeled["choir"],
                           bb.choir_voice(bb.mf(m), BAR, fem), t0,
                           gain=0.05, pan=rng.uniform(-0.5, 0.5))
    return ev, modeled, house


# =====================================================================
# II. THE SMF WRITER + tsf_render — the Kagami seat's own pattern
#    (one tempo track; each seat's program struck at tick 0 on its
#    own channel — a sampler voices no channel until a program
#    change strikes it).
# =====================================================================
TPQ = 480
TEMPO_US = round(60_000_000 / BPM)  # 451128 us = 133 BPM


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
        raw += bytes([status, d1]) if d2 is None \
            else bytes([status, d1, d2])
        last = tick
    raw += varlen(0) + b"\xff\x2f\x00"
    return b"MTrk" + struct.pack(">I", len(raw)) + bytes(raw)


def write_smf(path, tracks):
    """tracks: list of (channel, program, notes); notes are
    (start_s, dur_s, midi, vel) on the 133 BPM grid."""
    chunks = []
    tempo_body = (b"\x00\xff\x51\x03" + TEMPO_US.to_bytes(3, "big")
                  + b"\x00\xff\x2f\x00")
    chunks.append(b"MTrk" + struct.pack(">I", len(tempo_body))
                  + tempo_body)
    for channel, program, notes in tracks:
        evs = [(0, 0xC0 | channel, program, None)]
        for start_s, dur_s, midi, vel in notes:
            s_tick = round(start_s / BEAT * TPQ)
            d_tick = max(round(dur_s / BEAT * TPQ), 30)
            evs.append((s_tick, 0x90 | channel, midi, vel))
            evs.append((s_tick + d_tick, 0x80 | channel, midi, 0))
        evs.sort(key=lambda e: (e[0], e[1]))
        chunks.append(track_bytes(evs))
    data = (b"MThd" + struct.pack(">IHHH", 6, 1, len(chunks), TPQ)
            + b"".join(chunks))
    Path(path).write_bytes(data)


def tsf_render(bank, mid, out):
    subprocess.run([str(TSF), str(bank), str(mid), str(out)],
                   check=True, capture_output=True, text=True)
    data, sr = sf.read(str(out), dtype="float64", always_2d=True)
    assert sr == SR, f"tsf_render wrote {sr} Hz, expected {SR}"
    return data  # (n, 2) stereo


def fit(x, n=N):
    return x[:n] if len(x) >= n else np.pad(x, ((0, n - len(x)),
                                                 (0, 0)))


CHUNK_BARS = 12


def render_chunked(bank, prog, notes, tag):
    """Render one sampled seat in 12-bar chunks, concatenated
    sample-exact on the grid. COORDINATE, printed not smoothed:
    a single-pass full-track tsf_render of this score's piano
    seat was measured silent from bar 51 on (the same notes,
    retimed into a bars-60-70 excerpt, render at full level) —
    the chunked road is the bench's answer; no note in this
    score crosses a 12-bar boundary (the longest seat, the
    orchestra/choir bar tones, is exactly one bar), so the
    concatenation seam carries no sustained note across it."""
    out = np.zeros((N, 2))
    for c0 in range(0, NBARS, CHUNK_BARS):
        c1 = min(c0 + CHUNK_BARS, NBARS)
        t_lo, t_hi = c0 * BAR, c1 * BAR
        chunk = [(s - t_lo, d, m, v) for s, d, m, v in notes
                 if t_lo <= s < t_hi]
        if not chunk:
            continue
        mid = WORK / f"{tag}_c{c0:02d}.mid"
        wav = WORK / f"{tag}_c{c0:02d}.wav"
        write_smf(mid, [(0, prog, chunk)])
        x = tsf_render(bank, mid, wav)
        n_chunk = int(round((c1 - c0) * BAR * SR))
        i0 = int(round(t_lo * SR))
        seg = x[:n_chunk]
        out[i0:i0 + len(seg)] += seg
    return out


# =====================================================================
# III. THE SPATIAL ENGINE — REUSED from MOMENTVVM Spatial Stereo
#    Run 2 (build_spatial_stereo.py): CIPIC subject 003 loaded from
#    its SOFA seat, conditioned (diffuse-field EQ at half power,
#    per-position energy normalisation capped +-4 dB), sampled
#    onto the mirror-symmetrised 2.5-degree bilinear grid; static
#    seats by exact convolution; the room a decorrelated-impulse
#    pair (band-passed noise 420-8800 Hz, tau 0.11 s, 0.38 s,
#    a different seed per channel). Copied seat-for-seat; the
#    render runs at the set's native 44.1 kHz, as Run 2's did.
# =====================================================================
SRH = 44100
NH = 200
NF = 1024


def load_sofa(path):
    import h5py
    f = h5py.File(path, "r")
    ir = f["Data.IR"][()].astype(np.float64)
    sp = f["SourcePosition"][()].astype(np.float64)
    f.close()
    return ir, sp


def _unit_vecs(sp):
    a, e = np.radians(sp[:, 0]), np.radians(sp[:, 1])
    return np.stack([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a),
                     np.sin(e)], axis=1)


def _condition(ir, nh):
    H = np.fft.rfft(ir, NF, axis=2)
    df = np.sqrt(np.mean(np.abs(H) ** 2, axis=(0, 1)))
    df = np.maximum(df, df.max() * 1e-2)          # -40 dB floor
    out = np.fft.irfft(H / (df ** 0.5)[None, None, :], NF,
                       axis=2)[:, :, :nh]
    E = np.sum(out ** 2, axis=(1, 2))
    g = np.clip(np.sqrt(np.median(E) / E), 10 ** (-4 / 20),
                10 ** (4 / 20))
    return out * g[:, None, None], float(np.max(np.abs(
        20 * np.log10(g))))


def _blend3(ir, U, az, el):
    a, e = math.radians(az), math.radians(el)
    u = np.array([math.cos(e) * math.cos(a),
                  math.cos(e) * math.sin(a), math.sin(e)])
    d = U @ u
    idx = np.argsort(-d)[:3]
    w = np.maximum(d[idx], 0) ** 8
    w /= w.sum()
    return np.tensordot(w, ir[idx], axes=1)


class SpatialGrid:
    """The conditioned, mirror-symmetrised 2.5-degree grid."""

    def __init__(self, sofa_path):
        ir, sp = load_sofa(sofa_path)
        U = _unit_vecs(sp)
        cond, self.norm_cap_db = _condition(ir, NH)
        self.azs = np.arange(-180, 180, 2.5)
        self.els = np.arange(-25, 45.1, 2.5)
        self.grid = np.zeros((len(self.azs), len(self.els), 2, NH))
        for i, az in enumerate(self.azs):
            for j, el in enumerate(self.els):
                L1, R1 = _blend3(cond, U, az, el)
                L2, R2 = _blend3(cond, U, -az, el)
                self.grid[i, j] = (0.5 * (L1 + R2), 0.5 * (R1 + L2))

    def hrir(self, az, el):
        az = ((az + 180) % 360) - 180
        el = float(np.clip(el, self.els[0], self.els[-1]))
        fa, fe = (az - self.azs[0]) / 2.5, (el - self.els[0]) / 2.5
        i0 = int(np.floor(fa)) % len(self.azs)
        i1 = (i0 + 1) % len(self.azs)
        j0 = min(int(np.floor(fe)), len(self.els) - 2)
        j1 = j0 + 1
        wa, we = fa - np.floor(fa), fe - j0
        return ((1 - wa) * (1 - we) * self.grid[i0, j0]
                + wa * (1 - we) * self.grid[i1, j0]
                + (1 - wa) * we * self.grid[i0, j1]
                + wa * we * self.grid[i1, j1])

    def render_static(self, mono, az, el):
        """Exact convolution at one seat (Run 2's static road)."""
        h = self.hrir(az, el)
        return np.stack([sig.fftconvolve(mono, h[0])[:len(mono)],
                         sig.fftconvolve(mono, h[1])[:len(mono)]],
                        axis=1)


def room_ir(seed):
    """Run 2's decorrelated-impulse room kernel."""
    r = np.random.default_rng(seed)
    n = int(0.38 * SRH)
    t = np.arange(n) / SRH
    nz = r.standard_normal(n)
    sos = sig.butter(2, [420, 8800], btype="bandpass", fs=SRH,
                     output="sos")
    return sig.sosfilt(sos, nz) * np.exp(-t / 0.11)


def to_hr(x):
    return resample_poly(x, 147, 160, axis=0)


def from_hr(x):
    return resample_poly(x, 160, 147, axis=0)


# Spatial seats (azimuth deg, + = listener's left; elevation deg).
# Modest orchestra spread, choir wider and behind, harp/violin
# gentle — the task's seat law, struck static in Run 2's manner.
SEATS = {"piano": (-15, 0), "harp": (30, 5), "violin": (-40, 10),
         "orch_lo": (-20, 0), "orch_hi": (20, 5),
         "choir_a": (-140, 10), "choir_b": (140, 10)}
ROOM_WET = 0.32  # Run 2's struck wet level
HOOK_BARS = list(range(21, 29)) + list(range(45, 53)) \
    + list(range(69, 77))
DOWAP_DUCK_DB = -6.0  # choir/DOWAP under the verses' hooks


# =====================================================================
# IV. THE VOCALS — Strike 1's rendered lines, REUSED (never
#    re-rendered), re-seated: leads forward and dry, dual-mono
#    centre, no HRTF; whispers low and centred. Placements and
#    source mapping are mix_versions.py's own (its `build`
#    allocations for both versions), with the pans struck to
#    centre and the last verse placed phrase-by-phrase as there.
# =====================================================================
def build_vocals(seen, line_root, voice_of):
    vox = np.zeros(N)
    placements = []
    for bar in lyrics.BARS:
        no = bar[0]
        if 77 <= no <= 88:
            continue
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
        vox[i0:i1] += x[:i1 - i0]
        placements.append({"bar": no, "source_bar": src,
                           "voice": voice})
    for bar_no, _cyc, phrases in lyrics.LV_BARS:
        for idx, (voice, _segs) in enumerate(phrases):
            wav = (HERE / "lines_lv"
                   / f"bar{bar_no:02d}{'AB'[idx]}" / "line.wav")
            if not wav.exists():
                raise SystemExit(f"missing LV render {wav}")
            x = load_mono(wav)
            x = x * 10 ** ((-20.0 - rms_db(x)) / 20)
            i0 = int(round(((bar_no - 1) * lyrics.BAR_S
                             + idx * lyrics.BAR_S / 2) * SR))
            i1 = min(N, i0 + len(x))
            vox[i0:i1] += x[:i1 - i0]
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
        vox[i0:i1] += x[:i1 - i0]
        placements.append({"bar": bar_no, "source_bar": name,
                           "voice": "ARCHER-ADLIB"})
    return vox, placements


# =====================================================================
# V. DICTION MEASUREMENT — per-verse speech-band (300 Hz-3.4 kHz)
#    vocal-to-bed ratio on the stereo premaster, and the same on
#    the mono fold-down (the phone-speaker proxy). The vocal gain
#    is solved so the pooled verse ratio meets the Kagami
#    delivered law, 1.05 premaster.
# =====================================================================
VERSE_SPANS = [(5, 20), (29, 44), (53, 68), (77, 88)]


def band(x, sr=SR):
    sos = sig.butter(4, [300, 3400], btype="bandpass", fs=sr,
                     output="sos")
    return sig.sosfilt(sos, x, axis=0)


def verse_ratios(vocal_st, bed_st):
    vb, bb_ = band(vocal_st), band(bed_st)
    vm = band(vocal_st.mean(axis=1, keepdims=True))
    bm = band(bed_st.mean(axis=1, keepdims=True))
    out = {}
    num = den = mnum = mden = 0.0
    for a, b in VERSE_SPANS:
        i0, i1 = int((a - 1) * BAR * SR), int(b * BAR * SR)
        r = rms(vb[i0:i1]) / max(rms(bb_[i0:i1]), 1e-12)
        rm = rms(vm[i0:i1]) / max(rms(bm[i0:i1]), 1e-12)
        out[f"bars{a}-{b}"] = {"stereo": round(float(r), 3),
                               "mono_fold": round(float(rm), 3)}
        num += float(np.sum(vb[i0:i1] ** 2))
        den += float(np.sum(bb_[i0:i1] ** 2))
        mnum += float(np.sum(vm[i0:i1] ** 2))
        mden += float(np.sum(bm[i0:i1] ** 2))
    out["pooled"] = {"stereo": round(math.sqrt(num / den), 4),
                     "mono_fold": round(math.sqrt(mnum / mden), 4)}
    return out


# =====================================================================
# VI. SHIP — master (pipeline.master_signal road), encode at
#    exactly 320,000 bps with full scalar stereo forced, ID3v2.4
#    + USLT byte-identical to the lyric sheet, sheet embed by the
#    QVBR seat (sheetembed.py), read-back verified.
# =====================================================================
def frame_census(path):
    """measures.py's census, reused: MP3 frame channel modes
    counted from the frame headers themselves."""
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


def ship(mix, placements, ship_name, artist, note, diction):
    # Premaster conditioning, Kagami's seat: the house soft
    # limiter at the same float ceiling (-1.35 dBTP) so the
    # sampled bed's crest cannot force the ceiling to override
    # the loudness law inside master_signal.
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
                  text=f"{note} STRIKE 2 — Kagami-road sampled "
                       "bed (Salamander + SSO via tsf_render), "
                       "VBR Spatial Stereo (QVBR + MOMENTVVM "
                       "Run 2 CIPIC seat), leads dry centre. "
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
    # --- read-back verification
    audio = MP3(str(shipped))
    id3 = ID3(str(shipped))
    uslt = id3.getall("USLT")
    ext = sheetembed.extract_sheet(str(shipped))
    audio_hash_pre = sheetembed._mp3_audio_sha256(plain) \
        if hasattr(sheetembed, "_mp3_audio_sha256") else None
    report.update({
        "ship": ship_name,
        "mp3_bitrate": audio.info.bitrate,
        "mp3_seconds": round(audio.info.length, 3),
        "id3_frames": sorted({f.FrameID for f in id3.values()}),
        "uslt_byte_identical": bool(uslt) and uslt[0].text == lyr,
        "frame_census": frame_census(shipped),
        "sheet_extract": {
            "refusal": ext["refusal"],
            "abc_intact": ext.get("abc_intact"),
            "plate_intact": ext.get("plate_intact"),
            "audio_untouched": ext.get("audio_untouched")},
        "diction": diction,
        "placements": len(placements),
        "sha256": sha256(shipped),
        "master_wav": master_wav.name,
        "master_wav_sha256": sha256(master_wav)})
    (HERE / f"{stem}-strike2_report.json").write_text(
        json.dumps({"master": report, "placements": placements},
                   indent=1))
    print(ship_name, json.dumps(report), flush=True)
    return report


def main():
    rec = {"programs_verified_from_bank_phdr": PROG,
           "velocities": VEL, "seats": SEATS,
           "room_wet": ROOM_WET, "dowap_duck_db": DOWAP_DUCK_DB}
    ev, modeled, house = build_events()
    rec["events"] = {k: len(v) for k, v in ev.items()}
    (WORK / "events.json").write_text(json.dumps(rec["events"],
                                                 indent=1))

    # --- violin split law (Kagami): short -> Solo 12; long
    # tones (>= 13 eighths) -> 1st Violins Sustain 2. This
    # score's violin notes are 0.92 beat = 1.84 eighths each,
    # so the long seat receives no events — printed, not filled.
    vln_solo = [n for n in ev["violin"]
                if n[1] / BEAT * 2 < LONG_TONE_EIGHTHS]
    vln_long = [n for n in ev["violin"]
                if n[1] / BEAT * 2 >= LONG_TONE_EIGHTHS]
    rec["violin_split"] = {"solo_short": len(vln_solo),
                           "sustain_long": len(vln_long)}

    # --- MIDI per sampled seat
    def notes(seat, vel_key):
        return [(s, d, m, VEL[vel_key]) for s, d, m in ev[seat]]

    write_smf(WORK / "piano.mid",
              [(0, PROG["piano"], notes("piano", "piano"))])
    write_smf(WORK / "harp.mid",
              [(0, PROG["harp"], notes("harp", "harp"))])
    write_smf(WORK / "violin_solo.mid",
              [(0, PROG["vln_solo"],
                [(s, d, m, VEL["violin"]) for s, d, m in vln_solo])])
    write_smf(WORK / "orch.mid",
              [(0, PROG["orch_lo"], notes("orch_lo", "orch")),
               (1, PROG["orch_hi"], notes("orch_hi", "orch"))])
    write_smf(WORK / "choir.mid",
              [(0, PROG["choir"], notes("choir", "choir"))])

    # --- render the sampled seats (chunked road, see
    # render_chunked's coordinate note)
    sampled = {}
    sampled["piano"] = render_chunked(
        SALAMANDER, PROG["piano"], notes("piano", "piano"), "piano")
    sampled["harp"] = render_chunked(
        SSO, PROG["harp"], notes("harp", "harp"), "harp")
    sampled["violin"] = render_chunked(
        SSO, PROG["vln_solo"],
        [(s, d, m, VEL["violin"]) for s, d, m in vln_solo], "violin")
    sampled["orch_lo"] = render_chunked(
        SSO, PROG["orch_lo"], notes("orch_lo", "orch"), "orch_lo")
    sampled["orch_hi"] = render_chunked(
        SSO, PROG["orch_hi"], notes("orch_hi", "orch"), "orch_hi")
    sampled["choir"] = render_chunked(
        SSO, PROG["choir"], notes("choir", "choir"), "choir")

    # --- balance law (Kagami): each sampled voice gained so its
    # full-track RMS matches the modeled voice's RMS at the
    # package's written gains. The orchestra's modeled reference
    # is the two saw-pad seats summed, as build_bed.py sums them.
    gains = {}
    refs = {"piano": modeled["piano"], "harp": modeled["harp"],
            "violin": modeled["violin"],
            "orch_lo": modeled["orch_lo"],
            "orch_hi": modeled["orch_hi"],
            "choir": modeled["choir"]}
    for seat in refs:
        g = rms(refs[seat]) / max(rms(sampled[seat]), 1e-12)
        gains[seat] = {"modeled_rms": round(rms(refs[seat]), 6),
                       "sampled_rms": round(rms(sampled[seat]), 6),
                       "gain": round(float(g), 4),
                       "gain_db": round(float(20 * np.log10(g)), 2)}
        sampled[seat] = sampled[seat] * g
    rec["balance_gains"] = gains

    # --- DOWAP duck: the sampled choir is pulled back a further
    # -6 dB under the hook bars only (diction law; the chant
    # bars keep the matched gain). Printed, not smoothed.
    duck = 10 ** (DOWAP_DUCK_DB / 20)
    for b in HOOK_BARS:
        i0, i1 = int((b - 1) * BAR * SR), int(b * BAR * SR)
        sampled["choir"][i0:i1] *= duck

    # --- spatialise BED + CHOIR (MOMENTVVM manner, Run 2 grid)
    grid = SpatialGrid(SOFA_CIPIC)
    rec["hrtf_norm_cap_db"] = grid.norm_cap_db
    bed_sp = np.zeros((N, 2))
    for seat in ("piano", "harp", "violin", "orch_lo", "orch_hi"):
        mono48 = sampled[seat].mean(axis=1)
        bed_sp += from_hr(grid.render_static(to_hr(mono48),
                                             *SEATS[seat]))[:N]
    choir_sp = np.zeros((N, 2))
    mono48 = sampled["choir"].mean(axis=1)
    for seat in ("choir_a", "choir_b"):
        choir_sp += 0.5 * from_hr(
            grid.render_static(to_hr(mono48), *SEATS[seat]))[:N]
    # the room: decorrelated-impulse send from the spatialised
    # bed+choir, high-passed at 300 Hz — lows stay dry/centred.
    send48 = bed_sp + choir_sp
    sos_hp = sig.butter(2, 300, btype="highpass", fs=SRH,
                        output="sos")
    send_hr = sig.sosfilt(sos_hp, to_hr(send48), axis=0)
    room = np.stack(
        [sig.fftconvolve(send_hr[:, 0], room_ir(41))[:len(send_hr)],
         sig.fftconvolve(send_hr[:, 1], room_ir(97))[:len(send_hr)]],
        axis=1)
    spatial = send48 + from_hr(room * ROOM_WET)[:N]
    # the house foundation (kick/808/bass/kit) rides dry, centre:
    bed_full = spatial + house
    # Bed staging: Strike 1's written staging — the bed to
    # -21.5 dBFS RMS (mix_versions.py's seat) before the vocal
    # solve, so the premaster carries honest crest into the
    # mastering seat instead of a brick.
    bed_full = bed_full * 10 ** ((-21.5 - rms_db(bed_full)) / 20)
    sf.write(str(WORK / "bed-strike2-premaster.wav"),
             bed_full.astype(np.float32), SR, subtype="FLOAT")
    rec["bed_premaster_rms_db"] = round(rms_db(bed_full), 2)

    # --- the two versions: Strike 1's vocal renders, re-seated
    _t, seen1 = unique_bars()
    _t2, seen2 = unique_bars2()
    versions = [
        (seen1, "lines", lambda b: b[2],
         "detroit-pirate-v1-qasparr-lead-strike2.mp3",
         "Qasparr feat. Qveen Bee & Sage Archer",
         "VERSION 1 (STRIKE 2) — Qasparr lead."),
        (seen2, "lines2", lyrics.v2_voice,
         "detroit-pirate-v2-qveenbee-lead-strike2.mp3",
         "Qveen Bee feat. Sage Archer & Qasparr",
         "VERSION 2 (STRIKE 2) — leads swapped to opposite.")]
    for seen, root, voice_of, name, artist, note in versions:
        vox, placements = build_vocals(seen, root, voice_of)
        vox_st = np.stack([vox, vox], axis=1)  # dual-mono centre
        # solve the vocal gain for the Kagami law: pooled verse
        # speech-band ratio 1.05 premaster (linear in the gain).
        pre = verse_ratios(vox_st, bed_full)
        g = 1.05 / max(pre["pooled"]["stereo"], 1e-12)
        vox_st = vox_st * g
        diction = verse_ratios(vox_st, bed_full)
        diction["vocal_gain_db"] = round(float(20 * np.log10(g)), 2)
        diction["pre_gain_pooled"] = pre["pooled"]
        mix = bed_full + vox_st
        ship(mix, placements, name, artist, note, diction)
    (HERE / "strike2-build-record.json").write_text(
        json.dumps(rec, indent=1))
    print(json.dumps(rec, indent=1), flush=True)


if __name__ == "__main__":
    main()

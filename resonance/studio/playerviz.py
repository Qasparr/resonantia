# 93
# ---------------------------------------------------------------------
# playerviz.py -- The Player Visualizer demo driver: the phone's
# Stage C law (the analysis tap + the mapping law + the prime-
# collapse figure) mirrored on the bench and driven by a house
# master, so the founder can SEE the visualizer before the phone
# install -- his eye is the gate.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe, ARR,
# All Rights Reserved, Without Prejudice.
# Written I day of December, Anno V:xii e.n. (2026 e.v.); Doctrine
# date of the sitting, computed from DE421: Sol in 9° 27'
# Sagittarius (249° 27' ecliptical), Luna in 14° 17' Virgo
# (164° 17' ecliptical), dies Martis, Moon 10 / Day 5 of 28,
# Anno V:xii e.n. -- under the Method of Science, Aim of Religion:
# Scientific Illuminism.
#
# THE COMMISSION: the founder ordered (I Dec 2026, 10:42 EST):
# "I want a visualizer for it to use during media player use" --
# the prime-collapse figure as the Resonantia Player's live
# visualizer (Stage C of the Phone Road), and (10:43 EST): "Also
# the full cycle to be the splash screen that animates boot."
# The phone build stands in android/playerapp (viztap.hpp,
# VisualizerLaw.java, PrimeRoseFigure.java, SplashCycle.java).
# THIS module is its bench mirror and demo driver -- it invents
# nothing: the weighing is viztap's (4096 Hann, hop 2048,
# strongest bin per fold, coherent gain divided out, dBFS), the
# law is VisualizerLaw's (ported line for line below), the
# figure is primecollapse's (imported, never forked), the
# encode is pyramidasphere's ladder under mp4profile's law.
# Where the mirror and the phone could part, the battery
# (tests/test_studio_playerviz.py) holds them to the same
# planted tones the C++ battery planted.
#
# THE LAW (the phone's, stated in VisualizerLaw.java and kept
# here in one breath): each fold normalised on the theme
# table's dB law (floor -80, ceiling 0); the program energy is
# the folds' mean under the one dBFS reference; the collapse
# target is the program energy, the bloom target the HIGH
# fold, the stream light the MID fold, the flow drive the LOW
# fold; smoothing by the table's attack (1.0), peak hold (18
# weighings) and release (0.82 retention), with the snap that
# makes the endpoints seats, not asymptotes; the flow phase
# integrates per display frame. Silence -> the field at the
# floor (s = 0 exactly); full-band drive -> the rose bloomed
# (s = 1, b = 1).
#
# THE STREAMS (the Grok register, translated as on the phone):
# the founder's Grok rendering shows the field as flowing
# streams; here as there, each point draws a trail of ghost
# seats behind it along its morph path, turned about the
# sphere's centre by phase * 0.15 * path distance -- zero at
# the floor, so the floor state is the sworn field entire.
# Bloom is light, never geometry.
#
# THE AUDIO: the master's own stream rides the video under
# pyramidasphere.encode's ladder (copy first; AAC at the sworn
# 320,000 bps the one fallback) -- the demo SOUNDS like the
# master because it IS the master, untouched.
#
# THE UNSTAMPED SEAM: as with every visualizer render, this
# demo stands UNSTAMPED in the Render-as-Proof ledger -- no
# kind covers a picture, and none is forced.
#
# INPUTS / PROCESSES / OUTPUTS / TOLERANCES (the four elements):
#   Inputs:    a house master (any ffmpeg-readable file); the
#              Familia's faces through primecollapse's painter.
#   Processes: decode (mono, native rate) -> weigh (the tap's
#              law) -> drive (the mapping law) -> draw (PIL,
#              the studio's tile and figure) -> encode (the
#              ladder, the master's stream carried).
#   Outputs:   one MP4 of the master's duration at 30 fps, a
#              JSON run summary on stdout, and three stills
#              (the opening state, the fullest bloom, the
#              nearest half-collapse) when a stills dir is named.
#   Tolerances: weighing times exact by construction (weighing
#              k completes at sample 4096 + k*2048, as on the
#              phone); the law's endpoints exact (the battery);
#              the output's duration measured, not nominal.
# ---------------------------------------------------------------------

import argparse
import json
import math
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from . import primecollapse as pc
from . import pyramidasphere as pyr

# The tap's constants (viztap.hpp): the phone's own seats.
FFT_SIZE = 4096
HOP = 2048
FLOOR_DB = -120.0
FOLD_EDGES = (30.0, 240.0, 1920.0, 15360.0)

# The mapping law's constants: the shipped MAGVS visualizer
# table's values (the table governs on the phone; the mirror
# reads the same numbers, printed).
LAW_FLOOR_DB = -80.0
LAW_CEILING_DB = 0.0
LAW_ATTACK = 1.0
LAW_RELEASE = 0.82
LAW_PEAK_HOLD = 18
LAW_SNAP = 1e-3

TRAIL = 4
TRAIL_LAG = 0.035


# ---------------------------------------------------------------------
# The weighing -- viztap's law, mirrored. Pure (numpy).
# ---------------------------------------------------------------------

def weigh(samples, sr):
    """The tap's weighings of a mono signal: [(low, mid, high)]
    in dBFS, one per hop, weighing k completing at sample
    FFT_SIZE + k*HOP. Pure.

    MECHANISM: the history is the last FFT_SIZE samples; the
    window is Hann (np.hanning, the symmetric Hann the phone's
    header strikes); the amplitude scale 4/N divides out the
    coherent gain, so a bin-centred tone reads its own
    amplitude; each fold is weighed by its STRONGEST BIN (the
    scope SSVI law); silence weighs exactly FLOOR_DB.
    """
    samples = np.asarray(samples, dtype=np.float64)
    window = np.hanning(FFT_SIZE)
    freqs = np.fft.rfftfreq(FFT_SIZE, d=1.0 / sr)
    fold_bins = []
    for f in range(3):
        fold_bins.append(np.where(
            (freqs >= FOLD_EDGES[f]) & (freqs < FOLD_EDGES[f + 1]))[0])
    out = []
    end = FFT_SIZE
    while end <= len(samples):
        chunk = samples[end - FFT_SIZE:end] * window
        mags = np.abs(np.fft.rfft(chunk)) * (4.0 / FFT_SIZE)
        row = []
        for f in range(3):
            best = float(mags[fold_bins[f]].max()) \
                if len(fold_bins[f]) else 0.0
            db = 20.0 * math.log10(best) if best > 0.0 else FLOOR_DB
            row.append(max(db, FLOOR_DB))
        out.append(tuple(row))
        end += HOP
    return out


# ---------------------------------------------------------------------
# The mapping law -- VisualizerLaw.java, ported line for line.
# Pure.
# ---------------------------------------------------------------------

class PlayerLaw:
    """The phone's mapping law, mirrored (see the header)."""

    def __init__(self, born_at_rose=False):
        born = 1.0 if born_at_rose else 0.0
        self.collapse = born
        self.bloom = born
        self.light = born
        self.flow_drive = 0.0
        self.phase = 0.0
        self._holds = {name: [born, 0]
                       for name in ("collapse", "bloom", "light", "flow")}

    @staticmethod
    def normalise(db):
        e = (db - LAW_FLOOR_DB) / (LAW_CEILING_DB - LAW_FLOOR_DB)
        return min(1.0, max(0.0, e))

    def _step(self, name, state, target):
        hold = self._holds[name]
        if target >= state:
            state += LAW_ATTACK * (target - state)
            hold[0] = state
            hold[1] = 0
        elif hold[1] < LAW_PEAK_HOLD:
            hold[1] += 1
            hold[0] = state
        else:
            state = target + (state - target) * LAW_RELEASE
            if state - target < LAW_SNAP:
                state = target
            hold[0] = state
        return min(1.0, max(0.0, state))

    def on_bands(self, low_db, mid_db, high_db):
        e_low = self.normalise(low_db)
        e_mid = self.normalise(mid_db)
        e_high = self.normalise(high_db)
        energy = (e_low + e_mid + e_high) / 3.0
        self.collapse = self._step("collapse", self.collapse, energy)
        self.bloom = self._step("bloom", self.bloom, e_high)
        self.light = self._step("light", self.light, e_mid)
        self.flow_drive = self._step("flow", self.flow_drive, e_low)

    def on_display_frame(self):
        self.phase += (0.25 + 3.0 * self.flow_drive) * (math.pi / 32.0)


# ---------------------------------------------------------------------
# The driving: weighings applied on their own clock, the law
# stepped per video frame. Pure.
# ---------------------------------------------------------------------

def drive(samples, sr, fps=30):
    """Per-frame law states for a whole signal. Pure.

    MECHANISM: weighing k completes at sample FFT_SIZE +
    k*HOP; a video frame at time i/fps first applies every
    weighing whose completion time has come, then steps the
    display frame (the phase), then records the state. The
    frame count is the signal's duration at fps, rounded.
    Returns a list of dicts {s, bloom, light, phase, bands}.
    """
    weighings = weigh(samples, sr)
    n_frames = int(round(len(samples) / sr * fps))
    law = PlayerLaw()
    states = []
    applied = 0
    bands = (FLOOR_DB, FLOOR_DB, FLOOR_DB)
    for i in range(n_frames):
        frame_end_sample = (i + 1) / fps * sr
        while applied < len(weighings) and \
                FFT_SIZE + applied * HOP <= frame_end_sample:
            bands = weighings[applied]
            law.on_bands(*bands)
            applied += 1
        law.on_display_frame()
        states.append({"s": law.collapse, "bloom": law.bloom,
                       "light": law.light, "phase": law.phase,
                       "bands": bands})
    return states


# ---------------------------------------------------------------------
# The drawing -- primecollapse's scene, driven by the law.
# Rim (PIL), on the studio painter's tile.
# ---------------------------------------------------------------------

def _lerp(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def draw_driven(width, height, painter, figures, state):
    """One frame of the driven figure.

    MECHANISM: primecollapse.draw_frame's order and seats --
    the frame's members, the lattice sphere pasted UNCHANGED,
    the heart's stars, the interior action, the 31 nodes last
    -- with the scripted t replaced by the law's state: the
    morph at the collapse state, trails behind each point
    along its path (turned by the flow phase times path
    distance), the streams' brightness by the MID light, the
    rose line and the heart star's flare by the HIGH bloom.
    """
    faces = painter.faces
    img = Image.new("RGB", (width, height), pc.COLOUR_FIELD)
    d = ImageDraw.Draw(img)
    margin = 72
    rows = pyr.pyramid_rows(width, height)
    cx, heart_cy, r = pc.sphere_seat(width, height)
    t = state["s"]
    s = pc.smoothstep(t)
    bloom = state["bloom"]
    light = state["light"]
    phase = state["phase"]

    pc._text(d, (margin, 30), "LEX STELLARRVM PYRAMIDASPERE",
             faces.font("abc", 26), pc.COLOUR_GOLD)
    pc._text(d, (width - margin, 36), "PLAYER VISUALIZER -- STAGE C",
             faces.font("sans", 15), pc.COLOUR_FAINT, "ra")
    pc._text(d, (margin, 64),
             "The sphere during playback -- the folds steer the figure",
             faces.font("sans", 13), pc.COLOUR_FAINT)

    d.line([(cx, rows[0][0][1]), (width * 0.1906, height * 0.8556)],
           fill=pyr.COLOUR_FRAME, width=2)
    d.line([(cx, rows[0][0][1]), (width * 0.8094, height * 0.8556)],
           fill=pyr.COLOUR_FRAME, width=2)
    d.line([(width * 0.1906, height * 0.8556),
            (width * 0.8094, height * 0.8556)],
           fill=pyr.COLOUR_FRAME, width=2)
    for a, b in pyr.node_edges(rows):
        d.line([a, b], fill=pyr.COLOUR_FRAME, width=1)

    ri = int(round(r))
    img.paste(painter._tile, (int(cx) - ri, int(heart_cy) - ri),
              painter._mask)

    star_r = pc.rose_radius(width, height) * 1.30
    pts8 = pyr.star_points(cx, heart_cy, star_r, star_r * 0.62,
                           points=8)
    d.polygon(pts8, outline=pyr.COLOUR_LATTICE, width=1)
    gold = _lerp(pc.COLOUR_DIM, pc.COLOUR_GOLD, 0.30 + 0.70 * bloom)
    pts5 = pyr.star_points(cx, heart_cy, star_r * 0.90,
                           star_r * 0.90 * 0.45, points=5)
    d.polygon(pts5, outline=gold, width=2)

    field, rose = figures
    dot = _lerp(pc.COLOUR_LATTICE_DOT, pc.COLOUR_GREEN, s)
    bright = 90 + 165 * light
    dot = tuple(int(round(ch * bright / 255.0)) for ch in dot)
    for k in range(TRAIL, 0, -1):
        lag_t = max(0.0, t - k * TRAIL_LAG)
        pts = pc.morph_screen(lag_t, width, height, figures)
        drift = phase * 0.15 * (t - lag_t)
        cos_d, sin_d = math.cos(drift), math.sin(drift)
        alpha = (1.0 - k / (TRAIL + 1.0)) * 0.55
        ghost = tuple(int(round(ch * alpha)) for ch in dot)
        for x, y in pts:
            dx, dy = x - cx, y - heart_cy
            gx = cx + dx * cos_d - dy * sin_d
            gy = heart_cy + dx * sin_d + dy * cos_d
            d.ellipse([gx - 1.3, gy - 1.3, gx + 1.3, gy + 1.3],
                      fill=ghost)
    pts = pc.morph_screen(t, width, height, figures)
    if s > 0.5:
        line_colour = _lerp(pc.COLOUR_FIELD, pc.COLOUR_GOLD,
                            (s - 0.5) / 0.5)
        d.line(pts + [pts[0]], fill=line_colour, width=1)
    for x, y in pts:
        d.ellipse([x - 1.8, y - 1.8, x + 1.8, y + 1.8], fill=dot)
    if s > 0.85:
        for idx in painter.conjunctions:
            x, y = pts[idx]
            d.ellipse([x - 3.4, y - 3.4, x + 3.4, y + 3.4],
                      fill=pc.COLOUR_GOLD)

    for numeral, x, y in pc.node_numerals(width, height):
        rr = 3.0 if numeral < 31 else 4.5
        d.ellipse([x - rr, y - rr, x + rr, y + rr],
                  fill=pc.COLOUR_GOLD if numeral == 31 else pc.COLOUR_DIM)
        pc._text(d, (x + 8, y - 7), str(numeral),
                 faces.font("sans", 12),
                 pc.COLOUR_GOLD if numeral == 31 else pc.COLOUR_FAINT)

    low, mid, high = state["bands"]
    pc._text(d, (margin, height - 26),
             f"LOW {low:0.1f} · MID {mid:0.1f} · HIGH {high:0.1f} dBFS",
             faces.font("sans", 14), pc.COLOUR_FAINT)
    pc._text(d, (width // 2, height - 26),
             f"collapse = {t:0.3f} — bloom {bloom:0.2f}",
             faces.font("sans", 13), pc.COLOUR_FAINT, "ma")
    pc._text(d, (width - margin, height - 26), "RESONANTIA VISUALIZER",
             faces.font("sans", 14), pc.COLOUR_FAINT, "ra")
    return img


# ---------------------------------------------------------------------
# The render. Rim.
# ---------------------------------------------------------------------

def decode_mono(path):
    """Decode a file to mono float samples at its native rate.

    MECHANISM: ffprobe reads the rate; ffmpeg decodes mono
    f32le at that rate, untrammelled -- the weighing hears the
    master as the phone's decoder would hand it to the chain.
    """
    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "a:0",
         "-show_entries", "stream=sample_rate",
         "-of", "csv=p=0", str(path)],
        capture_output=True, text=True, check=True)
    sr = int(probe.stdout.strip())
    proc = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le",
         "-ac", "1", "-ar", str(sr), "-"],
        capture_output=True, check=True)
    return np.frombuffer(proc.stdout, dtype=np.float32).copy(), sr


def render(audio_path, out_path, width=1280, height=720, fps=30,
           stills_dir=None):
    """The whole road: decode -> weigh -> drive -> draw ->
    encode under pyramidasphere's ladder, the master's own
    stream carried. The summary is the run's manifest."""
    started = time.time()
    samples, sr = decode_mono(audio_path)
    states = drive(samples, sr, fps)
    painter = pc.ScenePainter(width, height)
    figures = painter.figures

    def frame_stream():
        for state in states:
            yield draw_driven(width, height, painter, figures, state)

    mode = pyr.encode(frame_stream(), audio_path, out_path, fps,
                      width, height)

    stills = {}
    if stills_dir is not None:
        stills_dir = Path(stills_dir)
        stills_dir.mkdir(parents=True, exist_ok=True)
        s_vals = [st["s"] for st in states]
        picks = {
            "still-opening": 0,
            "still-bloom": int(np.argmax(s_vals)),
            "still-mid": int(np.argmin(
                [abs(v - 0.5) for v in s_vals])),
        }
        for name, idx in picks.items():
            img = draw_driven(width, height, painter, figures,
                              states[idx])
            path = stills_dir / f"{name}.png"
            img.save(path)
            stills[name] = {"frame": idx, "s": states[idx]["s"],
                            "path": str(path)}

    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries",
         "format=duration", "-of", "csv=p=0", str(out_path)],
        capture_output=True, text=True, check=True)
    return {
        "scene": "player-visualizer-demo",
        "source": str(audio_path),
        "source_rate": sr,
        "frames": len(states),
        "fps": fps,
        "size": [width, height],
        "duration_measured_s": round(float(probe.stdout.strip()), 3),
        "s_range": [round(min(st["s"] for st in states), 4),
                    round(max(st["s"] for st in states), 4)],
        "audio_mode": mode,
        "audio": "the master's own stream under pyramidasphere's "
                 "ladder (copy first; AAC 320,000 bps the fallback)",
        "law": "viztap weighing (4096 Hann, hop 2048, strongest "
               "bin) -> VisualizerLaw (program mean -> collapse; "
               "HIGH -> bloom; MID -> light; LOW -> flow)",
        "stills": stills,
        "proof": "UNSTAMPED -- no ledger kind covers a visualizer "
                 "render; the ledger is untouched",
        "wall_time_s": round(time.time() - started, 2),
    }


def main(argv=None):
    """The CLI door: `python3 -m resonance.studio.playerviz`."""
    p = argparse.ArgumentParser(
        prog="playerviz",
        description="Render the Stage C player visualizer demo: "
                    "a house master driving the prime-collapse "
                    "sphere under the phone's own law.")
    p.add_argument("audio", help="the house master to drive it")
    p.add_argument("output", help="destination MP4")
    p.add_argument("--width", type=int, default=1280)
    p.add_argument("--height", type=int, default=720)
    p.add_argument("--fps", type=int, default=30)
    p.add_argument("--stills", default=None,
                   help="directory for the three still plates")
    args = p.parse_args(argv)
    summary = render(args.audio, args.output, width=args.width,
                     height=args.height, fps=args.fps,
                     stills_dir=args.stills)
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())

# 93 -- Live, Love, and let Love, Live.

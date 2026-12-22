#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  TRITONAL_ENCLAVE.PY — THE 611 STATION: TUNING, FRAME, AND BED
#
#  "Method of Science, Aim of Religion."
#  XXI day of December, Dies Lunae, Sol in Sagittario,
#  Anno V:xii e.n. (2026 e.v.) — 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  Scientific Illuminism: Enterprise • Educational •
#  Research & Development.
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#  Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
#  All Rights Reserved, Without Prejudice. Right of claim hereby
#  reserved and coined under the authority of the Living Man.
#
#  MECHANISM: tritone tuning from a root (432 / 432·√2 = 610.94 /
#  864), ordinal weighings, the 126-codon frame split over 9
#  doublets, the Plate 611 §VII audio bed rendered exactly as
#  specified and verified by FFT measurement, and the
#  Pavore-to-bounce parameter map. Court of record:
#  pontifex/research/meta-ai-arsenal-2026-12-21/COURT-A.md
#  §§IV, V.2, V.4. The plate's WAV was not in hand (audio seat
#  NOT-SEATED); this render + verify lifts that seat by
#  measurement — the desk's own render, measured, never the
#  plate's file impersonated.
#
#  DOCTRINE: Mars gate -> bellows -> Pallor gate; trembling made
#  direction. 432 Hz is Engine/Tritonal Master per pen seat 6B;
#  the 440 Hz default elsewhere stands untouched, and the
#  −31.77-cent relation prints at the crossing. "611" is a
#  rounded station name; exact measure 610.9403… governs.
#  The plate gives seats, not dB: every gain, pan weight, and
#  tremor depth below is DESK-CHOSEN and printed as such in
#  BED_DESK_CHOSEN, revisable by the founder's ear, the final
#  gate. No medical or therapeutic efficacy is claimed for any
#  frequency; SAY/SEE/FEEL offices remain the founder's pen.
#  This station bed is named apart from solfeggio_bed's reading
#  bed (separation bed ≠ station bed, COURT-A §VI).
#
#  FOUR-ELEMENT CONTENT TEST:
#    Inputs:     a root frequency, 126 codons, a tremor depth
#                in [0, 1], an output path for the bed WAV.
#    Processes:  tuning arithmetic, frame split, phase-continuous
#                envelope rendering, FFT/Goertzel verification.
#    Outputs:    tuning/weighing records, 9 channels, stereo
#                float32 (2, N) bed, 32-bit WAV, verify record.
#    Tolerances: bed 44.0 s at 48 kHz exact by sample count;
#                FFT peaks within ±1 Hz of 432/610.94/864 in
#                the 22–27 s window; tritone silent after 40 s
#                by Goertzel amplitude at 610.94 Hz.
# ═══════════════════════════════════════════════════════════════════

import math
import wave

import numpy as np

# ---------------------------------------------------------------------------
# I. TUNING AND WEIGHING — the original seats, preserved entire.
# MECHANISM: tritone = root·√2 (600 cents, self-inversion);
# weigh() is the English ordinal bank. FORTYFOUR 144 = 12² is the
# bounce tempo seat; PAVORE 77 meets AXONEME/HERTZ (correspondence).
# ---------------------------------------------------------------------------

ROOT_HZ = 432.0                 # Engine/Tritonal Master, pen seat 6B
DEFAULT_ELSEWHERE_HZ = 440.0    # standing house default, untouched
RELATION_432_VS_440_CENTS = round(
    1200.0 * math.log2(ROOT_HZ / DEFAULT_ELSEWHERE_HZ), 2)  # −31.77


def tuning(root=432.0):
    """Root, tritone (root*sqrt2), octave (root*2). Plate: 432/611/864."""
    return {"root": root, "tritone": root * math.sqrt(2),
            "octave": root * 2,
            "tritone_rounded": round(root * math.sqrt(2))}


def weigh(word):
    """English ordinal weighing (A=1..Z=26)."""
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())


def channel_split(codons):
    """126 codons over 9 doublets = 14 codons / 84 bit per channel. Exact or refuse."""
    if len(codons) != 126:
        raise ValueError(
            f"reasoning: 9x14=126 seat; proof: got {len(codons)}; "
            f"lift: supply 126 codons")
    return [codons[i * 14:(i + 1) * 14] for i in range(9)]


# ---------------------------------------------------------------------------
# II. THE PLATE 611 BED — render exactly, verify by measurement.
# MECHANISM (COURT-A §V.2): 44.0 s, 48 kHz, 32-bit stereo WAV.
#   0–8 s   root 432 centre + soft octave
#   8–16 s  tritone 610.94 left-weighted, 6 Hz Pavore tremor, shallow
#   16–32 s full bed, 144 BPM pulse on the octave
#   32–40 s tritone resolves out
#   40–44 s root fade (tritone silent)
# Tones are constant-frequency (phase is the exact integral, the
# solfeggio_bed cumulative-phase pattern at constant f) under
# smoothstep envelopes, so every join is phase- and slope-
# continuous: no clicks, no zipper. Pan: root centre, tritone
# left-weighted, octave right-weighted, per the plate.
# DOCTRINE: gains/pan/tremor depth are desk-chosen (plate gives
# seats, not dB) and printed in BED_DESK_CHOSEN for the ear.
# ---------------------------------------------------------------------------

BED_DURATION_S = 44.0
BED_SAMPLE_RATE = 48000
BED_BIT_DEPTH = 32
BED_TREMOR_HZ = 6.0
BED_PULSE_BPM = 144.0           # FORTYFOUR 144 = 12², beat 416.7 ms
BED_SECTIONS = (
    (0.0, 8.0, "root 432 centre + soft octave"),
    (8.0, 16.0, "tritone 610.94 left-weighted, 6 Hz tremor shallow"),
    (16.0, 32.0, "full bed, 144 BPM pulse on octave"),
    (32.0, 40.0, "tritone resolves out"),
    (40.0, 44.0, "root fade; tritone silent"),
)
BED_DESK_CHOSEN = {
    "gains_linear": {"root": 0.30, "tritone": 0.22, "octave": 0.15,
                     "octave_soft_0_8s": 0.08},
    "pan_weights_L_R": {"root": (1.0, 1.0),
                        "tritone": (1.0, 0.35),
                        "octave": (0.35, 1.0)},
    "tremor_depth_max": 0.25,
    "pulse_depth_max": 0.20,
    "envelope": "smoothstep between stated knots; 2 s entries, "
                "tritone out over 32–40 s, root fade 40–44 s",
    "status": "DESK-CHOSEN — plate gives seats, not dB; "
              "revisable by the founder's ear",
}
# Envelope knots (seconds, linear gain). Reasoning rides with each:
# root enters over 2 s (no click), holds the centre, fades 40–44.
_ROOT_KNOTS = ((0.0, 0.0), (2.0, 0.30), (40.0, 0.30), (44.0, 0.0))
# Octave soft under the root, full with the pulse, eases as the
# tritone resolves, fades with the root.
_OCTAVE_KNOTS = ((0.0, 0.0), (2.0, 0.08), (8.0, 0.08), (16.0, 0.15),
                 (32.0, 0.15), (40.0, 0.06), (44.0, 0.0))
# Tritone silent until its 8 s seat, in over 8–10, full through
# the pulse section, resolves out 32–40, silent after 40 exactly.
_TRITONE_KNOTS = ((0.0, 0.0), (8.0, 0.0), (10.0, 0.22),
                  (32.0, 0.22), (40.0, 0.0), (44.0, 0.0))
# Tremor depth and pulse depth breathe in/out at their section
# edges so the modulation itself never steps.
_TREMOR_DEPTH_KNOTS = ((0.0, 0.0), (8.0, 0.0), (9.0, 0.25),
                       (15.0, 0.25), (16.0, 0.0), (44.0, 0.0))
_PULSE_DEPTH_KNOTS = ((0.0, 0.0), (16.0, 0.0), (17.0, 0.20),
                      (31.0, 0.20), (32.0, 0.0), (44.0, 0.0))


def _envelope(t, knots):
    """Smoothstep envelope through (time, gain) knots, vectorised."""
    times = np.array([k[0] for k in knots], dtype=np.float64)
    gains = np.array([k[1] for k in knots], dtype=np.float64)
    idx = np.clip(np.searchsorted(times, t, side="right") - 1,
                  0, len(knots) - 2)
    t0, t1 = times[idx], times[idx + 1]
    g0, g1 = gains[idx], gains[idx + 1]
    frac = np.clip((t - t0) / (t1 - t0), 0.0, 1.0)
    smooth = frac * frac * (3.0 - 2.0 * frac)   # zero slope at knots
    return g0 + (g1 - g0) * smooth


def tritonal_bed(sample_rate=BED_SAMPLE_RATE):
    """Render the Plate 611 bed: stereo float32 (2, 44·sr).

    Refusals name their field with reasoning/proof/lift, per
    house law. The seat of record is 48 kHz; another rate renders
    the same 44.0 s form and prints as off-seat in the record.
    """
    sr = int(sample_rate)
    if sr <= 0:
        raise ValueError(
            f"tritonal_bed.sample_rate: {sample_rate!r} must be "
            f"positive; lift: supply the render rate "
            f"(48000 of record)")
    n = int(round(BED_DURATION_S * sr))
    t = np.arange(n, dtype=np.float64) / sr
    tones = tuning(ROOT_HZ)
    root = _envelope(t, _ROOT_KNOTS) * np.sin(
        2.0 * np.pi * tones["root"] * t)
    tremor_depth = _envelope(t, _TREMOR_DEPTH_KNOTS)
    tremor = 1.0 - tremor_depth * (
        0.5 - 0.5 * np.cos(2.0 * np.pi * BED_TREMOR_HZ * (t - 8.0)))
    tritone = _envelope(t, _TRITONE_KNOTS) * tremor * np.sin(
        2.0 * np.pi * tones["tritone"] * t)
    pulse_depth = _envelope(t, _PULSE_DEPTH_KNOTS)
    pulse = 1.0 - pulse_depth * (
        0.5 - 0.5 * np.cos(
            2.0 * np.pi * (BED_PULSE_BPM / 60.0) * (t - 16.0)))
    octave = _envelope(t, _OCTAVE_KNOTS) * pulse * np.sin(
        2.0 * np.pi * tones["octave"] * t)
    pan = BED_DESK_CHOSEN["pan_weights_L_R"]
    left = (pan["root"][0] * root + pan["tritone"][0] * tritone
            + pan["octave"][0] * octave)
    right = (pan["root"][1] * root + pan["tritone"][1] * tritone
             + pan["octave"][1] * octave)
    bed = np.stack([left, right]).astype(np.float32)
    # Peak bound by construction: 0.30 + 0.22 + 0.15 = 0.67 < 1.
    assert float(np.max(np.abs(bed))) <= 0.67 + 1e-6
    return bed


def write_bed_wav(path, bed, sample_rate=BED_SAMPLE_RATE):
    """Strike the bed as a 32-bit PCM stereo WAV (plate §VII)."""
    arr = np.asarray(bed, dtype=np.float64)
    if arr.ndim != 2 or arr.shape[0] != 2:
        raise ValueError(
            f"write_bed_wav.bed: expected stereo (2, N), got "
            f"shape {arr.shape}; lift: pass tritonal_bed() output")
    pcm = (np.clip(arr, -1.0, 1.0) * (2 ** 31 - 1)).round() \
        .astype("<i4")
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(4)               # 32-bit, as specified
        wf.setframerate(int(sample_rate))
        wf.writeframes(pcm.T.tobytes())  # interleave L,R,L,R…
    return str(path)


def read_bed_wav(path):
    """Read a PCM WAV back: (float64 stereo (2, N), rate, bits)."""
    with wave.open(str(path), "rb") as wf:
        channels, width = wf.getnchannels(), wf.getsampwidth()
        rate, frames = wf.getframerate(), wf.getnframes()
        raw = wf.readframes(frames)
    dtype = {2: "<i2", 3: None, 4: "<i4"}[width]
    if dtype is None:
        raise ValueError(
            f"read_bed_wav: {width * 8}-bit PCM not seated here; "
            f"lift: supply the 32-bit bed render_bed() strikes")
    pcm = np.frombuffer(raw, dtype=dtype).reshape(frames, channels)
    return (pcm.astype(np.float64) / (2 ** (8 * width - 1) - 1)).T, \
        rate, width * 8


def render_bed(path, sample_rate=BED_SAMPLE_RATE):
    """Render, strike the 32-bit WAV at path, verify, return record."""
    bed = tritonal_bed(sample_rate=sample_rate)
    write_bed_wav(path, bed, sample_rate=sample_rate)
    record = verify_bed(path)
    record["path"] = str(path)
    record["desk_chosen"] = BED_DESK_CHOSEN
    record["tuning_6b"] = {
        "master_engine_tritonal_hz": ROOT_HZ,
        "default_elsewhere_hz": DEFAULT_ELSEWHERE_HZ,
        "relation_432_vs_440_cents": RELATION_432_VS_440_CENTS,
        "ruling": "6B: 432 Engine/Tritonal Master; 440 default "
                  "elsewhere untouched; −31.77c at the crossing"}
    return record


def _fft_peak(channel, sample_rate, target_hz, search_hz=3.0):
    """Hann FFT peak near target: (peak_hz, amplitude estimate)."""
    window = np.hanning(len(channel))
    spec = np.abs(np.fft.rfft(channel * window))
    freqs = np.fft.rfftfreq(len(channel), 1.0 / sample_rate)
    band = np.where(np.abs(freqs - target_hz) <= search_hz)[0]
    idx = band[int(np.argmax(spec[band]))]
    # Hann coherent gain: amplitude ≈ 2|X| / sum(window).
    return float(freqs[idx]), float(2.0 * spec[idx] / window.sum())


def _goertzel_amplitude(channel, sample_rate, freq_hz):
    """Single-frequency amplitude (rectangular Goertzel)."""
    t = np.arange(len(channel), dtype=np.float64) / sample_rate
    kernel = np.exp(-2j * np.pi * freq_hz * t)
    return float(2.0 * abs(np.dot(channel, kernel)) / len(channel))


def verify_bed(source, sample_rate=BED_SAMPLE_RATE):
    """Verify the bed by measurement, from a buffer or a WAV path.

    FFTs the 22–27 s window (full-bed section) and asserts peaks
    within ±1 Hz of 432 / 610.94 / 864 on their seated channels
    (root centre, tritone left, octave right), then measures the
    tritone's silence after 40 s by Goertzel amplitude against
    the still-fading root. Returns the record; "pass" is the
    conjunction, every coordinate printed either way.
    """
    bits = None
    if isinstance(source, (str,)) or hasattr(source, "__fspath__"):
        bed, sample_rate, bits = read_bed_wav(source)
    else:
        bed = np.asarray(source, dtype=np.float64)
    sr = int(sample_rate)
    tones = tuning(ROOT_HZ)
    duration = bed.shape[1] / sr
    a, b = int(22.0 * sr), int(27.0 * sr)
    seats = {"root_centre_left": (0, tones["root"]),
             "root_centre_right": (1, tones["root"]),
             "tritone_left": (0, tones["tritone"]),
             "octave_right": (1, tones["octave"])}
    peaks = {}
    for name, (channel, target) in seats.items():
        peak_hz, amplitude = _fft_peak(bed[channel, a:b], sr, target)
        peaks[name] = {"target_hz": target, "peak_hz": peak_hz,
                       "error_hz": peak_hz - target,
                       "amplitude": amplitude,
                       "within_1hz": abs(peak_hz - target) <= 1.0,
                       "seated": amplitude >= 0.02}
    tail = bed[:, int(40.5 * sr):]
    tritone_tail = max(_goertzel_amplitude(tail[ch], sr,
                                           tones["tritone"])
                       for ch in (0, 1))
    root_tail = max(_goertzel_amplitude(tail[ch], sr, tones["root"])
                    for ch in (0, 1))
    silence = {"window_s": [40.5, duration],
               "tritone_amplitude": tritone_tail,
               "root_amplitude": root_tail,
               "ratio": tritone_tail / root_tail if root_tail else 0.0,
               "silent": tritone_tail < 0.005
               and tritone_tail < 0.05 * root_tail}
    checks = {
        "duration_44s": abs(duration - BED_DURATION_S) < 1.0 / sr,
        "stereo": bed.shape[0] == 2,
        "sample_rate_48khz": sr == BED_SAMPLE_RATE,
        "bit_depth_32": bits in (None, BED_BIT_DEPTH),
        "peaks_within_1hz": all(p["within_1hz"] and p["seated"]
                                for p in peaks.values()),
        "tritone_silent_after_40s": silence["silent"],
        "peak_bounded": float(np.max(np.abs(bed))) <= 0.67 + 1e-3,
    }
    return {"seat": "Plate 611 Tritonal Bed",
            "duration_s": duration, "sample_rate": sr,
            "bit_depth": bits, "sections": BED_SECTIONS,
            "peaks_22_27s": peaks, "tritone_silence": silence,
            "checks": checks, "pass": all(checks.values())}


# ---------------------------------------------------------------------------
# III. PAVORE-TO-BOUNCE — tremor depth to subdivision (COURT-A §V.4).
# MECHANISM: depth quarters step the subdivision at 144 BPM:
#   [0, .25) quarter · [.25, .5) 8th · [.5, .75) 16th · [.75, 1] 32nd
# subdivision = 2^(2 + min(3, floor(4·depth))); period is the beat
# (60000/144 = 416.67 ms) times 4/subdivision. Monotone by
# construction; endpoints depth 0 -> quarter, depth 1 -> 32nd.
# DOCTRINE: desk-chosen until the founder seats his own map; the
# trembling-to-bounce correspondence itself is DESCRIBED tier.
# ---------------------------------------------------------------------------

def pavore_bounce(depth):
    """Map Pavore tremor depth [0, 1] to a bounce subdivision."""
    if isinstance(depth, bool) or not isinstance(depth, (int, float)) \
            or not 0.0 <= float(depth) <= 1.0:
        raise ValueError(
            f"pavore_bounce.depth: {depth!r} outside [0, 1]; "
            f"lift: supply a tremor depth in [0, 1]")
    step = min(3, int(4.0 * float(depth)))
    subdivision = 2 ** (2 + step)
    beat_ms = 60000.0 / BED_PULSE_BPM
    names = {4: "quarter", 8: "8th", 16: "16th", 32: "32nd"}
    return {"depth": float(depth), "subdivision": subdivision,
            "name": names[subdivision], "bpm": BED_PULSE_BPM,
            "beat_ms": beat_ms,
            "period_ms": beat_ms * 4.0 / subdivision,
            "formula": "subdivision = 2^(2 + min(3, floor(4*depth))) "
                       "at 144 BPM; period = beat * 4/subdivision",
            "status": "DESK-CHOSEN until the founder seats his map"}


# ---------------------------------------------------------------------------
# IV. DIAGNOSTICS AND REPORT.
# ---------------------------------------------------------------------------

def diagnostics():
    """The original nine checks entire, plus the bed/bounce seats."""
    t = tuning()
    depths = [i / 20.0 for i in range(21)]
    subdivisions = [pavore_bounce(d)["subdivision"] for d in depths]
    checks = {
        "tritone_611": t["tritone_rounded"] == 611,
        "octave_864": t["octave"] == 864,
        "fortyfour_144": weigh("FORTYFOUR") == 144,
        "pavore_77": weigh("PAVORE") == 77,
        "144_is_12sq": 12 * 12 == 144,
        "44_4x11": 4 * 11 == 44,
        "77_7x11": 7 * 11 == 77,
        "channels_9x84_756": 9 * 84 == 756,
        "split_14_each": all(
            len(c) == 14 for c in channel_split(list(range(126)))),
        "bed_spec_44s_48khz_32bit":
            BED_DURATION_S * BED_SAMPLE_RATE == 2112000
            and BED_BIT_DEPTH == 32
            and abs(60000.0 / BED_PULSE_BPM - 416.6667) < 1e-3,
        "pavore_bounce_monotone_endpoints":
            subdivisions == sorted(subdivisions)
            and pavore_bounce(0.0)["subdivision"] == 4
            and pavore_bounce(1.0)["subdivision"] == 32
            and pavore_bounce(0.5)["name"] == "16th",
        "relation_432_vs_440_cents":
            RELATION_432_VS_440_CENTS == -31.77,
    }
    return checks


def report():
    """The instrument's face: tuning, bed spec, bounce, checks."""
    return {"seat": "Tritonal Enclave / Plate 611 Station",
            "status": "BUILT (bed render + verify seated)",
            "tuning": tuning(),
            "bed": {"duration_s": BED_DURATION_S,
                    "sample_rate": BED_SAMPLE_RATE,
                    "bit_depth": BED_BIT_DEPTH,
                    "sections": BED_SECTIONS,
                    "desk_chosen": BED_DESK_CHOSEN},
            "pavore_bounce_endpoints": [pavore_bounce(0.0),
                                        pavore_bounce(1.0)],
            "diagnostics": diagnostics()}


if __name__ == "__main__":
    print(tuning())
    print(diagnostics())
    assert all(diagnostics().values())
    print("93 — Method of Science. Aim of Religion.")

# ── Colophon ───────────────────────────────────────────────────────────────
# Extended 2026-12-21 under the founder's implement order,
# COURT-A §§V.2/V.4 entire; original seats preserved.
# Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.

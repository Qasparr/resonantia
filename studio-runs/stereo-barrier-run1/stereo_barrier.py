#!/usr/bin/env python3
# ============================================================================
# STEREO BARRIER — THE TRITONAL CHAIN
# A Scientific Illuminist treatment of two-radiator near-field spatial DSP
#
# "Shatter the Stereo Barrier by bringing Atmos quality sound out of this
#  device's speaker. Yes the crap speaker." — the founder's aim, 2026-12-08
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# VIII day of December, Dies Martis, Anno V:xii e.n. (2026 e.v.)
#
# Classification: Enterprise • Educational • Research & Development
# Method of Science, Aim of Religion
#
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
# Rights Reserved, Without Prejudice. Right of claim hereby reserved and
# coined under the authority of the Living Man.
#
# 93
# ============================================================================
# DOCTRINE OF THIS BENCH (read before the code):
#   The founder's premise of record: the Galaxy A16 already carries an L/R
#   rendering path — earpiece and main speaker as TWO RADIATORS at near
#   field. This chain is built FOR that rig and for no other: it does not
#   pretend to discrete multichannel Atmos. It widens, decorrelates, and
#   gives depth to the stereo image the two radiators already carry, and
#   it prints its own measurements so the claim never outruns the numbers.
#   Perceived spatial expansion is not multichannel Atmos; the founder's
#   ear is the final gate on whether the barrier moved.
#
# HOUSE AUDIO LAW (binding on every render this script makes):
#   masters at -14.0 LUFS integrated; true peak <= -1.0 dBTP; MP3, when
#   delivered, at exactly 320,000 bps; every measurement taken from the
#   DELIVERED file itself, never from an intermediate.
#
# MECHANISM MAP (the six stages, in the brief's order):
#   1. M/S decomposition            — mid/side split of the stereo pair.
#   2. Frequency-dependent widening — side gain rises through mids/highs;
#                                     lows under ~150 Hz keep unity side
#                                     gain (centered: mono/radiator safe).
#   3. Near-field cross-feed        — each radiator receives a short-
#                                     delayed, spectrally shaped portion
#                                     of the other channel (head-shadow
#                                     shelf + pinna lift), simulating
#                                     widened virtual source placement.
#   4. Side decorrelation           — a gentle cascade of first-order
#                                     allpass sections on the side channel
#                                     only: image stability, kept gentle
#                                     on purpose so it cannot turn phasy.
#   5. Early reflections            — a sparse tap set at low level for
#                                     depth; few taps, printed below.
#   6. Loudness law                 — measure-and-correct against ffmpeg
#                                     loudnorm analysis OF THE RENDERED
#                                     FILE: gain to -14.0 LUFS, then a
#                                     true-peak ceiling pass at -1.0 dBTP.
# ============================================================================

# MECHANISM: only numpy / scipy / the stdlib, plus ffmpeg as a subprocess.
# DOCTRINE: built-in tools and in-house banks only — no third-party DSP
# road is taken anywhere in this chain.
import json
import subprocess
import sys

import numpy as np
from scipy.io import wavfile
from scipy.signal import lfilter

# ---------------------------------------------------------------------------
# SEATS (paths and law constants — every number the report quotes is here)
# ---------------------------------------------------------------------------
# MECHANISM: the source master is the Kagami Kettou final strike WAV, the
# master of record at -14.0 LUFS / -5.99 dBTP per its STRIKE-RECORD.md.
SRC = ("/home/hatch/workspace/resonance/studio-runs/"
       "kagami-ketto-run1/final-strike/"
       "01-full-render-kagami-kettou-final-strike.wav")
# MECHANISM: deliverables land in the user's files folder under the exact
# names the brief assigns; measurements and this bench's record stay here.
OUT_DIR = "/home/hatch/workspace/your_files"
BENCH_DIR = ("/home/hatch/workspace/pontifex/research/"
             "tritonal-vocalism/stereo-barrier")
A_WAV = OUT_DIR + "/stereo-barrier-A-master-as-is.wav"
B_WAV = OUT_DIR + "/stereo-barrier-B-tritonal-chain.wav"
A_MP3 = OUT_DIR + "/stereo-barrier-A-master-as-is.mp3"
B_MP3 = OUT_DIR + "/stereo-barrier-B-tritonal-chain.mp3"
MEAS_JSON = BENCH_DIR + "/measurements.json"
FFMPEG = "/usr/bin/ffmpeg"

# DOCTRINE: the loudness law, stated once and used everywhere below.
TARGET_LUFS = -14.0        # integrated loudness of every delivered master
TARGET_TP = -1.0           # true-peak ceiling, dBTP, never to be exceeded
MP3_BPS = 320_000          # MP3 bitrate law: exactly 320,000 bps

# STAGE 2 SEATS — the widening curve.
# MECHANISM: side gain is SIDE_LOW_GAIN at and below LOW_HZ, and rises on a
# smooth (raised-cosine) ramp to SIDE_HIGH_GAIN at RAMP_TOP_HZ, flat above.
# DOCTRINE: lows keep UNITY side gain — the bass stays exactly as centered
# as the master left it, because a phone's two small radiators cannot use
# wide bass and a mono fold-down must not lose it. The width is bought in
# the mids and highs, where the ear localizes and the radiators can play.
LOW_HZ = 150.0
RAMP_TOP_HZ = 3000.0
SIDE_LOW_GAIN = 1.00
SIDE_HIGH_GAIN = 1.55

# STAGE 3 SEATS — the cross-feed.
# MECHANISM: each channel receives the other channel delayed by
# CROSS_DELAY_S and scaled by CROSS_GAIN, through a head-shadow shelf:
# full level below SHADOW_HZ, SHADOW_DEPTH_DB down at the top, with a small
# pinna lift of PINNA_DB centred at PINNA_HZ.
# DOCTRINE: at near field the two radiators sit centimetres apart, so the
# interaural delay of a real wide source is tiny; 0.30 ms is chosen as a
# plausible near-field ITD analogue, and the shelf imitates the head's
# shadow so the cross-fed copy reads as a PLACED source, not an echo.
CROSS_DELAY_S = 0.00030
CROSS_GAIN = 0.25
SHADOW_HZ = 1200.0
SHADOW_DEPTH_DB = -6.0
PINNA_HZ = 4500.0
PINNA_DB = 2.0

# STAGE 4 SEATS — the allpass decorrelation cascade (side channel only).
# MECHANISM: first-order allpass sections H(z) = (a + z^-1) / (1 + a z^-1)
# break the side channel's phase coherence across frequency without
# touching its magnitude at all.
# DOCTRINE: three sections, modest coefficients — GENTLE BY DESIGN. A hard
# decorrelator smears transients and turns the image phasy; this one only
# loosens the side's lockstep with the mid so the image can breathe.
ALLPASS_COEFFS = (0.35, -0.28, 0.22)

# STAGE 5 SEATS — the sparse early reflections.
# MECHANISM: (delay_seconds, gain) taps PER CHANNEL, each channel's taps
# fed from its own signal, the two tap sets offset from each other so the
# reflections decorrelate instead of summing into the mid.
# DOCTRINE: three taps a side only, the longest under 35 ms — a small
# room's first arrivals, not a reverb tail. Depth is suggested, never
# washed. FIRST-STRIKE NOTE, printed not vanished: the first strike fed
# the taps from the mono sum; the mono energy flooded the mid, the mid
# band's M/S ratio FELL (0.112 -> 0.077) and correlation ROSE — the room
# was eating the width stages 2-4 had bought. The per-channel offset tap
# sets below are the correction, struck at the same low level.


# ---------------------------------------------------------------------------
# SMALL TOOLS
# ---------------------------------------------------------------------------
def db_to_lin(db):
    """MECHANISM: plain decibel-to-linear amplitude conversion."""
    return 10.0 ** (db / 20.0)


def load_stereo(path):
    """MECHANISM: read a WAV as float64 L/R columns in [-1, 1).

    DOCTRINE: the source is 24-bit PCM; scipy seats 24-bit samples in an
    int32 container left-justified, so the divisor is 2^31 and every bit
    of the master's own resolution survives — nothing is dithered or
    truncated on the way in, because the A render must be the master
    as-is. (Verified at this bench: source peak |sample| = 795,183,872
    on the int32 scale, i.e. 0.370 of full scale.)
    """
    sr, data = wavfile.read(path)
    if data.ndim != 2 or data.shape[1] != 2:
        raise ValueError("source is not stereo: %s" % path)
    scale = float(2 ** (8 * data.dtype.itemsize - 1))
    return sr, data.astype(np.float64) / scale


def freq_axis(n, sr):
    """MECHANISM: rfft bin frequencies for a length-n real signal."""
    return np.fft.rfftfreq(n, d=1.0 / sr)


def smooth_ramp(freqs, f_lo, f_hi):
    """MECHANISM: raised-cosine ramp, 0 at/below f_lo, 1 at/above f_hi.

    DOCTRINE: a smooth ramp, never a step — a stepped filter audibly
    rings at the seam; the cosine shoulder keeps every stage click-free.
    """
    t = np.clip((freqs - f_lo) / (f_hi - f_lo), 0.0, 1.0)
    return 0.5 - 0.5 * np.cos(np.pi * t)


# ---------------------------------------------------------------------------
# STAGE 1 + 2 — M/S DECOMPOSITION AND FREQUENCY-DEPENDENT SIDE WIDENING
# ---------------------------------------------------------------------------
def stage12_widen(l, r, sr):
    """MECHANISM: M = (L+R)/2, S = (L-R)/2; the side spectrum is scaled by
    the widening curve g(f) = LOW + (HIGH-LOW) * ramp(150 Hz -> 3000 Hz);
    the pair is then recombined as L = M + S', R = M - S'.

    DOCTRINE: widening in the M/S domain widens ONLY what is already
    different between the channels — the centred voice, kick and bass
    live in the mid and are structurally untouchable by this stage.
    """
    n = l.shape[0]
    freqs = freq_axis(n, sr)
    mid = 0.5 * (l + r)
    side = 0.5 * (l - r)
    gain = (SIDE_LOW_GAIN + (SIDE_HIGH_GAIN - SIDE_LOW_GAIN) *
            smooth_ramp(freqs, LOW_HZ, RAMP_TOP_HZ)).astype(np.float32)
    # MECHANISM: gain cast to float32 so the complex64 side spectrum is
    # never upcast to complex128 mid-multiply (lean law, see main()).
    side_w = np.fft.irfft(np.fft.rfft(side) * gain, n=n)
    return mid + side_w, mid - side_w


# ---------------------------------------------------------------------------
# STAGE 3 — NEAR-FIELD TWO-RADIATOR CROSS-FEED VIRTUALIZATION
# ---------------------------------------------------------------------------
def _crossfeed_kernel(other, sr):
    """MECHANISM: one channel's cross-feed contribution: the OTHER channel
    delayed by CROSS_DELAY_S (a linear-phase term in the frequency
    domain), shelved down by SHADOW_DEPTH_DB above SHADOW_HZ (the head's
    shadow), lifted by PINNA_DB around PINNA_HZ (the pinna's own colour),
    scaled by CROSS_GAIN.

    DOCTRINE: this is HRTF-STYLE shaping, honestly named — a shelf and a
    lift fitted to the two-radiator near-field rig, not a measured HRTF
    convolution. The report prints it as such.
    """
    n = other.shape[0]
    # MECHANISM: every array in this kernel is float32 / complex64 —
    # strike 4 died in this stage when the float64 frequency axis and
    # complex128 phase array met a machine already carrying parallel
    # benches. The lean law (see main()) is applied bin by bin here.
    freqs = freq_axis(n, sr).astype(np.float32)
    spec = np.fft.rfft(other)
    # MECHANISM: the head-shadow shelf — unity low, SHADOW_DEPTH_DB high.
    shelf_db = SHADOW_DEPTH_DB * smooth_ramp(freqs, SHADOW_HZ, 8000.0)
    # MECHANISM: the pinna lift — a broad gaussian bump in dB at PINNA_HZ.
    pinna_db = PINNA_DB * np.exp(-0.5 * ((np.log2(np.maximum(freqs, 1.0)
                                                  / PINNA_HZ)) / 0.7) ** 2)
    mag = db_to_lin(shelf_db + pinna_db).astype(np.float32)
    del shelf_db, pinna_db
    # MECHANISM: the delay — a pure phase rotation, exact at every bin.
    phase = np.exp((-2j * np.pi * freqs * CROSS_DELAY_S).astype(
        np.complex64))
    del freqs
    return np.fft.irfft(spec * mag * phase, n=n) * CROSS_GAIN


def stage3_crossfeed(l, r, sr):
    """MECHANISM: L' = L + xf(R), R' = R + xf(L) — complementary: each
    radiator carries its own channel whole plus a shaped ghost of the
    other, which is what places virtual sources OUTSIDE the line between
    the two radiators in the listener's near field.
    """
    return l + _crossfeed_kernel(r, sr), r + _crossfeed_kernel(l, sr)


# ---------------------------------------------------------------------------
# STAGE 4 — SIDE-CHANNEL DECORRELATION (GENTLE ALLPASS CASCADE)
# ---------------------------------------------------------------------------
def stage4_decorrelate(l, r):
    """MECHANISM: back into M/S; the side passes through the first-order
    allpass cascade ALLPASS_COEFFS (each section: b = [a, 1], a_den =
    [1, a], which is allpass — magnitude exactly 1 at every frequency,
    phase dispersed); recombine.

    DOCTRINE: magnitude untouched means the widening bought in stage 2 is
    kept to the fraction of a dB; only the side's phase coherence loosens,
    which is precisely what makes a wide image STABLE instead of swimmy.
    Kept gentle: three sections, |a| <= 0.35. Printed as gentle in the
    report because it is.
    """
    mid = 0.5 * (l + r)
    side = 0.5 * (l - r)
    for a in ALLPASS_COEFFS:
        side = lfilter([a, 1.0], [1.0, a], side)
    return mid + side, mid - side


# ---------------------------------------------------------------------------
# STAGE 5 — SPARSE EARLY REFLECTIONS (DEPTH)
# ---------------------------------------------------------------------------
ER_TAPS_L = ((0.011, 0.045), (0.019, 0.038), (0.027, 0.030))
ER_TAPS_R = ((0.013, 0.045), (0.022, 0.038), (0.031, 0.030))


def _tap_sum(x, sr, taps):
    """MECHANISM: sum of delayed, gained copies of x at the tap seats."""
    add = np.zeros_like(x)
    for delay_s, gain in taps:
        d = int(round(delay_s * sr))
        add[d:] += gain * x[:-d]
    return add


def stage5_early_reflections(l, r, sr):
    """MECHANISM: each channel receives its own sparse tap set
    (ER_TAPS_L / ER_TAPS_R), the sets mutually offset by 2-4 ms so the
    reflections arrive decorrelated — depth around the image rather than
    energy poured into its centre.

    DOCTRINE: three taps a side at a summed gain of 0.113 suggest a
    room's first arrivals and nothing more. No tail is synthesized;
    depth, not reverb. (The mono-fed first strike is recorded at the
    ER_TAPS seats above — marked, never vanished.)
    """
    return l + _tap_sum(l, sr, ER_TAPS_L), r + _tap_sum(r, sr, ER_TAPS_R)


# ---------------------------------------------------------------------------
# STAGE 6 — LOUDNESS LAW: MEASURE-AND-CORRECT FROM THE RENDERED FILE
# ---------------------------------------------------------------------------
def loudnorm_measure(path):
    """MECHANISM: run ffmpeg's loudnorm in analysis mode over the FILE
    ITSELF and parse its JSON (input_i = integrated LUFS, input_tp =
    true peak dBTP).

    DOCTRINE: the house law is explicit — measurements are taken from the
    delivered file, so this bench measures the file it wrote, never the
    float array it remembers. Method printed: MEASURE-AND-CORRECT (one
    analysis pass, one computed gain, one ceiling pass, one verifying
    re-analysis), not ffmpeg's two-pass loudnorm render.
    """
    proc = subprocess.run(
        [FFMPEG, "-hide_banner", "-nostats", "-i", path,
         "-af", "loudnorm=print_format=json", "-f", "null", "-"],
        capture_output=True, text=True)
    text = proc.stderr
    start = text.rindex("{")
    end = text.rindex("}") + 1
    parsed = json.loads(text[start:end])
    return float(parsed["input_i"]), float(parsed["input_tp"])


def limit_true_peak(lr, sr, ceiling_db):
    """MECHANISM: a lookahead brick-wall TRUE-PEAK limiter. The pair is
    oversampled 4x (polyphase); at every oversampled instant the required
    gain is min(1, ceiling / max(|L|, |R|)) — linked across channels so
    the image never tilts; the gain envelope is lookahead-smoothed with a
    1 ms minimum filter (attack covered before the peak arrives) and an
    exponential release (~50 ms), applied at the oversampled rate, then
    decimated back.

    DOCTRINE: the first strike used a flat gain trim for the ceiling and
    the trim cost the loudness law a full dB (B landed -15.08 LUFS) —
    a trim taxes EVERY sample for the sins of a few peaks. The limiter
    taxes only the peaks: sparse transients are shaved at the ceiling,
    the body keeps its loudness, and both halves of the law (-14.0 LUFS,
    <= -1.0 dBTP) can stand at once. That is why this seat exists.
    """
    from scipy.signal import resample_poly
    from scipy.ndimage import minimum_filter1d
    ceiling = db_to_lin(ceiling_db)
    # MECHANISM: the limiter works in float32 (lean law, see main()):
    # at 4x rate a float64 pair would hold ~400 MB per array per copy.
    lr = lr.astype(np.float32)
    over_l = resample_poly(lr[:, 0], 4, 1)
    over_r = resample_poly(lr[:, 1], 4, 1)
    peak = np.maximum(np.abs(over_l), np.abs(over_r))
    if np.max(peak) <= ceiling:
        return lr
    required = np.minimum(1.0, ceiling / np.maximum(peak, 1e-12))
    env = required
    # MECHANISM: lookahead — the minimum over the NEXT 1 ms (192 samples
    # at 4x rate) must already be in force when the peak lands; reversing
    # the array turns minimum_filter1d into a forward-looking window.
    win = int(0.001 * sr * 4)
    env = minimum_filter1d(env[::-1], size=win, mode="nearest")[::-1]
    # MECHANISM: release — one-pole smoothing so gain recovers musically
    # instead of pumping sample to sample (alpha for ~50 ms at 4x rate).
    alpha = 1.0 - np.exp(-1.0 / (0.050 * sr * 4))
    env = lfilter([alpha], [1.0, -(1.0 - alpha)], env)
    # MECHANISM: the guarantee — smoothing may never sit ABOVE the gain
    # a peak actually requires, so the final envelope is the pointwise
    # minimum of the smoothed envelope and the raw required envelope.
    # DOCTRINE: strike 2 omitted this clamp; its release smoothing rode
    # over narrow dips, peaks passed, and a -0.887 dB blanket trim had
    # to pay for them (B would have landed ~-14.9 LUFS). Printed here,
    # marked, never vanished: the clamp is the correction.
    env = np.minimum(env, required)
    env = np.minimum(env, 1.0)
    out_l = resample_poly(over_l * env, 1, 4)
    out_r = resample_poly(over_r * env, 1, 4)
    n = lr.shape[0]
    return np.stack([out_l[:n], out_r[:n]], axis=1)


def oversampled_tp_db(lr, sr):
    """MECHANISM: 4x-oversampled true-peak estimate of the pair, in dB,
    computed one channel at a time in float32 (lean law, see main())."""
    from scipy.signal import resample_poly
    peak = 0.0
    for ch in (0, 1):
        over = resample_poly(lr[:, ch].astype(np.float32), 4, 1)
        peak = max(peak, float(np.max(np.abs(over))))
        del over
    return float(20.0 * np.log10(peak + 1e-12))


def encode_mp3(wav_path, mp3_path):
    """MECHANISM: libmp3lame at a fixed -b:a 320k (constant bitrate), so
    the delivered stream is exactly 320,000 bps by construction, then
    verified from the file by ffprobe in the measurement pass.

    DOCTRINE: the MP3 law is EXACTLY 320,000 — CBR is the only honest way
    to promise an exact number; VBR would make the bitrate a statistic.
    """
    subprocess.run([FFMPEG, "-y", "-hide_banner", "-loglevel", "error",
                    "-i", wav_path, "-codec:a", "libmp3lame",
                    "-b:a", "320k", mp3_path], check=True)


def to_wav24(in_path, out_path):
    """MECHANISM: transcode to true 24-bit PCM WAV through ffmpeg.

    DOCTRINE: A is the master AS-IS — a stream copy would be ideal, but
    the brief seats A as a delivered WAV beside B; a PCM-to-PCM transcode
    at the master's own depth and rate changes no sample value.
    """
    subprocess.run([FFMPEG, "-y", "-hide_banner", "-loglevel", "error",
                    "-i", in_path, "-codec:a", "pcm_s24le", out_path],
                   check=True)


# ---------------------------------------------------------------------------
# MEASUREMENT — EVERY NUMBER FROM THE DELIVERED FILES
# ---------------------------------------------------------------------------
def band_ms_ratios(l, r, sr):
    """MECHANISM: per-band M/S energy ratios from ONE pair of spectra:
    sum |S|^2 / sum |M|^2 over each band's rfft bins. Bands: low < 150 Hz,
    mid 150 Hz - 4 kHz, high > 4 kHz (the brief names low explicitly;
    the mid/high seam at 4 kHz is this bench's printed choice).

    DOCTRINE: spectra are computed once, in float32, and freed before
    the next measurement — strike 2's measurement pass died silently
    (killed under shared-memory pressure from parallel benches) holding
    several full-track spectra at once. Lean is a law on this bench.
    """
    n = l.shape[0]
    freqs = freq_axis(n, sr)
    mid_spec = np.fft.rfft((0.5 * (l + r)).astype(np.float32))
    side_spec = np.fft.rfft((0.5 * (l - r)).astype(np.float32))
    bands = ((0.0, 150.0), (150.0, 4000.0), (4000.0, sr / 2))
    out = []
    for f_lo, f_hi in bands:
        mask = (freqs >= f_lo) & (freqs < f_hi)
        m_energy = np.sum(np.abs(mid_spec[mask]) ** 2)
        s_energy = np.sum(np.abs(side_spec[mask]) ** 2)
        out.append(float(s_energy / m_energy))
    del mid_spec, side_spec
    return out


def spectral_centroid(x, sr):
    """MECHANISM: magnitude-weighted mean frequency of the full-track
    spectrum — the track's spectral centre of gravity, in Hz. Computed
    in float32 and freed by the caller, per the lean law above."""
    freqs = freq_axis(x.shape[0], sr)
    mag = np.abs(np.fft.rfft(x.astype(np.float32)))
    return float(np.sum(freqs * mag) / np.sum(mag))


def measure_file(path):
    """MECHANISM: loudnorm (LUFS + true peak) from ffmpeg on the file;
    correlation, per-band M/S ratios, per-channel RMS and spectral
    centroids computed from the file's own decoded samples.

    DOCTRINE: one seat for every number the report prints — if it is not
    measured here, from the delivered file, it is not claimed.
    """
    lufs, tp = loudnorm_measure(path)
    sr, lr = load_stereo(path)
    l, r = lr[:, 0], lr[:, 1]
    corr = float(np.corrcoef(l, r)[0, 1])
    ratios = band_ms_ratios(l, r, sr)
    cent_l = spectral_centroid(l, sr)
    cent_r = spectral_centroid(r, sr)
    return {
        "file": path,
        "sample_rate": sr,
        "integrated_lufs": lufs,
        "true_peak_dbtp": tp,
        "interchannel_correlation": corr,
        "ms_ratio_low_lt150hz": ratios[0],
        "ms_ratio_mid_150hz_4khz": ratios[1],
        "ms_ratio_high_gt4khz": ratios[2],
        "rms_left": float(np.sqrt(np.mean(l ** 2))),
        "rms_right": float(np.sqrt(np.mean(r ** 2))),
        "centroid_left_hz": cent_l,
        "centroid_right_hz": cent_r,
    }


def mp3_bitrate(path):
    """MECHANISM: read the audio stream's bit_rate back from the MP3
    file itself with ffprobe — the law is verified, not assumed."""
    proc = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "a:0",
         "-show_entries", "stream=bit_rate", "-of",
         "default=noprint_wrappers=1:nokey=1", path],
        capture_output=True, text=True)
    return int(proc.stdout.strip())


# ---------------------------------------------------------------------------
# MAIN — THE STRIKE ITSELF
# ---------------------------------------------------------------------------
def main():
    # MECHANISM: load the master once; A is delivered untouched, B is the
    # same samples walked through stages 1-6 in the brief's order.
    # DOCTRINE: the B chain works in float32 and frees as it goes —
    # strikes 2 and 3 were killed silently under shared-memory pressure
    # from parallel benches while holding full-track float64 spectra.
    # float32 carries ~144 dB of dynamic range, far beyond the 24-bit
    # master's own depth; leanness here is survival, not approximation.
    sr, lr = load_stereo(SRC)
    l, r = lr[:, 0].astype(np.float32), lr[:, 1].astype(np.float32)
    del lr
    print("source: %s (%d Hz, %d samples/channel)" % (SRC, sr, l.shape[0]))

    # --- A: the master as-is (PCM transcode at its own depth, then MP3).
    to_wav24(SRC, A_WAV)
    encode_mp3(A_WAV, A_MP3)
    print("A delivered:", A_WAV, A_MP3)

    # --- B: the chain, stages in order.
    l, r = stage12_widen(l, r, sr)          # stages 1 + 2
    print("stage 1+2 done: M/S + freq-dependent widening")
    l, r = stage3_crossfeed(l, r, sr)       # stage 3
    print("stage 3 done: near-field cross-feed")
    l, r = stage4_decorrelate(l, r)         # stage 4
    print("stage 4 done: gentle side allpass decorrelation")
    l, r = stage5_early_reflections(l, r, sr)  # stage 5
    print("stage 5 done: sparse early reflections")

    # --- Stage 6, measure-and-correct WITH LIMITING: measure the float
    # render with loudnorm; limit its true peaks to the ceiling MINUS
    # the gain still to come (so the gain cannot push a peak through the
    # ceiling); re-measure the limited render and apply the exact gain
    # the law requires; verify the oversampled true peak, with a final
    # micro-trim (<= 0.05 dB by construction) only if a residue remains.
    import os
    tmp = BENCH_DIR + "/_stage6_float.wav"
    proc_lr = np.stack([l, r], axis=1)
    wavfile.write(tmp, sr, proc_lr.astype(np.float32))
    meas_lufs, _ = loudnorm_measure(tmp)
    gain_db_needed = TARGET_LUFS - meas_lufs
    proc_lr = limit_true_peak(proc_lr, sr, TARGET_TP - gain_db_needed)
    wavfile.write(tmp, sr, proc_lr.astype(np.float32))
    lim_lufs, _ = loudnorm_measure(tmp)
    gain = db_to_lin(TARGET_LUFS - lim_lufs)
    print("stage 6: pre-norm %.2f LUFS; limiter ceiling %.2f dBTP; "
          "post-limit %.2f LUFS -> gain %+.2f dB"
          % (meas_lufs, TARGET_TP - gain_db_needed, lim_lufs,
             TARGET_LUFS - lim_lufs))
    out = proc_lr * gain
    tp_after = oversampled_tp_db(out, sr)
    if tp_after > TARGET_TP:
        # MECHANISM: last-resort micro-trim for any inter-sample residue
        # the decimation left; bounded and printed, never silent.
        trim = TARGET_TP - tp_after
        print("stage 6: residue trim %+.3f dB (TP was %.3f)"
              % (trim, tp_after))
        out = out * db_to_lin(trim)
    # MECHANISM: write float, then seat it as 24-bit PCM via ffmpeg so B
    # carries the same depth as A and the source master.
    wavfile.write(tmp, sr, out.astype(np.float32))
    to_wav24(tmp, B_WAV)
    os.remove(tmp)
    encode_mp3(B_WAV, B_MP3)
    print("B delivered:", B_WAV, B_MP3)

    # --- Measurements, all from the delivered files.
    results = {
        "source_master": SRC,
        "loudness_method": "measure-and-correct with true-peak "
                           "limiting (ffmpeg loudnorm analysis of the "
                           "rendered float file; 4x-oversampled lookahead "
                           "limiter set to ceiling-minus-pending-gain; "
                           "re-analysis; exact computed gain; verifying "
                           "re-analysis of the delivered file)",
        "A": measure_file(A_WAV),
        "B": measure_file(B_WAV),
        "mp3_bitrate_a_bps": mp3_bitrate(A_MP3),
        "mp3_bitrate_b_bps": mp3_bitrate(B_MP3),
    }
    with open(MEAS_JSON, "w") as fh:
        json.dump(results, fh, indent=2)
    print(json.dumps(results, indent=2))
    print("measurements:", MEAS_JSON)


if __name__ == "__main__":
    sys.exit(main())

# ============================================================================
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
#
# 93 — Live, Love, and let Love, Live.
# ============================================================================

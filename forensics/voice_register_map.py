#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "The method of science, the aim of religion." — the
# bench does not name a voice; it measures registers, and the
# desk names only what the measures, laid beside the paper,
# will carry. A resemblance is printed as a resemblance.
#
# voice_register_map.py — the register bench of the 2026-12-07
# forensic pass on two Gemini strikes ("Matches and Gold",
# Album I Track 1; "The Weight of the Water", Album II
# Track 1), with "Dearborn to Brightmoor" (Album I Track 5)
# read as the comparison strike, its lead of record.
#
# THE QUESTIONS THIS TOOL ANSWERS:
#   Q1 (Matches): how many distinct male voices carry the
#       strike, and which blocks does each carry? Laid beside
#       the formation (Sol Rey lead; Qasparr feature) and the
#       Dearborn comparison (Qasparr at the wheel), this is
#       what can settle whose voice carries the lead.
#   Q2 (Water): is the hook SUNG (pitched, salient) or
#       HALF-WHISPERED (unpitched, breathy)? The two desk
#       texts part exactly here — the cycle doc and the lyric
#       sheet seat a sung hook; the prompt pack's formation
#       line seats a whispered one.
#   Q3 (Water): are the body verses carried in the near-
#       whisper female register both texts describe for Noir,
#       and by the same voice as the hook or another?
#   Q4 (Water): does a SECOND sustained pitch line ride
#       under the hook — the wordless hum the prompt pack
#       ordered and no other text mentions?
#
# Date: VII day of December, Dies Lunae, Sol in Sagittarius,
#       Anno V:xii e.n. (2026 e.v.)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# Method of Science, Aim of Religion — Scientific Illuminism.
#
# THRESHOLDS — STATED BEFORE THE BENCH RAN (house rule):
#   - Analysis rate 11025 Hz (the strikes decimated x4); frame
#     1024 samples (~93 ms), hop 256 (~23 ms); F0 by FFT
#     autocorrelation, sought in 60-650 Hz.
#   - PITCHED frame: autocorrelation salience >= 0.55.
#   - MALE register: F0 in [65, 190] Hz. FEMALE register:
#     F0 in (190, 650] Hz. (Rap delivery sits low in both;
#     the boundary is a bench convention, printed as one.)
#   - VOCAL-ACTIVE frame: mid-channel RMS >= -38 dBFS.
#   - WHISPER-LEANING block: vocal-active, pitched fraction
#     < 0.35 of active frames, and breath share (energy in
#     4.0-5.5 kHz over total) >= 0.10.
#   - TWO-VOICE reading on a set of male-led blocks: a 2-means
#     split (features: median F0, median spectral centroid)
#     must cut within-cluster scatter by >= 30% against the
#     1-cluster fit AND separate the F0 centroids by >= 80
#     cents OR the spectral centroids by >= 12%. Anything
#     less prints as ONE VOICE at bench depth.
#   - SECOND LINE (the hum test): in a hook block's pitched
#     frames, after masking the primary F0's harmonics
#     (n = 1..8, +-4%), the strongest remaining spectral peak
#     in 80-2000 Hz must stand >= -18 dB under the primary's
#     fundamental peak and recur within +-6% of one frequency
#     in >= 40% of the block's pitched frames. Anything less
#     prints as NO SECOND LINE at bench depth.
#
# MECHANISM (step by step):
#   1. Decode; take the mid channel; decimate x4.
#   2. Per frame: RMS, F0 + salience (autocorrelation),
#      spectral centroid, breath share.
#   3. Aggregate frames into bars on the bench grid (the
#      intake's grid of record: bar seconds handed in), and
#      classify each bar by its dominant voiced class.
#   4. Cluster the male-led bars (Q1); run the second-line
#      test on the bars handed in with --dual-test (Q4);
#      print the whole map + a JSON beside it.
# Runtime: numpy + scipy + soundfile. The bench reads the RAW
# STRIKES (the founder's uploads), not the house masters —
# the masters carry the desk's own Sigma fixture and gain,
# and the evidence of record is the strike as struck.
# =====================================================================

import json
import os
import sys

import numpy as np
import soundfile as sf
from scipy.signal import decimate

SR_A = 11025
FRAME = 1024
HOP = 256
F0_LO, F0_HI = 60.0, 650.0
SALIENCE_MIN = 0.55
MALE_LO, MALE_HI = 65.0, 190.0
ACTIVE_DBFS = -38.0
BREATH_HI = 4000.0


def db(x):
    return 20.0 * np.log10(np.maximum(x, 1e-12))


def frame_features(mid_a):
    """MECHANISM: per-frame RMS, F0, salience, centroid, breath.

    DOCTRINE: the autocorrelation is read on the raw frame (no
    pre-emphasis), so the salience is the voice's own pitch
    strength against its breath — the very quantity Q2 turns on.
    """
    n_frames = 1 + (len(mid_a) - FRAME) // HOP
    idx = np.arange(FRAME)[None, :] + HOP * np.arange(n_frames)[:, None]
    frames = mid_a[idx]
    rms = np.sqrt(np.mean(frames ** 2, axis=1) + 1e-15)
    # FFT autocorrelation per frame.
    nfft = 2 * FRAME
    spec = np.fft.rfft(frames * np.hanning(FRAME), n=nfft, axis=1)
    ac = np.fft.irfft(spec * np.conj(spec), n=nfft, axis=1)[:, :FRAME]
    ac = ac / (ac[:, [0]] + 1e-15)
    lag_lo = int(SR_A / F0_HI)
    lag_hi = int(SR_A / F0_LO)
    band = ac[:, lag_lo:lag_hi]
    k = np.argmax(band, axis=1) + lag_lo
    salience = band[np.arange(n_frames), k - lag_lo]
    f0 = SR_A / np.maximum(k, 1)
    # Spectral centroid + breath share from the same FFT.
    # DOCTRINE: the frequency axis must span the whole rfft —
    # an early strike of this bench sliced the axis at half
    # the frame and the >= 4 kHz breath band fell outside it,
    # printing breath 0.0 on every bar of a dense mix. The
    # axis now runs to Nyquist, as the header's bands state.
    mag = np.abs(spec)
    freqs = np.fft.rfftfreq(nfft, 1.0 / SR_A)
    centroid = (mag * freqs[None, :]).sum(axis=1) / (mag.sum(axis=1) + 1e-15)
    hi = (freqs >= BREATH_HI)
    breath = (mag[:, hi] ** 2).sum(axis=1) / ((mag ** 2).sum(axis=1) + 1e-15)
    t = (np.arange(n_frames) * HOP + FRAME / 2) / SR_A
    return {"t": t, "rms_db": db(rms), "f0": f0,
            "salience": salience, "centroid": centroid,
            "breath": breath}


def block_map(feat, bar_s, dur):
    """MECHANISM: aggregate frames into bars; classify each bar."""
    n_blocks = int(dur // bar_s)
    blocks = []
    for b in range(n_blocks):
        m = (feat["t"] >= b * bar_s) & (feat["t"] < (b + 1) * bar_s)
        if m.sum() == 0:
            continue
        # MECHANISM: every per-frame array is cut to this bar's
        # frames BEFORE any mask is combined — masks of unlike
        # lengths are the classic silent-wrong-answer species.
        f_rms = feat["rms_db"][m]
        f_sal = feat["salience"][m]
        f_f0 = feat["f0"][m]
        f_cen = feat["centroid"][m]
        f_bre = feat["breath"][m]
        active = f_rms >= ACTIVE_DBFS
        pitched = active & (f_sal >= SALIENCE_MIN)
        male = pitched & (f_f0 >= MALE_LO) & (f_f0 <= MALE_HI)
        female = pitched & (f_f0 > MALE_HI) & (f_f0 <= F0_HI)
        n_act = max(int(active.sum()), 1)
        blk = {
            "bar": b + 1,
            "t0": round(b * bar_s, 2), "t1": round((b + 1) * bar_s, 2),
            "active_frac": round(float(active.mean()), 3),
            "pitched_frac_of_active": round(float(pitched.sum() / n_act), 3),
            "male_frac": round(float(male.sum() / n_act), 3),
            "female_frac": round(float(female.sum() / n_act), 3),
            "male_f0_med": (round(float(np.median(f_f0[male])), 1)
                            if male.sum() >= 5 else None),
            "female_f0_med": (round(float(np.median(f_f0[female])), 1)
                              if female.sum() >= 5 else None),
            "male_cent_med": (round(float(np.median(f_cen[male])), 0)
                              if male.sum() >= 5 else None),
            "female_cent_med": (round(float(np.median(f_cen[female])), 0)
                                if female.sum() >= 5 else None),
            "breath_med": round(float(np.median(f_bre[active])), 3)
            if active.any() else None,
        }
        # DOCTRINE: the class is a bench label over measured
        # shares, never a name; the desk names, the bench sorts.
        if blk["active_frac"] < 0.35:
            blk["class"] = "BED/QUIET"
        elif blk["male_frac"] >= 0.30 and blk["male_frac"] >= blk["female_frac"]:
            blk["class"] = "MALE-LED"
        elif blk["female_frac"] >= 0.30:
            blk["class"] = "FEMALE-LED"
        elif blk["pitched_frac_of_active"] < 0.35 and (blk["breath_med"] or 0) >= 0.10:
            blk["class"] = "WHISPER-LEANING"
        elif blk["pitched_frac_of_active"] >= 0.35:
            blk["class"] = "PITCHED-MIXED"
        else:
            blk["class"] = "UNPITCHED-ACTIVE"
        blocks.append(blk)
    return blocks


def male_clusters(blocks):
    """MECHANISM (Q1): 1- vs 2-means over the male-led bars.

    Features are standardised (F0 in cents re the set's median,
    centroid in log Hz) so neither axis silently rules.
    """
    pts = [b for b in blocks if b["class"] == "MALE-LED"
           and b["male_f0_med"] and b["male_cent_med"]]
    if len(pts) < 6:
        return {"n_male_blocks": len(pts), "verdict": "TOO FEW MALE BLOCKS"}
    f0c = np.array([1200.0 * np.log2(b["male_f0_med"] /
                    np.median([p["male_f0_med"] for p in pts]))
                    for b in pts])
    cen = np.array([np.log2(b["male_cent_med"]) for b in pts])
    X = np.column_stack([f0c / 100.0, cen * 4.0])

    def scatter(labels, centers):
        return float(sum(((X[i] - centers[labels[i]]) ** 2).sum()
                         for i in range(len(X))))

    c1 = X.mean(axis=0, keepdims=True)
    s1 = scatter(np.zeros(len(X), dtype=int), c1)
    order = np.argsort(f0c)
    centers = np.array([X[order[:len(X) // 2]].mean(axis=0),
                        X[order[len(X) // 2:]].mean(axis=0)])
    for _ in range(60):
        labels = np.argmin(((X[:, None, :] - centers[None]) ** 2).sum(-1),
                           axis=1)
        new = np.array([X[labels == j].mean(axis=0) if (labels == j).any()
                        else centers[j] for j in range(2)])
        if np.allclose(new, centers):
            break
        centers = new
    s2 = scatter(labels, centers)
    f0_sep_cents = abs(1200.0 * np.log2(
        np.median([pts[i]["male_f0_med"] for i in range(len(pts))
                   if labels[i] == 1]) /
        np.median([pts[i]["male_f0_med"] for i in range(len(pts))
                   if labels[i] == 0])))
    cen_sep = abs(np.median([pts[i]["male_cent_med"] for i in range(len(pts))
                             if labels[i] == 1]) /
                  np.median([pts[i]["male_cent_med"] for i in range(len(pts))
                             if labels[i] == 0]) - 1.0)
    reduction = 1.0 - s2 / max(s1, 1e-12)
    two = reduction >= 0.30 and (f0_sep_cents >= 80.0 or cen_sep >= 0.12)
    return {
        "n_male_blocks": len(pts),
        "scatter_reduction": round(reduction, 3),
        "f0_centroid_separation_cents": round(float(f0_sep_cents), 0),
        "spectral_centroid_separation_frac": round(float(cen_sep), 3),
        "verdict": "TWO VOICES at bench depth" if two else
                   "ONE VOICE at bench depth",
        "clusters": {
            f"C{j}": {
                "bars": [pts[i]["bar"] for i in range(len(pts))
                         if labels[i] == j],
                "f0_med": round(float(np.median(
                    [pts[i]["male_f0_med"] for i in range(len(pts))
                     if labels[i] == j])), 1),
                "cent_med": round(float(np.median(
                    [pts[i]["male_cent_med"] for i in range(len(pts))
                     if labels[i] == j])), 0),
            } for j in range(2)},
    }


def dual_line_test(x_a, feat, blocks_idx, bar_s):
    """MECHANISM (Q4): hunt a second pitch line under the hook.

    For every pitched frame inside the handed bars: take the
    spectrum, mask the primary F0's harmonics, and record the
    strongest surviving peak. A hum is a SUSTAINED line, so the
    test asks for recurrence at one frequency, not one frame's
    accident.
    """
    W = 4096
    freqs = np.fft.rfftfreq(W, 1.0 / SR_A)
    survivors = []
    for b in blocks_idx:
        m = (feat["t"] >= (b - 1) * bar_s) & (feat["t"] < b * bar_s) & \
            (feat["salience"] >= SALIENCE_MIN) & (feat["f0"] > MALE_HI)
        for t in feat["t"][m]:
            i0 = int(t * SR_A)
            seg = x_a[max(0, i0 - W // 2): i0 + W // 2]
            if len(seg) < W:
                continue
            S = np.abs(np.fft.rfft(seg * np.hanning(W)))
            f0 = float(np.median(feat["f0"][m])) if m.any() else 0.0
            if f0 <= 0:
                continue
            mask = np.ones_like(S, dtype=bool)
            for n in range(1, 9):
                mask &= ~((freqs > n * f0 * 0.96) & (freqs < n * f0 * 1.04))
            band = (freqs >= 80.0) & (freqs <= 2000.0) & mask
            if not band.any():
                continue
            Sb = np.where(band, S, 0.0)
            k = int(np.argmax(Sb))
            fund = S[int(np.argmin(np.abs(freqs - f0)))]
            rel_db = 20.0 * np.log10(Sb[k] / max(fund, 1e-12))
            if rel_db >= -18.0:
                survivors.append((round(float(freqs[k]), 1),
                                  round(float(rel_db), 1)))
    if not survivors:
        return {"bars": blocks_idx, "second_line_frames": 0,
                "verdict": "NO SECOND LINE at bench depth"}
    fr = np.array([s[0] for s in survivors])
    med = float(np.median(fr))
    recur = float(np.mean(np.abs(fr - med) <= 0.06 * med))
    return {"bars": blocks_idx,
            "second_line_frames": len(survivors),
            "median_freq_hz": round(med, 1),
            "recurrence_within_6pct": round(recur, 3),
            "verdict": "SECOND LINE SUSTAINED" if recur >= 0.40 else
                       "peaks scattered — NO SUSTAINED SECOND LINE"}


def main(argv):
    if len(argv) < 4:
        print("usage: voice_register_map.py AUDIO BAR_S OUT.json "
              "[--dual-test 13,14,15]", file=sys.stderr)
        return 2
    path, bar_s, out_path = argv[1], float(argv[2]), argv[3]
    dual = []
    if "--dual-test" in argv:
        spec = argv[argv.index("--dual-test") + 1]
        for part in spec.split(","):
            if "-" in part:
                a, b = part.split("-")
                dual.extend(range(int(a), int(b) + 1))
            else:
                dual.append(int(part))
    x, sr = sf.read(path)
    if x.ndim > 1:
        mid = 0.5 * (x[:, 0] + x[:, 1])
    else:
        mid = x
    dur = len(mid) / sr
    mid_a = decimate(mid.astype(np.float64), 4, ftype="fir")
    feat = frame_features(mid_a)
    blocks = block_map(feat, bar_s, dur)
    result = {"audio": path, "duration_s": round(dur, 3),
              "bar_s": bar_s, "blocks": blocks,
              "male_clusters": male_clusters(blocks)}
    if dual:
        result["dual_line_test"] = dual_line_test(mid_a, feat, dual, bar_s)
    with open(out_path, "w") as fh:
        json.dump(result, fh, indent=1)
    for b in blocks:
        print(f"bar {b['bar']:>3} [{b['t0']:>6.1f}-{b['t1']:>6.1f}s] "
              f"{b['class']:<16} act {b['active_frac']:.2f} "
              f"pit {b['pitched_frac_of_active']:.2f} "
              f"M {b['male_frac']:.2f}@{b['male_f0_med']} "
              f"F {b['female_frac']:.2f}@{b['female_f0_med']} "
              f"breath {b['breath_med']}")
    print("MALE CLUSTERS:", json.dumps(result["male_clusters"], indent=1))
    if dual:
        print("DUAL LINE:", json.dumps(result["dual_line_test"], indent=1))
    print(f"WROTE {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

# 93 — Live, Love, and let Love, Live.

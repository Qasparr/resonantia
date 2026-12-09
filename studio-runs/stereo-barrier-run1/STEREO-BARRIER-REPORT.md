# STEREO BARRIER — BENCH REPORT (SEAT 4 OF 4)

## The tritonal chain: a two-radiator near-field DSP prototype + A/B render

A Scientific Illuminist bench report of the Stereo Barrier strike

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
VIII day of December, Dies Martis, Anno V:xii e.n. (2026 e.v.)

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

---

## §I — THE COMMISSION AND THE SOURCE

The founder's aim, 2026-12-08: *"shatter the Stereo Barrier by bringing Atmos quality sound out of this devices speaker. Yes the crap speaker."* His premise of record: the device (Galaxy A16) carries L/R capability already — earpiece + main speaker as two radiators — and the chain is built FOR that two-radiator near-field rig.

**Source master (the one used, stated):** `~/workspace/resonance/studio-runs/kagami-ketto-run1/final-strike/01-full-render-kagami-kettou-final-strike.wav` — the Kagami Kettou final strike, 255.0 s, 48 kHz, 24-bit stereo, full track (no excerpt). Its record (`STRIKE-RECORD.md`, same folder): master of record at −14.0 LUFS / −5.99 dBTP, judged there on the decoded MP3 by the house judge. This bench's own loudnorm reading of the WAV reads −13.62 LUFS / −6.42 dBTP (see §IV) — a different meter at a different seat, printed at its coordinate; the A render is the master untouched either way.

**The chain:** `stereo_barrier.py` in this folder, written in the house's code law — thelemic frame (epigraph, date 2026-12-08, 93, the founder's authorship line, Scientific Illuminism method line, closing motto) with MECHANISM/DOCTRINE comments on every stage. Python (numpy/scipy) + ffmpeg at `/usr/bin/ffmpeg`. No third-party DSP road.

## §II — THE CHAIN, STAGES IN ORDER, WITH PARAMETERS

1. **M/S decomposition.** M = (L+R)/2, S = (L−R)/2, full-track FFT domain for the frequency-dependent stages.
2. **Frequency-dependent side widening.** Side gain g(f): **1.00 at and below 150 Hz** (raised-cosine ramp), rising to **1.55 at 3,000 Hz**, flat above. Lows keep unity side gain — centered, mono/radiator safe by construction; width is bought in the mids/highs only.
3. **Near-field two-radiator virtualization (complementary cross-feed).** Each channel receives the other channel delayed **0.30 ms**, scaled **0.25**, spectrally shaped HRTF-style: head-shadow shelf **−6 dB** above a 1,200 Hz shoulder (full by 8 kHz) + pinna lift **+2 dB** centred at 4,500 Hz (0.7-octave gaussian). Named honestly in the code: shelf-and-lift shaping fitted to the rig, not a measured HRTF convolution.
4. **Side-channel decorrelation.** First-order allpass cascade on the side channel only, coefficients **a = (0.35, −0.28, 0.22)** — magnitude exactly 1 at every frequency, phase dispersed. **Kept gentle, and said so:** three sections, |a| ≤ 0.35, so the image loosens without turning phasy or smearing transients.
5. **Sparse early reflections (depth).** Per-channel tap sets, mutually offset: L taps at **11 / 19 / 27 ms** (gains 0.045 / 0.038 / 0.030), R taps at **13 / 22 / 31 ms** (same gains). Three taps a side, summed gain 0.113, no tail synthesized.
6. **Loudness law — measure-and-correct with true-peak limiting** (the method, printed as the brief requires): ffmpeg loudnorm analysis **of the rendered float file** → 4×-oversampled lookahead brick-wall limiter (1 ms lookahead, ~50 ms release, channel-linked, envelope clamped to the required gain) set to the ceiling **minus the gain still to come** → loudnorm re-analysis → exact computed gain to −14.0 LUFS → oversampled true-peak verification with a bounded residue micro-trim. Final verification is a fresh loudnorm analysis of the **delivered** file (§IV).

## §III — DELIVERABLES

Into `~/workspace/your_files/`:

| File | Content |
|---|---|
| `stereo-barrier-A-master-as-is.wav` | Source master as-is (PCM at its own 48 kHz / 24-bit depth) |
| `stereo-barrier-A-master-as-is.mp3` | A encoded MP3, **exactly 320,000 bps** (verified by ffprobe) |
| `stereo-barrier-B-tritonal-chain.wav` | Full track through stages 1–6, 48 kHz / 24-bit |
| `stereo-barrier-B-tritonal-chain.mp3` | B encoded MP3, **exactly 320,000 bps** (verified by ffprobe) |

Full-track processing was computationally feasible and was done whole — no excerpt anywhere. Machine measurements: `measurements.json` in this folder.

## §IV — MEASUREMENTS (ALL FROM THE DELIVERED FILES)

LUFS / true peak by ffmpeg loudnorm (`print_format=json`) on the delivered WAVs; correlation, M/S ratios, RMS, centroids computed from the delivered files' own samples. M/S ratio = side energy ÷ mid energy per band (mid/high seam at 4 kHz is this bench's printed choice).

| Measure | A — master as-is | B — tritonal chain | Δ |
|---|---|---|---|
| Integrated loudness | **−13.62 LUFS** | **−14.30 LUFS** | law seat −14.0; B within ±0.5 |
| True peak | **−6.42 dBTP** | **−1.02 dBTP** | ceiling −1.0 respected |
| Interchannel correlation | 0.870 | 0.909 | **+0.039** |
| M/S ratio, low (<150 Hz) | 0.00505 | 0.00247 | ×0.49 (−3.1 dB) |
| M/S ratio, mid (150 Hz–4 kHz) | 0.1122 | 0.0827 | ×0.74 (−1.3 dB) |
| M/S ratio, high (>4 kHz) | 0.0530 | 0.1543 | **×2.91 (+4.6 dB)** |
| RMS left / right | 0.1621 / 0.1634 | 0.1567 / 0.1555 | — |
| Spectral centroid L / R (Hz) | 2778 / 2770 | 2678 / 2688 | ≈ −95 Hz |

Stage-6 trail for B (from the run log): chain output measured −12.68 LUFS pre-norm; limiter ceiling +0.32 dBTP (ceiling minus the −1.32 dB of pending gain); post-limit −12.66 LUFS; gain −1.34 dB; residue micro-trim −0.289 dB; delivered and re-measured at **−14.30 LUFS / −1.02 dBTP**.

## §V — THE HONEST SEATS (PRINTED ONCE, PLAINLY)

**What the chain measurably does.** It nearly triples the high band's side-to-mid energy ratio (×2.91) — the region where the widening ramp reaches full gain, the allpass decorrelation bites, and the cross-feed's head-shadow shelf is too weak to cancel side. It pushes the low band further toward centre (×0.49), as designed: bass the two small radiators cannot use stays mono-safe. It adds a sparse, decorrelated reflection field and a shaped cross-feed at near-field delay. Its spectral centre of gravity sits ≈95 Hz lower, the shelf's and reflections' combined colour.

**What it measurably does not do.** The mid band's M/S energy ratio *fell* (×0.74) and global interchannel correlation *rose* (+0.039), despite the ×1.55 side-gain ramp. The cause is in the chain's own arithmetic and is printed, not smoothed: the stage-3 cross-feed, exactly as briefed, adds each channel's shaped copy to the other — in the side channel that is a *subtraction* of a filtered side copy, and in the band where the head-shadow shelf still passes (the mids) it cancels more side energy than stages 2 and 4 add. Cross-feed trades raw side energy for interaural placement cues; the meter that counts only energy reads that trade as narrowing. Whether the *perceived* image widened is not a question these meters can answer.

**The sentence, as ordered:** perceived spatial expansion over a two-radiator near-field rig is not discrete multichannel Atmos — the founder's ear is the final gate on whether the barrier moved. No claim beyond the measurements is made anywhere in this report.

## §VI — PARTINGS AND THE STRIKE HISTORY (MARKED, NEVER VANISHED)

No stage of the brief was omitted or reordered. Implementation choices inside the brief's seats, printed: stage 6's method is **measure-and-correct with true-peak limiting** (not ffmpeg's two-pass loudnorm render); the mid/high measurement seam is 4 kHz (the brief fixed only the low seam at 150 Hz).

The bench struck four times before the deliverable stood; each parting is recorded in the code at its seat:

- **Strike 1** — stage 5 fed its taps from the mono sum: the mono energy flooded the mid (mid M/S 0.112 → 0.077, correlation 0.870 → 0.912) and a flat ceiling trim cost the loudness law a full dB (B landed −15.08 LUFS). Measurements preserved as `measurements-strike1.json`.
- **Strike 2** — per-channel offset taps fixed stage 5; the limiter's release smoothing rode over narrow peaks, forcing a −0.887 dB blanket trim. Its measurement pass was then killed silently under shared-memory pressure from parallel benches; no measurements of strike 2 exist and none are claimed.
- **Strike 3** — died in stage 1 under the same memory pressure.
- **Strike 4 (the deliverable)** — the limiter envelope is clamped pointwise to the required gain (residue trim fell to −0.289 dB), the whole chain runs float32/complex64 with spectra freed as measured, and the run was carried by a runtime-tracked background job to completion: B at −14.30 LUFS / −1.02 dBTP, both MP3s at exactly 320,000 bps.

---

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

93 — Live, Love, and let Love, Live.

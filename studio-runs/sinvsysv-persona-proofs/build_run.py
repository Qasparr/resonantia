# 93
# ---------------------------------------------------------------------
# build_run.py -- the SINVSYSV persona proof renders: the sworn
# phrase sung by all seven voiced seats of REBIS SINVSYSV on the
# BANK road, measured note by note, plus VOCALIS's Korean face
# struck on the PIECED road, plus the sheet that precedes them.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Written II day of December, Anno V:xii e.n. (2026 e.v.), under the Method of Science, Aim of Religion -- Scientific Illuminism
#
# Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.
#
# MECHANISM: three steps, in the house's standing order.
#   STEP 1 -- THE SHEET: the SWORN PHRASE of
#     resonance.studio.persona is written as ABC notation
#     (sworn-phrase.abc) at a stated tempo (quarter = 0.5 s,
#     Q:1/4=120), then engraved with lilypond via abc2ly when
#     the tools stand on the host; the disposition (struck or
#     the exact coordinate of the wall) is recorded either way.
#     Sheets before audio: no render starts before the sheet
#     file exists on disk.
#   STEP 2 -- BANK RENDERS: for each seat in the roster order,
#     spec = persona.spec_for(seat) and
#     resonance.studio.diffsinger.render(spec, run_dir/seat),
#     sequentially. A seat whose render raises is recorded as a
#     wall (the error text, whole) and the run continues with
#     the remaining seats. Every number reported is MEASURED
#     from the struck files, never read off the spec's
#     intentions:
#       * asked vs realized seconds: the spec's asked total
#         (max line offset + asked line duration) against
#         diffsinger.measure_wav on the assembly WAV.
#       * per-note pitch: each note's window is placed on the
#         assembly by the manifest's realized line timings
#         (line offset + within-line position scaled by
#         rendered/asked), the steady centre (middle 50%) is
#         read by autocorrelation (f0_autocorr -- the
#         fundamental; the coordinate is stated below), and
#         the error is stated in cents against the seat's
#         spec midi (already register-shifted). A note whose
#         centre cannot be placed inside the assembly is
#         counted unaligned, never interpolated.
#       * register check: the median of (realized -
#         written-unshifted) in cents over the aligned notes,
#         where written-unshifted = spec midi minus the seat's
#         register offset. Expectation: about -1200 for M
#         seats, about 0 for F seats; the measured number is
#         printed, not the expectation.
#       * vibrato: where the bridge saved F0 tracks (f0/ under
#         the seat dir; saved only when pitch_path is engaged),
#         the L3 sustained note's track is read over its steady
#         span (middle 50% of the voiced run), detrended by a
#         ~150 ms moving average, and depth is read as
#         sqrt(2)*RMS of the 3-8 Hz band signal (the
#         vocal_exam pitch-path judge's own amplitude law)
#         with the rate at the band's spectral peak; the raw
#         detrended peak-to-peak/2 rides beside it. For
#         RSV-T1 (no pitch_path, hence no saved F0) the
#         staircase is reported instead: the realized .ds
#         note steps at the boundaries, and "vibrato: none by
#         construction", cross-checked by the per-note audio
#         reads already in hand.
#       * the Nine seating ledger: the manifest's own totals
#         (stations + dispositions), copied, not recomputed.
#   STEP 3 -- THE PIECED PROOF (road = PIECED): VOCALIS's
#     Korean face. The bank holds no Korean, so the phrase
#     노래해 (노/래/해) is pieced from the translation
#     pronouncer's per-syllable MP3s fetched from the ordinary
#     public surface, no account (translate_tts, client=tw-ob).
#     Each fetch is inventoried (bytes + SHA-256, first 12
#     hex). Each unit is decoded to WAV (ffmpeg), trimmed to
#     its voiced steady portion by an energy gate (frame RMS
#     at 20% of the unit's peak frame; bounds printed),
#     measured for F0 by autocorrelation (the fundamental --
#     see the MEASUREMENT COORDINATE below), rate-shifted by
#     plain resampling to its target note (노 midi 69, 래
#     midi 72, 해 midi 71, at the 440-based frame
#     f = 440*2**((m-69)/12)), trimmed/padded (centre) to
#     0.5 s, joined with 15 ms equal-gain crossfades, and the
#     assembly loudness-normalized to RMS 0.100 (-20.0 dBFS)
#     and written with stdlib wave + numpy only. Measured:
#     per-unit realized F0 vs target (cents, read back off the
#     finished assembly's unit windows), seam jumps (max
#     |delta sample| at each join vs the median interior
#     |delta sample| of the units), total duration. If ANY
#     fetch or decode step fails, the failure coordinate is
#     printed, the pieced proof is marked FALLBACK (not
#     struck), and no other road is substituted silently.
#   STEP 4 -- THE REPORT: measurements.json (every figure at
#     full precision) and RUN-REPORT.md (thelemic header, the
#     Jung line, the figures at the instrument's print
#     precision: cents to 1 decimal, seconds to 3).
#
# Tolerances (the fourth element): cents are printed to
# 0.1, seconds to 0.001, and no figure is rounded before its
# median is taken. A measurement that cannot be made honestly
# is reported as a count of the unmeasurable, never as an
# invented number.
#
# MEASUREMENT COORDINATE -- THE PITCH ROAD (arbitrated on the
# bench before this run's figures were struck): the first
# strike read pitch by fourier.dominant_frequency, which
# returns the STRONGEST PARTIAL, not the fundamental. On these
# bank voices the second partial dominates: every M seat
# printed a spurious +1200 cents and a register of ~0, while
# the bridge's own emitted F0 tracks prove the conditioning
# pitch was the shifted line (RSV-1 L1 emitted median 260.2 Hz
# against the shifted line's 220/261.6/246.9/293.7/261.6). A
# synthetic control (220 Hz fundamental at 0.4 under a 440 Hz
# partial at 1.0) reads 440.0 by dominant frequency and 220.0
# by autocorrelation. Every pitch figure in this run is
# therefore an AUTOCORRELATION read of the note's steady
# centre (f0_autocorr below), confidence-gated at 0.30: a
# window under the gate is counted UNALIGNED, never read by
# force. The Fourier seat keeps its own office (spectrum,
# floor, band energy); the fundamental is the autocorrelation
# seat's.
# ---------------------------------------------------------------------

import hashlib
import json
import math
import subprocess
import sys
import urllib.parse
import wave
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO))

from resonance.studio import diffsinger as ds  # noqa: E402
from resonance.studio import fourier  # noqa: E402
from resonance.studio import persona as pm  # noqa: E402

SEATS = ["RSV-1", "RSV-2", "RSV-3", "RSV-4", "RSV-5",
         "RSV-T1", "RSV-T2"]
SR_PIECE = 44100            # the pieced assembly's rate
PIECE_RMS_TARGET = 0.100    # -20.0 dBFS RMS, stated, not hidden
PIECE_UNIT_S = 0.5
PIECE_XFADE_S = 0.015


def log(msg):
    print(f"[sinvsysv-persona-proofs] {msg}", flush=True)


# ---------------------------------------------------------------------
# Small WAV road (stdlib wave + numpy), shared by the measures.
# ---------------------------------------------------------------------

def read_wav_mono(path):
    """(samples float64 mono in [-1,1], sample_rate) off a WAV."""
    with wave.open(str(path), "rb") as w:
        sr = w.getframerate()
        ch = w.getnchannels()
        sw = w.getsampwidth()
        raw = w.readframes(w.getnframes())
    if sw == 2:
        a = np.frombuffer(raw, dtype="<i2").astype(np.float64) / 32768
    elif sw == 4:
        a = np.frombuffer(raw, dtype="<i4").astype(np.float64) / 2**31
    elif sw == 1:
        a = (np.frombuffer(raw, dtype=np.uint8).astype(np.float64)
             - 128) / 128
    else:
        raise ValueError(f"{path}: unsupported sample width {sw}")
    if ch > 1:
        a = a.reshape(-1, ch).mean(axis=1)
    return a, sr


def write_wav_mono(path, samples, sr):
    """Write float mono samples as PCM_16 with stdlib wave."""
    pcm = np.clip(samples, -1.0, 1.0)
    pcm = (pcm * 32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(pcm.tobytes())


def f0_autocorr(x, sr, fmin=50.0, fmax=1200.0):
    """(fundamental Hz, confidence) by normalized autocorrelation.

    MECHANISM: Hann-window the segment, autocorrelate by FFT,
    normalize by the zero-lag value, step past the zero-lag
    lobe to its first local minimum, and take the strongest
    peak in the lawful lag range [sr/fmax, sr/fmin], refined
    by parabolic interpolation. Confidence is the normalized
    autocorrelation at the chosen lag (1.0 = perfectly
    periodic). Returns (None, 0.0) for a silent or too-short
    segment. This is the pitch road for every figure in this
    run -- see the MEASUREMENT COORDINATE in the header.
    """
    x = np.asarray(x, dtype=np.float64)
    x = x - x.mean()
    if len(x) < 512 or np.max(np.abs(x)) < 1e-4:
        return None, 0.0
    xw = x * np.hanning(len(x))
    n = 1
    while n < 2 * len(xw):
        n *= 2
    spec = np.fft.rfft(xw, n)
    r = np.fft.irfft(spec * np.conj(spec), n)[:len(xw)]
    if r[0] <= 0:
        return None, 0.0
    r = r / r[0]
    lo = max(1, int(sr / fmax))
    hi = min(len(r) - 1, int(sr / fmin))
    d = lo
    while d < hi and r[d] > r[d + 1]:
        d += 1
    lag = d + int(np.argmax(r[d:hi + 1]))
    conf = float(r[lag])
    if 0 < lag < len(r) - 1:
        a, b, c = r[lag - 1], r[lag], r[lag + 1]
        den = a - 2 * b + c
        shift = 0.5 * (a - c) / den if den != 0 else 0.0
    else:
        shift = 0.0
    return sr / (lag + shift), conf


def cents(hz, target_hz):
    return 1200.0 * math.log2(hz / target_hz)


def midi_hz(midi):
    return 440.0 * 2.0 ** ((float(midi) - 69.0) / 12.0)


def median(xs):
    xs = sorted(xs)
    n = len(xs)
    if n == 0:
        return None
    return xs[n // 2] if n % 2 else 0.5 * (xs[n // 2 - 1] + xs[n // 2])


# ---------------------------------------------------------------------
# STEP 1 -- THE SHEET.
# ---------------------------------------------------------------------

ABC_TEXT = """X:1
T:Sworn Phrase -- SINVSYSV Persona Proofs
C:REBIS SINVSYSV (persona layer, resonance.studio.persona)
M:4/4
L:1/4
Q:1/4=120
K:C
V:1
% L1 aki no uta -- midis 69 72 71 74 72, quarters of 0.5 s at Q=120
A c' B d' c' |
% L2 umi no koe -- midis 67 69 71 72 71
G A B c' B |
% L3 ei -- one note, midi 69, held 1.4 s = 2.8 quarters (14/5)
A14/5 z7/5 |
"""


def step_sheet():
    """Write sworn-phrase.abc; try the lilypond engraving.

    Returns the sheet disposition dict. The ABC states its
    tempo in the header (Q:1/4=120, so a quarter reads 0.5 s
    and the L3 hold of 14/5 quarters reads 1.4 s).
    """
    abc_path = HERE / "sworn-phrase.abc"
    abc_path.write_text(ABC_TEXT, encoding="utf-8")
    log(f"sheet: {abc_path.name} written ({abc_path.stat().st_size} B)")
    disp = {"abc": "sworn-phrase.abc", "tempo": "Q:1/4=120 "
            "(quarter = 0.5 s; L3 hold 14/5 quarters = 1.4 s)",
            "pdf": None, "engraving": None}
    ly_path = HERE / "sworn-phrase.ly"
    pdf_path = HERE / "sworn-phrase-sheet.pdf"
    try:
        r1 = subprocess.run(["abc2ly", str(abc_path), "-o",
                             str(ly_path)],
                            capture_output=True, text=True,
                            timeout=120)
        if r1.returncode != 0 or not ly_path.exists():
            disp["engraving"] = (
                "WALL at abc2ly: exit "
                f"{r1.returncode}: {(r1.stderr or r1.stdout)[-400:]}")
            log(disp["engraving"])
            return disp
        r2 = subprocess.run(["lilypond", "-o",
                             str(HERE / "sworn-phrase-sheet"),
                             str(ly_path)],
                            capture_output=True, text=True,
                            timeout=300, cwd=str(HERE))
        if r2.returncode == 0 and pdf_path.exists():
            disp["pdf"] = "sworn-phrase-sheet.pdf"
            disp["engraving"] = (
                f"STRUCK: abc2ly + lilypond, "
                f"{pdf_path.stat().st_size} bytes")
        else:
            disp["engraving"] = (
                "WALL at lilypond: exit "
                f"{r2.returncode}: {(r2.stderr or r2.stdout)[-400:]}")
    except FileNotFoundError as exc:
        disp["engraving"] = f"WALL: tool absent on host: {exc}"
    except subprocess.TimeoutExpired as exc:
        disp["engraving"] = f"WALL: engraving timed out: {exc}"
    log(f"sheet: {disp['engraving']}")
    return disp


# ---------------------------------------------------------------------
# STEP 2 -- measurement machinery for one struck BANK render.
# ---------------------------------------------------------------------

def measure_notes(samples, sr, spec, manifest):
    """Per-note pitch reads off the assembly, by realized timing.

    MECHANISM: the manifest carries each line's offset, asked
    seconds and rendered seconds. A note's assembly window is
    offset + (its asked position within the line) scaled by
    rendered/asked; the read is f0_autocorr over the window's
    steady centre (middle 50%) -- the fundamental, not the
    strongest partial (see the header's MEASUREMENT
    COORDINATE). Returns (per_note rows, n_aligned). A note
    whose centre falls outside the assembly, under 30 ms, or
    under the 0.30 confidence gate is UNALIGNED.
    """
    by_id = {r["id"]: r for r in manifest["lines"]}
    rows, aligned = [], 0
    for line in spec["lines"]:
        mrow = by_id.get(line["id"])
        if mrow is None:
            continue
        asked = mrow["asked_s"]
        scale = (mrow["rendered_s"] / asked) if asked else 1.0
        t = 0.0
        for note in line["notes"]:
            start = mrow["offset_s"] + t * scale
            dur = note["dur"] * scale
            t += note["dur"]
            c0 = start + 0.25 * dur
            cdur = 0.5 * dur
            i0, i1 = int(round(c0 * sr)), int(round((c0 + cdur) * sr))
            target = midi_hz(note["midi"])
            if cdur < 0.03 or i0 < 0 or i1 > len(samples) or i1 - i0 < 256:
                rows.append({"line": line["id"], "midi": note["midi"],
                             "state": "UNALIGNED"})
                continue
            hz, conf = f0_autocorr(samples[i0:i1], sr)
            if hz is None or conf < 0.30:
                rows.append({"line": line["id"], "midi": note["midi"],
                             "state": "UNALIGNED",
                             "reason": f"autocorr confidence "
                                       f"{conf:.2f} under the 0.30 gate"})
                continue
            aligned += 1
            rows.append({"line": line["id"], "midi": note["midi"],
                         "target_hz": round(target, 4),
                         "measured_hz": round(hz, 4),
                         "conf": round(conf, 3),
                         "cents": round(cents(hz, target), 2)})
    return rows, aligned


def measure_vibrato_f0(seat_dir, line_id):
    """Vibrato off a saved F0 track for one sustained line.

    MECHANISM: the emitted track (f0/<line>.f0.npy, hop 512 at
    44.1 kHz) over the steady span (middle 50% of the voiced
    run): cents against the span median, detrended by a 13-
    frame (~150 ms) moving average; depth = sqrt(2)*RMS of
    the 3-8 Hz band signal (the vocal_exam judge's law) and
    also the detrended peak-to-peak/2; rate = the band's
    spectral peak. Returns None when no track stands.
    """
    path = seat_dir / "f0" / f"{line_id}.f0.npy"
    if not path.exists():
        return None
    f0 = np.load(path).astype(np.float64)
    voiced = f0 > 0
    if voiced.sum() < 40:
        return {"line": line_id, "state": "UNMEASURABLE",
                "reason": "voiced run too short for a sworn read"}
    idx = np.where(voiced)[0]
    s, e = idx[0], idx[-1] + 1
    seg = f0[s:e]
    n = len(seg)
    a, b = n // 4, n - n // 4
    steady = seg[a:b]
    steady = steady[steady > 0]
    if len(steady) < 30:
        return {"line": line_id, "state": "UNMEASURABLE",
                "reason": "steady span too short"}
    hop_s = 512.0 / 44100.0
    c = 1200.0 * np.log2(steady / np.median(steady))
    k = 13
    trend = np.convolve(c, np.ones(k) / k, mode="same")
    detr = (c - trend) * np.hanning(len(c))
    spec = np.fft.rfft(detr)
    freqs = np.fft.rfftfreq(len(c), hop_s)
    band = (freqs >= 3.0) & (freqs <= 8.0)
    band_spec = np.where(band, spec, 0.0)
    band_sig = np.fft.irfft(band_spec, len(c))
    depth = float(np.sqrt(2.0) * np.sqrt(np.mean(band_sig ** 2)))
    peak_i = int(np.argmax(np.where(band, np.abs(spec), 0.0)))
    raw = c - trend
    return {"line": line_id, "state": "MEASURED",
            "depth_cents_band": round(depth, 2),
            "depth_cents_p2p_half": round(
                float((np.max(raw) - np.min(raw)) / 2.0), 2),
            "rate_hz": round(float(freqs[peak_i]), 2),
            "steady_frames": int(len(steady)),
            "steady_s": round(len(steady) * hop_s, 4)}


def staircase_of(seat_dir):
    """The realized .ds note steps, for the proof seat's record."""
    path = seat_dir / "sequence-realized.ds"
    if not path.exists():
        return None
    segs = json.loads(path.read_text(encoding="utf-8"))
    out = []
    name2midi = {}
    base = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
    for seg in segs:
        midis = []
        for tok in seg["note_seq"].split():
            letter = tok[0]
            rest = tok[1:]
            sharp = rest.startswith("#")
            if sharp:
                rest = rest[1:]
            octv = int(rest)
            m = base[letter] + (1 if sharp else 0) + (octv + 1) * 12
            midis.append(m)
            name2midi[tok] = m
        steps = [midis[i + 1] - midis[i] for i in range(len(midis) - 1)]
        out.append({"text": seg["text"], "note_seq": seg["note_seq"],
                    "midis": midis, "steps_semitones": steps})
    return out


def measure_seat(seat_id, seat_dir, spec, manifest):
    """All Step-2 measurements for one struck render."""
    entry = pm.persona(seat_id)
    asm_path = seat_dir / manifest["assembly"]["file"]
    samples, sr = read_wav_mono(asm_path)
    asked_total = max(ln["offset"] + sum(n["dur"] for n in ln["notes"])
                      for ln in spec["lines"])
    realized_total = ds.measure_wav(asm_path)["duration_s"]
    rows, aligned = measure_notes(samples, sr, spec, manifest)
    good = [r for r in rows if "cents" in r]
    med_abs = median([abs(r["cents"]) for r in good])
    # Register: realized against the WRITTEN (unshifted) line --
    # cents_vs_written = cents_vs_shifted + offset*100.
    off = entry["register_offset_semitones"]
    reg = median([r["cents"] + off * 100.0 for r in good])
    vib = None
    if entry["pitch_path"] is not None:
        vib = measure_vibrato_f0(seat_dir, "sworn-l3")
        if seat_id == "RSV-T2":
            vib_b = measure_vibrato_f0(seat_dir, "sworn-l3b")
            vib = {"face_a_l3": vib, "face_b_l3b": vib_b,
                   "headline": vib}
    stair = staircase_of(seat_dir) if seat_id == "RSV-T1" else None
    return {
        "seat": seat_id, "name": entry["name"], "road": "BANK",
        "speaker": entry["speaker"], "gender": entry["gender"],
        "register_offset_semitones": off,
        "tempo_factor": entry["tempo_factor"],
        "pitch_path_applied": (
            "omitted (staircase)" if entry["pitch_path"] is None
            else ("True (house defaults)" if entry["pitch_path"] is True
                  else entry["pitch_path"])),
        "asked_s": round(asked_total, 4),
        "realized_s": realized_total,
        "n_notes": len(rows), "n_aligned": aligned,
        "per_note": rows,
        "median_abs_cents": (round(med_abs, 2)
                             if med_abs is not None else None),
        "register_offset_cents_measured": (round(reg, 2)
                                           if reg is not None else None),
        "vibrato": vib,
        "staircase": stair,
        "nine": manifest.get("nine"),
        "walls": manifest.get("walls", []),
        "assembly_file": manifest["assembly"]["file"],
        "assembly_measured": manifest["assembly"]["measured"],
    }


def step_bank():
    """Render all seven seats on the BANK road, measuring each."""
    results = {}
    for seat_id in SEATS:
        seat_dir = HERE / seat_id
        log(f"BANK {seat_id}: building spec")
        try:
            spec = pm.spec_for(seat_id)
            manifest = ds.render(spec, seat_dir, log=log)
        except Exception as exc:  # a wall is a result: record + go on
            wall = f"{type(exc).__name__}: {exc}"
            log(f"BANK {seat_id}: WALL -- {wall}")
            entry = pm.persona(seat_id)
            results[seat_id] = {
                "seat": seat_id, "name": entry["name"], "road": "BANK",
                "speaker": entry["speaker"], "state": "WALL",
                "wall": wall}
            continue
        m = measure_seat(seat_id, seat_dir, spec, manifest)
        m["state"] = "STRUCK"
        results[seat_id] = m
        log(f"BANK {seat_id}: asked {m['asked_s']}s realized "
            f"{m['realized_s']}s median| cents| {m['median_abs_cents']} "
            f"register {m['register_offset_cents_measured']}")
    return results


# ---------------------------------------------------------------------
# STEP 3 -- THE PIECED PROOF.
# ---------------------------------------------------------------------

PIECE_SYLLABLES = [("노", 69), ("래", 72), ("해", 71)]
TTS_URL = ("https://translate.google.com/translate_tts"
           "?ie=UTF-8&q={q}&tl=ko&client=tw-ob")


def _fetch(url, dest):
    r = subprocess.run(
        ["curl", "-s", "-f", "-A", "Mozilla/5.0", "--max-time", "60",
         url, "-o", str(dest)], capture_output=True, text=True)
    if r.returncode != 0 or not dest.exists() or dest.stat().st_size == 0:
        raise RuntimeError(
            f"curl exit {r.returncode}: {r.stderr.strip()[-300:]}")


def step_pieced():
    """Piece 노래해 from pronouncer units; measure the assembly.

    Any fetch/decode failure returns the FALLBACK record with
    its coordinate; no other road is substituted.
    """
    work = HERE / "pieced-units"
    work.mkdir(exist_ok=True)
    inventory, units = [], []
    try:
        for idx, (syl, target_midi) in enumerate(PIECE_SYLLABLES):
            url = TTS_URL.format(q=urllib.parse.quote(syl))
            mp3 = work / f"unit{idx}-{target_midi}.mp3"
            _fetch(url, mp3)
            data = mp3.read_bytes()
            inventory.append({
                "syllable": syl, "target_midi": target_midi,
                "url": url, "bytes": len(data),
                "sha256_12": hashlib.sha256(data).hexdigest()[:12]})
            log(f"PIECED fetch {syl}: {len(data)} B "
                f"sha {inventory[-1]['sha256_12']}")
            wavp = work / f"unit{idx}-{target_midi}.wav"
            r = subprocess.run(
                ["ffmpeg", "-v", "error", "-y", "-i", str(mp3),
                 "-ar", str(SR_PIECE), "-ac", "1",
                 "-c:a", "pcm_s16le", str(wavp)],
                capture_output=True, text=True)
            if r.returncode != 0 or not wavp.exists():
                raise RuntimeError(
                    f"ffmpeg decode of {syl} failed: "
                    f"{r.stderr.strip()[-300:]}")
            x, sr = read_wav_mono(wavp)
            # Energy gate: 20 ms frames, voiced at >= 20% of the
            # peak frame RMS; the steady portion is the longest
            # voiced run, its bounds printed in seconds.
            fr = int(0.020 * sr)
            nfr = len(x) // fr
            rms = np.sqrt(np.mean(
                x[:nfr * fr].reshape(nfr, fr) ** 2, axis=1))
            thr = 0.20 * float(np.max(rms))
            voiced = rms >= thr
            # The steady portion is the longest voiced run.
            runs, cur = [], 0
            for i, v in enumerate(voiced):
                if v:
                    cur += 1
                elif cur:
                    runs.append((i - cur, i))
                    cur = 0
            if cur:
                runs.append((len(voiced) - cur, len(voiced)))
            if not runs:
                raise RuntimeError(f"unit {syl}: no voiced frames "
                                   "over the energy gate")
            s_fr, e_fr = max(runs, key=lambda t: t[1] - t[0])
            s_s, e_s = s_fr * fr / sr, e_fr * fr / sr
            seg = x[int(s_s * sr):int(e_s * sr)]
            # F0 of the steady centre (middle 50%), by the
            # autocorrelation road (the header's coordinate:
            # the pronouncer voice's strongest partial is not
            # its fundamental either -- it read 411.9 / 206.0 /
            # 121.6 Hz by dominant frequency against true
            # fundamentals of ~101 / ~100 / ~91 Hz).
            c = seg[len(seg) // 4: len(seg) - len(seg) // 4]
            f0, conf = f0_autocorr(c, sr)
            if f0 is None or conf < 0.30:
                raise RuntimeError(
                    f"unit {syl}: F0 unreadable -- autocorr "
                    f"confidence {conf:.2f} under the 0.30 gate")
            target_hz = midi_hz(target_midi)
            # Rate-shift by resampling: new length = len * f0/target.
            ratio = f0 / target_hz
            n_new = max(16, int(round(len(seg) * ratio)))
            shifted = np.interp(
                np.linspace(0, len(seg) - 1, n_new),
                np.arange(len(seg)), seg)
            # Trim/pad (centre) to exactly 0.5 s.
            n_t = int(PIECE_UNIT_S * SR_PIECE)
            if len(shifted) >= n_t:
                st = (len(shifted) - n_t) // 2
                unit = shifted[st:st + n_t].copy()
            else:
                unit = np.zeros(n_t)
                st = (n_t - len(shifted)) // 2
                unit[st:st + len(shifted)] = shifted
            units.append(unit)
            inventory[-1].update({
                "decoded_s": round(len(x) / sr, 4),
                "trim_bounds_s": [round(s_s, 4), round(e_s, 4)],
                "measured_f0_hz": round(float(f0), 2),
                "target_hz": round(target_hz, 4),
                "rate_ratio": round(float(ratio), 4)})
    except Exception as exc:
        wall = f"{type(exc).__name__}: {exc}"
        log(f"PIECED: FALLBACK -- {wall}")
        return {"road": "PIECED", "state": "FALLBACK", "wall": wall,
                "inventory": inventory}
    # Assemble: 15 ms equal-gain crossfades at the two joins.
    xf = int(PIECE_XFADE_S * SR_PIECE)
    asm = units[0].copy()
    seam_at = []
    for unit in units[1:]:
        seam_at.append(len(asm) - xf)
        fade_out = np.linspace(1.0, 0.0, xf)
        fade_in = np.linspace(0.0, 1.0, xf)
        mixed = asm[-xf:] * fade_out + unit[:xf] * fade_in
        asm = np.concatenate([asm[:-xf], mixed, unit[xf:]])
    # Loudness-normalize the assembly to the stated RMS.
    rms_now = float(np.sqrt(np.mean(asm ** 2))) or 1.0
    asm = asm * (PIECE_RMS_TARGET / rms_now)
    out_path = HERE / "pieced-vocalis-ko.wav"
    write_wav_mono(out_path, asm, SR_PIECE)
    # Measure back off the finished file: per-unit F0 vs target,
    # seam jumps vs median interior |delta|.
    back, sr = read_wav_mono(out_path)
    per_unit = []
    bounds = [0]
    pos = int(PIECE_UNIT_S * SR_PIECE)
    for i in range(len(units)):
        if i:
            bounds.append(bounds[-1] + pos - xf)
    bounds.append(len(back))
    for i, (syl, target_midi) in enumerate(PIECE_SYLLABLES):
        s, e = bounds[i], bounds[i + 1]
        seg = back[s:e]
        # The shifted unit is a short blip centred in its
        # padded window: read the highest-energy 120 ms
        # sub-window inside the unit's span, by autocorrelation.
        win = int(0.120 * sr)
        hopw = int(0.030 * sr)
        best, best_e = None, -1.0
        for st in range(0, max(1, len(seg) - win + 1), hopw):
            cand = seg[st:st + win]
            en = float(np.sum(cand ** 2))
            if en > best_e:
                best, best_e = cand, en
        hz, conf = f0_autocorr(best, sr) if best is not None \
            else (None, 0.0)
        if hz is None or conf < 0.30:
            per_unit.append({
                "syllable": syl, "target_midi": target_midi,
                "target_hz": round(midi_hz(target_midi), 4),
                "state": "UNMEASURABLE",
                "reason": f"read-back autocorr confidence "
                          f"{conf:.2f} under the 0.30 gate"})
            continue
        per_unit.append({
            "syllable": syl, "target_midi": target_midi,
            "target_hz": round(midi_hz(target_midi), 4),
            "realized_hz": round(float(hz), 2), "conf": round(conf, 3),
            "cents": round(cents(hz, midi_hz(target_midi)), 2)})
    # Seam law, stated honestly for this construction: each
    # shifted unit is a short blip centred in a zero-padded
    # 0.5 s window, so the joins fall in padded silence. The
    # interior comparator is therefore the median |delta| over
    # the assembly's VOICED runs (gate |x| > 0.01, gaps of
    # 2000 samples or fewer merged), not over the padding --
    # a median taken over the pads would read 0 and say
    # nothing. The seam read is the max |delta| within
    # +/-20 ms of each join's centre.
    nz = np.where(np.abs(back) > 0.01)[0]
    runs = []
    if len(nz):
        start = prev = int(nz[0])
        for i in nz[1:]:
            i = int(i)
            if i - prev > 2000:
                runs.append((start, prev))
                start = i
            prev = i
        runs.append((start, prev))
    interior = []
    for a, b in runs:
        if b - a > 10:
            interior.extend(np.abs(np.diff(back[a:b])).tolist())
    med_interior = float(np.median(interior)) if interior else 0.0
    seams = []
    for j, at in enumerate(seam_at):
        c = at + xf // 2
        lo = max(0, c - int(0.020 * sr))
        hi = min(len(back) - 1, c + int(0.020 * sr))
        jump = float(np.max(np.abs(np.diff(back[lo:hi]))))
        seams.append({"join": j + 1, "at_s": round(at / sr, 4),
                      "max_abs_delta": round(jump, 6)})
    ceiling_n = int(np.sum(np.abs(back) >= 0.9999))
    result = {"road": "PIECED", "state": "STRUCK",
              "phrase": "노래해", "inventory": inventory,
              "file": "pieced-vocalis-ko.wav",
              "rms_target": PIECE_RMS_TARGET,
              "duration_s": round(len(back) / sr, 4),
              "per_unit": per_unit, "seams": seams,
              "median_interior_abs_delta": round(med_interior, 6),
              "voiced_runs_s": [[round(a / sr, 4), round(b / sr, 4)]
                                 for a, b in runs],
              "ceiling_samples": ceiling_n,
              "measured": ds.measure_wav(out_path)}
    log(f"PIECED: STRUCK {result['duration_s']}s; per-unit cents "
        f"{[u.get('cents', u.get('state')) for u in per_unit]}")
    return result


# ---------------------------------------------------------------------
# STEP 4 -- THE REPORT.
# ---------------------------------------------------------------------

def f1(x):
    return "n/a" if x is None else f"{x:.1f}"


def f3(x):
    return "n/a" if x is None else f"{x:.3f}"


def write_report(sheet, bank, pieced):
    """RUN-REPORT.md + measurements.json, figures at print precision."""
    data = {"run": "sinvsysv-persona-proofs", "sheet": sheet,
            "bank": bank, "pieced": pieced}
    (HERE / "measurements.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8")
    L = []
    L.append("# 93")
    L.append("")
    L.append("# SINVSYSV PERSONA PROOFS — RUN REPORT")
    L.append("")
    L.append("Authorship attributed exclusively to Johnathan "
             "'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, "
             "Without Prejudice)")
    L.append("Written II day of December, Anno V:xii e.n. "
             "(2026 e.v.)")
    L.append("Method of Science, Aim of Religion — Scientific "
             "Illuminism")
    L.append("")
    L.append("Jung credited — Psychological Types 1921 — "
             "Personality lettering system used with attestation, "
             "not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.")
    L.append("")
    L.append("## I. THE SHEET (sheets before audio)")
    L.append("")
    L.append(f"- ABC: `{sheet['abc']}` — tempo {sheet['tempo']}.")
    L.append(f"- Engraving: {sheet['engraving']}")
    L.append("")
    L.append("## II. BANK RENDERS (road = BANK, all seven seats)")
    L.append("")
    for seat_id in SEATS:
        m = bank[seat_id]
        L.append(f"### {seat_id} {m['name']} — {m.get('state')}")
        L.append("")
        if m.get("state") == "WALL":
            L.append(f"- WALL: {m['wall']}")
            L.append("")
            continue
        pp = m["pitch_path_applied"]
        pp_s = "omitted (staircase)" if pp == "omitted (staircase)" \
            else json.dumps(pp, ensure_ascii=False)
        L.append(f"- Speaker {m['speaker']} · gender {m['gender']} · "
                 f"register offset {m['register_offset_semitones']} st · "
                 f"tempo factor {m['tempo_factor']} · pitch_path: {pp_s}")
        L.append(f"- Asked {f3(m['asked_s'])} s · realized "
                 f"{f3(m['realized_s'])} s (assembly "
                 f"`{m['assembly_file']}`)")
        L.append(f"- Per-note pitch: {m['n_aligned']} of {m['n_notes']} "
                 f"notes aligned; median |cents| "
                 f"{f1(m['median_abs_cents'])}")
        cents_list = [r["cents"] for r in m["per_note"] if "cents" in r]
        L.append(f"  - per-note cents (aligned, in order): "
                 f"{[round(c, 1) for c in cents_list]}")
        L.append(f"- Register check: median (realized − written) "
                 f"{f1(m['register_offset_cents_measured'])} cents "
                 f"(expectation ≈ "
                 f"{m['register_offset_semitones'] * 100} for this seat)")
        vib = m["vibrato"]
        if m["seat"] == "RSV-T1":
            L.append("- Vibrato: none by construction (pitch_path "
                     "omitted — the staircase). Realized .ds steps:")
            for row in (m["staircase"] or []):
                L.append(f"  - {row['note_seq']} → midis {row['midis']}, "
                         f"steps {row['steps_semitones']} st")
        elif isinstance(vib, dict) and vib.get("headline"):
            h = vib["headline"]
            if h.get("state") == "MEASURED":
                L.append(f"- Vibrato (L3, F0 track): depth "
                         f"{f1(h['depth_cents_band'])} cents (band law; "
                         f"raw p2p/2 {f1(h['depth_cents_p2p_half'])}), "
                         f"rate {h['rate_hz']:.1f} Hz over "
                         f"{f3(h['steady_s'])} s steady")
            else:
                L.append(f"- Vibrato (L3, F0 track): {h}")
            if "face_b_l3b" in vib and vib["face_b_l3b"]:
                hb = vib["face_b_l3b"]
                if hb.get("state") == "MEASURED":
                    L.append(f"- Vibrato (L3b face B, F0 track): depth "
                             f"{f1(hb['depth_cents_band'])} cents, rate "
                             f"{hb['rate_hz']:.1f} Hz")
        elif isinstance(vib, dict) and vib.get("state") == "MEASURED":
            L.append(f"- Vibrato (L3, F0 track): depth "
                     f"{f1(vib['depth_cents_band'])} cents (band law; "
                     f"raw p2p/2 {f1(vib['depth_cents_p2p_half'])}), "
                     f"rate {vib['rate_hz']:.1f} Hz")
        else:
            L.append(f"- Vibrato: {vib}")
        nine = m["nine"] or {}
        L.append(f"- Nine ledger: stations "
                 f"{json.dumps(nine.get('stations', {}), ensure_ascii=False)}"
                 f" · dispositions "
                 f"{json.dumps(nine.get('dispositions', {}), ensure_ascii=False)}")
        for w in m["walls"]:
            L.append(f"- Wall (manifest): {w}")
        L.append("")
    L.append("## III. THE PIECED PROOF (road = PIECED) — VOCALIS, "
             "Korean face: 노래해")
    L.append("")
    if pieced.get("state") == "FALLBACK":
        L.append(f"- FALLBACK (not struck). Coordinate: {pieced['wall']}")
        for u in pieced.get("inventory", []):
            L.append(f"  - fetched before the wall: {u['syllable']} "
                     f"{u['bytes']} B sha256[0:12]={u['sha256_12']}")
    else:
        L.append(f"- STRUCK: `{pieced['file']}`, duration "
                 f"{f3(pieced['duration_s'])} s, normalized to RMS "
                 f"{pieced['rms_target']} "
                 f"(measured RMS {pieced['measured']['rms']}, peak "
                 f"{pieced['measured']['peak_dbfs']} dBFS).")
        L.append("- Unit inventory (fetch → trim → shift):")
        for u in pieced["inventory"]:
            L.append(f"  - {u['syllable']} → midi {u['target_midi']}: "
                     f"{u['bytes']} B, sha256[0:12]={u['sha256_12']}; "
                     f"decoded {f3(u['decoded_s'])} s, voiced trim "
                     f"[{f3(u['trim_bounds_s'][0])}, "
                     f"{f3(u['trim_bounds_s'][1])}] s; unit F0 "
                     f"{u['measured_f0_hz']:.1f} Hz → target "
                     f"{u['target_hz']:.1f} Hz (rate ratio "
                     f"{u['rate_ratio']})")
        L.append("- Realized per-unit pitch (read off the assembly):")
        for u in pieced["per_unit"]:
            if "cents" in u:
                L.append(f"  - {u['syllable']}: realized "
                         f"{u['realized_hz']:.1f} Hz vs target "
                         f"{u['target_hz']:.1f} Hz = "
                         f"{f1(u['cents'])} cents")
            else:
                L.append(f"  - {u['syllable']}: UNMEASURABLE — "
                         f"{u.get('reason')}")
        L.append(f"- Seams: median voiced-interior |Δsample| "
                 f"{pieced['median_interior_abs_delta']:.6f} "
                 f"(voiced runs "
                 f"{pieced.get('voiced_runs_s')}); joins: "
                 + "; ".join(
                     f"join {s['join']} at {f3(s['at_s'])} s max |Δ| "
                     f"{s['max_abs_delta']:.6f}"
                     for s in pieced["seams"])
                 + " -- the joins fall in the units' zero-padded "
                   "tails (each shifted unit is a short blip "
                   "centred in its 0.5 s window), so the seam "
                   "jump is 0 by the pad's construction, read "
                   "against the voiced interior beside it.")
        if pieced.get("ceiling_samples"):
            L.append(f"- Peak coordinate: RMS normalization to "
                     f"{pieced['rms_target']} drove the assembly "
                     f"peak to full scale; "
                     f"{pieced['ceiling_samples']} sample(s) sit "
                     f"at the PCM ceiling (peak "
                     f"{pieced['measured']['peak']} ).")
    L.append("")
    L.append("## IV. TOLERANCES")
    L.append("")
    L.append("Cents printed to 0.1, seconds to 0.001; medians taken "
             "before rounding. Pitch reads are autocorrelation "
             "fundamentals over each note's steady centre (middle "
             "50%), windows placed by the manifest's realized line "
             "timings, confidence-gated at 0.30. Coordinate: the "
             "Fourier seat's dominant frequency reads the strongest "
             "partial, not the fundamental, on these voices -- its "
             "first strike printed a spurious +1200 cents on every "
             "M seat, arbitrated against the bridge's emitted F0 "
             "tracks (RSV-1 L1 median 260.2 Hz = the shifted line) "
             "and a synthetic control (220.0 Hz by autocorrelation "
             "where dominant read 440.0). Unaligned notes are "
             "counted, never interpolated.")
    L.append("")
    L.append("93 — Live, Love, and let Love, Live.")
    (HERE / "RUN-REPORT.md").write_text("\n".join(L) + "\n",
                                        encoding="utf-8")
    log("report: RUN-REPORT.md + measurements.json written")


def main():
    sheet = step_sheet()
    bank = step_bank()
    pieced = step_pieced()
    write_report(sheet, bank, pieced)
    log("DONE")


if __name__ == "__main__":
    main()

# 93 -- Live, Love, and let Love, Live.

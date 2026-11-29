# 93
# ---------------------------------------------------------------------
# pitch_path.py -- P-1: the continuous pitch-path seat for the
# DiffSinger vocal road (Missing-Piece Sweep §VIII, entry P-1).
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# Written XXIX day of November, Dies Solis, Sol in 7° 38'
# Sagittarius (247° 38' ecliptical), Luna in 19° 51' Leo
# (139° 51' ecliptical), Moon 10 / Day 3 of 28,
# Anno V:xii e.n. (2026 e.v.), under the Method of Science, Aim
# of Religion -- Scientific Illuminism.
#
# MECHANISM: the vocal road this seat repairs was stepwise --
# diffsinger.build_line() enters one MIDI integer per phoneme,
# and render_diffsinger Stage 3 computed the F0 handed to the
# acoustic model and the vocoder DIRECTLY from that stepwise
# MIDI (_f0 = 440*2**((midi-69)/12)): a staircase with
# instantaneous jumps at phoneme boundaries, no glide, no
# overshoot, no vibrato (Sweep §VI.7 -- the code address of the
# "robotic" verdict). This module replaces the staircase, WHEN
# ENGAGED by the spec/job key "pitch_path", with a continuous
# path on the DiffSinger frame grid (hop 512 at 44.1 kHz,
# dt = 11.61 ms/frame):
#   * GLIDES: phoneme/note targets are joined in the cents
#     domain by smoothstep glides centred on the boundary.
#     The glide duration is set per transition class by a
#     portamento time constant (vowel->vowel longest,
#     consonant-involved shorter, rest-crossing none), and is
#     STRETCHED whenever the slew law requires it: a glide of
#     |delta| cents over D frames peaks at 1.5*|delta|/D
#     cents/frame (the smoothstep's maximum slope), so D is
#     raised until that peak respects the bound below.
#   * OVERSHOOT: at each glide's arrival the path overshoots
#     the target by OVERSHOOT_FRAC of the glide's interval
#     (capped), decaying with OVERSHOOT_TAU_S -- the throat
#     arriving slightly past the note and settling, stated as
#     a phrase-level arrival transient, not a decoration.
#   * VIBRATO: on vowel phonemes sustained at least
#     VIBRATO_MIN_SUSTAIN_S, a sinusoid at VIBRATO_RATE_HZ and
#     VIBRATO_DEPTH_CENTS with the 120 ms onset ramp the
#     arpeggio road's humanize_contour() already uses
#     (resonance/vocal.py) -- throats do not vibrate from the
#     first cycle.
#   * ATTACK SCOOPS: at each voiced run's onset (line start or
#     after a rest), the path approaches from SCOOP_CENTS
#     below with SCOOP_TAU_S -- humanize_contour()'s scoop law,
#     adapted to this grid.
#   * SLEW LIMITER (the sworn guarantee): after construction,
#     a final pass over each voiced run caps every frame-to-
#     frame step at BOUND_CENTS_PER_FRAME. The construction
#     already respects the bound; the limiter is the seat's
#     sworn word that no arithmetic slip can break it.
#
# THE STATED BOUND (the judge in vocal_exam.py carries the
# same numbers, and the tests assert they agree):
#   BOUND_CENTS_PER_FRAME = 100.0 cents/frame at hop 512 /
#   44.1 kHz. Rests are unvoiced (F0 = 0) and stand outside
#   the bound; the step INTO a rest and OUT of it is a
#   voicing edge, not a pitch jump.
#
# DOCTRINE -- ENGAGEMENT LAW: this seat is engaged only by
# the "pitch_path" key (a spec key in diffsinger.render(),
# carried through the bridge job). With the key absent, the
# bridge computes the staircase exactly as before and every
# prior render stays byte-for-byte what it was. This module
# is pure NumPy and deterministic (no randomness anywhere:
# vibrato phase starts at each sustained vowel's onset), so
# it is importable by the system interpreter for tests AND
# loadable by path by the lab bridge, which knows no package.
#
# DOCTRINE -- WHAT THIS SEAT IS NOT: it does not retime
# phonemes (the duration model owns frames), does not touch
# voicing/tension (the variance model owns those curves),
# and does not claim the founder's ear. It claims exactly
# its sworn figures, measured by vocal_exam's pitch-path
# judge: continuity within the bound, vibrato present where
# the law says it must be.
# ---------------------------------------------------------------------

import numpy as np

SR = 44100
HOP = 512
DT = HOP / SR                      # 0.01161 s per frame

# The sworn bound and the vibrato law, stated once here; the
# vocal_exam judge restates them and the tests assert the two
# statements agree, so a silent loosening on either side fails.
BOUND_CENTS_PER_FRAME = 100.0
VIBRATO_RATE_HZ = 5.5
VIBRATO_DEPTH_CENTS = 30.0
VIBRATO_MIN_SUSTAIN_S = 0.30
VIBRATO_RAMP_S = 0.12              # 120 ms onset ramp

# Glide portamento time constants per transition class: the
# glide's nominal duration is ~3*tau (a smoothstep spanning
# three time constants reads as an exponential-class glide
# at this grid), before the slew law stretches it.
TAU_VOWEL_VOWEL_S = 0.030          # vowel -> vowel: sung glide
TAU_CONSONANT_S = 0.018            # a consonant touches either side
OVERSHOOT_FRAC = 0.06              # of the glide interval
OVERSHOOT_CAP_CENTS = 25.0
OVERSHOOT_TAU_S = 0.045
SCOOP_CENTS = 70.0                 # humanize_contour()'s scoop
SCOOP_TAU_S = 0.030

DEFAULT_PARAMS = {
    "bound_cents_per_frame": BOUND_CENTS_PER_FRAME,
    "tau_vowel_vowel_s": TAU_VOWEL_VOWEL_S,
    "tau_consonant_s": TAU_CONSONANT_S,
    "overshoot_frac": OVERSHOOT_FRAC,
    "overshoot_cap_cents": OVERSHOOT_CAP_CENTS,
    "overshoot_tau_s": OVERSHOOT_TAU_S,
    "vibrato_rate_hz": VIBRATO_RATE_HZ,
    "vibrato_depth_cents": VIBRATO_DEPTH_CENTS,
    "vibrato_min_sustain_s": VIBRATO_MIN_SUSTAIN_S,
    "vibrato_ramp_s": VIBRATO_RAMP_S,
    "scoop_cents": SCOOP_CENTS,
    "scoop_tau_s": SCOOP_TAU_S,
}


def _smoothstep(u):
    """The C1 glide kernel: 3u^2 - 2u^3 on [0, 1]."""
    u = np.clip(u, 0.0, 1.0)
    return u * u * (3.0 - 2.0 * u)


def build_pitch_path(ph_midi, ph_frames, is_vowel, is_rest,
                     params=None):
    """Build the continuous F0 path for one built line.

    Inputs are per-phoneme, on the bridge's own grid:
      ph_midi:   the score pitch per phoneme (0 = rest phoneme)
      ph_frames: the duration model's realized frame count
                 per phoneme (the path NEVER retimes these)
      is_vowel:  True where the phoneme is a vowel of its tongue
      is_rest:   True where the phoneme is SP/AP
    Returns {"f0": Hz per frame (0 on rests), "midi": the
    continuous MIDI-float path per frame (the variance model's
    pitch input when engaged), "stats": the seat's own count
    of what it did -- glides by class, overshoots, vibrato
    spans, scoops -- so the manifest can confess the work}.
    """
    p = dict(DEFAULT_PARAMS)
    if params:
        unknown = set(params) - set(DEFAULT_PARAMS)
        if unknown:
            raise ValueError(
                f"pitch_path: unknown params {sorted(unknown)}")
        p.update(params)
    bound = float(p["bound_cents_per_frame"])
    n_ph = len(ph_midi)
    if not (len(ph_frames) == len(is_vowel) == len(is_rest)
            == n_ph):
        raise ValueError("pitch_path: per-phoneme inputs "
                         "disagree in length")
    frames = np.asarray(ph_frames, dtype=np.int64)
    T = int(frames.sum())
    if T == 0:
        return {"f0": np.zeros(0), "midi": np.zeros(0),
                "stats": {"frames": 0}}
    # Per-frame phoneme index and per-frame target (cents are
    # carried as MIDI float * 100; the path is built there).
    ph_of_frame = np.repeat(np.arange(n_ph), frames)
    bounds = np.concatenate([[0], np.cumsum(frames)])
    target = np.repeat(
        np.asarray(ph_midi, dtype=np.float64), frames)
    voiced = target > 0
    cents = target * 100.0
    path = cents.copy()

    stats = {"frames": T, "glides_vowel_vowel": 0,
             "glides_consonant": 0, "overshoots": 0,
             "vibrato_spans": 0, "scoops": 0}

    # ---- Glides + overshoot at every in-run target change --
    # A transition lives at a phoneme boundary where both sides
    # are voiced and the target changes. Rest-crossings get no
    # glide: the run breaks, and the next run opens with a scoop.
    for j in range(1, n_ph):
        b = int(bounds[j])           # first frame of phoneme j
        if b <= 0 or b >= T:
            continue
        prev_midi = float(ph_midi[j - 1])
        this_midi = float(ph_midi[j])
        if prev_midi <= 0 or this_midi <= 0:
            continue                 # a rest edge: no glide
        delta = (this_midi - prev_midi) * 100.0
        if delta == 0.0:
            continue
        vv = bool(is_vowel[j - 1]) and bool(is_vowel[j])
        tau = (p["tau_vowel_vowel_s"] if vv
               else p["tau_consonant_s"])
        stats["glides_vowel_vowel" if vv
              else "glides_consonant"] += 1
        # Nominal duration ~3*tau; the slew law then stretches
        # it until the smoothstep's peak slope (1.5*|delta|/D)
        # respects the bound.
        D = max(2, int(round(3.0 * tau / DT)))
        D_slew = int(np.ceil(1.5 * abs(delta) / bound))
        D = max(D, D_slew)
        lo = max(0, b - D // 2)
        hi = min(T, lo + D)
        lo = max(0, hi - D)          # keep D frames if possible
        u = (np.arange(lo, hi) - lo + 0.5) / D
        glide = (prev_midi * 100.0
                 + delta * _smoothstep(u))
        # Only the glide's own span is rewritten, and only
        # where the frames on both sides are voiced (a rest
        # inside the span keeps its silence).
        span_voiced = voiced[lo:hi]
        path[lo:hi] = np.where(span_voiced, glide, path[lo:hi])
        # Overshoot: arrival transient past the target,
        # decaying from the glide's end.
        over = float(np.clip(p["overshoot_frac"] * delta,
                             -p["overshoot_cap_cents"],
                             p["overshoot_cap_cents"]))
        if over != 0.0:
            stats["overshoots"] += 1
            n_over = int(round(3.0 * p["overshoot_tau_s"] / DT))
            for k in range(n_over):
                f = hi + k
                if f >= T or not voiced[f]:
                    break
                path[f] += over * np.exp(
                    -k * DT / p["overshoot_tau_s"])

    # ---- Vibrato on sustained vowels + scoops at run onsets -
    # Voiced runs are read off the TARGET (voicing is the
    # score's, not the path's). A scoop opens every run.
    runs = []
    i = 0
    while i < T:
        if voiced[i]:
            j = i
            while j < T and voiced[j]:
                j += 1
            runs.append((i, j))
            i = j
        else:
            i += 1
    for (s, e) in runs:
        stats["scoops"] += 1
        n_scoop = int(round(3.0 * p["scoop_tau_s"] / DT))
        for k in range(min(n_scoop, e - s)):
            path[s + k] -= p["scoop_cents"] * np.exp(
                -k * DT / p["scoop_tau_s"])
    for j in range(n_ph):
        if not is_vowel[j] or is_rest[j] or ph_midi[j] <= 0:
            continue
        s, e = int(bounds[j]), int(bounds[j + 1])
        dur_s = (e - s) * DT
        if dur_s < p["vibrato_min_sustain_s"]:
            continue
        stats["vibrato_spans"] += 1
        t = np.arange(e - s) * DT
        ramp = np.clip(t / p["vibrato_ramp_s"], 0.0, 1.0)
        path[s:e] += (p["vibrato_depth_cents"]
                      * np.sin(2 * np.pi
                               * p["vibrato_rate_hz"] * t)
                      * ramp)

    # ---- The slew limiter: the sworn guarantee -------------
    # Within each voiced run, no frame-to-frame step exceeds
    # the bound. Construction already honours it; this pass
    # makes the honour mechanical rather than argued.
    for (s, e) in runs:
        for f in range(s + 1, e):
            step = path[f] - path[f - 1]
            if step > bound:
                path[f] = path[f - 1] + bound
            elif step < -bound:
                path[f] = path[f - 1] - bound

    midi_path = path / 100.0
    f0 = np.where(voiced,
                  440.0 * 2 ** ((midi_path - 69.0) / 12.0), 0.0)
    return {"f0": f0.astype(np.float64),
            "midi": midi_path.astype(np.float64),
            "stats": stats}


def staircase_f0(ph_midi, ph_frames):
    """The prior road, stated in one place for the A/B: F0
    computed directly from the stepwise per-phoneme MIDI,
    0 on rests -- exactly render_diffsinger's old Stage 3."""
    midi_frames = np.repeat(
        np.asarray(ph_midi, dtype=np.float64),
        np.asarray(ph_frames, dtype=np.int64))
    return np.where(midi_frames > 0,
                    440.0 * 2 ** ((midi_frames - 69) / 12), 0.0)


# 93 -- Live, Love, and let Love, Live.

# 93
# ---------------------------------------------------------------------
# waveguide.py -- P-2: the waveguide string/body seat (Missing-Piece
# Sweep §VIII, entry P-2; physics at §III.9 and §III.8).
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# Written XXIX day of November, Dies Solis, Sol in 7° 38'
# Sagittarius (247° 38' ecliptical), Luna in 19° 51' Leo
# (139° 51' ecliptical), Moon 10 / Day 3 of 28,
# Anno V:xii e.n. (2026 e.v.), under the Method of Science, Aim
# of Religion -- Scientific Illuminism.
#
# MECHANISM -- THE PATH IS THE COMPUTATION: the d'Alembert
# solution of the 1-D wave equation writes the string's motion
# as two TRAVELLING waves, y(x,t) = y+(t - x/c) + y-(t + x/c).
# This seat computes exactly that: two delay lines per
# polarisation, one per direction of travel, closed into a loop
# by the two terminations. The nut reflects with inversion and
# no loss (the losses are lumped at the bridge, Smith's
# discipline). The bridge reflection carries, in order:
#   * an ALLPASS DISPERSION stage (first-order allpass, the
#     stiffness term: its group delay falls with frequency, so
#     high partials run sharp -- the inharmonicity of a stiff
#     string, measured in this module's own reports);
#   * a one-pole LOWPASS LOSS FILTER (the distributed loss of
#     the string, lumped: per-partial decay is SET BY DESIGN --
#     the loop gain is solved so the fundamental's decay equals
#     the spec's t60_s exactly under the filter's own magnitude
#     response, and every other partial's design decay is the
#     same formula read at that partial's frequency);
#   * a TUNING ALLPASS (first-order allpass whose phase delay at
#     the fundamental supplies the fractional remainder of the
#     period, so the loop's total phase at f0 is 2*pi BY
#     CONSTRUCTION, not by integer rounding of the delay lines);
#   * the BODY FEEDBACK term (below).
# The two delay lines have unequal lengths when the period's
# parity requires it -- the string does not care which end
# holds the odd sample; the tuning allpass absorbs the rest.
#
# EXCITATION -- A POSITIONED PLUCK: the lines are loaded with
# the plucked string's initial condition, in two parts whose
# mode weights BOTH obey the pluck-position law
# sin(n*pi*x_pluck/L) of Sweep §III.8:
#   * the triangular displacement of a string pulled aside at
#     x_pluck and released (mode weights ~ sin(n*pi*x/L)/n^2);
#   * a localised BURST (a Gaussian bump centred at x_pluck,
#     width 2% of the string -- the finger's finite contact),
#     whose weight grows with velocity: a harder pluck is a
#     brighter pluck. Its mode weights are the same sin law
#     times the bump's own spectrum.
# Pluck at L/2 therefore suppresses every even partial; pluck
# at L/4 suppresses partials 4, 8, 12, ... -- the sworn test
# measures both, and the demo's spectra show the L/4 notches.
#
# THE BODY -- COUPLED MODES AT THE BRIDGE: a bank of modal
# resonators (RBJ bandpass biquads, 0 dB peak gain, centre
# frequencies and bandwidths stated in DEFAULT_BODY_MODES --
# this desk's guitar-class body, an approximation stated, not
# a measured instrument) is driven by the bridge wave. Its
# summed output is (a) radiated into the output at body_level
# and (b) fed back into the string loop at the bridge point
# through the coupling gain -- the bridge admittance Y_b(w)
# of §III.8 in lumped form: the string loses energy into the
# body, and the body pushes back.
#
# TWO POLARISATIONS, TWO-STAGE DECAY: a real string vibrates
# in two planes. The vertical plane couples hard to the body
# through the bridge; the horizontal couples weakly. This seat
# runs both: polarisation A at the design decay, polarisation
# B at t60/pol_ratio and with the stronger body feedback. The
# struck note's envelope is the sum of two decays -- fast
# early, slow late -- which is the two-stage decay Fletcher &
# Rossing name, and the sworn test measures it in the
# envelope, not in the code's intentions.
#
# THE OUTPUT IS THE BRIDGE FORCE: what the body receives from
# a string is force, and the force at the bridge is the
# spatial slope of the string there -- for a travelling wave,
# slope is the time derivative. The string's contribution to
# the output is therefore d/dt of the summed bridge wave,
# normalised by 1/(2*pi*f0) so the fundamental's level is
# comparable across pitches; the body's own radiation is
# pressure-like and is added un-differentiated. This is why
# the seat's spectrum reads ~1/n where a displacement pickoff
# would read ~1/n^2 -- stated here so no reader mistakes the
# brightness for an accident.
#
# DOCTRINE -- ENGAGEMENT LAW: this seat is engaged only when
# a caller asks for it by name (strike()/render() with a spec
# dict). Nothing in pipeline.py calls it; every existing road
# is untouched and every prior render stays what it was. Pure
# NumPy; no new dependency; fully deterministic (the
# excitation is a stated shape, no noise anywhere), so a
# strike can be re-struck and re-measured identically.
#
# THE STATED BOUNDS (the sworn test in
# tests/test_studio_waveguide.py charges exactly these):
#   PITCH_BOUND_CENTS = 15.0 across the stated range
#     (MIDI 40..76, E2..E5);
#   per-partial decay within max(35% of design, 8 dB/s);
#   two-stage decay ratio inside [1.35, 3.5];
#   pluck at L/2 puts partial 2 at least 15 dB below its
#     level at pluck L/4;
#   spectral centroid across velocities 0.45/0.72/1.0 within
#     +/-20% of the median, and the partials count on the
#     same reads at least 60% of the SF2 sample road's count
#     on the same line (the transcription lab's tsf_render,
#     SSO violin) -- the sweep's killing evidence, seated as
#     a test: if the seat measured no richer than the sample
#     road, or the two-stage decay or the pluck law failed,
#     the piece would not have landed.
# ---------------------------------------------------------------------

import json
import math
from pathlib import Path

import numpy as np

SR = 48000                   # the studio rate (pipeline's TARGET_SR)
PEAK_TARGET = 0.89           # struck notes are peak-set to velocity * this

# The sworn bounds, stated once here; the tests import them,
# so neither side can loosen silently.
PITCH_BOUND_CENTS = 15.0
RANGE_MIDI = (40, 76)        # E2 .. E5, the seat's stated range
DECAY_TOL_FRAC = 0.35
DECAY_TOL_DB_S = 8.0
TWO_STAGE_BAND = (1.35, 3.5)
PLUCK_FLOOR_DB = 15.0
CENTROID_STABILITY_FRAC = 0.20
RICHNESS_FRACTION_OF_SAMPLE_ROAD = 0.60

# The body bank: (centre Hz, bandwidth Hz, gain). A guitar-
# class body's first modes -- air ~100 Hz, top plate ~190 Hz,
# and their companions -- at this desk's values. APPROXIMATION,
# STATED: these are design values for a plausible wooden body,
# not measurements of any one instrument; the coupling they
# produce (two-stage decay, bridge loading) is the physics
# under test, not the biography of a guitar.
DEFAULT_BODY_MODES = (
    (102.0, 1.4, 0.90),
    (187.0, 2.2, 0.70),
    (263.0, 3.0, 0.55),
    (348.0, 3.8, 0.40),
    (447.0, 4.6, 0.30),
    (560.0, 5.5, 0.22),
    (690.0, 6.5, 0.16),
)

DEFAULT_SPEC = {
    "midi": 57,                    # A3; or "note": "A3", or "freq_hz"
    "duration_s": 2.5,
    "velocity": 0.8,
    "pluck_position": 0.25,        # x/L, in (0, 1)
    "t60_s": 3.0,                  # design decay of the fundamental, pol A
    "loss_cutoff_hz": 12000.0,     # the loss filter's one-pole corner
    "stiffness": 0.35,             # dispersion allpass coefficient
    "body": {
        "modes": None,             # None = DEFAULT_BODY_MODES
        "coupling": 0.30,          # bridge admittance feedback gain
        "level": 0.35,             # body radiation in the output
        "pol_ratio": 3.0,          # pol B decays this many times faster
        "pol_b_level": 0.9,        # pol B's weight at the bridge
    },
}

_NOTE_BASE = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


def note_to_midi(name):
    """A note name ('A3', 'C#4', 'Eb2') to its MIDI number."""
    s = str(name).strip()
    letter = s[0].upper()
    if letter not in _NOTE_BASE:
        raise ValueError(f"waveguide: note name {name!r} not known")
    rest = s[1:]
    acc = 0
    while rest[:1] in ("#", "b"):
        acc += 1 if rest[0] == "#" else -1
        rest = rest[1:]
    octave = int(rest)
    return 12 * (octave + 1) + _NOTE_BASE[letter] + acc


def midi_to_freq(midi):
    return 440.0 * 2.0 ** ((float(midi) - 69.0) / 12.0)


def spec_freq(spec):
    """The spec's fundamental: freq_hz, else midi, else note."""
    if spec.get("freq_hz"):
        return float(spec["freq_hz"])
    if spec.get("midi") is not None:
        return midi_to_freq(spec["midi"])
    if spec.get("note"):
        return midi_to_freq(note_to_midi(spec["note"]))
    return midi_to_freq(DEFAULT_SPEC["midi"])


def full_spec(spec=None):
    """The caller's spec over the defaults, body merged likewise.

    Unknown keys are refused by name -- a spec that silently
    drops a parameter is a spec that lies in the manifest.
    """
    out = dict(DEFAULT_SPEC)
    out["body"] = dict(DEFAULT_SPEC["body"])
    if spec:
        unknown = set(spec) - set(DEFAULT_SPEC) - {"note", "freq_hz"}
        if unknown:
            raise ValueError(
                f"waveguide: unknown spec keys {sorted(unknown)}")
        for k, v in spec.items():
            if k == "body":
                bad = set(v) - set(DEFAULT_SPEC["body"])
                if bad:
                    raise ValueError(
                        f"waveguide: unknown body keys {sorted(bad)}")
                out["body"].update(v)
            else:
                out[k] = v
    return out


# ---------------------------------------------------------------------
# Filter mathematics, stated so the design can be re-derived.
# ---------------------------------------------------------------------

def _allpass_phase_delay(c, w):
    """Phase delay (samples) at radian frequency w of the
    first-order allpass H(z) = (c + z^-1)/(1 + c z^-1)."""
    z = np.exp(1j * w)
    h = (c + z ** -1) / (1.0 + c * z ** -1)
    ph = -float(np.angle(h))
    while ph < 0.0:
        ph += 2.0 * math.pi
    while ph >= 2.0 * math.pi:
        ph -= 2.0 * math.pi
    return ph / w


def _lowpass_phase_delay(b, w):
    """Phase delay (samples) of H(z) = (1-b)/(1 - b z^-1)."""
    z = np.exp(1j * w)
    h = (1.0 - b) / (1.0 - b * z ** -1)
    ph = -float(np.angle(h))
    while ph < 0.0:
        ph += 2.0 * math.pi
    while ph >= 2.0 * math.pi:
        ph -= 2.0 * math.pi
    return ph / w


def _lowpass_mag(b, w):
    """Magnitude of H(z) = (1-b)/(1 - b z^-1) at w."""
    z = np.exp(1j * w)
    return abs((1.0 - b) / (1.0 - b * z ** -1))


def _solve_allpass_for_delay(target, w):
    """The allpass coefficient whose phase delay at w is target
    samples (target in (0, 2)), by bisection -- the phase delay
    is monotonic in c, so sixty halvings are a proof, not a hope."""
    lo, hi = -0.95, 0.95
    d_lo = _allpass_phase_delay(lo, w)
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        d = _allpass_phase_delay(mid, w)
        if d_lo < _allpass_phase_delay(hi, w):
            if d < target:
                lo = mid
            else:
                hi = mid
        else:
            if d > target:
                lo = mid
            else:
                hi = mid
    return 0.5 * (lo + hi)


def _bandpass_coeffs(freq, bw):
    """RBJ bandpass (constant 0 dB peak gain) as a flat state
    list [b0, b1, b2, a1, a2] for the per-sample loop."""
    q = freq / bw
    w = 2.0 * math.pi * freq / SR
    alpha = math.sin(w) / (2.0 * q)
    cw = math.cos(w)
    a0 = 1.0 + alpha
    return [alpha / a0, 0.0, -alpha / a0,
            -2.0 * cw / a0, (1.0 - alpha) / a0]


# ---------------------------------------------------------------------
# The design: everything about a strike that is decided before
# a sample is computed, printed so a reader can re-derive it.
# ---------------------------------------------------------------------

def design(spec=None):
    """Solve a spec into the loop's working numbers.

    Returns the design record: the fundamental, the period in
    samples, the two line lengths, every filter coefficient,
    the solved loop gains, and the DESIGN DECAY TABLE -- the
    per-partial decay rates (dB/s, polarisation A) the loss
    filter's own mathematics promises, which the sworn test
    then measures the struck audio against.
    """
    spec = full_spec(spec)
    f0 = spec_freq(spec)
    if not 55.0 <= f0 <= 1200.0:
        raise ValueError(
            f"waveguide: fundamental {f0:.1f} Hz outside the "
            f"seat's working span 55..1200 Hz")
    pluck = float(spec["pluck_position"])
    if not 0.0 < pluck < 1.0:
        raise ValueError("waveguide: pluck_position must be in (0, 1)")
    period = SR / f0
    w0 = 2.0 * math.pi * f0 / SR
    b_lp = math.exp(-2.0 * math.pi
                    * float(spec["loss_cutoff_hz"]) / SR)
    stiff = float(spec["stiffness"])
    tau_lp = _lowpass_phase_delay(b_lp, w0)
    tau_disp = _allpass_phase_delay(stiff, w0)
    total = int(round(period - tau_lp - tau_disp - 1.0))
    if total < 8:
        raise ValueError("waveguide: period too short for the loop")
    rem = period - total - tau_lp - tau_disp
    c_tune = _solve_allpass_for_delay(rem, w0)
    # Loop gains solved from the spec's t60: per round trip the
    # fundamental's amplitude multiplier must be
    # 10^(-3/(f0*t60)) -- that IS -60 dB in t60 seconds at f0
    # round trips per second -- divided by the loss filter's
    # own magnitude at f0, which the filter contributes.
    body = spec["body"]
    gains = {}
    decays = {}
    for pol, t60 in (("a", float(spec["t60_s"])),
                     ("b", float(spec["t60_s"])
                      / float(body["pol_ratio"]))):
        m_target = 10.0 ** (-3.0 / (f0 * t60))
        gains[pol] = m_target / _lowpass_mag(b_lp, w0)
        table = []
        for k in range(1, 13):
            m = gains[pol] * _lowpass_mag(
                b_lp, 2.0 * math.pi * k * f0 / SR)
            table.append(round(20.0 * math.log10(m) * f0, 2))
        decays[pol] = table
    modes = body["modes"] or DEFAULT_BODY_MODES
    return {
        "f0_hz": round(f0, 4),
        "period_samples": round(period, 4),
        "line_lengths": [total // 2, total - total // 2],
        "loss_b": b_lp,
        "loss_phase_delay_at_f0": round(tau_lp, 4),
        "dispersion_coeff": stiff,
        "dispersion_phase_delay_at_f0": round(tau_disp, 4),
        "tuning_allpass_coeff": c_tune,
        "tuning_phase_delay_at_f0": round(rem, 4),
        "loop_gain_a": gains["a"],
        "loop_gain_b": gains["b"],
        "design_decay_db_per_s": decays,
        "body_modes": [list(m) for m in modes],
    }


# ---------------------------------------------------------------------
# The strike.
# ---------------------------------------------------------------------

def _pluck_shape(x, pluck, burst_weight):
    """The initial condition at string position x in [0, 1]:
    the released triangle plus the finger's localised burst.
    Both parts carry the sin(n*pi*pluck) mode law."""
    tri = x / pluck if x < pluck else (1.0 - x) / (1.0 - pluck)
    bump = math.exp(-0.5 * ((x - pluck) / 0.02) ** 2)
    return 0.5 * (tri + burst_weight * bump)


def strike(spec=None):
    """Strike one note: returns (audio, report).

    audio is a float64 buffer at SR, peak-set to
    velocity * PEAK_TARGET. The report carries the spec as
    struck, the design record, and the MEASURED reads of the
    struck buffer (see measure()) -- the manifest pattern of
    the house's other seats: numbers re-read from the sound,
    never copied from the intentions.
    """
    spec = full_spec(spec)
    d = design(spec)
    n = int(round(float(spec["duration_s"]) * SR))
    return _strike_loop(spec, d, n)


def _strike_loop(spec, d, n):
    """The per-sample traversal, cleanly stated. See strike()."""
    f0 = d["f0_hz"]
    pluck = float(spec["pluck_position"])
    vel = float(spec["velocity"])
    body = spec["body"]
    burst_w = 0.30 + 0.85 * vel
    m1, m2 = d["line_lengths"]
    stiff = d["dispersion_coeff"]
    b_lp = d["loss_b"]
    c_tune = d["tuning_allpass_coeff"]

    class Pol:
        __slots__ = ("rg", "lg", "i1", "i2", "lp", "dx", "dy",
                     "tx", "ty", "gain")

    def make_pol(gain):
        p = Pol()
        p.rg = [_pluck_shape(j / m1, pluck, burst_w) for j in range(m1)]
        p.lg = [_pluck_shape(1.0 - j / m2, pluck, burst_w)
                for j in range(m2)]
        p.i1 = p.i2 = 0
        p.lp = p.dx = p.dy = p.tx = p.ty = 0.0
        p.gain = gain
        return p

    pols = [make_pol(d["loop_gain_a"]), make_pol(d["loop_gain_b"])]
    amps = [1.0, float(body["pol_b_level"])]
    modes = []
    for freq, bw, g in d["body_modes"]:
        modes.append([_bandpass_coeffs(freq, bw), g, 0.0, 0.0, 0.0, 0.0])
    coupling = float(body["coupling"])

    bridge_wave = np.zeros(n)
    body_wave = np.zeros(n)
    fb = 0.0
    for i in range(n):
        bridge = 0.0
        for pi, p in enumerate(pols):
            a = p.rg[p.i1]         # wave arriving at the bridge
            bb = p.lg[p.i2]        # wave arriving at the nut
            bridge += amps[pi] * a
            # Dispersion allpass (stiffness).
            y = stiff * a + p.dx - stiff * p.dy
            p.dx = a
            p.dy = y
            # Loss lowpass (the lumped distributed loss).
            y = (1.0 - b_lp) * y + b_lp * p.lp
            p.lp = y
            # Tuning allpass (the fractional remainder).
            inp = y
            y = c_tune * inp + p.tx - c_tune * p.ty
            p.tx = inp
            p.ty = y
            # Bridge reflection: inversion, loop gain, and the
            # body pushing back at the bridge point. The nut
            # reflection is inversion alone.
            p.rg[p.i1] = -bb
            p.lg[p.i2] = -p.gain * y + (fb if pi == 1 else 0.5 * fb)
            p.i1 = (p.i1 + 1) % m1
            p.i2 = (p.i2 + 1) % m2
        # The body bank, driven by the bridge wave: each mode a
        # bandpass resonator state; the sum radiates and feeds
        # back (fb is read by the NEXT sample's reflections --
        # a one-sample bridge latency, stated, inaudible and
        # inside every tolerance this seat swears).
        b_out = 0.0
        for m in modes:
            (b0, b1, b2, a1, a2), g, x1, x2, y1, y2 = m
            s = b0 * bridge + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2
            m[2], m[3], m[4], m[5] = bridge, x1, s, y1
            b_out += g * s
        fb = coupling * b_out * 0.15
        bridge_wave[i] = bridge
        body_wave[i] = b_out

    # The output: bridge FORCE (the travelling wave's time
    # derivative, normalised by 1/(2*pi*f0)) plus the body's
    # pressure radiation at body level.
    force = np.gradient(bridge_wave) * (SR / (2.0 * math.pi * f0)) * 0.7
    audio = force + float(body["level"]) * 0.35 * body_wave
    peak = float(np.max(np.abs(audio))) if n else 0.0
    factor = (vel * PEAK_TARGET / peak) if peak > 0.0 else 1.0
    audio = audio * factor
    report = {
        "tool": "resonance.studio.waveguide",
        "spec": spec,
        "design": d,
        "peak_factor_applied": round(factor, 4),
        "measured": measure(audio, d),
    }
    return audio, report


def render(spec=None):
    """The caller's door, in the house idiom: strike() by name."""
    return strike(spec)


# ---------------------------------------------------------------------
# Measurement: the reads the sworn test charges, reusable by
# any caller (and by the demo's report).
# ---------------------------------------------------------------------

def measure_fundamental(buf, f0_hint, sr=SR):
    """The struck fundamental by zero-padded FFT peak with
    parabolic refinement, read over [0.05, 0.95] s (clipped to
    the buffer). Autocorrelation is NOT used: a dispersive
    string's waveform period is not its fundamental's period,
    and the bench proved the bias on this seat's own strikes
    (up to +31 cents at E5) before this estimator replaced it.
    """
    buf = np.asarray(buf, dtype=np.float64)
    i0 = int(0.05 * sr)
    i1 = min(len(buf), int(0.95 * sr))
    if i1 - i0 < 4096:
        i0, i1 = 0, len(buf)
    seg = buf[i0:i1] * np.hanning(i1 - i0)
    n_fft = 1 << 19
    s = np.abs(np.fft.rfft(seg, n_fft))
    fr = np.fft.rfftfreq(n_fft, 1.0 / sr)
    i = int(np.argmin(np.abs(fr - f0_hint)))
    j = i - 8 + int(np.argmax(s[max(0, i - 8):i + 9]))
    y0, y1, y2 = s[j - 1], s[j], s[j + 1]
    denom = y0 - 2.0 * y1 + y2
    frac = 0.5 * (y0 - y2) / denom if denom else 0.0
    return float(fr[j] + frac * (fr[1] - fr[0]))


def partial_amplitudes(buf, f0, kmax=12, t0=0.05, t1=0.45, sr=SR):
    """Harmonic partial amplitudes in one window. The search
    around each k*f0 spans +/-4% because the seat's partials
    are dispersive (stretched sharp); a read that looks only
    at exact harmonics would miss the very stiffness the seat
    exists to carry."""
    buf = np.asarray(buf, dtype=np.float64)
    seg = buf[int(t0 * sr):int(t1 * sr)]
    seg = seg * np.hanning(len(seg))
    s = np.abs(np.fft.rfft(seg))
    fr = np.fft.rfftfreq(len(seg), 1.0 / sr)
    out = []
    for k in range(1, kmax + 1):
        lo = int(np.argmin(np.abs(fr - k * f0 * 0.96)))
        hi = int(np.argmin(np.abs(fr - k * f0 * 1.04)))
        out.append(float(s[lo:hi + 1].max()))
    return np.array(out)


def partial_decays(buf, f0, kmax=6, t_start=0.30, t_end=1.80,
                   win=0.25, hop=0.125, sr=SR):
    """Per-partial decay rates (dB/s): windowed partial
    amplitudes fitted linearly in dB. The fit starts at
    t_start, after the fast polarisation has spent itself, so
    the read charges polarisation A's design table."""
    ts, amps = [], []
    t = t_start
    while t + win <= t_end + 1e-9:
        ts.append(t + win / 2.0)
        amps.append(partial_amplitudes(buf, f0, kmax, t, t + win, sr))
        t += hop
    ts = np.array(ts)
    amps = np.array(amps)
    slopes = []
    for k in range(kmax):
        db = 20.0 * np.log10(np.maximum(amps[:, k], 1e-12))
        slopes.append(float(np.polyfit(ts, db, 1)[0]))
    return np.array(slopes)


def envelope_slopes(buf, sr=SR):
    """Two-stage decay read: RMS envelope (25 ms hops) fitted
    in dB over an EARLY window [0.05, 0.30] s and a LATE
    window [1.00, 2.00] s (clipped to the buffer's span).
    Returns (early_db_per_s, late_db_per_s, ratio)."""
    buf = np.asarray(buf, dtype=np.float64)
    hop_n = int(0.025 * sr)
    m = len(buf) // hop_n
    env = np.array([np.sqrt(np.mean(buf[i * hop_n:(i + 1) * hop_n] ** 2))
                    for i in range(m)])
    t = np.arange(m) * 0.025
    db = 20.0 * np.log10(np.maximum(env, 1e-9))

    def fit(a, b):
        sel = (t >= a) & (t <= b)
        return float(np.polyfit(t[sel], db[sel], 1)[0])

    dur = len(buf) / sr
    early = fit(0.05, min(0.30, 0.2 * dur))
    late = fit(min(1.00, 0.45 * dur), min(2.00, 0.85 * dur))
    ratio = (early / late) if late else None
    return early, late, ratio


def spectral_reads(buf, f0, sr=SR):
    """The lab's reads on one strike: partials count (harmonic
    peaks above -50 dB of the fundamental, k = 1..39, the
    inharmonicity-aware search) and spectral centroid, both
    over [0.05, 0.45] s."""
    amps = partial_amplitudes(buf, f0, 39, 0.05, 0.45, sr)
    count = int(np.sum(amps > amps[0] * 10.0 ** (-50.0 / 20.0)))
    seg = buf[int(0.05 * sr):int(0.45 * sr)]
    seg = seg * np.hanning(len(seg))
    s = np.abs(np.fft.rfft(seg))
    fr = np.fft.rfftfreq(len(seg), 1.0 / sr)
    centroid = float(np.sum(fr * s) / np.sum(s)) if np.sum(s) else 0.0
    return {"partials_above_-50db": count,
            "centroid_hz": round(centroid, 1)}


def measure(buf, d, sr=SR):
    """Every measured read of one struck buffer, in one record."""
    f0 = d["f0_hz"]
    f_meas = measure_fundamental(buf, f0, sr)
    cents = 1200.0 * math.log2(f_meas / f0) if f_meas > 0 else None
    dec = partial_decays(buf, f0, sr=sr) \
        if len(buf) / sr >= 1.9 else None
    early, late, ratio = envelope_slopes(buf, sr)
    peak = float(np.max(np.abs(buf))) if len(buf) else 0.0
    rms = float(np.sqrt(np.mean(buf ** 2))) if len(buf) else 0.0
    return {
        "duration_s": round(len(buf) / sr, 4),
        "peak_dbfs": round(20 * math.log10(peak), 2) if peak else None,
        "rms_dbfs": round(20 * math.log10(rms), 2) if rms else None,
        "fundamental_hz": round(f_meas, 2),
        "fundamental_cents_error": None if cents is None
        else round(cents, 1),
        "partial_decay_measured_db_per_s":
            None if dec is None else [round(x, 1) for x in dec],
        "partial_decay_design_db_per_s":
            d["design_decay_db_per_s"]["a"][:6],
        "envelope_early_db_per_s": round(early, 1),
        "envelope_late_db_per_s": round(late, 1),
        "two_stage_ratio": None if ratio is None else round(ratio, 2),
        "spectral": spectral_reads(buf, f0, sr),
    }


# ---------------------------------------------------------------------
# The demonstration run: strikes across pitch, velocity, and
# pluck position, struck and measured into one folder.
# ---------------------------------------------------------------------

DEMO_STRIKES = (
    {"label": "a2-pluck-quarter", "midi": 45, "pluck_position": 0.25},
    {"label": "a3-pluck-quarter", "midi": 57, "pluck_position": 0.25},
    {"label": "a3-pluck-half", "midi": 57, "pluck_position": 0.5},
    {"label": "a3-pluck-eighth", "midi": 57, "pluck_position": 0.125},
    {"label": "a3-soft", "midi": 57, "velocity": 0.45},
    {"label": "a3-hard", "midi": 57, "velocity": 1.0},
    {"label": "e2-low", "midi": 40, "pluck_position": 0.25},
    {"label": "e5-high", "midi": 76, "pluck_position": 0.25},
)


def build_demo(out_dir):
    """Strike DEMO_STRIKES into out_dir with a measured report.

    WAVs are struck through eightoeight.write_wav (the house
    striker, 24-bit, peak-set) from buffers already peak-set
    by strike() -- the factor is confessed in the report.
    """
    from .eightoeight import write_wav
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    entries = []
    for s in DEMO_STRIKES:
        spec = {k: v for k, v in s.items() if k != "label"}
        buf, report = strike(spec)
        factor = write_wav(out / f"{s['label']}.wav", buf)
        report = dict(report)
        report["label"] = s["label"]
        report["file"] = f"{s['label']}.wav"
        report["wav_peak_factor_applied"] = round(factor, 4)
        entries.append(report)
    manifest = {
        "tool": "resonance.studio.waveguide",
        "label": ("P-2 demonstration strikes: a plucked string "
                  "computed as two travelling waves per "
                  "polarisation, closed through a modal body "
                  "at the bridge. No samples; every note is a "
                  "new event at its own pitch, velocity, and "
                  "pluck position."),
        "sr": SR,
        "stated_bounds": {
            "pitch_bound_cents": PITCH_BOUND_CENTS,
            "decay_tolerance": "max(35% of design, 8 dB/s)",
            "two_stage_ratio_band": list(TWO_STAGE_BAND),
            "pluck_floor_db": PLUCK_FLOOR_DB,
        },
        "entries": entries,
    }
    (out / "REPORT.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2),
        encoding="utf-8")
    lines = ["# WAVEGUIDE P-2 -- DEMONSTRATION REPORT", ""]
    for e in entries:
        m = e["measured"]
        lines.append(
            f"- {e['label']}: f0 design {e['design']['f0_hz']} Hz, "
            f"measured {m['fundamental_hz']} Hz "
            f"({m['fundamental_cents_error']} cents); "
            f"two-stage ratio {m['two_stage_ratio']}; "
            f"partials > -50 dB: "
            f"{m['spectral']['partials_above_-50db']}; "
            f"centroid {m['spectral']['centroid_hz']} Hz")
    (out / "REPORT.md").write_text("\n".join(lines) + "\n",
                                   encoding="utf-8")
    return manifest


# ---------------------------------------------------------------------
# The CLI, in the studio idiom:
#   python3 -m resonance.studio.waveguide strike [--midi 57]
#       [--param k=v ...] [--out strike.wav]
#   python3 -m resonance.studio.waveguide demo --out DIR
# ---------------------------------------------------------------------

def _coerce(value):
    for cast in (int, float):
        try:
            return cast(value)
        except ValueError:
            pass
    if value.lower() in ("true", "false"):
        return value.lower() == "true"
    return value


def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(
        prog="resonance.studio.waveguide",
        description="P-2: the waveguide string/body seat -- a "
                    "plucked string as two travelling waves per "
                    "polarisation through a coupled modal body.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("strike", help="strike one note")
    p.add_argument("--midi", type=int)
    p.add_argument("--note")
    p.add_argument("--out")
    p.add_argument("--param", action="append", default=[],
                   help="spec override k=v, repeatable")
    p = sub.add_parser("demo", help="strike the demonstration run")
    p.add_argument("--out", required=True)
    args = ap.parse_args(argv)
    if args.cmd == "demo":
        manifest = build_demo(args.out)
        print(json.dumps(manifest, ensure_ascii=False, indent=2))
        return 0
    if args.cmd == "strike":
        spec = {}
        if args.midi is not None:
            spec["midi"] = args.midi
        if args.note:
            spec["note"] = args.note
        for kv in args.param:
            k, _, v = kv.partition("=")
            spec[k] = _coerce(v)
        buf, report = strike(spec)
        if args.out:
            from .eightoeight import write_wav
            write_wav(args.out, buf)
            report = dict(report)
            report["file"] = args.out
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0
    return 2


if __name__ == "__main__":
    import sys
    sys.exit(main())

# 93 -- Live, Love, and let Love, Live.

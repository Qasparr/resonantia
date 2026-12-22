# 93
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
# SINVSYSV seat: RSV-5 VOCALIS (Talking / Singing).
# "Jung credited — Psychological Types 1921 — Personality lettering
# system used with attestation, not theft. REBIS SINVSYSV builds
# upon Jung + SINVSYSV."
"""resonance/studio/voice_changer.py -- the unified voice changer.

MECHANISM: one preset surface composing seats that already stood
apart -- vocal.formant_preserving_shift (formants stay home),
pitch.shift.pitch_shift (formants ride, the chipmunk/mask tell,
labelled as such), ring modulation (robot sidebands, exact
arithmetic), debuzz + add_presence (whisper approximation).
No new DSP is invented; the gain is one door, one report, one
gate. Inputs: mono (N,) or channels-first (C,N) float audio, sr.
Outputs: same shape, float64, plus a report dict naming every
stage applied and its honest limit. Tolerances: identity is
bit-exact; length never changes; peak is soft-capped at 0.999
only when a preset would exceed it (confessed in the report).

DOCTRINE: a preset is a desk-built instrument, not a persona.
It does not clone, identify, or impersonate any singer; the
founder's ear is the final gate on whether any preset sounds
like anything worth keeping. Unknown presets refuse with
reasoning, proof, and lift (2026-12-14 gate law).
"""
import numpy as np

from resonance.pitch.shift import pitch_shift
from resonance.vocal import add_presence, debuzz, formant_preserving_shift

__all__ = ["PRESETS", "change_voice", "preset_report"]

# MECHANISM: preset table is data, not code paths -- each entry
# names its stages so the report can print them verbatim.
PRESETS = {
    "identity": {"stages": [], "limit": "bit-exact passthrough"},
    "deep": {"stages": [("formant_shift", -4.0)],
             "limit": "formants re-seated approximately (vocal.py)"},
    "bright": {"stages": [("formant_shift", 4.0)],
               "limit": "formants re-seated approximately (vocal.py)"},
    "chipmunk": {"stages": [("naive_shift", 7.0)],
                 "limit": "formants ride with pitch -- the tell, on purpose"},
    "mask": {"stages": [("naive_shift", -7.0)],
             "limit": "formants ride with pitch -- the tell, on purpose"},
    "robot": {"stages": [("ring_mod", 30.0), ("debuzz", 0.3)],
              "limit": "ring-mod sidebands at +/-30 Hz; intelligibility is the ear's call"},
    "whisper": {"stages": [("debuzz", 0.6), ("presence", -30.0)],
                "limit": "approximation only -- no excitation replacement; voiced pitch remains"},
}


def preset_report(name):
    """Report for one preset; unknown names gate with proof."""
    if name not in PRESETS:
        raise ValueError(
            f"voice_changer: unknown preset {name!r}. Reasoning: "
            f"only seated presets run, nothing is improvised. "
            f"Proof: PRESETS keys are {sorted(PRESETS)}. Lift: "
            f"name a seated preset, or seat a new one in PRESETS "
            f"with its stages and limit printed.")
    p = PRESETS[name]
    return {"preset": name, "stages": [list(s) for s in p["stages"]],
            "limit": p["limit"], "tier": "desk-built instrument; "
            "founder's ear is the final gate"}


def _ring_mod(x, sr, carrier_hz):
    # MECHANISM: y = x * cos(2*pi*fc*t), per channel, same carrier
    # phase both channels so the stereo image never splits.
    t = np.arange(x.shape[-1]) / float(sr)
    return x * np.cos(2.0 * np.pi * carrier_hz * t)


def change_voice(x, sr, preset="identity"):
    """Apply a preset. Returns (audio, report); shape preserved."""
    report = preset_report(preset)  # gates unknown names first
    x = np.asarray(x, dtype=np.float64)
    if x.ndim not in (1, 2) or x.size == 0:
        raise ValueError(
            f"voice_changer: need non-empty (N,) or (C,N), got "
            f"{x.shape}. Reasoning: shape law of the vocal wing. "
            f"Proof: vocal.py seats are channels-first. Lift: "
            f"reshape to (N,) or (C,N).")
    if sr <= 0:
        raise ValueError(f"voice_changer: sr must be > 0, got {sr}")
    y = x.copy()
    for stage, arg in PRESETS[preset]["stages"]:
        if stage == "formant_shift":
            y = formant_preserving_shift(y, sr, arg)
        elif stage == "naive_shift":
            y = (pitch_shift(y, sr, arg) if y.ndim == 1 else
                 np.stack([pitch_shift(ch, sr, arg) for ch in y]))
        elif stage == "ring_mod":
            y = _ring_mod(y, sr, arg)
        elif stage == "debuzz":
            y = debuzz(y, sr, amount=arg)
        elif stage == "presence":
            y = add_presence(y, sr, level_db=arg)
    y = np.asarray(y, dtype=np.float64)
    # MECHANISM: length law -- every seat preserves length; assert
    # by construction, trim/pad confessed if a seat ever parts.
    if y.shape != x.shape:
        report["shape_parting"] = [list(x.shape), list(y.shape)]
        out = np.zeros_like(x)
        n = min(x.shape[-1], y.shape[-1])
        out[..., :n] = y[..., :n]
        y = out
    peak = float(np.max(np.abs(y))) if y.size else 0.0
    report["peak_before_cap"] = peak
    if peak > 0.999:  # soft cap, confessed -- never silent clipping
        y = y * (0.999 / peak)
        report["capped_to"] = 0.999
    return y, report


# 93 — Live, Love, and let Love, Live.

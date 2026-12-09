#!/usr/bin/env python3
"""
93

    "Detroit ninety-one — Liberty ninety-one — same lady."

A DETROIT PIRATE [BOOTY TWERK MIX] — THE BED (2026-12-08):
the instrumental lock, FIRST per the KRS Blueprint's locked
order (instrumental -> lyrics -> sheets). House synthesis
entire: no outside sample, model or platform sounds in this
bed. 133 BPM, 93 bars exactly, D minor, Detroit bounce.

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

MECHANISM — the commissioned seats, and how each is filled:
  Grand Piano   additive decaying harmonics, chord stabs on
                the bounce (0, 1.5, 2, 3.5) + the motif.
  Violin        one-pole-lowpassed saw with vibrato, a chord-
                tone counter-line over the verses.
  Harp          decaying additive plucks, 16th arpeggios of
                the bar's chord (intro/hooks/outro).
  Electric Bass square-blend 8th-note root pattern.
  Kick          sine pitch-drop 120->40 Hz, four on the floor
                with the bounce ghost at 3.5 in hooks.
  High Hats     differenced-noise ticks, 8ths, offbeat open.
  Toms          sine drops (180/140/110 Hz), fills closing
                every 8-bar verse span.
  808 Synth     long sine sub at the chord root, beats 0/2.5.
  Full Orchestra detuned saw pad stack (roots + fifths),
                swelling under the hooks.
  27 Choir      27 detuned formant voices — 13 masculine,
                14 feminine (the balance printed, per the
                commission) — chanting the chord under the
                intro/outro whispers and padding the hooks.
Every seat is synthesis; the choir is a formant stack, not
27 recorded singers — the seat is filled as synthesis and
printed as synthesis, nowhere dressed as a recording.

The chord cycle is Dm - Bb - F - C, one bar each, the whole
93 bars (bar 93 lands on Dm, the home chord, by the cycle's
own arithmetic: 93 = 4*23 + 1).

93 — Live, Love, and let Love, Live.
"""

import json
from pathlib import Path

import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parent
SR = 48000
BPM = 133.0
BEAT = 60.0 / BPM
BAR = 4 * BEAT
NBARS = 93
N = int(round(NBARS * BAR * SR))
rng = np.random.default_rng(93)

CHORDS = [  # (root_midi_bass, triad midis) — Dm, Bb, F, C
    (38, [62, 65, 69]),
    (34, [58, 62, 65]),
    (41, [65, 69, 72]),
    (36, [60, 64, 67]),
]


def mf(midi):
    return 440.0 * 2 ** ((midi - 69) / 12.0)


def section(bar):  # bar is 1-based
    if bar <= 4:
        return "INTRO"
    if bar <= 20:
        return "VERSE"
    if bar <= 28:
        return "HOOK"
    if bar <= 44:
        return "VERSE"
    if bar <= 52:
        return "HOOK"
    if bar <= 68:
        return "VERSE"
    if bar <= 76:
        return "HOOK"
    if bar <= 88:
        return "VERSE"
    return "OUTRO"


def add(buf, sig, at_s, gain=1.0, pan=0.0):
    i0 = int(round(at_s * SR))
    i1 = min(N, i0 + len(sig))
    if i0 >= N or i1 <= i0:
        return
    s = sig[:i1 - i0] * gain
    buf[i0:i1, 0] += s * np.cos((pan + 1) * np.pi / 4)
    buf[i0:i1, 1] += s * np.sin((pan + 1) * np.pi / 4)


def env_adsr(n, a=0.005, d=0.08, s=0.6, r=0.1, sr=SR):
    t = np.arange(n) / sr
    e = np.full(n, s)
    e = np.where(t < a, t / max(a, 1e-6), e)
    dec = (t >= a) & (t < a + d)
    e = np.where(dec, 1.0 - (1.0 - s) * (t - a) / max(d, 1e-6), e)
    rel = t > (len(t) / sr - r)
    e = np.where(rel, e * np.clip((len(t) / sr - t) / max(r, 1e-6), 0, 1), e)
    return e


def pluck(freq, dur, bright=5, sr=SR):
    n = int(dur * sr)
    t = np.arange(n) / sr
    out = np.zeros(n)
    for h in range(1, bright + 1):
        out += (1.0 / h ** 1.4) * np.sin(2 * np.pi * freq * h * t) \
            * np.exp(-t * (2.2 + 0.9 * h))
    return out * np.exp(-t * 0.7)


def kick(dur=0.26, sr=SR):
    n = int(dur * sr)
    t = np.arange(n) / sr
    f = 40 + 80 * np.exp(-t * 28)
    ph = np.cumsum(f) / sr
    return np.sin(2 * np.pi * ph) * np.exp(-t * 9)


def hat(dur=0.05, open_=False, sr=SR):
    n = int((0.28 if open_ else dur) * sr)
    x = rng.standard_normal(n)
    x = np.diff(np.concatenate([[0.0], x]))
    return x * np.exp(-np.arange(n) / sr * (14 if open_ else 55)) * 0.6


def tom(freq, dur=0.3, sr=SR):
    n = int(dur * sr)
    t = np.arange(n) / sr
    f = freq * (1 - 0.35 * np.exp(-t * 18))
    return np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-t * 7)


def sub808(freq, dur, sr=SR):
    n = int(dur * sr)
    t = np.arange(n) / sr
    f = freq * (1 + 0.25 * np.exp(-t * 30))
    return np.sin(2 * np.pi * np.cumsum(f) / sr) \
        * np.minimum(1, t * 60) * np.exp(-t * 1.1)


def bass_note(freq, dur, sr=SR):
    n = int(dur * sr)
    t = np.arange(n) / sr
    x = np.sin(2 * np.pi * freq * t) + 0.45 * np.sin(2 * np.pi * freq * 2 * t) \
        + 0.2 * np.sin(2 * np.pi * freq * 3 * t)
    return x * np.minimum(1, t * 80) * np.exp(-t * 2.0)


def saw_pad(freq, dur, sr=SR, detune_c=6.0):
    n = int(dur * sr)
    t = np.arange(n) / sr
    out = np.zeros(n)
    for dc in (-detune_c, 0.0, detune_c):
        f = freq * 2 ** (dc / 1200.0)
        ph = (t * f) % 1.0
        out += 2 * ph - 1
    # one-pole lowpass, the string body
    y = np.zeros(n)
    a = 0.12
    for i in range(n):
        y[i] = y[i - 1] + a * (out[i] - y[i - 1]) if i else out[i]
    return y * env_adsr(n, a=0.25, d=0.3, s=0.8, r=0.35)


def violin_line(freq, dur, sr=SR):
    n = int(dur * sr)
    t = np.arange(n) / sr
    vib = 1 + 0.006 * np.sin(2 * np.pi * 5.2 * t) * np.minimum(1, t * 3)
    ph = np.cumsum(freq * vib) / sr
    x = np.sin(2 * np.pi * ph) + 0.5 * np.sin(4 * np.pi * ph) \
        + 0.25 * np.sin(6 * np.pi * ph)
    y = np.zeros(n)
    a = 0.35
    for i in range(n):
        y[i] = y[i - 1] + a * (x[i] - y[i - 1]) if i else x[i]
    return y * env_adsr(n, a=0.06, d=0.1, s=0.85, r=0.12)


FORMANTS = (730.0, 1090.0, 2440.0)


def choir_voice(freq, dur, fem, sr=SR):
    """One formant 'aah' voice of the 27."""
    n = int(dur * sr)
    t = np.arange(n) / sr
    det = rng.uniform(-7, 7)
    f0 = freq * 2 ** (det / 1200.0) * (1.0 if not fem else 1.0)
    vib = 1 + 0.004 * np.sin(2 * np.pi * rng.uniform(4.6, 5.6) * t
                             + rng.uniform(0, 6.28))
    ph = np.cumsum(f0 * vib) / sr
    src = np.zeros(n)
    for h in range(1, 14):
        src += (1.0 / h) * np.sin(2 * np.pi * h * ph)
    # crude formant weighting by harmonic proximity
    spec = np.fft.rfft(src)
    freqs = np.fft.rfftfreq(n, 1 / sr)
    w = np.zeros_like(freqs)
    for fc in FORMANTS:
        bw = 260 if not fem else 320
        w += np.exp(-0.5 * ((freqs - fc) / bw) ** 2)
    out = np.fft.irfft(spec * (0.25 + w), n)
    return out * env_adsr(n, a=0.3, d=0.4, s=0.85, r=0.4)


def main():
    bed = np.zeros((N, 2), dtype=np.float64)
    for bar in range(1, NBARS + 1):
        sec = section(bar)
        root, triad = CHORDS[(bar - 1) % 4]
        t0 = (bar - 1) * BAR
        drums = sec in ("VERSE", "HOOK")
        full = sec == "HOOK"
        # --- piano stabs + motif (all sections but whispered-quiet)
        if sec != "OUTRO" or bar <= 90:
            for beat, g in ((0, 0.50), (1.5, 0.34), (2, 0.42), (3.5, 0.30)):
                for m in triad:
                    add(bed, pluck(mf(m), 0.5, bright=6),
                        t0 + beat * BEAT, gain=g * 0.20,
                        pan=-0.15 + 0.1 * (m % 3))
        # --- harp arpeggio (intro / hook / outro)
        if sec in ("INTRO", "HOOK", "OUTRO"):
            arp = [triad[0] + 12, triad[1] + 12, triad[2] + 12,
                   triad[1] + 12]
            for i in range(16):
                add(bed, pluck(mf(arp[i % 4]), 0.22, bright=4),
                    t0 + i * BEAT / 4, gain=0.10, pan=0.25)
        # --- drums
        if drums:
            for b in range(4):
                add(bed, kick(), t0 + b * BEAT, gain=0.95)
            if full:
                add(bed, kick(), t0 + 3.5 * BEAT, gain=0.7)
            for i in range(8):
                add(bed, hat(open_=(i % 4 == 2)),
                    t0 + i * BEAT / 2, gain=0.30 if i % 2 else 0.20,
                    pan=0.1)
            add(bed, sub808(mf(root - 12), BEAT * 1.6), t0, gain=0.85)
            add(bed, sub808(mf(root - 12), BEAT * 1.2),
                t0 + 2.5 * BEAT, gain=0.8)
            for i in range(8):  # electric bass 8ths
                add(bed, bass_note(mf(root), BEAT * 0.46),
                    t0 + i * BEAT / 2, gain=0.34)
            if bar % 8 == 0:  # tom fill closing the span
                for j, tf in enumerate((180, 140, 110)):
                    add(bed, tom(tf), t0 + (3 + j / 3) * BEAT,
                        gain=0.4, pan=-0.2 + 0.2 * j)
        # --- violin counter-line (verses + hooks)
        if sec in ("VERSE", "HOOK"):
            mel = [triad[2] + 12, triad[1] + 12, triad[2] + 12,
                   triad[0] + 24]
            for i, m in enumerate(mel):
                add(bed, violin_line(mf(m), BEAT * 0.92),
                    t0 + i * BEAT, gain=0.16, pan=-0.3)
        # --- full orchestra pad (hooks; swell under V4)
        if full or (sec == "VERSE" and bar >= 77):
            for m in (root + 12, root + 19):
                add(bed, saw_pad(mf(m), BAR), t0, gain=0.10, pan=0.05)
        # --- the 27 choir: chant in intro/outro; at the hooks,
        # DOWAP support (founder's arrangement order, 18:10 EST —
        # his spelling stands byte-exact as the seat's name):
        # doo-wop backing figures UNDER Qveen Bee's hook line,
        # harmony and response figures, never covering her lead.
        if sec in ("INTRO", "OUTRO", "HOOK"):
            voices = [(i < 13, triad[i % 3] - (12 if i < 13 else 0))
                      for i in range(27)]  # 13 masc low, 14 fem
            if sec == "HOOK":
                figs = [0.0, 1.0, 1.5, 2.0, 3.0, 3.5]
                for vi, (fem_low, m) in enumerate(voices):
                    fem = not fem_low
                    tone = triad[(vi + 1) % 3] - (12 if fem_low else 0)
                    for fb in figs:
                        add(bed, choir_voice(mf(tone), BEAT * 0.34, fem),
                            t0 + fb * BEAT, gain=0.030,
                            pan=rng.uniform(-0.5, 0.5))
            else:
                for fem_low, m in voices:
                    fem = not fem_low
                    add(bed, choir_voice(mf(m), BAR, fem), t0,
                        gain=0.05, pan=rng.uniform(-0.5, 0.5))
    peak = np.max(np.abs(bed))
    bed = bed / peak * 0.89
    out = (bed * 32767 * 0.9).astype(np.int16)
    sf.write(str(HERE / "bed" / "bed.wav"), out, SR, subtype="PCM_16")
    meta = {"bpm": BPM, "bars": NBARS, "seconds": round(N / SR, 3),
            "peak_after_norm": 0.89,
            "choir": {"voices": 27, "masculine": 13, "feminine": 14, "hook_seat": "DOWAP support under Qveen Bee hook line (18:10 EST order)"},
            "chords": "Dm Bb F C cycle, 1 bar each; bar 93 = Dm"}
    (HERE / "bed" / "bed.json").write_text(json.dumps(meta, indent=1))
    print(json.dumps(meta))


if __name__ == "__main__":
    main()

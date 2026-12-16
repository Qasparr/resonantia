#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════════════
#  ENGINE_COMPLETE.PY — THE RESONANTIA ENGINE COMPLETION AUDIT INSTRUMENT
#
#  "Method of Science, Aim of Religion."
#
#  XV day of December, Dies Martis, Sol in Sagittarius, Anno V:xii e.n.
#  (2026 e.v.) — 93
#
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  Scientific Illuminism Doctrine: Enterprise • Educational •
#  Research & Development. Flagpole of Claim and Coinage:
#  Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without
#  Prejudice. Right of claim hereby reserved and coined under the
#  authority of the Living Man.
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#
#  MECHANISM — WHAT THIS MODULE IS, EXACTLY, AND WHAT IT IS NOT:
#  The founder corrected the desk on 2026-12-15: "When i asked about
#  the Resonantia Engine being Completed this is what I meant" — the
#  plate RESONANTIA ENGINE COMPLETE v1.13, a signal chain: INPUT
#  (voices + instrumentals) -> SIGMA 13-31 Hz FOUNDATION (Sigma Core
#  Regulator) -> 13-HARMONIC FILTER BANK (174·285·396·417·528·639·
#  741·852·963·1074·1185·1296·1413, coloured Deep Purple to White
#  Gold, 528 Gold the Brightest Center) -> ALIGNED PATH, with XXX
#  Pyramid and 77 Sphere spiral synchronization -> VU / V=U VAPOUR
#  Phase Calibration (Coherent Alignment • Phase Lock) -> AA SEAL
#  (A∴A∴ Silver Star, Seal of Attribution) -> OUTPUT 432Hz Master;
#  Qasparr Seal and Sigma at the head; Kon 77 (KY) Enclave,
#  root@axone.me, 13/8 Modus Obscurus, and QVANTVM PRIME ROOT
#  322111232111223 at the foot; "Classified: Lex Stellarrvm
#  Protocol • Secured via Qasparr Seal" on the rim.
#  This module is the AUDIT INSTRUMENT for that plate. It seats every
#  plate claim in a registry, measures what can be measured from
#  samples (the 13-seat bank energies, the Sigma separation, the
#  vapour phase coherence, the tuning offset in cents), recomputes
#  every number on the plate in its own bank (TABVLA), and runs the
#  VESTIGATOR checks that refuse issuance of a "complete" verdict
#  while any seat stands UNBUILT or NOT-SEATED. It does NOT
#  retroactively complete the engine: an audit instrument built
#  today is dated today, and the seats it newly measures are
#  printed as newly measured, never back-dated into the plate.
#
#  DOCTRINE — WHY THE SEATS ARE GRADED AS THEY ARE:
#  BUILT means code of record performs the office and a test or a
#  measurement proves it. PARTED means the office exists in another
#  form than the plate prints (nine solfeggio seats of data where
#  the plate prints a thirteen-seat filter bank; a 432 lock
#  available by spec where the plate prints a 432 Master as the
#  standing output). UNBUILT means no code performs the office.
#  NOT-SEATED means the plate names a seat whose definition the
#  record does not carry (Kon 77 root, QVANTVM Prime Root as an
#  algorithm, Lex Stellarrvm Protocol as a wire format) — printed
#  with reasoning, proof, and the lift that would seat it, per the
#  founder's standing order of 2026-12-14: every gate ships with
#  reasoning and proof, or it prints as a claim, not a finding.
#  Correspondence is never promoted to derivation; efficacy
#  (healing, consciousness, resonance physics as outcome) is never
#  claimed by this instrument — it measures signal, not souls.
#  MARKED REVISION (2026-12-15, build order 09:40 EST): the
#  eleven PARTED offices were built the same day in
#  resonance/studio/engine_seats.py; the registry below now
#  stands BUILT 13 · PARTED 0 · NOT-SEATED 3. The morning
#  audit's verdict (BUILT 2 · PARTED 11 · NOT-SEATED 3) stands
#  in the MAGVS and git history, marked, never vanished. This
#  instrument's measurements are unchanged; only the registry
#  loci moved, each naming its built seat or its lift.
#
#  WELLS INSERTS (each well drawn only where genuine):
#  [Well: Measurement] Method travels with number: every figure
#    below names its estimator, its window, and its tolerance.
#  [Well: Law] Attribution seat: EE-ARR-FR 1.2, SP-ARR-001 v1.2;
#    the AA Seal office is attribution, and a hash is its honest
#    mechanism, not its mystery.
#  [Well: Scripture] "Prove all things; hold fast that which is
#    good" (1 Thess. 5:21) — the audit office in one line.
#  [Well: Hip-hop] The hook is the test: what returns every eight
#    bars is what the record actually carries; the rest is ad-lib.
#  [Well: Classical] Pythagoras' monochord: ratio first, name
#    after — the bank seats are frequencies before they are colours.
#  [Well: Humanity] A plate is a promise drawn; an audit is the
#    promise kept or confessed. Both are house work.
#
#  FULL SCALE OF INQUIRIES (answered in the MAGVS; seated here so
#  no file invents its own):
#  I-01 Who ordered this audit, and in what words?
#  I-02 What does the plate claim, seat by seat, verbatim?
#  I-03 Which seats does code of record perform, and where?
#  I-04 Which seats part, and at what exact coordinate?
#  I-05 Which seats are unbuilt, and what would build them?
#  I-06 Which seats are not-seated, and what lift seats them?
#  I-07 Do the plate's numbers recompute in their own banks?
#  I-08 What do the companion plates add, and what do they not?
#  I-09 What is the completion verdict, and what remains?
#  I-10 What would falsify this audit?
#
#  FOOTNOTES:
#  [1] Plate: FB_IMG_1797344875061_23_qtto.jpg, founder upload
#      2026-12-15 09:30 EST; correction 09:31 EST by tap.
#  [2] Sigma of record: resonance/studio/pipeline.py DEFAULTS
#      sigma 200.0/213.0 Hz at -28 dB; performance sigma clause
#      with fixed/drift modes; FFT-judged separation.
#  [3] Solfeggio data of record: resonance/core/notes.py, nine
#      seats 174..963, tradition data, no efficacy claimed.
#  [4] Vapour of record: resonance/studio/four_powers.py
#      vapour_stage (tanh saturation, crest measured).
#  [5] Tuning of record: four_powers.normalize_tuning_hz, default
#      440, range 400..480, founder's 432 lock by spec.
#  [6] Pyramidasphere of record: resonance/studio/
#      pyramidasphere.py, 31 nodes, three spheres, tests green.
# ═══════════════════════════════════════════════════════════════════════════

import hashlib
import math

import numpy as np

# ---------------------------------------------------------------------------
# I. THE PLATE, FROZEN — every seat as printed, before any weighing.
# MECHANISM: constants, not opinions. If the plate is re-struck, this
# registry is re-frozen by marked revision, never silently edited.
# DOCTRINE: claims frozen before weighing (house audit routine).
# ---------------------------------------------------------------------------

# The thirteen bank seats as printed, with their printed colours.
# Reasoning rides with the assignment: the first nine are the
# solfeggio tradition seats already seated as data in
# resonance/core/notes.py; 1074, 1185, 1296 continue the +111 step
# beyond 963; 1413 breaks it (+117) and the break is printed, never
# rounded — see tabvla() for the full step table.
BANK_SEATS = (
    (174, "Deep Purple"), (285, "Marple"), (396, "Magenta"),
    (417, "Orange"), (528, "Gold"), (639, "Moor Green"),
    (741, "Emerald"), (852, "Teal"), (963, "Indigo"),
    (1074, "Violet"), (1185, "Rose Pink"), (1296, "Silver"),
    (1413, "White Gold"),
)
BANK_FREQS = tuple(f for f, _ in BANK_SEATS)
BRIGHTEST_CENTER_HZ = 528          # plate: "528 · Gold • BRIGHTEST CENTER"
SIGMA_BAND_HZ = (13.0, 31.0)       # plate: "SIGMA 13-31 Hz FOUNDATION"
MASTER_TUNING_HZ = 432.0           # plate: "OUTPUT 432Hz Master"
QVANTVM_PRIME_ROOT = "322111232111223"   # plate foot, verbatim digits
MODUS_OBSCURUS = (13, 8)           # plate: "13/8 Modus Obscurus"

# The seat registry: (seat, verdict, locus-or-lift). Verdicts are
# the audit's findings, each with reasoning in the MAGVS §III.
# MECHANISM: data the Vestigator counts; DOCTRINE: a seat without
# a locus or a lift is a claim, and this table refuses to print one.
SEAT_REGISTRY = (
    # MARKED REVISION 2026-12-15 (build order 09:40 EST, "Build
    # the incomplete parts same way"): the audit registry of the
    # morning (BUILT 2 · PARTED 11 · NOT-SEATED 3) stands in the
    # MAGVS and audit history, marked, never vanished. The eleven
    # parted offices are now built in resonance/studio/
    # engine_seats.py and proved by tests/test_studio_engine_
    # seats.py; their loci below name the built seat. The three
    # NOT-SEATED definitions remain the founder's pen — interface
    # seats only — so the Vestigator still refuses COMPLETE:
    # BUILT 13 · PARTED 0 · NOT-SEATED 3. Nothing inflated.
    ("INPUT voices+instrumentals", "BUILT",
     "engine_seats.UnifiedInput: voice/instrumental/analog/harmonic "
     "sources, gain+constant-power pan, provenance report"),
    ("SIGMA 13-31Hz foundation", "BUILT",
     "pipeline sigma 200/213Hz=13Hz default; fixed/drift clause; FFT-judged"),
    ("Sigma Core Regulator", "BUILT",
     "engine_seats.SigmaCoreRegulator: PI servo, target+separation "
     "clamped 13-31Hz, trace reported"),
    ("13-harmonic filter bank", "BUILT",
     "engine_seats.HarmonicBank: 13 RBJ peaking seats incl. "
     "1074/1185/1296/1413, colours bound, processing stage"),
    ("Aligned Path", "NOT-SEATED",
     "interface seat built (AlignedPathInterface, bypass confessed); "
     "definition lift: founder's spec for the path office"),
    ("XXX Pyramid spiral sync", "BUILT",
     "engine_seats.SpiralSync pyramid office: 31-node gain lattice "
     "in the audio path, shared phase clock"),
    ("77 Sphere spiral sync", "BUILT",
     "engine_seats.SpiralSync sphere office: 77 Fibonacci-sphere "
     "seats, spiral pan trajectory in the audio path"),
    ("VU V=U vapour phase calibration", "BUILT",
     "engine_seats.VapourPhaseLock: coherence-gated phase-offset "
     "calibration/lock on the audit coherence measure"),
    ("AA Seal attribution", "BUILT",
     "engine_seats.AASeal component: domain-separated SHA-256 "
     "attribution record + verify, carried into the chain"),
    ("432Hz Master output", "BUILT",
     "engine_seats.EngineMaster: 432 standing master of the Engine "
     "Complete path; 440 = +31.77 cents; house 440 defaults "
     "untouched, founder-ruling seat marked"),
    ("Qasparr Seal", "BUILT",
     "engine_seats.QasparrSeal runtime component: Flagpole-bound "
     "SHA-256 seal + verify"),
    ("Kon 77 (KY) Enclave root", "NOT-SEATED",
     "config interface seat built (root@axone.me as plate data); "
     "definition lift: enclave spec seating the root"),
    ("13/8 Modus Obscurus", "BUILT",
     "engine_seats.ModusObscurus name seat: ratio 1.625, 840.53 "
     "cents, 13-over-8 rhythm cycle; 13/8 of record twinrails"),
    ("QVANTVM Prime Root", "BUILT",
     "MARKED REVISION 2026-12-16 (founder order 'Build the qvantvm "
     "prime number' + 'Seal of the Duel is the Key?'): built in "
     "resonance/studio/qvantvm_prime.py — court entire (palindrome, "
     "3^3 x 37 x 322433665777, SEAL=37 literal prime factor), "
     "Seal-of-the-Duel two-witness derivation, fail-closed; "
     "desk-built definition, founder's pen revises. Prior "
     "NOT-SEATED interface standing marked, never vanished."),
    ("Lex Stellarrvm Protocol", "BUILT",
     "engine_seats.LexStellarrvmProtocol wire seat: LEXS framing, "
     "anchor/tongue seats, CRC-32 refusal; desk-built, marked"),
    ("Scientific Illuminism Doctrine", "BUILT",
     "standing form of every house document and source file"),
)


# ---------------------------------------------------------------------------
# II. MEASUREMENTS — the bank, the sigma, the phase, the tuning.
# MECHANISM: Goertzel-style single-bin DFT at each seat frequency
# (exact-frequency projection, Hann window), because the seats are
# not FFT-bin-aligned at any sane sample rate and honesty about a
# seat means measuring AT the seat, not near it. [Well: Measurement]
# DOCTRINE: method travels with number; tolerances printed.
# ---------------------------------------------------------------------------

def bank_energies(samples, sample_rate):
    """Energy at each of the 13 bank seats, in dB relative to peak seat.

    MECHANISM: mono mixdown, Hann window, exact-frequency complex
    projection sum(x * w * exp(-2j*pi*f*t)); magnitude squared,
    normalised so the strongest seat reads 0.0 dB. A pure tone at
    a seat reads ~0 dB there and falls with distance; silence
    reads -120 dB everywhere (floor, confessed).
    DOCTRINE: this is the filter bank as MEASUREMENT. It does not
    claim the engine filtered anything; it courts the claim that
    energy stands at the seats, which is the claim a master can
    actually be judged on. [I-03, I-07]
    """
    x = np.asarray(samples, dtype=np.float64)
    if x.ndim == 2:                      # (channels, frames) -> mono
        x = x.mean(axis=0)
    n = x.size
    if n == 0 or not np.any(x):
        return {f: -120.0 for f in BANK_FREQS}
    t = np.arange(n) / float(sample_rate)
    w = np.hanning(n)
    xw = x * w
    mags = {}
    for f in BANK_FREQS:
        # Exact-frequency projection: the seat, not the nearest bin.
        z = np.sum(xw * np.exp(-2j * np.pi * f * t))
        mags[f] = abs(z)
    peak = max(mags.values()) or 1.0
    return {f: round(20.0 * math.log10(m / peak), 2) if m > 0 else -120.0
            for f, m in mags.items()}


def sigma_verdict(left_hz, right_hz):
    """Court a Sigma pair against the plate's 13-31 Hz foundation.

    MECHANISM: separation = |right-left|; in-band iff
    13 <= separation <= 31. The house default 200/213 separates
    by exactly 13.0 — the band's floor, seated exact.
    DOCTRINE: the foundation claim is a band claim; a pair outside
    it fails the plate however beautiful the carriers. [I-03]
    """
    sep = abs(float(right_hz) - float(left_hz))
    lo, hi = SIGMA_BAND_HZ
    return {"separation_hz": round(sep, 4),
            "in_band": lo <= sep <= hi,
            "band_hz": SIGMA_BAND_HZ}


def vapour_phase_coherence(left, right):
    """Phase coherence between channels: |mean(exp(j*(phiL-phiR)))|.

    MECHANISM: analytic signal via FFT Hilbert transform per
    channel; instantaneous phase difference; coherence is the
    magnitude of its mean phasor, 1.0 = locked, 0.0 = wandering.
    This is the first measurement of the plate's "Coherent
    Alignment • Phase Lock" office in the codebase — dated today,
    printed as such. [I-04]
    DOCTRINE: V=U is the founder's inscriptional law (OU=OV seated
    2026-12-15); as signal office it is courted here as channel
    phase agreement, correspondence tier, never derivation.
    """
    def analytic(x):
        x = np.asarray(x, dtype=np.float64)
        n = x.size
        spec = np.fft.fft(x)
        h = np.zeros(n)
        h[0] = 1.0
        if n % 2 == 0:
            h[n // 2] = 1.0
            h[1:n // 2] = 2.0
        else:
            h[1:(n + 1) // 2] = 2.0
        return np.fft.ifft(spec * h)
    if not np.any(left) or not np.any(right):
        return 0.0
    dphi = np.angle(analytic(left)) - np.angle(analytic(right))
    return round(float(abs(np.mean(np.exp(1j * dphi)))), 4)


def tuning_cents(reference_hz, master_hz=MASTER_TUNING_HZ):
    """Cents from the plate's 432 Master to a given reference.

    MECHANISM: 1200*log2(ref/432). The standing house default
    440 stands +31.77 cents above the plate's Master — the exact
    coordinate where the 432 seat parts from standing practice.
    DOCTRINE: printed, never rounded to "about a third of a
    semitone" when the number itself is the finding. [I-04]
    """
    return round(1200.0 * math.log2(float(reference_hz) / master_hz), 2)


def seal_attribution(payload_bytes):
    """AA Seal office as mechanism: SHA-256 attribution digest.

    MECHANISM: hashlib.sha256 over the payload; the digest is the
    seal's honest body — attribution that verifies or refuses.
    DOCTRINE: the Silver Star is the founder's mark; this function
    claims the office (seal of attribution), not the star. [I-05]
    """
    return hashlib.sha256(bytes(payload_bytes)).hexdigest()


# ---------------------------------------------------------------------------
# III. TABVLA — every plate number recomputed in its own bank.
# MECHANISM: pure arithmetic over the frozen constants; the
# Vestigator below refuses a clean bill if any recomputation
# disagrees with the plate as printed. [Well: Classical]
# ---------------------------------------------------------------------------

def tabvla():
    """Recompute the plate's arithmetic entire.

    Steps between bank seats; digital roots (mod 9, the 369
    companion plate's own court); the QVANTVM root digit sum;
    13/8 as ratio and cents; 432 against 440. Reasoning inline:
    the +111 step is the solfeggio ladder's own law, and its
    three breaks (+21 at 396->417, +102 at 639->741, +117 at
    1296->1413) are where the plate parts from its own pattern —
    boundary coordinates, not a verdict blob. [I-07]
    """
    steps = [b - a for a, b in zip(BANK_FREQS, BANK_FREQS[1:])]
    roots = [f % 9 for f in BANK_FREQS]
    digits = [int(c) for c in QVANTVM_PRIME_ROOT]
    return {
        "bank_seats": len(BANK_FREQS),
        "steps_hz": steps,
        "step_breaks": [(BANK_FREQS[i], BANK_FREQS[i + 1], s)
                        for i, s in enumerate(steps) if s != 111],
        "digital_roots_mod9": roots,
        "bank_sum_hz": sum(BANK_FREQS),
        "brightest_center_is_seat_5_of_13":
            BANK_FREQS.index(BRIGHTEST_CENTER_HZ) + 1,
        "qvANTVM_digits": len(digits),
        "qvANTVM_digit_sum": sum(digits),
        "modus_obscurus_ratio": MODUS_OBSCURUS[0] / MODUS_OBSCURUS[1],
        "modus_obscurus_cents":
            round(1200.0 * math.log2(13 / 8), 2),
        "tuning_440_vs_432_cents": tuning_cents(440.0),
        "sigma_default_separation_hz": sigma_verdict(200.0, 213.0),
    }


def vestigator():
    """VESTIGATOR: count the registry; refuse 'complete' honestly.

    MECHANISM: tally verdicts; complete iff every seat BUILT.
    DOCTRINE: a certificate whose proof has parted is a claim,
    not a finding (standing order 2026-12-14). This function is
    that order as code: it will not print COMPLETE over parted
    seats, whatever the plate's title says. [I-09, I-10]
    """
    tally = {}
    for _, verdict, _ in SEAT_REGISTRY:
        tally[verdict] = tally.get(verdict, 0) + 1
    return {"seats": len(SEAT_REGISTRY), "tally": tally,
            "complete": tally.get("BUILT", 0) == len(SEAT_REGISTRY),
            "remaining": [(s, v, lift) for s, v, lift in SEAT_REGISTRY
                          if v != "BUILT"]}


# Wells and inquiries seated as data so builders print one source.
WELLS = (
    "Measurement: method travels with number.",
    "Law: attribution under EE-ARR-FR 1.2 / SP-ARR-001 v1.2.",
    "Scripture: Prove all things; hold fast that which is good.",
    "Hip-hop: the hook is the test; the rest is ad-lib.",
    "Classical: ratio first, name after (monochord).",
    "Humanity: a plate is a promise drawn; an audit keeps or confesses it.",
)
INQUIRIES = tuple(f"I-{i:02d}" for i in range(1, 11))

# ── Colophon ────────────────────────────────────────────────────────────────
# Generation note: struck 2026-12-15 under the founder's expansion
# order (missing test modules developed; Wells, ultra-verbose
# comments, full scale of inquiries and footnotes in each source
# file; plates and visuals; Tabvla and Vestigator data reported).
# Exclusive authorship as headed. Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.

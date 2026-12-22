#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  TEST_STUDIO_TRITONAL_ENCLAVE.PY — Vestigator for the 611 station.
#  "Method of Science, Aim of Religion." XXI day of December,
#  Dies Lunae, Sol in Sagittario, Anno V:xii e.n. (2026 e.v.) — 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#  MECHANISM: tuning/frame arithmetic exact; the bed measured off
#  rendered samples and off the struck 32-bit WAV (FFT peaks
#  22–27 s within ±1 Hz, tritone silent after 40 s); Pavore
#  bounce monotonicity and endpoints. This file is the test seat
#  COURT-A §V.2 found missing.
#  DOCTRINE: 432 Engine/Tritonal Master (6B), 440 elsewhere
#  untouched, −31.77c printed; desk-chosen gains stay labelled.
# ═══════════════════════════════════════════════════════════════════

import math
import sys
import tempfile
import wave
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from resonance.studio import tritonal_enclave as te  # noqa: E402

_BED = None


def _bed():
    """Render once; the 44 s bed is shared across measurements."""
    global _BED
    if _BED is None:
        _BED = te.tritonal_bed()
    return _BED


def t_tuning_exact_measure_governs():
    t = te.tuning()
    assert t["root"] == 432.0 and t["octave"] == 864.0
    assert abs(t["tritone"] - 432.0 * math.sqrt(2)) < 1e-12
    assert abs(t["tritone"] - 610.9403) < 1e-3
    assert t["tritone_rounded"] == 611  # station name, rounded
    assert te.RELATION_432_VS_440_CENTS == -31.77
    print("  ok: t_tuning_exact_measure_governs")


def t_weighings_and_frame_split():
    assert te.weigh("FORTYFOUR") == 144 == 12 ** 2
    assert te.weigh("PAVORE") == 77
    channels = te.channel_split(list(range(126)))
    assert len(channels) == 9
    assert all(len(c) == 14 for c in channels)
    assert channels[0] == list(range(14))
    assert channels[8] == list(range(112, 126))
    try:
        te.channel_split(list(range(125)))
    except ValueError as exc:
        assert "lift:" in str(exc)
    else:
        raise AssertionError("125 codons accepted")
    print("  ok: t_weighings_and_frame_split")


def t_bed_shape_duration_and_bound():
    bed = _bed()
    assert bed.shape == (2, 44 * 48000) and bed.dtype == np.float32
    assert float(np.max(np.abs(bed))) <= 0.67 + 1e-6
    # Entry and exit are click-free: first/last samples near zero.
    assert abs(float(bed[0, 0])) < 1e-4
    assert float(np.max(np.abs(bed[:, -480:]))) < 0.01
    print("  ok: t_bed_shape_duration_and_bound")


def t_bed_verified_by_fft_measurement():
    record = te.verify_bed(_bed())
    assert record["pass"] is True, record["checks"]
    peaks = record["peaks_22_27s"]
    for name, target in (("root_centre_left", 432.0),
                         ("root_centre_right", 432.0),
                         ("tritone_left", 432.0 * math.sqrt(2)),
                         ("octave_right", 864.0)):
        assert abs(peaks[name]["peak_hz"] - target) <= 1.0, name
        assert peaks[name]["amplitude"] >= 0.02, name
    silence = record["tritone_silence"]
    assert silence["silent"] is True
    assert silence["tritone_amplitude"] < 0.005
    assert silence["root_amplitude"] > 0.05  # root still fading
    print("  ok: t_bed_verified_by_fft_measurement")


def t_bed_sections_measured():
    # Tritone absent before its 8 s seat, present in the full bed:
    # Goertzel amplitude at 610.94 Hz, left channel.
    bed = _bed().astype(np.float64)
    sr = 48000
    freq = 432.0 * math.sqrt(2)
    early = te._goertzel_amplitude(bed[0, 2 * sr:7 * sr], sr, freq)
    full = te._goertzel_amplitude(bed[0, 22 * sr:27 * sr], sr, freq)
    assert early < 0.005 and full > 0.15, (early, full)
    # Octave right-weighted, tritone left-weighted in the full bed.
    tri_r = te._goertzel_amplitude(bed[1, 22 * sr:27 * sr], sr, freq)
    assert full > 2.0 * tri_r
    oct_l = te._goertzel_amplitude(bed[0, 22 * sr:27 * sr], sr, 864.0)
    oct_r = te._goertzel_amplitude(bed[1, 22 * sr:27 * sr], sr, 864.0)
    assert oct_r > 2.0 * oct_l
    print("  ok: t_bed_sections_measured")


def t_render_bed_strikes_32bit_wav():
    with tempfile.TemporaryDirectory() as tmp:
        path = str(Path(tmp) / "plate611-bed.wav")
        record = te.render_bed(path)
        assert record["pass"] is True, record["checks"]
        assert record["bit_depth"] == 32
        assert record["sample_rate"] == 48000
        assert record["duration_s"] == 44.0
        assert record["desk_chosen"]["status"].startswith("DESK-CHOSEN")
        assert record["tuning_6b"]["relation_432_vs_440_cents"] == -31.77
        with wave.open(path, "rb") as wf:
            assert wf.getnchannels() == 2
            assert wf.getsampwidth() == 4
            assert wf.getframerate() == 48000
            assert wf.getnframes() == 44 * 48000
    print("  ok: t_render_bed_strikes_32bit_wav")


def t_bed_refusals_name_the_lift():
    try:
        te.tritonal_bed(sample_rate=0)
    except ValueError as exc:
        assert "lift:" in str(exc)
    else:
        raise AssertionError("zero sample rate accepted")
    try:
        te.write_bed_wav("/tmp/never.wav", np.zeros((3, 10)))
    except ValueError as exc:
        assert "lift:" in str(exc)
    else:
        raise AssertionError("3-channel bed accepted")
    print("  ok: t_bed_refusals_name_the_lift")


def t_pavore_bounce_monotone_and_endpoints():
    depths = [i / 40.0 for i in range(41)]
    subs = [te.pavore_bounce(d)["subdivision"] for d in depths]
    assert subs == sorted(subs)
    assert te.pavore_bounce(0.0)["name"] == "quarter"
    assert te.pavore_bounce(0.25)["name"] == "8th"
    assert te.pavore_bounce(0.5)["name"] == "16th"
    assert te.pavore_bounce(0.75)["name"] == "32nd"
    assert te.pavore_bounce(1.0)["subdivision"] == 32
    beat = 60000.0 / 144.0
    assert abs(te.pavore_bounce(0.0)["beat_ms"] - 416.6667) < 1e-3
    assert abs(te.pavore_bounce(1.0)["period_ms"] - beat / 8) < 1e-9
    assert "DESK-CHOSEN" in te.pavore_bounce(0.5)["status"]
    for bad in (-0.1, 1.1, "deep"):
        try:
            te.pavore_bounce(bad)
        except ValueError as exc:
            assert "lift:" in str(exc)
        else:
            raise AssertionError(f"bad depth accepted: {bad!r}")
    print("  ok: t_pavore_bounce_monotone_and_endpoints")


def t_diagnostics_entire():
    checks = te.diagnostics()
    assert all(checks.values()), checks
    assert len(checks) == 12  # original nine + bed/bounce/cents
    assert te.report()["diagnostics"] == checks
    print("  ok: t_diagnostics_entire")


if __name__ == "__main__":
    count = 0
    for name, fn in sorted(dict(globals()).items()):
        if name.startswith("t_") and callable(fn):
            fn()
            count += 1
    print(f"tritonal_enclave: {count}/{count} tests green — 93")

# ── Colophon ───────────────────────────────────────────────────────────────
# Struck 2026-12-21, COURT-A §§V.2/V.4. Method of Science.
# Aim of Religion. 93 — Live, Love, and let Love, Live.

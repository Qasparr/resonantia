#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════════════
#  TEST_STUDIO_SOLFEGGIO_BED.PY — tests for the seated Solfeggio
#  designs and the 13/22/31-under-432 reading bed.
#
#  "Method of Science, Aim of Religion."
#  XXI day of December, Anno V:xii e.n. (2026 e.v.) — 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#
#  MECHANISM: script-style tests in the house manner (each prints
#  "  ok: <name>"; failure raises). Run from repo root:
#      PYTHONPATH=. python3 tests/test_studio_solfeggio_bed.py
#  Exact where arithmetic, FFT-measured where audio, tolerances
#  stated at each seat. A test that cannot fail is a claim: the
#  design tables are asserted seat-for-seat, and the bed's centre
#  and separations are measured off the rendered samples, not
#  read back from the constants that made them.
#
#  DOCTRINE: Seat 6B — 432 master Engine/Tritonal, 440 default
#  elsewhere, +31.77c printed. The last test guards the 'elsewhere'
#  half: importing/rendering the bed must not move any standing
#  440 default. Nothing prior is struck by this file's existence.
# ═══════════════════════════════════════════════════════════════════════════

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from resonance.core import notes  # noqa: E402
from resonance.studio import engine_complete as ec  # noqa: E402
from resonance.studio import solfeggio_bed as sb  # noqa: E402

SR = 48000
_passed = 0


def check(name, fn):
    global _passed
    fn()
    _passed += 1
    print(f"  ok: {name}")


def _peak_hz(channel, sr=SR):
    """FFT peak of one channel, Hann-windowed (house estimator)."""
    spec = np.abs(np.fft.rfft(channel * np.hanning(len(channel))))
    freqs = np.fft.rfftfreq(len(channel), 1.0 / sr)
    return float(freqs[int(np.argmax(spec))])


def t_designs_seated_exact():
    # The twelve-1331 design, seat for seat; 1317 replaced, marked.
    assert sb.SOLFEGGIO_12_1331 == (174, 285, 396, 417, 528, 639,
                                    741, 852, 963, 1074, 1185, 1331)
    assert 1317 not in sb.SOLFEGGIO_12_1331
    assert sb.SOLFEGGIO_12_REPLACED == 1317
    assert 1331 == 11 ** 3
    # Prior designs imported from their seats, not restated copies:
    assert sb.SOLFEGGIO_9 == notes.SOLFEGGIO_FREQS and len(sb.SOLFEGGIO_9) == 9
    assert sb.SOLFEGGIO_13_BANK == ec.BANK_FREQS and len(sb.SOLFEGGIO_13_BANK) == 13
    assert sb.SOLFEGGIO_LADDER_6 == (396, 417, 528, 639, 741, 852)
    # Every design is a subset/superset relation the record states:
    assert set(sb.SOLFEGGIO_LADDER_6) < set(sb.SOLFEGGIO_9)
    assert set(sb.SOLFEGGIO_9) < set(sb.SOLFEGGIO_12_1331)
    assert set(sb.SOLFEGGIO_9) < set(sb.SOLFEGGIO_13_BANK)


def t_nearest_names_its_design():
    # The ambiguity the function exists to refuse: same input,
    # different honest answers under different named laws.
    assert sb.nearest_in_design(1300, "bank13") == 1296
    assert sb.nearest_in_design(1300, "twelve1331") == 1331
    assert sb.nearest_in_design(530, "nine") == 528
    try:
        sb.nearest_in_design(528, "thirteen-ish")
    except ValueError as exc:
        assert "lift:" in str(exc)
    else:
        raise AssertionError("unknown design accepted")


def t_envelope_knots_exact():
    assert sb.separation_at(0.0) == 13.0
    assert sb.separation_at(1 / 3) == 22.0
    assert sb.separation_at(2 / 3) == 31.0
    assert sb.separation_at(1.0) == 13.0          # head = tail, loop joins
    assert sb.separation_at(1 / 6) == 17.5        # midpoint of the climb
    assert sum(sb.SOUND_ROOT_HZ) == 66.0          # 13+22+31 = C(12,2)
    assert sb.SOUND_ROOT_HZ[1] == (13.0 + 31.0) / 2.0


def t_bed_measured_off_samples():
    # One full 66 s loop would be slow to FFT whole; render 6 s
    # with loop_s=6 so all three knots sound inside the render,
    # then measure short windows centred on each knot phase.
    bed = sb.reading_bed(duration=6.0, sample_rate=SR, loop_s=6.0)
    assert bed.shape == (2, 6 * SR) and bed.dtype == np.float32
    # Peak bounded by the -28 dB foundation gain (float32 slack).
    assert float(np.max(np.abs(bed))) <= 10 ** (-28.0 / 20.0) * 1.001
    # Windows: phase 0 (sep 13) wraps the loop join, so measure at
    # t=3.0 s (phase 1/2, sep 26.5) and t=1.0 s (phase 1/6, 17.5)
    # plus t=5.0 s (phase 5/6, sep 22.0 on the fall 31->13).
    # Tolerance: separation glides 4.5 Hz/s at loop_s=6, so the
    # window is 1.0 s (1 Hz bins; the glide smears symmetrically
    # about the centre instant). Assert centre 432 ±1.0 and
    # separation within ±1.0 of the envelope's stated value.
    for t_mid, sep_expected in ((1.0, 17.5), (3.0, 26.5), (5.0, 22.0)):
        a = int((t_mid - 0.5) * SR)
        b = int((t_mid + 0.5) * SR)
        left = _peak_hz(bed[0, a:b].astype(np.float64))
        right = _peak_hz(bed[1, a:b].astype(np.float64))
        assert abs((left + right) / 2.0 - 432.0) <= 1.0, (t_mid, left, right)
        assert abs((right - left) - sep_expected) <= 1.0, (t_mid, left, right)


def t_bed_refusals_name_the_lift():
    for kwargs in ({"duration": 0}, {"gain_db": 3.0}, {"loop_s": -1},
                   {"carrier_hz": 10.0}):
        try:
            sb.reading_bed(**kwargs)
        except ValueError as exc:
            assert "lift:" in str(exc), kwargs
        else:
            raise AssertionError(f"bad bed spec accepted: {kwargs}")


def t_crown_pair_exact():
    crown = sb.crown_pair(duration=2.0, sample_rate=SR)
    left = _peak_hz(crown[0].astype(np.float64))
    right = _peak_hz(crown[1].astype(np.float64))
    # 2 s window -> 0.5 Hz bins; seats are 1324.5 / 1337.5 exact.
    assert abs(left - 1324.5) <= 0.5 and abs(right - 1337.5) <= 0.5
    assert abs((right - left) - 13.0) <= 0.5


def t_6b_relation_printed_and_defaults_untouched():
    assert sb.MASTER_ENGINE_HZ == 432.0
    assert sb.DEFAULT_ELSEWHERE_HZ == 440.0
    assert sb.RELATION_440_VS_432_CENTS == 31.77
    assert abs(1200.0 * math.log2(440.0 / 432.0) - 31.77) < 0.01
    rep = sb.report()
    assert rep["tuning_6b"]["relation_440_vs_432_cents"] == 31.77
    assert "+31.77c" in rep["tuning_6b"]["ruling"]
    # The 'elsewhere' half of 6B: standing defaults did not move.
    assert notes.A4_FREQ == 440.0
    assert notes.note_to_freq("A4") == 440.0
    from resonance.binaural import generator
    import inspect
    assert inspect.signature(generator.binaural_beat) \
        .parameters["carrier"].default == 440.0


if __name__ == "__main__":
    check("t_designs_seated_exact", t_designs_seated_exact)
    check("t_nearest_names_its_design", t_nearest_names_its_design)
    check("t_envelope_knots_exact", t_envelope_knots_exact)
    check("t_bed_measured_off_samples", t_bed_measured_off_samples)
    check("t_bed_refusals_name_the_lift", t_bed_refusals_name_the_lift)
    check("t_crown_pair_exact", t_crown_pair_exact)
    check("t_6b_relation_printed_and_defaults_untouched",
          t_6b_relation_printed_and_defaults_untouched)
    print(f"solfeggio_bed: {_passed}/7 tests green — 93")

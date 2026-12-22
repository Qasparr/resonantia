# 93 — Slice C unbuilt-seats battery (voice changer, karaoke
# words, spatial scene, Kon77/Aligned spec instruments).
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from resonance.metadata.karaoke_words import parse_enhanced_lrc
from resonance.spatial.scene import render_scene
from resonance.studio import spec_instruments as si
from resonance.studio.voice_changer import PRESETS, change_voice

SR = 44100
PASSED = 0


def check(name, fn):
    global PASSED
    fn(); PASSED += 1; print(f"  ok: {name}")


def _tone(hz=220.0, n=SR):
    t = np.arange(n) / SR
    return 0.5 * np.sin(2 * np.pi * hz * t)


def _peak_hz(x):
    mag = np.abs(np.fft.rfft(x * np.hanning(len(x))))
    return np.fft.rfftfreq(len(x), 1 / SR)[int(np.argmax(mag))]


# voice changer -------------------------------------------------
def t_identity_bit_exact():
    x = _tone(); y, r = change_voice(x, SR, "identity")
    assert np.array_equal(x, y) and r["stages"] == []

def t_deep_lowers_bright_raises():
    x = _tone(440.0)
    yd, _ = change_voice(x, SR, "deep")
    yb, _ = change_voice(x, SR, "bright")
    assert _peak_hz(yd) < 400 and _peak_hz(yb) > 480, (_peak_hz(yd), _peak_hz(yb))

def t_robot_sidebands():
    y, _ = change_voice(_tone(440.0), SR, "robot")
    # ring mod moves energy off the carrier to 440+/-30
    assert abs(_peak_hz(y) - 440) > 15

def t_all_presets_shape_and_cap():
    x = np.stack([_tone(), _tone(330.0)])
    for name in PRESETS:
        y, r = change_voice(x, SR, name)
        assert y.shape == x.shape and np.max(np.abs(y)) <= 0.999 + 1e-9, name

def t_unknown_preset_gates_with_proof():
    try:
        change_voice(_tone(), SR, "celebrity-clone")
        raise AssertionError("should gate")
    except ValueError as e:
        assert "Reasoning:" in str(e) and "Lift:" in str(e)

# karaoke words -------------------------------------------------
LRC = ("[00:01.00]<00:01.00>Hello <00:01.50>brave <00:02.00>world\n"
       "[00:03.00]plain line here\nnot a lyric line\n")

def t_word_parse_and_lookup():
    tr = parse_enhanced_lrc(LRC)
    assert tr.parse_report["timed_lines"] == 1
    assert tr.parse_report["plain_lines"] == 1
    assert tr.words[tr.word_at(1.6)].text == "brave"
    assert tr.word_at(0.5) == -1
    i, frac = tr.progress(1.75)
    assert tr.words[i].text == "brave" and abs(frac - 0.5) < 0.01

def t_plain_words_marked_untimed():
    tr = parse_enhanced_lrc(LRC)
    plain = [w for w in tr.words if w.line_index == 1]
    assert plain and all(not w.timed for w in plain)
    assert "[brave]" in tr.render_terminal(1.6)

# spatial scene -------------------------------------------------
def t_scene_center_and_right():
    x = _tone(440.0, SR // 2).astype(np.float32)
    mix, rep = render_scene([{"audio": x, "azimuth_deg": 0}], SR)
    assert mix.shape == (2, len(x))
    assert np.allclose(mix[0], mix[1], atol=1e-5)  # centred law
    mix_r, _ = render_scene([{"audio": x, "azimuth_deg": 90}], SR)
    assert np.sqrt(np.mean(mix_r[1] ** 2)) > np.sqrt(np.mean(mix_r[0] ** 2))
    assert "NOT measured HRTF" in rep["model"]

def t_scene_multi_and_gate():
    a, b = _tone(220.0, 1000).astype(np.float32), _tone(330.0, 500).astype(np.float32)
    mix, rep = render_scene([{"audio": a, "azimuth_deg": -45, "distance_m": 2},
                             {"audio": b, "azimuth_deg": 45}], SR)
    assert mix.shape == (2, 1000) and rep["sources"][1]["padded_samples"] == 500
    try:
        render_scene([], SR); raise AssertionError("should gate")
    except ValueError as e:
        assert "Lift:" in str(e)

# spec instruments ----------------------------------------------
def t_spec_missing_and_complete():
    r = si.validate_aligned_path_spec(None)
    assert r["status"] == "NOT-SEATED" and "path_office" in r["missing"]
    full = {k: "x" for k in ("chain_position", "path_office",
            "failure_behaviour", "inputs", "processes",
            "outputs", "tolerances")}
    r2 = si.validate_aligned_path_spec(full)
    assert r2["status"] == "AWAITING-FOUNDER-SEATING" and not r2["missing"]
    rk = si.validate_kon77_spec({"root": "root@axone.me"})
    assert rk["seated"] == ["root"] and "authority" in rk["missing"]

def t_activation_refuses_with_proof():
    try:
        si.activate("Kon 77 (KY) Enclave", {})
        raise AssertionError("should refuse")
    except PermissionError as e:
        assert "Reasoning:" in str(e) and "Lift:" in str(e)


if __name__ == "__main__":
    for name, fn in sorted(dict(globals()).items()):
        if name.startswith("t_"):
            check(name, fn)
    print(f"{PASSED} slice-C tests passed.")
# 93 — Live, Love, and let Love, Live.

# 93
# ---------------------------------------------------------------------
# make_hook_fixture.py -- the runner that hands the vocalizer
# host battery its filed material.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe,
# ARR, All Rights Reserved, Without Prejudice.
# Written II day of December, Anno V:xii e.n. (2026 e.v.), under
# the Method of Science, Aim of Religion -- Scientific
# Illuminism.
#
# MECHANISM: the Stage D vocalizer battery (vocalizer_host_test
# .cpp, check 2) weighs the seat's detector against FILED
# MATERIAL: the DiffSinger Phase 1 phase-proof render and the
# run's REALIZED sequence. This runner extracts the fixture the
# battery reads:
#   argv[1] (out): the assembly WAV's samples as raw float32
#                  (mugetsu-hook.wav, mono 44.1 kHz, PCM_16 ->
#                  float / 32768)
#   argv[2] (out): the note grid, one line per note --
#                  "startSec durSec midi" -- built from
#                  sequence-realized.ds: each line's offset plus
#                  its notes' REALIZED durations, a note's
#                  duration being the sum of its phonemes'
#                  ph_dur (the duration model's own grid, grouped
#                  by ph_num). The score's grid (spec.json) is
#                  NOT the sung grid; the realized file is the
#                  run's own record of what was sung, and the
#                  battery weighs against the record.
#
# USAGE: python3 make_hook_fixture.py <wav.f32> <notes.txt>
# The run folder is read from its standing seat under
# studio-runs/; nothing in it is edited.
# ---------------------------------------------------------------------

import json
import struct
import sys
import wave
from pathlib import Path

RUN = (Path(__file__).resolve().parents[3]
       / "studio-runs" / "mugetsu-hook-engine-run1")

NAMES = {"C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3,
         "E": 4, "F": 5, "F#": 6, "Gb": 6, "G": 7, "G#": 8,
         "Ab": 8, "A": 9, "A#": 10, "Bb": 10, "B": 11}


def _midi(name):
    if name == "rest":
        return 0
    cut = 2 if ("#" in name or "b" in name[1:]) else 1
    return 12 * (int(name[cut:]) + 1) + NAMES[name[:cut]]


def main():
    wav_out, notes_out = sys.argv[1], sys.argv[2]
    w = wave.open(str(RUN / "mugetsu-hook.wav"))
    frames = w.readframes(w.getnframes())
    samples = struct.unpack("<%dh" % (len(frames) // 2), frames)
    with open(wav_out, "wb") as f:
        f.write(struct.pack("<%df" % len(samples),
                            *[s / 32768.0 for s in samples]))
    seq = json.loads((RUN / "sequence-realized.ds").read_text())
    lines = []
    for entry in seq:
        ph_dur = [float(x) for x in entry["ph_dur"].split()]
        ph_num = [int(x) for x in entry["ph_num"].split()]
        t = float(entry["offset"])
        k = 0
        for num, name in zip(ph_num, entry["note_seq"].split()):
            dur = sum(ph_dur[k:k + num])
            k += num
            lines.append(f"{t:.4f} {dur:.4f} {_midi(name)}")
            t += dur
    Path(notes_out).write_text("\n".join(lines) + "\n")
    print(f"fixture: {len(samples)} samples, {len(lines)} notes")


if __name__ == "__main__":
    main()
# 93 -- Live, Love, and let Love, Live.

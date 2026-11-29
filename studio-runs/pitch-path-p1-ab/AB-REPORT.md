# P-1 A/B REPORT — STAIRCASE vs CONTINUOUS PITCH PATH

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XXIX day of November, Dies Solis, Sol in 7° 38' Sagittarius,
Luna in 19° 51' Leo, Moon 10 / Day 3 of 28, Anno V:xii e.n. (2026 e.v.)
Method of Science, Aim of Religion — Scientific Illuminism.

## The take

One line — **hook-l1** of the DETROIT MUGETSU hook, built from
run 2's filed `spec.json` (same score, same lyrics of record) —
rendered through the full DiffSinger bridge (duration →
variance → acoustic → PC-NSF-HiFiGAN) **twice**, every
parameter frozen except the pitch road:

- `staircase/` — no `pitch_path` key: the prior road.
- `path/` — `pitch_path` engaged (default parameters).

Both runs saved their F0 tracks (`f0/hook-l1.f0.npy` emitted,
`f0/hook-l1.staircase.npy` the staircase reference) and their
audio (`vocal.wav`, `lines/hook-l1.wav`). Both F0 tracks were
measured by `vocal_exam.judge_pitch_path` on each run's own
realized phoneme frames. Driver: `build_ab.py` in this folder;
raw figures: `ab-figures.json`.

## The figures

| Measure | Staircase | Path |
|---|---|---|
| Realized frames / seconds | 130 / 1.5093 s | 130 / 1.5093 s (identical — the path never retimes) |
| Max charged step (cents/frame) | **400.00** | **87.96** |
| Charged steps / consonant steps excluded | 117 / 12 | 117 / 12 |
| Violations of the 100 cents/frame bound | **3** | **0** |
| Continuity verdict | **FAIL** | **PASS** |
| `note_slur` (.ds) | `0 0 0 0 0 0 0` | `0 1 1 1 1 1 1` |
| Path stats | — | 3 vowel→vowel glides, 2 consonant glides, 5 overshoots, 1 scoop, 0 vibrato spans |
| Bridge wall time | 27.26 s | 20.69 s |

## The vibrato boundary, stated plainly

Hook-l1 holds **no vowel phoneme at or past the 0.30 s
sustain floor** (the line is 1.51 s of short morae), so the
judge's vibrato leg reads **UNSUSTAINED on both roads** and
the seat correctly applied no vibrato spans. The vibrato leg
of the sworn test stands proven where a sustained vowel
exists — the unit tests' planted 0.60 s vowel, measured at
≥ the 10-cent depth floor in the 4–7 Hz band
(`tests/test_studio_pitch_path.py::TestVibratoMeasured`) —
not on this line. No figure here claims otherwise.

## What this proves and what it does not

Proven: the emitted F0 track in path mode is continuous
within the stated bound outside consonant boundaries (and,
on this line, at consonant boundaries too — max charged
step is the charged figure; the seat's limiter holds the
bound everywhere voiced), the staircase is not, durations
are untouched, and slurs are written where notes join
without a rest. Not proven here: the founder's ear on the
path audio — that gate is his, and the A/B audio stands in
this folder for it.

93 — Live, Love, and let Love, Live.

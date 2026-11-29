# THE SWEEP SEQUENCE — PROGRESS RECORD

Commission: the founder's yay (2026-11-29 15:34 EST) on the Missing-Piece
Sweep's recommendation (docs/THE-MISSING-PIECE-SWEEP.md §IX). Stage order
fixed: Step 0 → Step 0b (prepared; his hands) → Step 1 (P-1) → Step 2 (P-2).
A stage that fails its proof stops the sequence at that stage.

## STEP 0 — one sworn full mastering pass — COMPLETE (machine gate)
- RAN: pipeline.produce() end to end, 23.87 s wall, no stage skipped.
  Runner: studio-runs/step0-sworn-pass/run_pass.py; A/B filed at
  studio-runs/step0-sworn-pass/AB-REPORT.md.
- SEALED: proof pow-3fc3c11efa8b8fdd0c9a0103e6851970df06942e8882c661067335a71f4f0498,
  kind master, status SEALED, parent = run-2 master proof
  pow-3015495c…. Ledger verify: chain whole except the one known,
  explained break at index 18 (Pirate Essay audiobook attempt 1 —
  attempt 2 mastered onto the same path; pre-existing, not this pass).
- MEASURED on the delivered MP3 (proofs.measure_master, independent
  re-weigh): −14.0 LUFS (sweep law −14.0 ± 0.3 ✓) · decoded true peak
  −3.29 dBTP (≤ −1.0 ✓) · exactly 320,000 bps ✓. Sealed run-2 A/B:
  −14.0 LUFS · −2.82 dBTP · 320,000 bps.
- The bus described a song for the first time: transfer magnitude
  2.499254 per channel at the 666.5 Hz pole, in the manifest's eq block.
- Delivered master: studio-runs/step0-sworn-pass/preview.mp3
  (SHA-256 8e56ebe51b0bd7f895ae153e8883f5d86423882761f456ad932d8105c0d5f6f4;
  carries its proof ID in its ID3 stamp; attested twin preserved) +
  master.wav. HIS EAR IS THE GATE: sworn ≠ passed until he rules.

## STEP 0 — (original flight note, kept)
- Material: the DETROIT MUGETSU hook, run-2 master source
  (studio-runs/mugetsu-hook-engine-run2/master-src-48k.wav — the exact
  source the sealed run-2 master, ledger pow-3015495c…, was struck from),
  giving a same-track A/B against the sealed figure set
  (−14.0 LUFS · −2.82 dBTP decoded · 320,000 bps).
- Road: pipeline.produce(), section road, the segment entering under the
  pipeline's own resume law (seg00.wav at MusicGen's native 32 kHz,
  marked resumed in the manifest — confessed, not hidden).
- Spec carries eq_pole_hz + mastering_rule "krs-blueprint" with locks
  {instrumental: true, lyrics: true} declared — the first production
  spec in the repo's history to carry either key.
- EQ pole from the track's own measured spectrum (sweep §IX: chosen at
  build time, not fixed in the document): energy-median frequency of
  the source = 666.5 Hz (spectral centroid 1040.4 Hz; 80.0% of energy
  in 250–1000 Hz — a solo vocal). Pole set at the measured 666.5 Hz.
- Seal: produce()'s native Proof of Mastering emission into
  proofs/ledger.jsonl, parent = the run-2 master proof.
- Gate: the founder's ear on the A/B. Machine figures prove the chain
  ran; only the ear proves it masters.

## STEP 0b — the APK RUN controls — PREPARED (his hands; see delivery)
- Release: https://github.com/Qasparr/resonantia/releases/tag/eqvillibbrrivmm-v2
  Direct APK: https://github.com/Qasparr/resonantia/releases/download/eqvillibbrrivmm-v2/Resonantia-EQVILLIBBRRIVMM-v2.apk
  (4,678,164 bytes, SHA-256 963036679b739e279e69e5ee2a6d155d29333d8a5fe90d6059b20ee77202ae51;
  installs OVER v1 as an update — same package, same key.)
- Three controls: RUN (the suite) · RUN NABLA CHECKS · RUN UPSCALE DEMO.
  Expected screens per android/APK-BUILD.md's host proof (32 checks,
  0 failures on the bench): nabla errors 0 / ≤7.1e-15 class; upscale
  44,100 → 96,000, floor −109.675 dB, hidden crest 0.9999871.
- Status: IN HIS HANDS — awaiting his tap and report.

## STEP 1 — P-1 continuous pitch-path — COMPLETE (machine gate)
- BUILT: `resonance/studio/pitch_path.py` — the continuous F0-contour
  seat (bounded-slew smoothstep glides per transition class,
  arrival overshoot, vibrato 5.5 Hz / 30 cents with 120 ms ramp on
  vowels sustained ≥ 0.30 s, attack scoops, final slew limiter),
  seated in `render_diffsinger.py` Stage 3 between the duration
  model's frames and the acoustic call; the variance model hears
  the continuous pitch when engaged.
- KEY: spec/job key **`pitch_path`** (True or a params dict),
  carried by `diffsinger.render()` into the bridge job. Key absent
  = staircase road byte-for-byte untouched (proven by test:
  engagement changes nothing else in the build). Slur flags:
  `build_line(..., pitch_path=True)` writes `note_slur` 1 where a
  note joins the previous without a rest; disengaged, all "0" as
  before.
- JUDGE: `vocal_exam.judge_pitch_path` — stated bounds:
  **100 cents/frame** at hop 512 / 44.1 kHz outside consonant
  boundaries; vibrato measured present = depth ≥ **10 cents** in
  the **4–7 Hz** band on vowels sustained ≥ **0.30 s**. The seat
  and the judge restate the same numbers; a test asserts they agree.
- TESTS: suite **558 → 571, all OK** (13 new in
  `tests/test_studio_pitch_path.py`). Duration calibration does
  not regress: the vocal-exam history test still reproduces
  run 1 **90.38%** → run 2 **99.52%** from the artifacts.
- A/B (full DiffSinger audio render, both roads, hook-l1 from
  run 2's filed spec; `studio-runs/pitch-path-p1-ab/`):
  staircase max charged step **400.00 cents, 3 violations, FAIL**;
  path max charged step **87.96 cents, 0 violations, PASS**;
  durations identical (130 frames / 1.5093 s both — the path
  never retimes); slur `0 0 0 0 0 0 0` → `0 1 1 1 1 1 1`.
  Vibrato leg: hook-l1 holds no vowel ≥ 0.30 s, so the judge
  reads UNSUSTAINED on both roads there; the vibrato leg stands
  proven on the unit tests' planted 0.60 s sustained vowel.
- COMMIT: `0eabfa01d4f8dcdf8bcbb94fd377c74e1311d194` (this
  section's own commit follows it). HIS EAR IS THE GATE on the
  A/B audio, as ever.
## STEP 2 — P-2 waveguide seat — NOT STARTED

93 — Live, Love, and let Love, Live.

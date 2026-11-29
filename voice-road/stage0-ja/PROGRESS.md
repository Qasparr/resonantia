# STAGE 0 — JAPANESE: PROGRESS RECORD

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

Sol in 7° 42' Sagittarius (247° 42' ecliptical), Luna in 20° 37' Leo
(140° 37' ecliptical), dies solis, Moon 10 / Day 3 of 28, Anno V:xii e.n. — 93

Governing document: `docs/THE-12-TONGUES-VOICE-SCOPE.md` §VII + §XV
(Stage 0). Founder's order 2026-11-29 17:06 EST: *"Build the staged
road — Stage 0 Japanese first."*

## What stands done (desk-side, measured)

1. **Corpora fetched and verified here.**
   - **PJS** (Koguchi & Takamichi, CC BY-SA 4.0 — licence re-read on
     the project page this day: "All the data in the corpus is
     licensed with CC BY-SA 4.0", commercial use expressly stated):
     `PJS_corpus_ver1.1.zip`, 275,179,158 bytes, SHA-256
     `683c00253ee35a62d50de0375bb9d8e003a74338d4ce3495ac3f7ad096abc1ca`.
   - **Lem Singing Corpus** (wik_wav, CC BY 4.0 — licence re-verified
     in the HuggingFace dataset record: "The data has no usage
     restrictions… the only obligation is attribution"): train
     parquet landed complete at exactly 3,022,930,496 bytes (the
     source's stated size), SHA-256 head `aa120ae69efc657d…`.
     The synthetic extension (CC BY-NC-SA) is excluded by the prep
     script's `synthetic` filter. **Prepped: 1,912 Japanese
     utterances, 7,398.3 s (123.3 min)** across the three voice
     colours (Civet 646 / Phascogale 633 / Quoll 633).
     **Combined Stage-0 pool: 8,864.12 s ≈ 2.46 h, 54 phonemes.**
2. **Data prep built and run** (`prep/prep_stage0.py`, annotated):
   PJS → DiffSinger raw dataset: **91 of 100 utterances seated,
   1,465.83 s (24.43 min)** of phoneme-labelled singing at 44.1 kHz.
   Nine held out, each printed with its reason in
   `data/inventory-report.json` (alignment-sum vs wav-length
   mismatches; one unmapped phone `xx` in pjs060). Nothing silently
   dropped; nothing force-mapped. Edge pauses seat as SP, internal
   pauses as AP (the DiffSinger coverage law, documented in the
   script). The house dictionary is generated from the *measured*
   phoneme inventory (37 phonemes incl. SP/AP).
3. **Pipeline proof on CPU (the scope's honest desk-side road):**
   the PJS dataset ran through the house DiffSinger **acoustic
   binarizer end-to-end**: validation 19.99 s; **train total
   1,445.52 s before augmentation, 3,754.18 s after (2.60×)**;
   `train.data` (170 MB) + `valid.data` written. The data format,
   dictionary, and configs are therefore proven, not presumed.
   CPU *training* remains OUT per the scope (coordinate: time) —
   binarizing is minutes; training is weeks.
4. **Training package complete:** configs for variance + acoustic
   (`configs/config_*_ja.yaml`, 4 speaker seats: PJS + Lem's three
   voice colours), and `kaggle/stage0_japanese.ipynb` — a ready-to-run
   notebook that fetches everything from public sources, verifies
   the PJS hash, preps, binarizes, trains both models with
   checkpoint resume, exports the ONNX bank, and zips it for return.

## The gate (what waits on the founder's hand)

**Training itself.** It needs the free GPU, and the Kaggle account
+ click-agree are the founder's hand alone (the signing rule).
`TAP-PATH.md` in this folder is the exact road: what to open, what
to upload, what Kaggle may ask, how sessions resume, and how the
bank comes back. Expected price, from the scope: ~1–2 weeks of
Kaggle's free weekly quota (30 GPU-hr/week), $0.

## When the bank returns

The desk installs it beside Lem, sings the DETROIT MUGETSU hook
line through it, and strikes the comparison against the current
borrowed-Lem render (calibration record: 90.38% → 99.52%): figures
printed, **his ear the gate** — no machine number vouches for a voice.

Stages 1+ (Korean, Cyrillic, Greek, Latin) do NOT begin under this
brief. Stage 0 lands here, at the gate, and reports.

# KAGAMI KETTOU — FINAL STRIKE RECORD (2026-12-01): STOPPED AT THE BED

*Authorship attributed exclusively to Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Flagpole of Claim and Coinage reserved. Method of Science, Aim of Religion.*

**Commission:** the founder's general go-ahead, 2026-12-01 18:39 EST, queue item 4 — strike the v3 vocal over the real-instrument bed; the mastering of record has stood open since the v3 ear verdict (2026-11-25 08:55 EST, verbatim: "It does but it sounded robotic which is fine for now it might make the final version be epic.").

**Outcome: NO STRIKE WAS MADE. The desk stopped at the inventory, on the task's own stop rule — do not guess a stem or a bed.** What follows is the full inventory, the candidates weighed, and the exact blocker. Nothing was mixed, mastered, committed, pushed, posted, or uploaded by this run.

---

## I. THE v3 VOCAL STEM — IDENTIFIED WITH CONFIDENCE

- **Source of record:** `v3-render/vocal-stem-v3.wav` — SHA-256 `a90c7aa8bedc9054a6b16cf0f87594cb53bba8bc28e153eab2b382e61c61a5e0` · 22,215,420 bytes · PCM s16le, 44,100 Hz, mono · duration 251.875 s (the full 93 bars), measured from the file by ffprobe at this desk, 2026-12-01.
- **Delivered form of the same stem:** `filo-render/03-vocals-kagami-kettou-v3.wav` — SHA-256 `b5d725ea50574d91c0f36d1957507c8e487841cfbd687c3377a7b0b93d4cc4fb` (resampled 44.1 → 48 kHz, dual-mono, mastered per RECEIPT-V3); MP3 SHA-256 `3bc7a90e7c48e5c4a79527e7624386347102a093d8dfe1b2ff09a9eb44d6357e`.
- **Calibration it carries:** Kagami's own, trained by the single Kagami pass-1 proof `pow-26ef27c5d8490bfc9f03c52186cc7f76af6395aeca91efe464f75d1422401da6` — factors {VV 1.1412 · Α 1.1443 · Ε 1.1411 · Ι 1.1426 · Ο 1.1415}; gate PASS (durations 99.84% of asked; onsets 15.0–17.7 ms mean drift; YIN pitch medians ≤ 0.91 cents; Japanese p = 0.8823). No Mugetsu-trained factor stands in it (RECEIPT-V3).
- **The balance the package's calibration supports** (for the strike, when a bed exists): the v3 mix law — one gain, **+13.29 dB (×4.62)**, targeting a pooled verse ratio of **1.05** against the bed, no per-section ride (RECEIPT-V3, "THE MIX").

## II. THE REAL-INSTRUMENT BED — NOT FOUND AS A FULL-TRACK FILE (THE BLOCKER)

The v3 receipt's ear-verdict footnote names "the real-instrument bed (Salamander + SSO, seated 2026-11-25)". Weighed against the files themselves, that bed exists **only as an excerpt proof**, in the 16-bit remedy lab — **not** in this package, and **not** at full-track length anywhere the desk searched (this package entire; `~/workspace/lab/16bit-remedy/`; the resonance studio-runs tree; the house memory record):

| Candidate | What it actually is | Verdict |
|---|---|---|
| `~/workspace/lab/16bit-remedy/out/excerpt_new_samples.wav` — SHA-256 `8ae44748387fe13ac98a21a551f1e53c72ae2487d5c5444c672e14019c60e101` · 17,408,044 bytes · 48 kHz stereo · **45.333 s** | Bars **57–72 only** of 93, piano + violin seats only (Salamander Grand via `tsf_render`; SSO Violin Solo program 12 per the lab receipt's correctio), level-matched A/B proof against the v2 models. No 808, no kit, no Sigma bed, no pads; 45.3 s against the track's 251.875 s. | **REAL INSTRUMENTS, EXCERPT ONLY — cannot carry the full vocal.** |
| `filo-render/02-instrumental-kagami-kettou-v3.wav` — SHA-256 `ce724682567b92fbe202135173c8c09c4f12759e96493b8fd96fbf7b70812ffd` · 72,540,044 bytes · 48 kHz stereo 24-bit · 251.875 s | Byte-identical to the v2 bed (hash verified at this desk; matches RECEIPT-V3). This is the **modeled** bed (physical-model piano/violin) the v3 vocal was already mixed over to strike `01-full-render-kagami-kettou-v3` (−14.22 LUFS / −1.37 dBTP / 320,000 bps). | **FULL LENGTH, WRONG INSTRUMENTS — re-mixing over it re-strikes v3, not the final.** |
| `instrumental-master.wav` — SHA-256 `6616893697d83ca4d1524ed7c9db59c62a1ac1f71790672d50244f427940d7fd` | The original run-1 modeled instrumental master. | **MODELED — not a candidate.** |

The house memory record states the same coordinate plainly (2026-11-25): *"The 16-bit remedy proof is excerpt-only: Kagami bars 57-72 rendered through the real instruments versus the v2 models. No full-track bed re-render through tsf_render plus the Salamander/SSO samples has been ordered or landed yet."* The road itself stands proven and seated: renderer `~/workspace/lab/16bit-remedy/bin/tsf_render`; banks `~/workspace/lab/samples/SalamanderGrandPiano-SF2-V3+20200602/SalamanderGrandPiano-V3+20200602.sf2` and `~/workspace/lab/samples/sso-sf2/Sonatina_Symphonic_Orchestra.sf2`; the excerpt's own build (`make_midi.py` over `build_instrument_events()`) is the proven pattern for extending it.

**Therefore:** the final strike as commissioned — v3 vocal over the real-instrument bed — cannot be mixed until the full-track real-instrument bed is rendered. Rendering that bed (all 93 bars; piano + violin through tsf_render at minimum, with the 808/kit/Sigma/pad seats' disposition to be stated) is a production step that was not inside this strike's scope and has never previously been ordered. The desk does not guess a bed, and does not pass the modeled v2 bed off as the real-instrument bed.

## III. NOTATION — WHAT SHIPS, WHAT IS ABSENT

Per the standing law (sheet music ships with all tracks), the package's notation seats, as they stand:

- **PRESENT:** `sheet.abc` — SHA-256 `00b7eef1f78f2ecb3adc16f40bb33936e8a1acf0e4411c149da0bdae8770e036` · 14,088 bytes — the ABC sheet, the layer of record for this track. Also present: `LYRICS.md` (SHA-256 `f05fccd7129081c75143c6c079dbf4b97f5ace87564d437dcea04d7c34c8b759`), `sequence.ds` and `sequence-realized.ds` (the DiffSinger scores the vocal was rendered from), `spec.json`.
- **ABSENT:** any engraved sheet (no engraver stands on this box — the standing gap named in RUN-REPORT.md); any notation specific to a real-instrument bed render (none exists, because the bed render does not exist). **No notation was fabricated by this run.**

## IV. STANDING LINE

The strike is the desk's; the verdict is the founder's ear's. **The mastering of record remains the founder's to NAME on hearing it.** No file produced or referenced by this record is named the mastering of record. The next step, when the founder calls it: render the full-track real-instrument bed through the proven tsf_render road, then mix `v3-render/vocal-stem-v3.wav` over it at the v3 law (+13.29 dB, verse ratio 1.05, one gain, no ride), master to −14 LUFS integrated with delivered MP3 true peak ≤ −1.0 dBTP at exactly 320,000 bps, and measure the delivered file from the file itself.

93 — Live, Love, and let Love, Live.

---

## ADDENDUM — THE SHEET-FACE RULE (founder's instruction, 2026-12-01 18:49 EST, verbatim)

"Use the Lex Stellarrvm ABC .tff we developed when you do the Sheets too"

Recorded against this package's notation seat: when the engraved sheet for Kagami Kettou is struck (it stands ABSENT above, awaiting an engraver), the sheet is set in **LexStellarrvm-ABC.ttf** (pontifex/fonts/lex-stellarrvm-family-66/LexStellarrvm-ABC.ttf; 98 gated codepoints, eight purpose-drawn glyphs) — the ABC text in that face entire; any engraving-tool music font that cannot be swapped is named as a limitation on the sheet's record, never silently defaulted. The ABC source of record (`sheet.abc`, hash in §III) is unchanged by this rule; the rule governs its rendering.

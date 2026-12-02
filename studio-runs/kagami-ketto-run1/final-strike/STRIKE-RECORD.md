# KAGAMI KETTOU — THE FINAL STRIKE RECORD

## The full-track real-instrument bed, the v3 voice struck over it, the sheet engraved and embedded

A Scientific Illuminist record of the Kagami Kettou final strike

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
I day of December, Dies Martis, Moon 10 / Day 5, Anno V:xii e.n. (2026 e.v.)

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

---

## THE COMMISSION

The founder's tap, 2026-12-01 19:25 EST: *"Commission the full-track Kagami bed render, then strike."* The governing coordinates are the run's own `FINAL-STRIKE-RECORD-2026-12-01.md`, which weighed the candidates and held the next step ready. This record is what was built, measured, and shipped under that commission. **Nothing in this record names the strike the mastering of record. That name is the founder's alone, on hearing it. This strike awaits his ear.**

## §I — THE BED: SOURCE PER PART, PROGRAMS, DISPOSITIONS

The bed's composition source is the package's own ground truth — the event data of `build_kagami_ketto.py` (`build_instrument_events()` for the instruments, `vocal_events()` for the voices, `kit_steps()` for the kit) — the same data the ABC of record was written from. **The modeled v2 bed's audio was not used as a source for any part**; the modeled voices were re-computed only as balance references (below). No 45-second excerpt was spliced; the bed is the full 93 bars.

Renderer: the 16-bit remedy lab's TinySoundFont seat, `~/workspace/lab/16bit-remedy/bin/tsf_render`. Banks: Salamander Grand Piano SF2 V3+20200602 (SHA-256 `c2dc9b63…`, Alexander Holm, CC BY 3.0) and Sonatina Symphonic Orchestra (SHA-256 `5d0d79ff…`, Mattias Westlund, CC Sampling Plus 1.0) — the lab's credited seats, per its CREDITS.md.

| Seat | Source (package data) | Road | Program / seat | Notes struck |
|---|---|---|---|---|
| Piano RH + LH | `inst["RH"]` + `inst["LH"]` | tsf_render, one MIDI (vel. 92 / 80, the excerpt proof's velocities) | Salamander Grand, program 0 | 513 |
| Violin, melodic | `inst["VLN"]`, dur < 13 eighths | tsf_render (vel. 84) | SSO **12 = Violin Solo** | 202 |
| Violin, long tones | `inst["VLN"]`, dur ≥ 13 eighths | tsf_render (vel. 84) | SSO **2 = 1st Violins Sustain** | 14 |
| Super 808 bass | `inst["B808"]` | house seat `bk.eightoeight_note`, code-identical to the package's own render | — | 173 events |
| 808 kit | `bk.kit_steps()` per section | house seats `bk.kit_hit` (kick/snare/hat/rim), code-identical | — | 1,111 hits |
| Sigma bed (432/438 Hz) | `bk.SIGMA_BED` spec | house seat `bk.sigma_bed_render`, code-identical | — | continuous |
| Shion pads | close-section pad law | house seat `bk.pad_note`, code-identical | — | per package law |

**Dispositions, stated before rendering and held:** the two seats with real-instrument counterparts (piano, violin) render through tsf_render. The 808, kit, Sigma bed, and pads have no counterpart in the credited banks — the SSO's remaining seats (35 Mixed Choir, 39 Glockenspiel, 42 Xylophone — program 42 is XYLOPHONE, per the owned correctio; 12 is the Violin Solo) are seated by **no event in this piece**, so nothing was substituted for them, and no event was re-voiced to reach them. The four electronic seats render by the house's existing sworn seats — the package builder's own synthesis functions, imported, not re-implemented. The choice per seat stands in the table above; nothing was silently substituted.

**Balance of the sampled seats:** each sampled voice was gained so its full-track RMS equals the RMS of the package's modeled voice for the same events, computed at the package's own written gains (piano vel. 0.34 / 0.30; violin vel. 0.38) — the excerpt proof's law ("RMS-matched at the package's written gains"), extended from 45 seconds to the full track. Piano: modeled RMS 0.17325, sampled 0.05652, gain ×3.065 (+9.73 dB). Violin: modeled 0.05204, sampled 0.02998, gain ×1.736 (+4.79 dB).

**Length:** the grid is 251.875 s (93 bars × 13 eighths at 144 BPM); the bed file runs 255.000 s, the difference (3.125 s) being the instruments' natural ring-out past the grid, as the excerpt proof's renders also ring. Bed premaster (float, unmastered): `bed-premaster.wav`, 97,920,096 bytes, SHA-256 `5cf90feb…`; its coordinates: −9.83 LUFS, true peak +12.36 dBTP (see §II for what that peak cost and how it was met).

## §II — THE STRIKE: THE VOICE OVER THE BED

The vocal is `v3-render/vocal-stem-v3.wav`, SHA-256 verified before use: `a90c7aa8bedc9054a6b16cf0f87594cb53bba8bc28e153eab2b382e61c61a5e0` ✓. It is used **as it stands** — resampled 44.1 → 48 kHz by the exact rational 160/147, seated dual-mono, one gain, no ride, no re-pitching, no re-timing.

**The gain law, and the one place this strike parts from a number in the record — printed, not smoothed.** RECEIPT-V3's law is the verse ratio **1.05**; its +13.29 dB was the gain that law *computed* against the v2 mastered bed (pooled raw verse ratio 0.227 — re-measured at this desk against that bed: 0.2275 ✓). Against this new bed the raw pooled verse ratio reads 0.1136, so the same law computes **+19.32 dB (×9.242)**. Struck flat at +13.29 dB, the verses would read **0.525** — the voice buried at half the law's seat, the v1 failure this whole arc exists to repair. The strike applies the law, not the artifact of the old bed. Premaster verse ratios under the applied gain: Verse A 1.073, Verse B 1.030, pooled **1.0500**; Shion 2.324; Close 3.885 (the close stands forward by the package's own design, as in every prior render).

**Premaster conditioning.** The one coordinate where the new bed parts from the modeled record is crest: bed premaster true peak **+12.36 dBTP** against the modeled premaster's **+5.35 dBTP** (both measured at this desk; loudness matched, −9.83 against −9.94 LUFS) — the sampled piano's natural transients at the matched RMS. Struck raw through the package's mastering seat, that crest forced the ceiling trim to override loudness and the master landed at −16.56 LUFS, outside the law. The premaster was therefore conditioned with the house's own soft limiter (`pipeline.soft_limit`) at the same float ceiling, **−1.35 dBTP**, at premaster stage — the same seat and the same ceiling the modeled road meets inside `master_signal` after gain staging; no foreign processing was introduced. Raw premaster: −5.01 LUFS / +14.15 dBTP. Conditioned: −6.72 LUFS / +0.97 dBTP (the limiter bounds sample peaks at the ceiling; the oversampled true peak of the conditioned float reads as measured).

**Mastering** (the package's own `master_and_judge` seat, `pipeline.master_signal` → −14.0 LUFS, float ceiling −1.35 dBTP, WAV 24-bit + MP3, judged by `vocal_exam.judge_masterlaw` on the decoded MP3):

| Render | LUFS (law −14.0 ± 0.5) | Decoded TP (law ≤ −1.0) | Bitrate (law exactly 320,000) | Verdict |
|---|---|---|---|---|
| 01 full render | **−14.0** | **−5.99 dBTP** | **320,000 bps** | **COMPLIANT** |
| 02 instrumental | **−14.0** | **−2.15 dBTP** | **320,000 bps** | **COMPLIANT** |

Mastering reports: full — gain −7.28 dB, trim 0.00, ceiling did not override; bed — gain −3.18 dB, trim 0.00, ceiling did not override. Delivered balance, read as RECEIPT-V3 reads it (full master minus bed master): Verse A 0.763, Verse B 0.795, Shion 1.372, Close 1.738, overall 0.904 — beside v3's own delivered coordinates (0.725 / 0.768 / 1.354 / 1.724), the voice's delivered seat is the seat the law has always landed.

## §III — THE NOTATION: ABC OF RECORD, ENGRAVED SHEET, FACE RULE

**The ABC of record stands.** `sheet.abc`, SHA-256 `00b7eef1…`, is untouched by this strike and is the sheet embedded in the delivery (§IV).

**A seam found in the ABC, printed as found:** the ABC's bare-lowercase octave seat is ambiguous — `midi_token` maps octaves 4 and 5 to the same token, so the duel violin's `c` (MIDI 72) and the vocal chant's `c` (MIDI 60) print identically, and the ABC alone underdetermines the engraving. The engraved sheet was therefore struck from the package's **event data** (the ABC's own source), never from the ABC text.

**Three artifacts in the package's event data, printed at their coordinates, marked, never vanished, and not repaired by this build:** Shion's lines carry three non-sounding events from `tile_durations`' shave loop (its assert reads the sum, so a duration driven to zero or below still passes): (start 560.0 eighths, dur **−1.0**, MIDI 65), (start 575.0, dur **−3.0**, MIDI 65), (start 624.0, dur **0.0**, MIDI 65). They cannot sound and are not engraved. Their sounding neighbours overrun two barlines (bars 44 and 48), so Shion's staff is engraved in **two voices** at those seams; every other staff is single-voiced.

**The engraved sheet** (`kagami-kettou.ly` → `kagami-kettou.pdf`, 7 pages, SHA-256 `5c857df2…`): seven staves — Violin, Grand Piano (RH/LH), Super 808 Bass, 808 Kit (drum staff, the package's `kit_steps` law), KUROGANE, THE MIRROR, SHION — 13/8 at 144 BPM, section marks at their bars. Audit: the emitted notation text was decoded back to (bar, offset, duration, pitch) and compared against the source events — **exact for every voice**: Violin 230, RH 340, LH 173, 808 Bass 173, Kurogane 253, Mirror 239, Shion 145 = **1,553 pitched note segments**, plus 1,111 kit hits written from the same `kit_steps` data. The plate embedded in the delivery is page 1 of this PDF (`sheet-plate.png`, SHA-256 `6d4943be…`).

**Face rule (the Sheets Rule, 2026-12-01 18:49):** every text face on both sheet documents is **LexStellarrvm-ABC** (SHA-256 `c5d9ee54…`) — titles, instrument names, section marks, lyrics on the engraved sheet; and the ABC-face typeset (`kagami-kettou-abc-face.pdf`, 6 pages, SHA-256 `3c5f39c3…`) sets the ABC of record verbatim in LexStellarrvm-ABC at 8.0 pt on US Letter landscape, hash-gated against the ABC of record before a glyph was placed, failing closed on any codepoint the faces do not hold (audit: LexStellarrvm-Japanese holds 決・鏡・闘； LexStellarrvm-ABC holds —). **Limitation, printed as the Vox Fantasma strike printed it:** LilyPond's music glyphs themselves (noteheads, clefs, flags) are set in LilyPond's own Emmentaler music font, which cannot be swapped for LexStellarrvm-ABC — the engraved sheet's *text* is entirely in the house face; its *music glyphs* are Emmentaler, and that is stated here rather than silently defaulted.

## §IV — THE EMBED

The delivery MP3 carries its sheet through the QVBR sheet-embed seat (`resonance/studio/sheetembed.py`): the ABC of record as TXXX/SHEET-ABC, the plate as the APIC leaflet, and the SHEET-PROOF provenance frame, in an ID3v2.4 tag. Verification, weighed after the embed:

- Extracted ABC **byte-identical** to `sheet.abc` ✓
- Extracted plate **byte-identical** to `sheet-plate.png` ✓
- The seat's own checks: audio_untouched ✓, abc_intact ✓, plate_intact ✓
- Audio stream identity, weighed independently: source audio SHA-256 `a922b04c…` = embedded audio SHA-256 `a922b04c…` ✓
- The un-embedded master stands unchanged beside it (SHA-256 `05a8881c…` before and after the embed) ✓

Embedded delivery: `kagami-kettou-final-strike-embedded.mp3`, 10,347,101 bytes, SHA-256 `e3f25667…`.

## §V — FILES

| File | Bytes | SHA-256 |
|---|---|---|
| 01-full-render-kagami-kettou-final-strike.wav | 73,440,050 | `7780c898…` |
| 01-full-render-kagami-kettou-final-strike.mp3 (un-embedded master) | 10,202,925 | `05a8881c…` |
| 02-instrumental-kagami-kettou-final-strike.wav | 73,440,050 | `0f6f9626…` |
| 02-instrumental-kagami-kettou-final-strike.mp3 | 10,202,925 | `77a2f1f8…` |
| kagami-kettou-final-strike-embedded.mp3 (THE DELIVERY) | 10,347,101 | `e3f25667…` |
| bed-premaster.wav (float, unmastered, unconditioned) | 97,920,096 | `5cf90feb…` |
| kagami-kettou.pdf (engraved sheet, 7 pp) | 1,072,144 | `5c857df2…` |
| kagami-kettou-abc-face.pdf (ABC of record in the house face, 6 pp) | 144,837 | `3c5f39c3…` |
| sheet-plate.png (engraved p. 1, the embedded leaflet) | 129,445 | `6d4943be…` |

Builders, kept with the strike: `build_final_strike.py` (bed + strike), `build_kagami_sheet.py` (engraving + decode audit), `render_abc_face.py` (ABC-face typeset); machine records: `build-record.json`, `sheet-record.json`, `abc-face-record.json`, `embed-record.json`.

## THE CLOSE

The bed is newly rendered, full-track, through the house's real-instrument road; the v3 voice stands over it at the law's own seat; the sheet is engraved, audited note-exact, and embedded in the delivered file with its proof. **The strike awaits the founder's ear. The mastering of record remains his to name.**

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

93 — Live, Love, and let Love, Live.

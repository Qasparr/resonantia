<!--
93
The run report of POLYGLOT CALIBRATION RUN 1 — Phase 1 of the
Polyglot Crew Vocal Program (docs/POLYGLOT-CREW-VOCAL-PROGRAM.md).
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice).
VIII day of December, Dies Martis, Sol in Sagittarius,
Moon 10 / Day 12, Anno V:xii e.n. (2026 e.v.)
Scientific Illuminism: Method of Science, Aim of Religion.
Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
All Rights Reserved, Without Prejudice.
-->

# POLYGLOT CALIBRATION RUN 1 — RUN REPORT

**What this run is:** score-first render training and
calibration on the in-house Lem bank (BANK road, DiffSinger
plug point, the Divine Nine as the vowel interlingua). **What
it is not:** no voicebank was trained. The deferred neural
road (program Phase 4) has not started, and no entry fed by
this run claims otherwise.

**The sheets stood first.** `calibration-sheet.abc` (six
tunes: the Anchor in both tongues, the sworn line, the filed
hook line, the alto and tenor derived seats) and
`switch-sheet.abc` (the pilot, spans labeled) were written
before any render; the build refused to start without them.
abc2midi converted both sheets (seven MIDI files beside them).
The LilyPond engraving wall stands at its coordinate: in this
filesystem view neither `lilypond` nor `abc2ly` stands on PATH,
so no engraved PDF was struck; the .abc sheets and their MIDI
conversions are the sheet of record for this run.

**The resume coordinate, printed.** The first build process
was killed by a service restart during its second strike:
Sol Rey's strike stood complete on disk and was measured from
disk, not re-struck. Ari Sparkz's directory held bridge
intermediates and no manifest — an incomplete strike, never
measured, never entered; it was cleared and re-struck under
`resume_run.py`, which completed the run. A pre-flight smoke
render of Sol Rey's spec (10/10 aligned, median |cents| 3.3)
preceded the run and was superseded by the run's own strike
of the same spec, measured below.

## The strike, judged against the sealed criteria (program Section X)

Every render was measured note by note (autocorrelation over
each note's steady centre, confidence gate 0.30) and judged:
**criterion 1** — median |cents| ≤ 25 and ≥ 90% of notes
aligned; **criterion 2** — median (realized − written) within
±50 cents. All sixteen renders PASS both.

| Render | Tongue | Notes aligned | Median \|cents\| | Register (cents) | Verdict |
|---|---|---|---|---|---|
| Sol Rey | ja | 10/10 | 3.3 | +1.1 | PASS |
| Ari Sparkz | ja | 10/10 | 3.4 | +1.8 | PASS |
| Sage Archer | ja | 10/10 | 4.5 | +3.0 | PASS |
| Noir (near-whisper seat) | ja | 10/10 | 0.6 | −0.4 | PASS |
| Lullaby Lux — FIRST RENDER | ja | 10/10 | 1.6 | +0.1 | PASS |
| Harbor June — FIRST RENDER | ja | 10/10 | 7.5 | +2.1 | PASS |
| Qveen Bee | ja | 10/10 | 6.3 | +2.5 | PASS |
| Lady Lilith | ja | 10/10 | 5.4 | +1.2 | PASS |
| Banshee — FIRST RENDER | ja | 10/10 | 2.5 | +0.5 | PASS |
| Kurogane | en | 15/16 | 3.2 | +1.3 | PASS |
| Yami | en | 15/16 | 1.6 | +0.6 | PASS |
| Shion | en | 15/16 | 2.3 | +0.3 | PASS |
| Qveen Bee — filed line, as written | en | 9/10 | 11.6 | −7.1 | PASS |
| Qveen Bee — DERIVED SEAT alto (−5) | en | 9/10 | 13.8 | −2.1 | PASS |
| Qveen Bee — DERIVED SEAT tenor (−12) | en | 9/10 | 9.5 | −3.0 | PASS |
| Qveen Bee — PILOT SWITCH TRACK | en/ja | 37/40 | 12.6 | −2.2 | PASS (criteria 1–2; seams below) |

**Criterion 3 — the tongue's own contrasts kept: PASS.**
Every render's Nine ledger stands in its manifest. The
Japanese renders seat only the tongue's own five stations
(Α Ε Ι Ο VV); the schwa cell stands NOT-SEATED by design, no
note written or sung for it. The English renders seat
Α Ε Η Ω VV with consonants PASS_NATIVE; the English anchor's
schwa (ax) is sung as the tongue's own phoneme under its
UNSEATED station, exactly as the program prints it. No vowel
was forced onto a station its tongue does not hold.

**Criterion 4 — label honesty: PASS.** Every file is named
with member, tongue, and road (BANK); the register entries
this run feeds carry Bleats TTS; the alto and tenor strikes
are entered as derived seats of the Qveen Bee voice-family,
never as independent voices.

**The one unaligned coordinate, named.** In every English
strike, exactly one note reads under the confidence gate:
note 3 of the hook line, the syllable "tchets" (ch ax t s) —
the line's shortest vowel wrapped in the densest consonant
cluster — confidence 0.13–0.24 against the 0.30 gate, in the
filed line, in both derived seats, in all three Mugetsu
chant-cell renders, and in all three English spans of the
pilot. It is **counted, not forced**: the note was sung; the
measurement road cannot certify its centre, and the record
says so at the same coordinate every time rather than
interpolating a number. Aligned fractions stand at 0.90–1.00,
inside criterion 1's bar at every seat.

**Noir's near-whisper seat, at its size.** Her calibration
was struck at Phascogale base 53 with a damped pitch path
(vibrato 5 cents, scoop 15) — the quietest measurement of the
run (median |cents| 0.6). The manner stands as the program
prints it: register + path, the bank singing pitched — an
approximation of the near-whisper, labeled as such, not a
whisper synthesis.

## The pilot switch track — the seams (criteria 6–8)

One continuous performance (`pilot/pilot-switch-track.wav`,
14.03 s): [EN] hook line · [JA] sworn line 1 · [EN] hook line
· [JA] sworn line 2 · [EN>JA] the mid-line switch. Register
read on both sides of every seam (criterion 7): **no register
step at any seam** — the before/after medians stand within
+8.1/−0.0 cents of the written line on both sides of all five
seams, inside the one ±50 bar. One voice, one seat, through
every switch (criterion 7: PASS). The seam-adjacent ledgers
print in the pilot's manifest; the first vowel after every
switch seats at its own tongue's station (criterion 8: PASS).

| Seam | Written gap | Realized gap | Explained by |
|---|---|---|---|
| span1-en → span2-ja | 0.25 s breath | 0.618 s | breath + span 1's shortfall 0.368 s |
| span2-ja → span3-en | 0.25 s breath | 0.649 s | breath + span 2's shortfall 0.399 s |
| span3-en → span4-ja | 0.25 s breath | 0.618 s | breath + span 3's shortfall 0.368 s |
| span4-ja → span5a-en | 0.25 s breath | 0.660 s | breath + span 4's shortfall 0.410 s |
| span5a-en → span5b-ja (MID-LINE) | 0.00 s | 0.119 s | span 5a's shortfall 0.119 s exactly |

**Criterion 6 — judged at its coordinate.** None of the
criterion's failure modes occurred: no seam swallows a
phoneme, none doubles one, and every span starts exactly
where the sheet put it. The tiling **parts** on its absolute
measure: each realized gap exceeds the written gap by exactly
the departing span's duration-model shortfall (the bank
realizes ≈ 0.84–0.86× the asked durations, the road's known
wall, printed in the persona-proof record before this run).
The mid-line seam — the one the phase exists for — is the
tightest on the track: 0.119 s, the departing span's shortfall
to the digit, against a written gap of zero. The coordinate
stands printed, marked, not smoothed: the switch is clean in
every mode the criterion names as failure, and the seam's
width is the duration model's, measured seam by seam above.

## Files

- Sheets: `calibration-sheet.abc`, `switch-sheet.abc` (+ abc2midi conversions)
- Build: `build_run.py`; resume driver: `resume_run.py`; logs: `build.log`, `resume.log`
- Measurements: `measurements.json` (per-note, whole)
- Renders: `members/<member>-<tongue>/` (manifest + vocal.wav + lines), `qveen-derived/{filed,alto,tenor}/`, `pilot/`

The founder's ear is the final gate above every figure in
this report; nothing here is called good until he names it.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
All Rights Reserved, Without Prejudice.
93 — Live, Love, and let Love, Live.

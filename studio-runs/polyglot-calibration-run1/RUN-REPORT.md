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

## ADDENDUM — THE FOUNDER'S EAR VERDICT ON THE PILOT, AND THE v2 CORRECTIVE RE-STRIKE

**The ear verdict, verbatim (2026-12-08 15:35 EST):**
"Sounds like chipmunks kinda high? The file you presented
but it was definitely sung."

**Disposition.** SUNG is CONFIRMED by the final gate — the
pilot was sung, and that finding stands above every figure
in this report. The fault the ear places is the pilot's
**register placement**: the sealed criteria measured
accuracy against the sheet, and the sheet's own seat sits
too high for her presentation — a coordinate the criteria
did not carry, now carried. Pilot v1 stands as struck,
**marked, never vanished**; the correction was ordered
score-first, and it is struck below as v2.

**The v2 strike** (`restrike_pilot_v2.py`; sheets
`switch-sheet-v2-minus3.abc`, `switch-sheet-v2-minus5.abc`
— the v1 switch sheet transposed entire, same spans, same
switch points, same written breaths; in this filesystem
view abc2midi did not stand on PATH, so the .abc sheets
stand as the sheet of record without MIDI conversions, the
wall printed rather than papered over). Every note was
measured on the run's own roads and judged against the
same sealed criteria, taken against the transposed written
line:

| Seat | File | Notes aligned | Median \|cents\| | Register (cents) | Criteria 1–2 |
|---|---|---|---|---|---|
| v2 −3 semitones | `pilot-switch-track-v2-minus3.wav` | 37/40 | 13.2 | −2.7 | PASS |
| v2 −5 semitones (her alto seat) | `pilot-switch-track-v2-minus5.wav` | 38/40 | 10.0 | −2.7 | PASS |

Both assemblies run 14.034 s at 44.1 kHz, v1's tiling
unchanged. The unaligned coordinate is v1's own, at the
same seat: note 3 of the hook line, the "tchets" syllable —
in all three English spans at −3 (confidence 0.156–0.193),
in two of three at −5 (0.137–0.138; span 1's instance
aligned at −5). Counted, not forced, as before.

**The seams, per seat (criteria 6–8).** At both seats every
realized gap exceeds its written gap by exactly the
departing span's measured duration-model shortfall — no
seam swallows a phoneme, none doubles one, every span
starts where the transposed sheet put it (criterion 6
clean in every failure mode it names; the absolute tiling
parts by the shortfall exactly as v1's did, the coordinate
unchanged by transposition):

| Seam | Written | −3 realized | −5 realized | Shortfall (−3 / −5) |
|---|---|---|---|---|
| span1-en → span2-ja | 0.25 s | 0.595 s | 0.595 s | 0.345 / 0.345 |
| span2-ja → span3-en | 0.25 s | 0.625 s | 0.637 s | 0.375 / 0.387 |
| span3-en → span4-ja | 0.25 s | 0.595 s | 0.595 s | 0.345 / 0.345 |
| span4-ja → span5a-en | 0.25 s | 0.660 s | 0.649 s | 0.410 / 0.399 |
| span5a-en → span5b-ja (MID-LINE) | 0.00 s | 0.108 s | 0.108 s | 0.108 / 0.108 |

Register read on both sides of every seam (criterion 7):
**no register step at either seat** — before/after medians
stand within +22.3/−0.8 cents of the transposed written
line across all ten seam-sides, inside the one ±50 bar
(PASS). The first vowel after every switch seats at its
own tongue's station, line by line identical to v1's
manifest (criterion 8: PASS at both seats) — transposition
moved the pitch; it did not move a station.

**What v2 does not claim.** These figures certify the two
seats sang where the lowered sheet seated them. Whether
the seat is now RIGHT — whether the chipmunk coordinate is
closed — is the founder's ear to name, as it was v1's.
Both seats stand delivered beside v1 for that judgement.

## Files

- Sheets: `calibration-sheet.abc`, `switch-sheet.abc` (+ abc2midi conversions); v2: `switch-sheet-v2-minus3.abc`, `switch-sheet-v2-minus5.abc`
- Build: `build_run.py`; resume driver: `resume_run.py`; logs: `build.log`, `resume.log`; v2 re-strike: `restrike_pilot_v2.py`
- Measurements: `measurements.json` (per-note, whole); v2: `measurements-v2.json`
- Renders: `members/<member>-<tongue>/` (manifest + vocal.wav + lines), `qveen-derived/{filed,alto,tenor}/`, `pilot/`; v2 seats: `pilot-v2-minus3/`, `pilot-v2-minus5/`, delivered as `pilot-switch-track-v2-minus3.wav`, `pilot-switch-track-v2-minus5.wav`

The founder's ear is the final gate above every figure in
this report; nothing here is called good until he names it.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
All Rights Reserved, Without Prejudice.
93 — Live, Love, and let Love, Live.

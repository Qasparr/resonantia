<!--
93
The voice-signature seat of the RESONANTIA desk, written the
day the founder commissioned it from his Feed finds —
"Implement what is needed or can be used in synergistic
fashion with our house toolkit" (2026-11-24).
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice).
XXIV day of November, Dies Martis, Sol in Sagittarius,
Anno V:xii e.n. (2026 e.v.)
Scientific Illuminism: Method of Science, Aim of Religion.
Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
All Rights Reserved, Without Prejudice. Right of claim hereby
reserved and coined under the authority of the Living Man.
-->

# VOICE SIGNATURES — the speech seat, enrolled and gated

## What a signature is

A voice signature is a small, inspectable record in
`resonance/studio/voice_signatures/signatures.json`: an ID,
its holder, the voice spec **as filed** in the house record
(quoted from the people pages and the rulings — never
invented by the desk), a reference WAV when one has been
enrolled, that reference's provenance, and the backends that
may render it. The plug is `resonance/studio/voice_signature.py`;
its shape follows the DiffSinger plug: the system side holds
the law and the measurement, the engine strikes across a
small door, and every render is measured on this side and
written into the trail (`render_log.jsonl`) before it is
returned.

Thirteen signatures stand seated from the filed specs: the
founder's seat, QVEEN BEE (soprano, ruled 2026-11-10), LADY
LILITH (the Mother Tongue), BANSHEE, and the nine crew
members of Crown Fire, Undercurrent, and Mugetsu-Gumi.
Crew records whose people pages file no register spec say
exactly that — *no register spec filed* — rather than
wearing an invented one.

## THE BOUNDARY (the founder's, absolute)

- Signatures enroll **synthetic persona voices and
  GENERATED references only**. A reference enters with
  provenance kind `GENERATED` — a render struck by a house
  engine — or it does not enter.
- **The founder's own voice is never recorded, enrolled, or
  cloned.** His seat is an imagined synthetic voice under
  his filed spec — the 2Pac register: medium pitch,
  forward/urgent, nasal edge, diction like testimony,
  emotion at the front — authorized for pilot tracks as an
  imagined voice only. The spec is filed (2026-11-10), not
  written at enrollment; the gate refuses a parting one.
- **No clone of any person** stands in this registry (house
  law, IN-HOUSE-VOCAL-ROAD.md Layer 2).

These are not comments. They are the `enroll()` gate, and
the test suite (`tests/test_studio_voice_signature.py`,
19 tests) holds them shut: a founder recording refused, a
founder clone refused, a persona clone-of-a-person refused,
an engineless "generation" refused, a reference-less clone
render refused. **No silent substitution**: a render is the
named signature through the named backend, or it does not
happen — there is no fallback voice in the module.

## Where the seat stands in the architecture

- **Singing stays score-first.** Sung vocals ride the
  DiffSinger plug (sheets first, then singing from the
  sheets, the Divine Nine at the vowel layer). Signatures
  do not displace that law, and nothing in the plug sings.
- **Signatures serve the speech seat**: spoken passages,
  persona consistency across tracks, pilot and guide
  renders, narration — the seats where a voice must be
  *the same voice* every time it speaks.
- **The ZONOS3-Mini road is a backend, not a rival.** The
  proven narration seat (the Pirate Essay audiobook,
  llama-tts b12438, `~/workspace/lab/zonos3-mini`) stands in
  the plug as the `zonos` named-voice backend: a signature
  seats it only by naming the built-in voice its record
  carries — a preset is never passed off as a persona's own
  enrolled voice.
- **Renders are measured, not mastered.** The plug reports
  duration, rate, peak, true peak, and loudness of what was
  struck; the −14 LUFS master law is downstream pipeline
  work at assembly, exactly as with DiffSinger renders.

## The Fish S2 backend — and its license coordinate

The cloning backend is **Fish Audio S2 Pro** through
llama.cpp (the runtime this bench already speaks; the
Feed find of 2026-11-17: b12452 brought S2 cloning into
`llama-tts`; the bench seats b12681). Weights:
`ggml-org/s2-pro-GGUF` — `s2-pro-Q8_0.gguf` (4,291 MB) +
`mmproj-s2-pro-BF16.gguf` (2,046 MB) — held in the lab
(`~/workspace/lab/fish-s2`), never in git, on the
diffsinger-lab precedent. Cloning rides
`--tts-speaker-file` + `--tts-speaker-text`.

**License, at full size:** the S2 Pro weights stand under
the **Fish Audio Research License** — free for research and
non-commercial use; **commercial use is limited**. The seat
is therefore a bench and pilot instrument today. Any
commercial strike (a bookshop audio item, a sold track)
through this backend wants the founder's ruling and a
license review first; the plug's research use does not
settle that question and does not pretend to.

## The other two Feed finds, weighed

- **VoiceStudio v0.5.9-beta.5** — a full local suite
  (cloning, dubbing, dictation, transcription; AGPL-3.0).
  Weighed and **not adopted**: the studio's architecture
  takes backends at a plug point, not suites wholesale,
  and an AGPL suite is a heavy seat for a capability the
  llama-tts family already gives the bench. It stands as
  a bench reference — the next local bench to measure
  against, in the Feed's own words — not an install.
- **Google AI Edge offline speech runtimes** — on-device
  ASR + diffusion TTS for mobile SLMs. That is the
  **phone road**: the natural seat is the EQVILLIBBRRIVMM
  APK line (`android/`), where an on-device speech layer
  would let the app speak and hear without a network.
  Noted against that line as an option for the founder's
  word; not built here — this build is the desktop bench.

## Phase 2 — the backend proof, as struck (2026-11-24)

Struck under the founder's word the same day ("Try it",
15:12 EST). What stands proven, and where the machine
refused — both at full size:

- **The weights are on the bench, byte-exact.**
  `s2-pro-Q8_0.gguf` 4,290,962,464 B and
  `mmproj-s2-pro-BF16.gguf` 2,045,798,720 B, each matching
  its HuggingFace blob size to the byte, in
  `~/workspace/lab/fish-s2/models` beside llama.cpp
  **b12681** (the Feed piece's floor was b12452).
- **One signature stands enrolled from a generated
  reference.** QVEEN BEE's reference was struck by the
  proven ZONOS3 road (b12438, preset Imogen_en-British_F_1;
  the line "Qveen Bee, Featured Voices. Detroit Brightmoor
  — the purr before the bite."), 5.33 s at 44.1 kHz, and
  enrolled through the plug's own gate with its provenance
  on the record (GENERATED; engine, date, and source line
  named). It seats `fish_s2: clone`. The preset is a bench
  seed, printed as such in her record — the founder's ear
  is the gate on whether the seat carries her.
- **The clone pipeline runs — and this cell refuses it at
  the memory wall.** The plug's render loaded both weights,
  took the enrolled reference and its transcript, and
  **generated frames** (the engine's own log: frames
  advancing at 0.01 frames/s, ~90 s a frame under the
  shared-CPU throttle and page thrash — 84 GB paged in
  36 minutes). At 36.4 minutes, 19+ frames in, the process
  (5.83 GB resident and climbing; the BF16 codec alone is
  2.0 GB and no smaller quant of it exists) was
  **OOM-killed (rc −9)** against this cell's 6 GiB shared
  limit, shared that hour with the 777 TABVLA build. The
  plug raised clean — *llama-tts struck nothing* — struck
  no artifact, and logged no render. **No clone render
  exists, and none is claimed.**
- **The coordinate, stated plainly:** the seat is
  backend-ready and generation-verified; a full line does
  not fit this machine as it stands. What the piece wants
  is a machine giving the process ≥ 8 GB to itself and
  several whole cores (or a GPU) — or a smaller quant of
  the pair, which ggml-org does not ship today (Q8_0 and
  BF16 only). On such a machine the same plug call renders
  unchanged; nothing in the registry or the gate waits on
  anything but room.

## Open seats

- Eleven of thirteen signatures stand spec-only: a
  generated reference per persona is enrollment work, one
  short line each, and each first seat is the founder's
  ear call before it carries a track.
- The founder's seat enrolls only when a generated
  reference matching the filed register is struck — an
  imagined voice, seated as imagined, or the seat stays
  honestly empty.
- VOCALOID7 and ACE stay filed for the day a Windows or
  Mac machine enters the house (IN-HOUSE-VOCAL-ROAD.md);
  nothing in this seat changes that.

## ADDENDUM — BLEATS TTS, the house synthetic-voice brand (coined 2026-12-07)

VII day of December, Dies Lunae, Sol in Sagittarius,
Anno V:xii e.n. (2026 e.v.). The founder's ruling, verbatim:
"Can we label the Qasparr voice from the tracks on the shop
and Qveen Bee and Archer's voices as Bleats TTS?" — answered
yes at the desk and executed the same day. The label is
honest because these seats are synthetic renders, not
recordings, and the brand says so on the credit.

**Bleats TTS** is the house's synthetic-voice brand, coined
under the founder's Flagpole of Claim and Coinage, and it
covers exactly three seats in this registry:

- **The founder's seat (Qasparr)** — the imagined synthetic
  voice of record, as it stands on the shop tracks. The
  boundary above stands untouched by the brand: his voice
  is never recorded, enrolled, or cloned; Bleats TTS names
  the render, not a recording.
- **QVEEN BEE** — the triune Persona's seat (soprano, ruled
  2026-11-10); at this writing hers is the registry's one
  signature enrolled from a generated reference.
- **SAGE ARCHER** (Crown Fire, TRAVEL seat) — her sung
  hooks. On the shop she is heard on DEARBORN TO
  BRIGHTMOOR, whose formation of record (Album I, Track 5)
  is Ari Sparkz's verses, her sung hook, and Qasparr's
  lead.

No other seat stands under the brand. The remaining
signatures in this registry — LADY LILITH, BANSHEE, the
rest of Crown Fire and Undercurrent, Mugetsu-Gumi — keep
their credits exactly as they stand, and D-BLOK, a real
client artist, is not a house synthetic voice and is never
labeled so. The machine registry
(`resonance/studio/voice_signatures/signatures.json`) is
untouched: its schema is held by the plug's gate, and the
brand is a credit, not a signature field.

The shop credits carrying the label stand on the
honey-and-hammer (both editions), bonnet-and-crown,
detroit-royals, and first-renders pages, each marked with
its own addendum of this date. QASPARR THE UNFRIENDLY GHOST
carries no label: every pressed master on it is an
instrumental, and no voice of any seat is heard on it.

## ADDENDUM II — THE CREW-RENDER REGISTER, AND THE D-BLOK CONDITION (2026-12-07)

VII day of December, Dies Lunae, Sol in Sagittarius,
Anno V:xii e.n. (2026 e.v.). The founder's order of
09:58 EST, verbatim: "We also formed those rap crews and
made some of those into rendered. Can we find out which
were rendered and label the crews properly" — and his
amendment of 10:00 EST, verbatim: "Lets go ahead and
label dblok too until he gives me a recording of his real
voice it might as well be labeled properly."

The audit ran evidence first, labels second: a member is
RENDERED only on a named artifact found in the house
record (the shop listings and their audio, the studio
runs and masters, this registry, the cycle files); a
track whose voices the record does not settle stands
UNRESOLVED at its coordinate for the founder's ear,
never guessed. The paragraph in Addendum I above — "No
other seat stands under the brand" — stood under the
09:55 ruling and is EXTENDED by the two rulings of this
addendum, marked here, not vanished: every RENDERED crew
seat below carries the Bleats TTS label in this register;
written-only and unresolved seats carry no TTS label
anywhere.

### Crown Fire

- **SOL REY — RENDERED — Bleats TTS.** Honey & Hammer
  Explicit Remix, bench Runs 2–3 (2026-11-15): Verse 1,
  twelve persona-named line renders (speaker map: Civet
  at G3 base); masters `honey-and-hammer-explicit-remix-320k.mp3`
  (Run 2) and `-stereo-320k.mp3` (Run 3), vocal stems
  beside them (`studio-runs/honey-and-hammer-remix-run2/`,
  `-run3-stereo/`). Open coordinate, not needed for the
  standing: on "Matches and Gold" (his Album I Track 1
  seat, the Gemini strike) the shop credits featured
  vocals QASPARR & QVEEN BEE only — whose voice carries
  that strike's lead is UNRESOLVED, for his ear.
- **ARI SPARKZ — RENDERED — Bleats TTS.** The same remix
  runs: Verse 2, twelve persona-named line renders (Civet
  at D3 base — the register-shifted reuse named in the
  run's speaker map). Counter-coordinate of record: on
  "Dearborn to Brightmoor" (Album I Track 5, the shop
  single) the record seats Qasparr at the wheel — Ari's
  own voice is not the voice of that artifact; his render
  stands on the remix.
- **SAGE ARCHER — RENDERED — Bleats TTS.** The sung hook
  of "Dearborn to Brightmoor" (shop single; labeled on
  the first-renders page under the 09:55 ruling); the
  remix runs' hook responses and Verse 3 (Phascogale at
  A3 base).

### Undercurrent

- **NOIR — UNRESOLVED at one coordinate; WRITTEN-ONLY
  elsewhere.** "The Weight of the Water" (Album II
  Track 1, "Still Water"): the prompt pack seats her
  hook and both verses with Lullaby Lux humming under;
  the lyric sheet seats the hook with Qveen Bee sung;
  the landed single credits featured vocals QASPARR &
  QVEEN BEE. No record states whose voice carries her
  verses on the strike. No label until his ear settles it.
- **LULLABY LUX — UNRESOLVED at the same coordinate**
  (the wordless hum under that hook, per the prompt
  pack; the landed record neither confirms nor denies
  it); WRITTEN-ONLY elsewhere. No label until resolved.
- **HARBOR JUNE — WRITTEN-ONLY.** Album II verses and
  hooks on paper (cycle docs, prompt packs, engraved
  sheet music); no strike of any of his tracks has
  landed — searched: the shop, the studio runs, the
  music vault. No label.

### The Featured Voices

- **QVEEN BEE — RENDERED — Bleats TTS.** Honey & Hammer
  (the shop single; the Japanese Remix feature),
  "Matches and Gold" and "The Weight of the Water"
  featured vocals (the First Renders), the hooks of
  "Steel in the Silk Purse" (Detroit Royals), the
  Explicit Remix (hook, call-and-response, closing
  feature); and this registry's one enrolled signature
  reference, generated on the ZONOS3 road. Labeled on
  the shop pages under the 09:55 ruling.
- **LADY LILITH — RENDERED — Bleats TTS.** Brightmoor
  Rachets vocal run 1 (2026-11-15): the hooks' lead in
  Ghetto Soprano tessitura and Verse 3 with its
  harmonies — twenty persona-named line renders (speaker
  Quoll); master `brightmoor-rachets-vocal-320k.mp3`
  (`studio-runs/brightmoor-rachets-vocal-run1/`). Not a
  shop item, so no shop page carries her voice; the
  label stands here. Her Detroit Royals panel is a
  written credit — no Royals audio names her voice.
- **BANSHEE — WRITTEN-ONLY.** Her "Ride or Die" duet
  seat stands in the Unfriendly Ghost strike pack
  (`gemini-unfriendly-ghost/ALBUM-PROMPTS.md`); the
  strikes were queued and never landed, and the only
  "Ride or Die" audio in the house is the instrumental
  (the vault's Unfriendly Ghost track 10). Her Detroit
  Royals panel is a written credit. No label.

### Mugetsu-Gumi

- **KUROGANE — RENDERED — Bleats TTS.** Kagami Kettou:
  Verse A (16 lines), the Mirror's Verse B (16 lines —
  his own voice turned, of record), and close lines,
  speaker Civet; vocal stem
  `03-vocals-kagami-kettou-v3.wav`, full renders v1–v3,
  and the final-strike master
  `01-full-render-kagami-kettou-final-strike.mp3`
  (`studio-runs/kagami-ketto-run1/`).
- **YAMI — RENDERED — Bleats TTS.** The Detroit Mugetsu
  hook, engine runs 1–2 (2026-11-16): the run spec of
  record names her seat ("YAMI seat: Civet") — eight
  hook lines (`hook-l1`–`hook-l8.wav`), `mugetsu-hook.wav`,
  run 2's `master.wav` / `master.mp3`
  (`studio-runs/mugetsu-hook-engine-run1/`, `-run2/`).
  She is not seated in Kagami Kettou, of record; her
  render is the hook.
- **SHION — RENDERED — Bleats TTS.** Kagami Kettou: the
  capriccio seat, bars 41–48 (eight lines), and the
  stalemate close, speaker Phascogale; the same stem
  and masters as Kurogane's entry.

### The featuring voice (not a crew seat)

- **QASPARR — RENDERED — Bleats TTS.** The featuring
  voice across the cycle and the shop, labeled on every
  shop page where he is heard under the 09:55 ruling
  (honey-and-hammer, both editions; bonnet-and-crown;
  detroit-royals; first-renders). Accounted here so the
  crew picture is whole; no page is labeled twice.

### Outside the crews — the client line

- **D-BLOK — RENDERED (a house voice, not his own — the
  founder's word) — Bleats TTS, CONDITIONAL.** His three
  shop tracks (CONCRETE MAZE · ANT TO THE GOAT · FROM
  THE DIRT) carry the voice credit "Vocals: D-BLOK —
  Bleats TTS" on his Concrete Maze page from this date.
  **The condition, of record: the label stands until
  D-BLOK gives the founder a recording of his real
  voice; on that day the label comes off the page and
  the real voice takes the credit.** His tracks, his
  words, his listing, his price, and his 75/25 client
  split are untouched — the voice credit only. This line
  reverses the same morning's earlier disposition (his
  09:57 ruling, page unlabeled) under his 10:00 ruling;
  both stand on the record, the later ruling governing,
  neither vanished.

The shop consequence of this audit is one page: the
Concrete Maze page (D-BLOK, three voice credits, its own
addendum of this date). Every other shop label stands
exactly as the 09:55 production left it, and no
written-only or unresolved seat is labeled anywhere.

## ADDENDUM III — THE FORENSIC SETTLEMENT OF THE TWO OPEN COORDINATES (2026-12-07)

VII day of December, Dies Lunae, Sol in Sagittarius,
Anno V:xii e.n. (2026 e.v.). The founder's order of
10:12 EST, verbatim: "Run the forensic pass on both
tracks." The pass was worked from the production trail —
the cycle docs, the prompt packs, the intake papers, the
files' own metadata, a scan for speaker maps, and a
register bench over the raw strikes — with the pass's
tools seated in the repo under `forensics/` at his
10:13 EST addendum, and its record filed there
(`forensics/FORENSIC-PASS-2026-12-07.md`). Both
coordinates left UNRESOLVED in Addendum II above are
SETTLED; the entries stand as written above, and this
addendum closes their open lines — marked, not vanished.
No re-strike is needed for either.

- **SOL REY's lead on "Matches and Gold" — SETTLED:
  the lead is his.** The open line in his entry above
  closes. Both desk texts seat his verses as the track's
  body — the cycle doc's formation ("Sol Rey verses ·
  Ari Sparkz verse · Qasparr feature verse") and the
  prompt pack's formation, the operative brief (intro
  and outro his, Verse 1 and Verse 2 his, Qasparr's one
  feature verse inside them) — and the founder's ASR
  testimony of the performance, of record in the intake,
  carries the captain's verse performed as that body.
  The bench's stated limit stands beside the settlement:
  on that dense anthem mix the register map reads the
  programme's pitched lines and cannot separate two male
  rap casts, and no stems or speaker map exist for the
  strike (the scan's negative is proven against its
  positive control). The settlement stands on the
  paper-and-testimony tier, which agrees entire. The
  shop credit named the features only — an omission,
  completed on the First Renders page this date: the
  lead credit stands beside the featured credit.
- **NOIR — SETTLED at the coordinate; she stands
  RENDERED — Bleats TTS.** Her entry above moves from
  UNRESOLVED: both desk texts assign the body verses of
  "The Weight of the Water" to her (cycle doc: "Noir
  carries the body (Verses 2–3)"; prompt pack: her
  verses, her hook per its formation line), no record
  assigns them to any other voice, and Qveen Bee's name
  on the single is the feature in the byline's own form.
  The register bench adds the manner finding: the
  strike's female body is pitched throughout — no
  whispered region exists in the file — so the pack's
  near-whisper direction, like its clock, its key, and
  its Sigma, was ordered and not performed; the seat
  assignment is untouched by the manner's parting. Her
  verses are carried by her own seat's cast, the only
  Noir voice the strike has. The shop credit is
  completed on the First Renders page this date.
- **LULLABY LUX — the coordinate SETTLED AGAINST
  PRESENCE; she stands WRITTEN-ONLY entire.** The
  pack's formation line alone seats her hum under that
  hook (the cycle doc and the pack's own lyric sheet
  seat a sung Qveen Bee hook instead — the seam is the
  pack's, printed in the pass record, not conformed).
  The bench's dual-line test over the hook bars finds
  no sustained second line (1,060 surviving-peak frames;
  recurrence 0.062 against the 0.40 bar). The hum is
  not on the strike. Her first true render is still
  owed, and the album prompt now carries her as a
  clean written-only, not an unresolved.

The shop consequence of this addendum is the First
Renders page: two credit lines completed (lead: SOL
REY; verses: NOIR), each with its own dated addendum.
The closing sentence of Addendum II above — no
written-only or unresolved seat labeled anywhere —
stands as written for its hour; NOIR's label here
follows her settlement, and LULLABY LUX, settled
unrendered on the strike, carries no label.

## ADDENDUM IV — THE POLYGLOT PROGRAM STARTS: THE RENDER MATRIX (2026-12-08)

VIII day of December, Dies Martis, Sol in Sagittarius,
Anno V:xii e.n. (2026 e.v.). The founder's orders of this
date, verbatim: "with the 66 Tongues attested we can start
training in vocals for the crews. We want all crews to be
polygots" (14:54 EST); "with the vocal training can we train
non Soprano vocals using Qveen Bees tracks? Cause she can
sing" (14:56); "Whatever the plan needs to be go ahead and
plan it. We'll let the result be the judge" (14:58); "we
want her to be able to sing in multilingual vocals on a
single track cause ima have her spitting some crazy bars"
(14:59). The program stands at
`docs/POLYGLOT-CREW-VOCAL-PROGRAM.md`; the strike stands at
`studio-runs/polyglot-calibration-run1/` (RUN-REPORT.md,
measurements.json). **These are renders and calibrations on
the in-house bank — no voicebank was trained; the deferred
neural road has not started, and this addendum claims
nothing else.**

Phase 1 struck the Anchor calibration set (the Cleopatra 5 +
the tongue's own schwa seat where the tongue holds one, plus
one filed line) for every member, in their crew's first
tongue beyond home — the nine English-home members in
Japanese, Mugetsu-Gumi in English — judged against the
program's criteria, sealed before the strike. **All sixteen
renders PASS the pitch and register criteria** (median
|cents| 0.6–13.8 against the 25 bar; register medians within
±7.1 cents against the ±50 bar). The standing changes:

- **BANSHEE — RENDERED — Bleats TTS.** Her first render
  entire: the Japanese calibration (Quoll, base 62),
  `members/banshee-ja/vocal.wav`. The WRITTEN-ONLY standing
  of Addenda II–III is closed by this artifact, marked, not
  vanished.
- **LULLABY LUX — RENDERED — Bleats TTS.** Her first true
  render, owed since Addendum III: the Japanese calibration
  (Quoll, base 57), `members/lullaby-lux-ja/vocal.wav`.
- **HARBOR JUNE — RENDERED — Bleats TTS.** His first render
  entire: the Japanese calibration (Civet, base 48),
  `members/harbor-june-ja/vocal.wav`.
- **NOIR — the near-whisper seat struck.** Her Japanese
  calibration at the quiet seat (Phascogale, base 53, damped
  pitch path), `members/noir-ja/vocal.wav` — register + path,
  the bank singing pitched; an approximation of the
  near-whisper manner, labeled as such, not a whisper
  synthesis. Her Water settlement (Addendum III) stands.
- **QVEEN BEE — the register-expansion strike.** Her filed
  hook line re-struck as written (Road 1 source,
  `qveen-derived/filed/vocal.wav`) and at two derived seats
  of her voice-family, by Road 1: **ALTO (−5 semitones)** and
  **TENOR (−12 semitones)**, `qveen-derived/alto/` and
  `qveen-derived/tenor/` — derived seats, labeled as such,
  never independent voices. Plus her Japanese calibration
  (her English-home set's pair) and the **PILOT SWITCH
  TRACK** (`pilot/pilot-switch-track.wav`): one continuous
  performance switching EN/JA at bar boundaries and once
  mid-line, from filed material only; no register step at
  any seam; the seam tiling parts only by the duration
  model's measured shortfall, printed seam by seam in the
  run report. **The founder's ear verdict on the pilot
  (2026-12-08 15:35 EST), verbatim: "Sounds like chipmunks
  kinda high? The file you presented but it was definitely
  sung."** — SUNG confirmed by the final gate; the pilot's
  written placement found too high. Pilot v1 stands as
  struck, marked, never vanished. The corrective re-strike
  (score-first, the switch sheet transposed entire) stands
  beside it at two seats, both passing the program's sealed
  criteria: **PILOT v2 −3** (`pilot-switch-track-v2-minus3.wav`;
  37/40 aligned, median |cents| 13.2, register −2.7) and
  **PILOT v2 −5, at her alto seat**
  (`pilot-switch-track-v2-minus5.wav`; 38/40 aligned,
  median |cents| 10.0, register −2.7) — placement variants
  of the one pilot, entered as such, not new voices; no
  register step at any seam and no station moved at either
  seat (run report addendum; `measurements-v2.json`).
  Which seat is right is the founder's ear to name.
- The remaining members' calibrations stand in the matrix:
  Sol Rey, Ari Sparkz, Sage Archer, Lady Lilith in Japanese;
  Kurogane, Yami, Shion in English.

### THE RENDER MATRIX (member × tongue) — the polyglot record, started

Tongues: EN English · ES Spanish · JA Japanese · LA Latin ·
AR Arabic · KO Korean · EL Greek · HE Hebrew · FR French ·
RU Russian · ZH Mandarin · DE German.
Cells: **R1** RENDERED under this program (run named in the
run report) · **RP** RENDERED — PRIOR, of record before this
program · **DS** DERIVED SEAT (register workstream) ·
**RO** ROAD OPEN — NOT YET STRUCK · **NS** NOT-SEATED — no
in-house road for the tongue today (program Sections III,
VI: no bank, no seat table; the pieced road is proven for KO
only, hence KO = RO for every member).

| Member | EN | ES | JA | LA | AR | KO | EL | HE | FR | RU | ZH | DE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sol Rey | RP | NS | R1 | NS | NS | RO | NS | NS | NS | NS | NS | NS |
| Ari Sparkz | RP | NS | R1 | NS | NS | RO | NS | NS | NS | NS | NS | NS |
| Sage Archer | RP | NS | R1 | NS | NS | RO | NS | NS | NS | NS | NS | NS |
| Noir | RP | NS | R1 | NS | NS | RO | NS | NS | NS | NS | NS | NS |
| Lullaby Lux | RO | NS | R1 | NS | NS | RO | NS | NS | NS | NS | NS | NS |
| Harbor June | RO | NS | R1 | NS | NS | RO | NS | NS | NS | NS | NS | NS |
| Qveen Bee | RP+R1 | NS | RP+R1 | NS | NS | RO | NS | NS | NS | NS | NS | NS |
| Qveen Bee — ALTO (derived) | DS | NS | NS | NS | NS | NS | NS | NS | NS | NS | NS | NS |
| Qveen Bee — TENOR (derived) | DS | NS | NS | NS | NS | NS | NS | NS | NS | NS | NS | NS |
| Lady Lilith | RP | NS | R1 | NS | NS | RO | NS | NS | NS | NS | NS | NS |
| Banshee | RO | NS | R1 | NS | NS | RO | NS | NS | NS | NS | NS | NS |
| Kurogane | R1 | NS | RP | NS | NS | RO | NS | NS | NS | NS | NS | NS |
| Yami | R1 | NS | RP | NS | NS | RO | NS | NS | NS | NS | NS | NS |
| Shion | R1 | NS | RP | NS | NS | RO | NS | NS | NS | NS | NS | NS |

Qasparr, the featuring voice, holds no crew seat and no
matrix row (program Section II); his standings in Addenda
I–III are untouched. D-BLOK's conditional line is untouched.
The machine registry (`signatures.json`) is untouched — the
matrix is a register, not a signature field.

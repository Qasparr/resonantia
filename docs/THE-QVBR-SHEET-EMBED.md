# THE QVBR SHEET EMBED

*Subtitle:* A Scientific Illuminist treatment of the master that carries its own sheet

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
I day of December, Dies Martis, Sol in 9° 48' Sagittarius (249° 48' ecliptical), Luna in 18° 59' Virgo (168° 59' ecliptical), Moon 10 / Day 5 of 28, Anno V:xii e.n. (2026 e.v.)

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

---

## I. THE ORDER

The founder's order (2026-12-01 18:52 EST), verbatim: "Then we can use the QVBR upgrade we developed earlier to embed Sheets into the MP4 or MP3 itself with a similar upgrade to ID3v4."

Two readings ride with the order, printed in the open:

- **"ID3v4" is read as ID3v2.4** — per the founder's own corrected record (2026-10-01: the RESONANCE roadmap seats ID3v2.4 tags, correcting the initial "ID3v4" wording). The house's `resonance/tags/id3.py` header prints the same correction: there is no "ID3v4"; the honest current version is ID3v2.4.
- **QVBR is named with its charter expansion** — "QVBR — Quantum Variable Bitrate" (REBIS SINVSYSV Charter, §IV): the house's variable-bitrate line, whose developed substance in the record is the MP3 master law (320k-class VBR with the measured average printed honestly). **Correction at its coordinate, marked not vanished:** the desk's checkpoint summary carried QVBR as *unexpanded*; the REBIS study's record audit (2026-12-01) found the expansion seated in the charter itself, and the charter governs. Beyond the expansion, the charter seats no office, mechanism, or measurement for QVBR — and this build invents none.

The Sheets Rule of the same day (18:49 EST) governs the plate: every sheet is set in **LexStellarrvm-ABC**, the Family-66's ABC member.

## II. THE SEATS THAT ALREADY STOOD

The grep was run before a line was written, and the build stands on what it found:

- `resonance/tags/id3.py` — the v0.2.0 player-half seat: ID3v2.4 read/write (TIT2/TPE1/TALB/TRCK/TCON/TDRC + APIC) through **mutagen**. Mutagen is **not installed on this host** (measured at this desk), and the studio's law is stdlib-only, so this seat cannot be the build's engine here; it stands as the roadmap's record that ID3v2.4 is the house's tag version.
- `resonance/studio/mp3tags.py` — the sworn master seat: a pure-stdlib ID3v2 reader/writer that carries foreign frames payload-for-payload, re-emits as ID3v2.4, never touches the audio body, and already gives every delivered master its face (TXXX/RESONANTIA PROOF, the Flagpole in COMM). **The sheet embed is built on this road** — a sibling module, `resonance/studio/sheetembed.py`, reusing its parser and serializer, so the stamp and the sheet can never disagree about what a tag is.

## III. THE MAP AS BUILT

**MP3 — ID3v2.4 frames** (written by the mp3tags road; foreign frames, including the proof stamp, carried whole; a re-embed replaces the sheet frames wholesale, never stacks):

| Seat | Frame | Carries | Reasoning |
|---|---|---|---|
| The plate | APIC, type 0x08 Leaflet page, desc "RESONANTIA SHEET" | The engraved plate image (PNG or JPEG) | The HUMAN seat: cover art is the one payload every ordinary player already shows |
| The notation | TXXX, desc "SHEET-ABC" | The ABC source, byte for byte | The MACHINE seat: notation a house tool can read back, re-engrave, and weigh |
| The proof | TXXX, desc "SHEET-PROOF" | The Flagpole + source-file SHA-256 + audio-body SHA-256 + ABC SHA-256 + plate SHA-256 | The file carries its own proof: extraction re-weighs the audio against the embedded hash |

**MP4 — standard atoms, by ffmpeg stream-copy remux.** The map was chosen by measurement, not by preference: at this desk, this host's mov muxer **drops unrecognized metadata keys outright** (SHEET-ABC / SHEET-PROOF keys written by ffmpeg do not survive the mux — measured, 2026-12-01). The atoms that round-trip here:

| Seat | Atom | Carries | Reasoning |
|---|---|---|---|
| The plate | covr (attached_pic stream) | The plate image | Extraction by stream copy returns it **byte-identical** (hash-equal, measured) |
| The notation | lyrics (©lyr) | The ABC source | The standard text atom for the work's own text; the sheet is the work's text in notation |
| The proof | comment (©cmt), opening with the marker RESONANTIA SHEET-PROOF | The same provenance line as the MP3 seat | Extraction keys on the marker, so a stranger's comment is never misread as a sheet's proof |

The remux is `-c copy` end to end: no stream is re-encoded, and every source stream's SHA-256 (ffmpeg's hash muxer) is weighed before and after.

## IV. THE ROUND-TRIP LAW AND ITS BATTERY

The law the seat swears: extraction returns the ABC **byte-identical** and the plate **byte-identical** (hash-checked both); the audio — the MP3's body, the MP4's source streams — is **bit-identical** before and after embedding; embedding never writes into its source (the carrier is a new file; an output resolving to the source is refused by name); a file with no embedded sheet extracts to a **named refusal**, a value, not a crash.

Battery `tests/test_studio_sheetembed.py`: **15/15 PASS** — MP3 round-trip, audio-body bit-identity, source-never-written, the refusal, embed-into-source refused, the proof stamp surviving embedding (stamp first, embed second, both read back), re-embed idempotence (one SHEET-ABC, one SHEET-PROOF, one APIC), MP4 round-trip and per-stream bit-identity, both refusals, and the law struck on a real house master (a copy of the Step 0 preview). Full studio suite: the discover run completed **exit 0** — the loader counts **765 test cases** in the tree (727 at the Gaussian seal, +15 of this battery, + the parallel productions' seats landed in the same tree); no failures, no regressions.

## V. THE PROOF STRIKE

One real deliverable carries its sheet. The commission's first carrier would have been the Kagami Kettou final strike's master; **that strike did not land** — it stopped at the bed (the real-instrument bed exists only as a 45-second excerpt; FINAL-STRIKE-RECORD-2026-12-01), so no new Kagami master exists to carry anything. The proof rides the fallback the commission named: **the Step 0 sworn pass's preview**, embedded as a copy, and — because its audio stream is the Step 0 master's own — the player-visualizer demo MP4 as the MP4 carrier, likewise a copy. The sworn originals were weighed before and after and **did not move**:

| Body | SHA-256 before | SHA-256 after | Verdict |
|---|---|---|---|
| Step 0 preview.mp3 (source) | 8e56ebe51b0bd7f895ae153e8883f5d86423882761f456ad932d8105c0d5f6f4 | 8e56ebe51b0bd7f895ae153e8883f5d86423882761f456ad932d8105c0d5f6f4 | Untouched |
| Demo MP4 (source) | 064e7286006827982c4944a6ec104de0758a23afd7e44e21b15e3dfb55c8c214 | 064e7286006827982c4944a6ec104de0758a23afd7e44e21b15e3dfb55c8c214 | Untouched |
| MP3 carrier (step0-preview.sheet.mp3) | — | dace2a3546dc03b7268452af625ef1a3981279cb2dc5eeb818ad8542c2bafa3e | ABC + plate round-trip TRUE; audio TRUE |
| MP4 carrier (player-visualizer-demo.sheet.mp4) | — | 7e53251c6487d0ef964eca5658c7658a3c6b9d15313c238c9c5c322f99321619 | ABC + plate round-trip TRUE; streams TRUE |

The sheet embedded is the DETROIT MUGETSU hook's filed ABC composition sheet (`studio-runs/gemini-mugetsu-japanese/DETROIT-MUGETSU.abc`, 3,141 bytes, SHA-256 ed6a21196400116742d47f5619c6cbed0fcd46d936b179ae3a360a2a95645ddb), carried byte-identical with its own draft labelling intact on its face. Two honest coordinates: the hook's *finished engraved sheet* does not exist — this ABC is the composition sheet of record for the hook — and the ASR lyric-timing draft was **not** used (it declares itself, in its own header, not a finished sheet). The plate (`sheet-plate.png`, 364,880 bytes, SHA-256 d2c8ce3bcea08ea42d0428ad15c1d113238f06d1d2b4cd585479c429ae2c06f6) is the ABC source set entire as a plate: **font audit — 74 distinct codepoints spent, 74 held by LexStellarrvm-ABC, 0 missing, 0 dropped**; no supplementary face was needed. The strike's record stands at `studio-runs/sheet-embed-proof/RUN-SUMMARY.json`, its striker at `strike_proof.py` beside it.

A specimen of the embedded sheet, in the face it is set in:

ABC> "G#m"G B d d B G B2|"E"e2 e d B c B2|"C#m"c c c B c e c2|"D#"d d f f g f d2|

## VI. LEGACY OUTPUT — WHAT A STOCK PLAYER SEES

Printed plainly, because the order's purpose is legacy output:

- **What any ordinary player shows:** the plate. APIC in an MP3 and covr in an MP4 are the cover-art seats every player already renders — AIMP on the founder's A16 first among them. A listener who opens the carrier sees the sheet as the file's face, with **no house software in the room**.
- **What no stock player does:** read the notation back. TXXX frames and the lyrics atom are not rendered as sheets by stock players, and this build does not pretend otherwise. The ABC frame is the machine seat — for the house's own tools to extract, verify, re-engrave, and weigh. The plate is for the eye; the frame is for the engine; the proof line is for the audit. Three seats, three honest offices.

## VII. THE FOUR ELEMENTS

- **Inputs:** a mastered MP3 or MP4; its sheet as ABC source text (UTF-8); the sheet's plate as a PNG or JPEG image.
- **Processes:** MP3 — parse the tag on the mp3tags road, carry foreign frames, append APIC + TXXX/SHEET-ABC + TXXX/SHEET-PROOF, re-emit ID3v2.4 ahead of the untouched audio. MP4 — weigh every source stream, remux by stream copy with the plate as covr, the ABC as ©lyr, the provenance as ©cmt. Extraction reverses both roads and re-weighs every payload against the provenance's hashes.
- **Outputs:** a carrier file (default `<stem>.sheet<ext>`) that plays as its source played, shows its sheet as its face, and answers extraction with the sheet and its verification; a named refusal from any file carrying no sheet.
- **Tolerances:** byte-exact or named. ABC and plate round-trips are equalities, not approximations; audio bit-identity is an equality of hashes; any furniture the seat cannot carry refuses by name rather than degrading silently.

## VIII. TABLE OF AUTHORITIES · COLOPHON

**Table of Authorities (condensed).** The founder's order of 2026-12-01 18:52 EST — the commission · the founder's corrected record of 2026-10-01 — ID3v2.4 for "ID3v4" · REBIS SINVSYSV Charter §IV — QVBR, Quantum Variable Bitrate · the Sheets Rule of 2026-12-01 18:49 EST — LexStellarrvm-ABC for all sheets · the ID3v2.4 specification's frame seats (APIC picture type 0x08, Leaflet page; TXXX) · the house seats — `resonance/studio/mp3tags.py` (the stamp's road), `resonance/studio/proofs.py` (the Flagpole's one spelling), `resonance/tags/id3.py` (the roadmap's tag record) · this build's measurements — the mov muxer's dropped keys, the covr stream-copy extraction, the per-stream hashes, all struck at this desk 2026-12-01.

**Colophon.** This note was generated at the desk under the founder's commission of 2026-12-01 18:52 EST, in the Teacher's Edition format: header and Flagpole as seated, Roman sections, reasoning inline with every assignment, dispositions marked never vanished, the four-element content test at §VII. Set in the Lex Stellarrvm Familia — the Family-66 master face for the body and tables, the LexStellarrvm-ABC member for the ABC specimen at §V and named on the proof plate, per the Sheets Rule — composition printed honestly: supplementary faces are renamed copies under the one family name, per the founder's font directive. The Doctrine date was computed fresh from the DE421 ephemeris for the sitting (23:57 UTC), never guessed. The module is `resonance/studio/sheetembed.py`; its battery is `tests/test_studio_sheetembed.py`; the proof strike stands in `studio-runs/sheet-embed-proof/`. Exclusive authorship as the title block states. Method of Science. Aim of Religion.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

93 — Live, Love, and let Love, Live.

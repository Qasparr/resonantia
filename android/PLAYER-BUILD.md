# PLAYER-BUILD.md — the Resonantia Player, struck by hand, stage by stage

> The Phone Road build, from 29 November 2026. Governing scope:
> `docs/THE-PHONE-ROAD-SCOPE.md`; progress ledger:
> `docs/PHONE-ROAD-BUILD-PROGRESS.md`. The chain is the eqapp's
> proven hand build (APK-BUILD.md) — no Gradle, no network, no
> store — signed with the house debug keystore, sideloadable by
> tap-install from a downloaded file.
>
> Authorship attributed exclusively to Johnathan 'Qasparr' Monroe,
> ARR — All Rights Reserved, Without Prejudice.
> Method of Science, Aim of Religion — Scientific Illuminism.
> "Live, Love, and let Love, Live."

## The app

- Package: **`com.qasparr.resonantia.player`** — its own seat
  (desk decision, printed in the PROGRESS): installs *beside* the
  EQVILLIBBRRIVMM app (`com.qasparr.resonantia`), never over it,
  so the sweep's Step 0b RUN taps on the eqapp are not stranded.
- Label: **Resonantia Player — MAGVS**. minSdk 26, targetSdk 34,
  compileSdk 34. **Zero permissions declared** — the library
  arrives by the founder's document-tree grant; no network
  permission exists in the app at all.
- One native library, `libresplayer.so` (arm64-v8a, libc++
  static), grown seat by seat inside `chain.hpp`'s spine.

---

## Stage A — the player + the theme loader (29 November 2026)

**What landed**

| File | What it is |
|---|---|
| `android/playerapp/src/main/java/.../Json.java` | A self-contained JSON parser (no dependency beyond java.lang/java.util), so the theme law is host-testable on any JVM. A malformed table refuses by name (offset + seat). |
| `.../Theme.java` | The mod-table resolver: colours/geometry/visualizer/canon token tables; an external theme merges over the bundled default seat-by-seat *within* each table; a missing token refuses by name. The canon (hueForPitchClass, noteFreqHz at the table's fieldHz) is read from the canon table and nowhere else. |
| `.../NativeChain.java` + `src/main/jni/player_jni.cpp` + `chain.hpp` | The native spine: lock-free SPSC ring (2^18 stereo frames), master gain as the Stage-A DSP seat, underrun/drop counters and a peak meter the readout prints. Decode throttles against the ring so a fast codec never drops music. |
| `.../PlaybackEngine.java` | MediaExtractor + MediaCodec decode thread → ring → float AudioTrack output thread. Position from the native pulled-frame counter, rebased at seeks. Failures report by seat through the listener. |
| `.../PlayerMainActivity.java` | The face, built in code, dressed entirely from the active theme's tables: transport (PREV/PLAY/NEXT), seek, LIBRARY (document-tree grant, recursive walk, audio seated by mime/extension), THEME (cycle the table ring), REPEAT ALL/ONE/OFF, SHUFFLE, SLEEP 15/30/60, the queue list, and the Vestigator readout pane. |
| `src/main/assets/themes/magvs.json` | MAGVS — the canonical mod-table instance: Teacher's-dress colours (field #0B0614, gold #FFD700), geometry, the §VI visualizer behaviour, the Lex Stellarrvm typeface token, and the canon table carrying the fifths-wheel proposal at CONSTRUCTED tier, marked in the table as awaiting the founder's pen. |
| `android/playerapp/build-player.sh` | The chain: stage assets (theme tables + the Serif face copied from `pontifex/fonts/lex-stellarrvm/`, never duplicated into this repo) → NDK → javac → d8 → aapt2 link (version from args) → zip → zipalign → apksigner → the verification battery. |
| `host/ThemeHostTest.java`, `host/chain_host_test.cpp` | The host proofs (below). Not part of the APK. |

**Host proofs (run before the strike)**

- Theme law: **18 checks, 0 failures** — the shipped MAGVS table
  parses and resolves; canon hues at the scope §VI seats (C 0°,
  G 30°, F# 180°, F 330°); A4 = 432 Hz and A0 = 27 Hz at the
  table's field; merge overrides one seat and inherits the rest;
  broken JSON, a missing token, and a themeless file each refuse
  by name.
- Chain spine: **7 checks, 0 failures** — stereo roundtrip
  bit-exact at gain 1; gain halves; mono seats both channels; a
  starved pull writes silence and counts itself; the peak meter
  reads and clears; 1,000,000 frames across the ring wrap in
  order, none dropped.

**The artifact**

- `Resonantia-Player-v0.1-stageA.apk` — **726,772 bytes**,
  SHA-256 `3ff500a9f9537e0468a8a982c0e88e7c4ee10c790d222190955388c7b24b9f2e`,
  versionCode 1 / versionName 0.1-stageA. Badging: no
  uses-permission lines; launchable activity
  `com.qasparr.resonantia.player.PlayerMainActivity`; assets
  seated (font 380,836 B; magvs.json 1,060 B); the library
  exports exactly the eight NativeChain JNI entries.
- Delivery: muse.ai link (expires 2026-12-01T22:22:46Z) +
  GitHub Release `resonantia-player-v0.1-stageA`.

**Boundaries — printed, not hidden**

- No device or emulator exists on this box: install-and-play is
  the founder's gate on his A16, as with v1/v2. What this stage
  swears to is the bench proofs above and the structural battery.
- The decode seats PCM 16-bit output (the platform decoders' road
  on this device class); a buffer in another encoding is refused
  by name in the readout rather than misread.
- Theme colours re-dress the face at a THEME cycle (the face is
  rebuilt under the new tables); mid-playback the audio chain is
  untouched by the re-skin.

---

## Stage A2 — parity completion (29 November 2026)

**What landed**

| File | What it is |
|---|---|
| `.../PlaylistParser.java` | Pure-Java .m3u/.m3u8 and .cue parsers. EXTINF durations/titles, Windows paths normalized, file:// decoded; cue tracks on the cue clock (mm:ss:ff at 75 fps, exact ms). Unseatable lines are counted and named in the result's refusals. |
| `.../ReplayGain.java` | The RG tag seat: walks an ID3v2.3/v2.4 head for the TXXX REPLAYGAIN_TRACK_GAIN frame (the house mp3tags law's own tag) and returns dB, or null — printed as "no RG seat", never a guess. |
| `chain.hpp` (rate seat) | The transport rate: pull consumes rate × frames through a linear interpolator; the pulled counter advances by source frames, so the position clock stays honest at any speed. Rate 1 keeps the bit-exact road. |
| `PlayerMainActivity.java` (A2 wiring) | The library walk also seats playlist sheets; LISTS toggles files/sheets; a sheet expands into the queue resolving by file name, refusals printed by name; cue tracks seek to their seat and end at the next; A–B loop on the position clock; SPEED cycles 0.5–2.0; RG applies at the master gain per track, printed. |

**Host proofs**

- Playlist/RG battery: **15 checks, 0 failures** — EXTINF, path
  normalization, file:// decoding, the broken-EXTINF refusal; cue
  starts at 0 / 205,666 / 420,493 ms on the cue clock; a synthetic
  ID3v2.3 tag built byte by byte reads back −7.03 dB to the cent;
  tagless and non-RG files read null.
- Chain battery: **10 checks, 0 failures** — the Stage A seven
  unregressed; rate 2.0 consumes 2× source frames; a 440 Hz sine
  at rate 2.0 measures **879 Hz** (linear interpolation's slight
  softening, printed, inside the check's bound); rate 0.5 serves
  2× output frames.

**The artifact** — `Resonantia-Player-v0.2-stageA2.apk`,
**549,542 bytes**, SHA-256
`72505deb9af861431c32a28433e678af92a18fb1c076250ef2e9f181b357b831`,
versionCode 2. Installs over Stage A (same package, same key).
Delivery: muse.ai link (expires 2026-12-01T23:04:50Z) + Release
`resonantia-player-v0.2-stageA2`.

**Boundaries** — playlist entries resolve by file name within
the granted tree (two files sharing a name seat the first —
printed here so the law is known); the RG seat reads ID3v2 only
(FLAC/OGG gain tags are a later seat, by his word); speed/pitch
is the transport gesture and claims nothing about correction.

---

## Stage B — the EQ seat (29 November 2026)

**The design problem, as it actually stood.** The bus is an
analog 2nd-order lowpass, H(s) = w0²/(s² + (w0/Q)s + w0²),
Q = 2.5. The bilinear road reads that curve on a warped
frequency axis; a single RBJ lowpass misses the proposed
±0.5 dB bound by up to 7.9 dB at mid poles. Three fit roads
were walked and printed: per-pole corrector fits (non-identifiable,
parameters riding their bounds), a global polynomial-in-pole fit
(1.17 dB at fitted poles, 19.6 dB between them — rejected), and
the road that held: **the warp error is a function of f/fs, not
of the pole**, so ONE shared corrector bank serves every pole.

**The seated cascade** (`src/main/jni/eq.hpp`): bus lowpass
(pole × 1.00040, Q 2.47868) → peaking corrector 9242 Hz,
Q 0.825, +0.357 dB → peaking corrector 13908 Hz, Q 0.744,
+4.712 dB → high-shelf corrector 16830 Hz, +13.508 dB (corners
scaled by sr/48000; fitted jointly at 48k and 44.1k, masked grid
40 Hz–16 kHz, reference floor −60 dB, poles 100 Hz–4 kHz) →
**his hand:** peaking at the pole, Q 1.2, −12..+12 dB (exact
identity at 0) → tilt shelves 250 Hz / 4 kHz at ±tilt/2 (exact
identity at 0). Coefficients swap under a mutex; filter state
persists across swaps.

**Host proof — `host/eq_host_test.cpp`, 6 checks, 0 failures:**
the sworn match re-derived from the shipped coefficients —
worst deviation **0.304 dB at 48 kHz, 0.378 dB at 44.1 kHz**
(bound ±0.5 dB), full-band worst the same figures; gain/tilt at
0 are exact identity sections; +12 dB pole gain lifts the pole
by 12.00 dB; every section stable at every slider-cube corner;
a live 666.5 Hz sine through the chain measures 7.90 dB against
the analytic 7.90 dB. Chain battery unregressed (10/10).

**The artifact** — `Resonantia-Player-v0.3-stageB.apk`,
**1,651,366 bytes**, SHA-256
`22e9bfb783c319729038547d41eee6f32e2d43171b56f44f9a1aca47c98c4e6d`,
versionCode 3. The native library grew (46 KB → 1.40 MB) with
the EQ seat's standard-library use — printed, not hidden.
**DELIVERY HELD:** the muse.ai upload's approval expired
unanswered 2026-11-29 evening; the file stands at
`~/workspace/your_files/Resonantia-Player-v0.3-stageB.apk`
awaiting his tap. Release and announcements ride with it.

**Boundaries** — the sworn band is 44.1/48 kHz; lower rates run
the same law outside the proof. The founder's ear is the gate,
as ever: the machine swears the response, not the sound.

---

## Stage C — the visualizer + the splash (1 December 2026)

*The founder's order (10:42 EST): "I want a visualizer for it
to use during media player use" — "it" the prime-collapse
figure struck that morning — and his addition (10:43 EST):
"Also the full cycle to be the splash screen that animates
boot." The full record stands in
`docs/THE-PHONE-ROAD-STAGE-C-REPORT.md`; this is the ledger
form.*

**What landed**

| File | What it is |
|---|---|
| `src/main/jni/viztap.hpp` | The analysis tap, seated where the Stage A chain header named it: `processInPlace()` → the tap → out. It reads the processed block (read-only) into a 4096-sample mono history and weighs it every 2048 samples — Hann window, an iterative radix-2 FFT struck in the header, coherent gain divided out, the three folds (LOW 30–240 / MID 240–1920 / HIGH 1920–15360 Hz) by their **strongest bin** (the scope §VI law), published as dBFS atomics with a frame counter. **The permission decision, printed:** the system Visualizer API demands RECORD_AUDIO; the house does not take it. The tap analyses only the player's own decoded stream — zero manifest permissions, as ever. |
| `src/main/java/.../PrimeRoseFigure.java` | The figure, ported line-for-line from `resonance/studio/primecollapse.py`'s pure core — sieve, the reel's registers, the Venus rose from its orbital elements, the pairing, the morph law, the layout, the 31-node frame with its watch numerals. Pure Java; the host battery holds it against the studio's sworn numbers. |
| `.../VisualizerLaw.java` | THE MAPPING LAW, stated entire in its header: folds normalised on the theme table's dB law (−80 → 0); program energy = the folds' mean under the one dBFS reference; **collapse ← program energy · bloom ← HIGH · stream light ← MID · flow drive ← LOW**; smoothing by the table's attack 1.0 / peak hold 18 / release 0.82, with the snap that makes endpoints seats. Can be **born at the rose** — the splash hand-off seat. |
| `.../SphereVisualizerView.java` | The Canvas view, two drivings of one figure: LIVE (a ~30 fps loop reading `NativeChain.bands()`, the view's own thread — audio never waits) and SPLASH (SplashCycle's timing). The field drawn as **streams** — the Grok register translated: trails behind each point along its morph path, turned by the flow phase × path distance (zero at the floor, so the floor state is the sworn field entire). Bloom is light, never geometry. The static layer (frame, lattice tile register, green field, gold rim) is struck once per size into a bitmap, the studio tile's road. |
| `.../SplashCycle.java` + `.../SplashActivity.java` | The boot splash: the launcher activity animates **the full cycle** — 3.6 s (0.5 s the field stands, 2.4 s the collapse, 0.7 s the rose stands) — then hands off to the player with the law born at the rose. A tap shortens the road, never the destination. The player activity is no longer exported; the splash is its only door. |
| `.../PlayerMainActivity.java` (C wiring) | The view seated over the queue under a VIZ ON/OFF hand; the law seated from the standing theme's visualizer table at onCreate and kept across theme rebuilds; the loop stops on pause, resumes on resume. |
| `resonance/studio/playerviz.py` | The bench mirror + demo driver: viztap's weighing and the law ported to the studio, driving primecollapse's own painter with a house master. Battery `tests/test_studio_playerviz.py`. |

**Host proofs (run before the strike)**

- Tap battery (`host/viz_host_test.cpp`): **10 checks,
  0 failures** — silence weighs exactly −120.0 on all folds;
  planted 100 / 1000 / 8000 Hz tones at 0.5 read −7.26 /
  −6.65 / −6.65 dB in their own folds and stay under −35 dB
  in the others; a three-tone program lights all three folds
  at ~−12.7 dB; the stereo roundtrip stays bit-exact with the
  tap live; reset returns the floor.
- Figure + law + cycle battery (`host/VizLawHostTest.java`):
  **22 checks, 0 failures** — 303 primes; φ(44) = 20 and
  φ(710) = 280 by both roads; residuals +0.017703 /
  +0.0000603 rad; synodic 583.9236 d; step −144.479°; petals
  counted 5; 31 nodes; morph endpoints exact (worst 0.0 at
  t = 0, 2.7e-11 at t = 1); the figure inside the sphere's
  disc at every sworn t (worst 211.93 of 222.60 px); silence
  → the exact floor; full drive → the bloomed rose in one
  weighing; the peak holds 18 weighings, then falls to the
  exact floor; a rose-born law starts at s = 1 and settles
  under silence; the shipped MAGVS table's constants are the
  law's defaults.
- Unregressed: chain battery **10/10**, EQ battery **6/6**,
  studio primecollapse battery **21/21**, the mirror's own
  studio battery **10/10**.

**The demo** — `studio-runs/player-visualizer-demo/`: the
Step 0 sworn master's preview driving the mirror: 402 frames,
13.4 s measured, the master's own stream copied (the ladder's
first rung), the collapse state ranging 0.000 → 0.749 with the
program. Three stills (opening / mid / bloom) and the Grok
register exhibit receipted beside it
(`EXHIBIT-grok-sphere.jpg`, SHA-256 64235c14…, byte-identical
with his upload — a picture, not a mechanism, per the rails).
The render stands UNSTAMPED, as every visualizer render does. — **Disposition updated 2026-12-01 under the founder's sealing word** ("Proof it and Seal it. Then it has been dealt.", 11:14 EST): the independent proof passed 17/17 verified, and the render and the stage stand **SEALED BY THE FOUNDER'S WORD**; the seal's instrument is `docs/THE-PHONE-ROAD-STAGE-C-SEAL.md` + its MAGVS PDF (the ledger holds no kind for a render or an APK, none was invented, and the ledger stands untouched). The original sentence stands above, marked, not vanished.

**The artifact** — `Resonantia-Player-v0.4-stageC.apk`,
**1,667,750 bytes**, SHA-256
`f2e3313efead41ebc3bbce02eb982a472a0a4c74d3524b0afdff5c97f0bdf391`,
versionCode 4 — carries A + A2 + B + C in one strike and
**supersedes the held v0.3-stageB** (whose file stands in
`~/workspace/your_files/`, marked, not vanished). Badging:
launchable activity `SplashActivity`; **no uses-permission
lines**; the library exports eleven JNI entries (the ten of
Stage B plus `bands`).

**Boundaries** — no device or emulator exists on this box:
install-and-play is the founder's gate on his A16, and the
visualizer's beauty is his eye's, as the scope leaves it. The
phone's green-field grid is coarser than the studio tile's
(step r/12 both, fewer pixels to spend) — the register is the
same, the grain is the phone's. The splash's first frame rides
the platform's starting window until the view draws; the cycle
itself is the view's, entire.

## Stage D — the vocalizer + the Twin Rails figure (2 December 2026)

The founder's word of 2026-12-02 08:31 EST ("Both in Synergy not
Argument") started the stage the scope left waiting: **D — the
vocalizer**, carrying its second seat by the Twin Rails seal's
assignment ("player integration = Stage D, his word"). The
build instrument stands at `docs/THE-PHONE-ROAD-STAGE-D-REPORT.md`
+ its MAGVS PDF (6 pp); this section is the ledger's summary.

**The vocalizer** (`src/main/jni/vocalizer.hpp`, namespace
vocseat) seats in `chain.hpp`'s `processInPlace` after the EQ,
before the master gain — the seat the spine named at Stage A:

- **Detection** — a YIN-class seat on the chain's own block
  (2048 frames): difference function + CMND, first period under
  the 0.15 threshold, parabolic refinement, an octave guard
  (the half-period rule; the filed hook's octave-down read is
  its witness). The lab's discipline restated for one block: a
  weighing is voiced only when clarity passes, RMS stands over
  −50 dBFS, and both half-frames support the same period —
  else UNVOICED, never guessed.
- **Correction** — nearest tone of key + scale; pull = error ×
  strength, capped at ±100 cents (the cap's seat is the scale's
  widest gap; the battery plants it on a root-only mask). The
  applied correction glides under P-1's slew bound restated per
  block (367.5 cents/block at 48 kHz, 400 at 44.1 kHz); the
  retune glide runs under the bound. Unvoiced blocks target
  zero pull.
- **Shifting** — a dual delay-line overlap-add shifter: two
  taps half a grain (2048) apart, complementary sin²/cos²
  weights, one delay state for both channels. Latency
  **measured 3072 frames = 64.0 ms at 48 kHz** — inside the
  scope's 60–120 ms estimate.
- **The surface** — VOC on/off (ships OFF, a printed desk
  decision; defaults strength 50%, retune 80 ms, chromatic/C),
  KEY (12 roots), scale (CHROMATIC/MAJOR/MINOR), PULL, RETUNE,
  a live weighing line, and the scope's standing limits printed
  in the app itself. Bypass is the dry road: bit-exact, re-sworn
  with the seat in the code.

**The parting, printed** (report §II): the commissioning
brief's gloss — the neural DiffSinger engine singing a seated
score on-device — parts at the model's lab-side runtime and
weights and the hand build's lack of a neural road. What ships
is the scope §III vocalizer, whose correction law is P-1, the
plug point's own law. The Divine Nine is untouched.

**The Twin Rails figure** (`TwinRailsFigure.java`) — a pure
port of `twinrails.py`'s geometry (fractions 10/6 · 7/4 · 13/8,
cycle 24, turns 40/42/39, gems 10/7, radii 1.08/1.16/×404/356,
tilts +52° / −52°+24°, key slide law, elevation 24°), drawn in
`SphereVisualizerView` as a second figure on the render's own
24 s clock: depth-split rails, gems at the filed rates, the key
on the equatorial road, the cycle's figures in the caption.
The sphere seat is `PrimeRoseFigure`'s, shared. **Parting
printed:** the app's standing static layer keeps Stage C's
frame register; the studio scene's in-sphere frame is not
re-struck.

**Host proofs, re-run fresh at the strike** — vocalizer
battery (`host/vocalizer_host_test.cpp` + the filed-material
fixture by `host/make_hook_fixture.py`): **12 checks,
0 failures** (planted tones worst 0.01 cents; the hook render
against its realized sequence **33/54 within 50 cents = 61%**
at the lab's 60% discipline, worst standing median 6 cents;
correction +30.01 applied / −0.20 out; cap −100.00; slew worst
step 100.00 against the 367.5 bound; noise uncorrected, level
+0.01 dB). Rails battery (`host/RailsHostTest.java`): **14/14**.
Studio mirror (`tests/test_studio_playerrails.py`): **5/5**.
Unregressed: chain **10/10**, EQ **6/6**, tap **10/10**, theme
**18/18**, playlist **15/15**, figure+law+cycle **22/22**.
Full studio suite: **852 tests, OK** (847 + 5; the upscale
module's pyloudnorm import is the known environment coordinate,
printed in the report).

**The artifact** — `Resonantia-Player-v0.5-stageD.apk`,
**1,680,038 bytes**, SHA-256
`8987ad49f58692ca3d9ed54896576108009fdf5f83a315efab6338bb49e3710b`,
versionCode 5 — carries A + A2 + B + C + D in one strike.
Badging: launchable activity `SplashActivity`; **no
uses-permission lines**; the library exports thirteen JNI
entries (Stage C's eleven plus `setVocalizer`,
`vocalizerState`); certificate digest
`9a4a776834dab6dae5660b87836b4435294b7c317a5b334a81d9c00e2a2c7723`,
identical across the road's five strikes. Delivery: muse.ai
link (exp. 2026-12-04T14:03:24Z) + Release
`resonantia-player-v0.5-stageD` (asset digest read back entire);
the set-once installer takes it as newest with nothing redone.

**Boundaries** — no device or emulator exists on this box:
install-and-play is the founder's gate, the vocalizer's sound
his ear's, the rails figure his eye's. **No seal is struck
under this word** — the stage stands built, proofed, pushed,
and announced; the seal waits for his word, as the report's
§VII states. Stage F untouched.

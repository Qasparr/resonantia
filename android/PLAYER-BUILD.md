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

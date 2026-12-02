# THE PHONE ROAD — STAGE D: THE VOCALIZER + THE TWIN RAILS FIGURE

*Subtitle:* A Scientific Illuminist treatment of the Resonantia Player v0.5-stageD — the player gains its correction hand, and the sealed Twin Rails stand around its sphere

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Sol in 10° 24′ Sagittarius (250° 24′ ecliptical), Luna in 26° 45′ Virgo (176° 45′ ecliptical), dies Mercurii, Moon 10 / Day 6 of 28, Anno V:xii e.n. (II day of December, 2026 e.v.; Sol and Luna computed from DE421, ecliptic of date, for the moment of this instrument's striking)

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

Binding: EE-ARR-FR 1.2 (Free to Learn, Visible Credit, Billions Clause — Source-Available, NOT Open-Source), the house standard seated 2026-11-29.

---

## §I. THE ORDER

**Who.** The founder, Johnathan 'Qasparr' Monroe, in live chat, 2026-12-02.

**What.** His word, verbatim — **"Both in Synergy not Argument"** (08:31 EST) — spoken over two readied items, of which this stage is one: **Stage D of the Phone Road, the vocalizer**, standing unstarted since the road's scope fixed it, its second seat assigned by the Twin Rails seal (2026-12-01): *"player integration = Stage D, his word."*

**Why.** The road's stages land in their order and stop at their gates: A (the player), A2 (parity), B (the EQ), C (the visualizer, sealed 2026-12-01) — D waited on the core, the EQ's chain order, and P-1's movement law, all of which stand. His word starts it; this instrument is its record.

**How.** Scope printed from the artifacts before building (§II); the build struck on the sealed Stage C base, forked forward, the sealed seat untouched; the proof struck from the artifacts themselves (§V); delivery by both roads (§VI). **No seal is struck under this word** — the stage is delivered built, proofed, pushed, and announced; the seal waits for his word, and §VII says so in the open.

**The four elements (the content test).** *Inputs:* the founder's order; the governing scope (`docs/THE-PHONE-ROAD-SCOPE.md`, §III + §IV); the sealed Stage C artifacts (resonantia `d64c290`'s line through `fe1a6b9`); P-1's sworn law (`resonance/studio/pitch_path.py`); the sealed Twin Rails geometry (`resonance/studio/twinrails.py`, seal `0ced651`); the filed hook render and its realized sequence (the Phase 1 phase proof). *Processes:* scope → build both seats on the v0.4 base → host batteries (the new seats sworn, the old seats re-run) → the full studio suite → the hand build's own verification battery → delivery by both roads → this instrument. *Outputs:* `Resonantia-Player-v0.5-stageD.apk`; the vocalizer seat (`vocalizer.hpp` + its chain/JNI/Java surface); the rails figure (`TwinRailsFigure.java` + the view's second figure); batteries (`vocalizer_host_test.cpp` 12, `RailsHostTest.java` 14, `test_studio_playerrails.py` 5, the fixture runner `make_hook_fixture.py`); GitHub Release `resonantia-player-v0.5-stageD`; this instrument and its MAGVS PDF; the announcements. *Tolerances:* a check verifies only on exact agreement of the measured value with the printed one (hashes entire, byte counts entire, battery counts entire); every parting prints at its coordinate, unsmoothed — three stand in this instrument (§II ×2, §V ×1), none hidden.

## §II. THE SCOPE AS PRINTED (before building)

**Seat 1 — the vocalizer** is the scope §III's seat, the governing definition of Stage D: a realtime detector, a correction path inheriting P-1's movement law, and a shifter, seated in the native chain **after the EQ and before the master gain** — the seat `chain.hpp` named for it at Stage A. Controls are the scope's: key + scale, strength, retune speed, bypass. It works on the player's own decoded stream; **no permission is added** — the manifest's zero-permission fence (the RECORD_AUDIO refusal) stands in the shipped artifact, verified at §V.

**The parting with the commissioning brief's gloss, printed at its coordinate.** The brief framed the seat as the house singing engine seated in the app — a seated score sung through the DiffSinger plug point, on-device. That reading **parts** at one coordinate: the neural acoustic model's runtime and weights are lab-side (the DiffSinger lab's venv; models and audio stay out of git by the road's own law), and the hand build has no neural-runtime road — its JVM has no network and no dependency is fetched. What ships is the vocalizer the house's governing scope seats at Stage D, whose correction law **is** P-1 — the same law Phase 1 seated in the DiffSinger road between the duration model and the acoustic call, which is the plug point's own law. The Divine Nine remains the synthesis road's canonical vowel interlingua, untouched and unseated in the app; nothing in this stage claims it. If the founder rules the neural engine itself onto the phone, that is a further stage with its own scope — this instrument does not pretend to it.

**Seat 2 — the Twin Rails figure**: the sealed render family's geometry seated as a player visual, following the Stage C port pattern (a pure Java port, a host battery against the studio's sworn numbers, a studio mirror). **Its parting, printed:** the studio scene seats its 31-node frame *inside* the sphere (twinrails R3); the phone's standing static layer (Stage C, sealed) seats its frame around the sphere and is **not re-struck** — the rails, gems, and key are exact; the frame register is the app's own.

**Desk decisions taken at the threshold (printed, revisable by his pen).** (1) The vocalizer ships **OFF**: the founder's hand seats it; the surface stands at the scope's conservative defaults (strength 50%, retune 80 ms, chromatic over C). (2) The rails figure keeps **the render's own clock** (the 24 s grand cycle), not the analysis tap's — the sealed scene's cycle is time's, and the phone keeps the same clock; the FIGURE hand cycles the view between the two figures. (3) The shifter is the scope's overlap-add family in its delay-line form (two taps, complementary weights) — chosen because it is sample-streaming inside an in-place block chain, where a windowed phase vocoder would need the block structure rebuilt around it; its measured latency stands at §V, inside the scope's estimate.

## §III. THE VOCALIZER — WHAT WAS BUILT

One header, `android/playerapp/src/main/jni/vocalizer.hpp`, three components:

- **Detection.** A YIN-class seat on the chain's own block (2048 frames): the difference function, its cumulative-mean normalisation, the first period under the 0.15 voicing threshold, parabolic refinement, and an **octave guard** (while the half-period also stands under the threshold, the shorter period is the fundamental — the filed hook carries the witness that taught it: one note read exactly an octave down before the guard stood). The transcription lab's discipline rides restated for one block: a weighing is voiced only when the clarity passes, the RMS stands over −50 dBFS, and **both half-frames support the same period** — a frame that cannot agree with itself is reported unvoiced, never guessed.
- **The correction path.** The nearest tone of the chosen key + scale; the pull is the error times the strength, **capped at ±100 cents** (the cap's seat is the scale's widest gap — in chromatic no pitch stands more than 50 cents from a semitone, and the battery plants its cap check on a root-only mask, where the gap is real). The applied correction glides under **P-1's slew bound, restated per block**: 100 cents per P-1 frame (hop 512 at 44.1 kHz) × (block seconds / P-1 frame seconds) = **367.5 cents per 2048-frame block at 48 kHz** (400 at 44.1 kHz) — the retune glide runs under that bound, slower at his hand, never faster. Unvoiced blocks set the target to zero pull: unvoiced material is not corrected, and the glide home rides the same law.
- **Shifting.** A dual delay-line overlap-add shifter: two read taps half a grain (2048) apart on a history ring, complementary sin²/cos² weights so a tap is silent at its own wrap, the common delay ramping under the correction ratio — **both channels under the same delay state**, so the stereo image never splits. Its latency is measured, not estimated: **3072 frames, 64.0 ms at 48 kHz**, inside the scope's 60–120 ms estimate for the path.

The surface (in `PlayerMainActivity`): VOC on/off, KEY (12 roots), scale (CHROMATIC / MAJOR / MINOR), PULL (strength 0–100%), RETUNE (0–300 ms), a live weighing line (detected → target Hz, applied cents, clarity) — and **the standing limits printed in the app itself**, as the scope orders: on a finished mix the seat bends the whole signal with the voice and formants shift with the pitch; it does not separate stems, and a corrected playback is not the singer's performance. Bypass is the dry road: with the seat off, the chain never calls it and the block crosses **bit-exact** (the Stage A law, re-sworn at §V with the seat seated in the code).

## §IV. THE TWIN RAILS FIGURE — WHAT WAS BUILT

`TwinRailsFigure.java` — a line-for-line pure port of `twinrails.py`'s geometry core: the filed fractions **10/6 · 7/4 · 13/8** closing over the LCM grand cycle **24** to the forced turns **40 / 42 / 39**; the numerators as the gem counts (**10** outer, **7** inner); the radii by the sworn ratios (equatorial **1.08**, inner **1.16**, outer = inner × **404/356**); the tilts (outer **+52°** about the vertical; inner **−52°** and a further **24°**); the key's slide law in radius (outer rail exact at t = 0, inner exact at t = 1/6, **three arrivals** per cycle, **39 circuits**, one slide per 13 circuits); the view elevation **24°**. The sphere's seat is `PrimeRoseFigure`'s — the family's, shared, not forked a second time.

In `SphereVisualizerView`, a second figure beside the Stage C sphere: the three rails as depth-split polylines (far side dimmer, as the studio's draw splits by depth), the gems riding at the filed rates, the key travelling the equatorial road with a green body and a white heart, the 31 nodes struck over all, and a caption carrying the cycle's own figures — phase, the key's radius in sphere radii, the turns. The splash is untouched: the rails are a live figure, seated by the FIGURE hand.

## §V. THE PROOF

Struck from the artifacts themselves in this pass. **Tally: every check verified; the partings stand at §II (×2) and at P11's coordinate (×1), printed, none smoothed.**

- **P1 — The vocalizer battery** (`host/vocalizer_host_test.cpp`, compiled from the shipped headers, run fresh): **12 checks, 0 failures** — bypass bit-exact through the chain with the seat seated; planted tones 110–880 Hz read within **0.01 cents** worst (bound 10); a harmonic stack reads its fundamental; silence and white noise unvoiced. **VERIFIED.**
- **P2 — Detection on filed material** (the same battery, check 2; fixture by `host/make_hook_fixture.py` from the run's own files): the Phase 1 hook render against its **realized** sequence — five windows per note, the median of the voiced reads, the lab's 60% discipline as the tolerance: **33 of 54 notes within 50 cents (61%)**, worst standing median **6 cents**. **VERIFIED** — at the discipline's own measure, printed at its measure: the notes that do not stand are the short and consonant-centred ones, whose windows the method itself drops.
- **P3 — The correction figures**: a tone 30 cents flat is pulled to its tone — applied **+30.01 cents**, output re-detected at **−0.20 cents**; strength 0.5 applies **+20.00** of a 40-cent error; the cap holds at **−100.00** against a 150-cent error on the root-only mask. **VERIFIED.**
- **P4 — The slew law**: over a violent program (the root alternating with a tone 300 cents over it, block to block), the applied correction swings its full lawful travel every block — worst step **100.00 cents/block** against the restated bound **367.5** — and never passes the cap. **VERIFIED.**
- **P5 — Unvoiced untouched**: noise through the live seat leaves the applied correction at **0.000 cents** and the level at **+0.01 dB**. **VERIFIED.**
- **P6 — Latency, measured**: a burst's edge through the live seat sounds **3072 frames** after its input edge — **64.0 ms at 48 kHz**, inside the scope §III's 60–120 ms estimate. **VERIFIED.**
- **P7 — The rails battery** (`host/RailsHostTest.java`, the shipped pure classes compiled fresh): **14 checks, 0 failures** — the LCM recomputed from the fractions (24), the turns forced, the radii at their ratios, every ring closed and at its radius over 72 samples × 3 rails, the key's endpoints exact, three arrivals, 1001 phases never outside the rails, the figure at t = 1 where it stood at t = 0, the gems as filed. **VERIFIED.**
- **P8 — The studio mirror** (`tests/test_studio_playerrails.py`): **5 tests, OK** — every constant printed in the Java source read out of the file and held against `twinrails.py`'s own; the port and the studio are the same figure. **VERIFIED.**
- **P9 — The old seats, unregressed, re-run fresh**: chain **10/10**, EQ **6/6** (Stage B's sworn seat), tap **10/10**, theme **18/18**, playlist **15/15**, figure + law + cycle **22/22** (Stage C entire). **VERIFIED.**
- **P10 — The full studio suite, re-run fresh**: **852 tests, OK, exit 0** — the 847 of the Borromean seal's count plus this stage's 5, no regressions. (The run's environment coordinate is printed, as the Vector Calcvlvs audit printed it: a bare shell path missing the user site-packages fails `test_studio_upscale`'s pyloudnorm import — an environment gap, predating this build; under the house path the module runs 21/21 and the suite stands entire.) **VERIFIED.**
- **P11 — The APK's body**: `Resonantia-Player-v0.5-stageD.apk` measures **1,680,038 bytes**, SHA-256 `8987ad49f58692ca3d9ed54896576108009fdf5f83a315efab6338bb49e3710b`; aapt2 badging reads package `com.qasparr.resonantia.player`, **versionCode 5**, **versionName 0.5-stageD**, launchable activity `SplashActivity`. **VERIFIED.**
- **P12 — The permission fence**: the badging carries **zero uses-permission lines** — Stage D adds no permission; the RECORD_AUDIO refusal stands in the shipped artifact. **VERIFIED.**
- **P13 — Signing continuity**: apksigner reads certificate SHA-256 digest `9a4a776834dab6dae5660b87836b4435294b7c317a5b334a81d9c00e2a2c7723` — **identical across v0.1, v0.2, v0.3, v0.4, and v0.5**, so v0.5 installs over the sealed Stage C under the same key. **VERIFIED.**
- **P14 — The JNI surface**: `libresplayer.so` inside the shipped APK exports **thirteen** `Java_…_NativeChain_` entries — Stage C's eleven plus `setVocalizer` and `vocalizerState`. **VERIFIED.**
- **P15 — The Release**: GitHub Release `resonantia-player-v0.5-stageD` stands published; its asset reads **1,680,038 bytes** with digest `sha256:8987ad49…0b` — the local APK's hash entire. **VERIFIED.**
- **P16 — The sealed base untouched**: the Stage C artifacts stand as sealed (the v0.4 APK's hash re-read in this pass: `f2e3313e…f391`, the seal's figure); Stage D's code was forked forward from it, and nothing under the seal was edited. **VERIFIED.**

## §VI. THE DELIVERY

- **The direct road** (his phone's road — the muse.ai link, opened in Chrome Dev, loose file): https://muse.ai/files/1236666022872766/1017312561450110/ikv5kq4xeu82ezf22jrpz360/Resonantia-Player-v0.5-stageD.apk — **expires 2026-12-04T14:03:24Z**.
- **The Release road** (does not expire): https://github.com/Qasparr/resonantia/releases/tag/resonantia-player-v0.5-stageD
- **The install, as it stands for him:** the set-once installer needs **nothing redone**. Its law takes the newest `Resonantia-Player-*.apk` in `/sdcard/Download` by modification time — download v0.5 by either road, then run the standing command: `bash /sdcard/Download/install-resonantia-player.sh`. It installs over v0.4 under the same certificate and proves the package on the device, as it proved the stages before it.

## §VII. WHAT THIS BUILD DOES NOT CLOSE

- **Install-and-play on the A16** — his tap, as with every stage; the machine has sworn the artifact, not the phone's reception of it.
- **His ear** — the vocalizer's sound is his verdict, as Stage B's EQ sound was; the bench has sworn the detector's agreement, the correction's figures, and the shifter's delay, never the singing.
- **His eye** — the rails figure on the phone is his to judge, as the sphere was.
- **The seal** — none is struck under this word. Stage D stands built, proofed, pushed, and announced; it is *dealt* only when his word seals it, as Stage C was.
- **Stage F** (TEEPEEMEE flash-verify) — untouched, waiting as the road left it.
- **The note→colour canon** — untouched, a desk proposal at CONSTRUCTED tier, his pen.
- **The neural singing engine on-device** — not built, not claimed (§II's parting); a further stage if he rules it.

## TABLE OF AUTHORITIES (condensed)

- The founder's order, 2026-12-02 08:31 EST (live chat) — the stage's authority, §I.
- `docs/THE-PHONE-ROAD-SCOPE.md` — the governing scope: §III the vocalizer seat entire (its components, controls, limits, latency), §IV the stage order and D's proof.
- `docs/THE-PHONE-ROAD-STAGE-C-SEAL.md` — the sealed base; its §V left Stage D waiting, as this instrument finds it.
- `docs/THE-TWIN-RAILS-SEAL.md` — the rails' seal; its §V assigned the player integration to this stage.
- `resonance/studio/pitch_path.py` — P-1: the sworn bound (100 cents/frame, hop 512 / 44.1 kHz) the correction path inherits; `resonance/studio/diffsinger.py` — the plug point where that law is seated in the synthesis road.
- `resonance/studio/twinrails.py` + `tests/test_studio_twinrails.py` (19/19 at the seal) — the figure ported and the numbers it is held against.
- `studio-runs/mugetsu-hook-engine-run1/` — the filed material of P2: `mugetsu-hook.wav`, `sequence-realized.ds`, and its RUN-REPORT (the lab's segment-median discipline and its 60% rule).
- The artifacts themselves: `~/workspace/your_files/Resonantia-Player-v0.5-stageD.apk`; GitHub Release `resonantia-player-v0.5-stageD`; the shipped sources and host batteries named in §V.
- SP-ARR-001 v1.2 / EE-ARR-FR 1.2 — the house standard under which this instrument issues.

## COLOPHON

Generated in-house, Resonantia, II day of December, Anno V:xii e.n. Set in the Lex Stellarrvm Familia (Family-66): the Familia master in the body, LexStellarrvm-ABC at the titles and emphasis runs, the composition printed here rather than hidden, as the house renders do. Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice). The proof was struck by the desk from the artifacts themselves; no seal is struck in this instrument — the stage awaits the founder's word for that, as §VII states. Method of Science. Aim of Religion.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.

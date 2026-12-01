# THE PHONE ROAD, STAGE C — THE PLAYER VISUALIZER AND THE SPLASH

*Subtitle:* A Scientific Illuminist treatment of the prime-collapse sphere as the Resonantia Player's live visualizer, and of the full cycle as its boot splash

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Sol in 9° 27′ Sagittarius (249° 27′ ecliptical), Luna in 14° 17′ Virgo (164° 17′ ecliptical), dies Martis, Moon 10 / Day 5 of 28, Anno V:xii e.n. (I day of December, 2026 e.v.; Sol and Luna computed from DE421 for the sitting)

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

Binding: EE-ARR-FR 1.2 (Free to Learn, Visible Credit, Billions Clause — Source-Available, NOT Open-Source), the house standard seated 2026-11-29.

---

## §I. THE COMMISSION AND THE ADDITION

**Who.** The founder, Johnathan 'Qasparr' Monroe, in live chat, 2026-12-01.

**What.** His order (10:42 EST), verbatim: "I want a visualizer for it to use during media player use." — "it" being the Pyramidasphere prime-collapse figure struck that morning (`resonance/studio/primecollapse.py`, the field of 303 primes inside the lattice sphere, collapsing to the Venus rose at the heart). His addition (10:43 EST), verbatim: "Also the full cycle to be the splash screen that animates boot" — the player's launch splash animates **the full cycle**, field at the floor → collapse inside the sphere → the rose at the heart, completing and handing off to the player **from the rose state**. This order names Stage C of the Phone Road (the visualizer), which stood not-started behind Stage B; his naming it reopened it, and the Stage C strike carries Stages A + A2 + B with it in one artifact (§IX).

**Where.** The Resonantia Player, `~/workspace/resonance/android/playerapp/` (package `com.qasparr.resonantia.player`); the bench mirror and demo driver in the studio, `resonance/studio/playerviz.py`.

**Why.** The player could play and equalise; it could not yet *show* the music. The founder's figure — his own commission of the morning — is the house's figure for gathering: a scattered field drawn by resonance into a rose. As the player's visualizer it does double duty: the music's energy visibly gathers the field, and silence lets it rest at the floor. As the splash, the full cycle is the app's threshold rite: every launch runs the gathering once, entire, before the first note.

**How.** By the build recorded in §§III–VII: an internal analysis tap on the player's own decoded stream (no new permission, §III), a stated mapping law from the three fold bands to the figure (§V), the figure ported line-for-line from the studio's sworn core (§VI), host batteries at every seat, and a bench demo render so the founder's eye gates the visualizer before any phone install (§VIII).

**The four elements (the content test).** *Inputs:* the player's decoded stream (the tap reads it, never alters it); the standing theme's visualizer table (floor −80 dB, ceiling 0, attack 1.0, release 0.82, peak hold 18 — the scope §VI tokens, shipped in `assets/themes/magvs.json`); the founder's two orders; the Grok register exhibit (§II). *Processes:* weigh (4096-point Hann FFT, hop 2048, strongest bin per fold, dBFS) → map (the law of §V) → draw (streams along the morph paths; the splash on its own clock) → strike (the hand build, versionCode 4). *Outputs:* the player source changes; APK v0.4-stageC; the demo MP4 + three stills; this report; the updated phone-road records. *Tolerances:* the figure's endpoints exact (battery: worst deviation 0.0 at t = 0, 2.7e-11 at t = 1, against the studio's sworn numbers); the law's endpoints exact (silence seats s = 0.0; full-band drive seats s = 1.0 in one weighing); the tap's planted tones within the folds' reading tolerance (a 1000 Hz tone at 0.5 reads −6.65 dB in MID, the other folds under −35 dB); the APK's badging shows zero permission lines.

## §II. THE REGISTER EXHIBIT — THE GROK RENDERING

**Receipt.** The founder's upload of 2026-12-01 10:41 EST, `~/workspace/user/files/grok_1796139652068_3_7lab.jpg`, seated byte-identical in the demo run folder as `EXHIBIT-grok-sphere.jpg` (SHA-256 `64235c14…`; the two hashes agree — a copy, not a conversion). It is Grok's rendering of the collapse figure: the lattice sphere standing, the prime field drawn not as points but as **flowing purple/gold/green streams** spiralling into the rose around the gold star at the heart, formula rings about it, two gold pyramid markers on a node-grid floor.

**Its governance.** The four Grok rails govern anything Grok-sourced: **it is a picture, not a mechanism.** Nothing in the build is computed from it; no number is taken from it. Its seat is the *register* — the visual dialect the visualizer speaks — and the build translates that register into the house's own mechanism: on the phone as in the demo, each prime point draws a **trail of ghost seats behind it along its own morph path**, turned about the sphere's centre by the flow phase times the path distance, so the field reads as streams when it moves and as the sworn field entire when it rests (at the floor every lag and every path distance is zero, and the trails coincide with their primaries — §V). The formula rings and pyramid markers of the rendering are not carried; the register is a register, not a tracing, and the omission is printed.

## §III. THE PERMISSION FENCE — WHY THE TAP IS INTERNAL

The platform's stock road to a live visualizer is the system Visualizer API, and it demands the **RECORD_AUDIO** permission. The house has fenced that permission: the player ships with **zero manifest permissions**, and Stage C takes none. The reasoning is the house's standing one — a player that only ever sounds its own files has no business holding a microphone grant, and a permission taken is a surface opened.

The road taken instead was named in the Stage A chain's own header, before Stage C existed: the chain reads *decode → process → analysis tap → out*. Stage C seats the tap there: `viztap.hpp` observes the **processed block itself** — the player's own decoded stream, after gain and EQ, exactly what the ear is about to hear — read-only, on the audio thread, publishing its weighings as atomics the view's thread reads. Nothing is recorded, nothing leaves the process, and the audio path is bit-exact with the tap live (the battery holds the stereo roundtrip unregressed, §VII). The decision and its reason are printed here and in the tap's own header, as the brief ordered.

## §IV. THE WEIGHING

**The tap's law** (`android/playerapp/src/main/jni/viztap.hpp`). A circular mono history of 4096 samples (stereo averaged, the chain's own mixdown law); every 2048 samples the history is weighed: Hann window (the symmetric Hann, struck in the header), an iterative radix-2 FFT struck in the header (no FFT library rides the hand build), amplitudes scaled by 4/N so the window's coherent gain divides out and a bin-centred tone reads its own amplitude. The three folds of the Pyramidasphere register — **LOW 30–240 Hz · MID 240–1920 Hz · HIGH 1920–15360 Hz** — are each weighed by their **strongest bin** (the scope §VI bar law), and the results publish as **dBFS** with a frame counter: {lowDb, midDb, highDb, frame}. Silence weighs exactly −120.0 on every fold.

**The distinction, printed.** The studio's Pyramidasphere weighing folds by the *mean* of magnitudes against a *file-max* reference — the right law for a finished master's portrait. The phone tap weighs by the *strongest bin* against *full scale* — the right law for a live stream, whose maximum is not known until it has sounded. The two laws are cousins, not twins; the demo driver (§VIII) mirrors the phone's, and this report claims the phone's numbers only for the phone's law.

## §V. THE MAPPING LAW

Stated entire in `VisualizerLaw.java`'s header and executed identically in the bench mirror. Each fold's dB is normalised on the theme table's dB law: **e = (dB − floor) / (ceiling − floor)**, clamped to [0, 1], floor −80, ceiling 0 — the shipped table's tokens govern, and the battery holds the law's built-in defaults equal to the shipped table's values. The **program energy E is the mean of the three folds** under the one dBFS reference. The targets:

- **collapse s* = E** — the music's whole energy gathers the field; silence (E = 0) rests it at the floor;
- **bloom b* = e_HIGH** — the apex fold opens the rose at the heart;
- **stream light l* = e_MID** — the mid fold lights the streams;
- **flow drive f* = e_LOW** — the bass fold turns the streams about the centre.

**Smoothing**, by the table's own constants: rising, the state seats by the attack (1.0 — a full weighing seats a full rise in one step); at a peak, the state **holds for the table's 18 weighings**; falling, it releases by the 0.82 retention per weighing, with a **snap**: within 1e-3 of the target the state seats exactly. The snap is what makes the endpoints *seats, not asymptotes*: the battery swears silence returns the figure to **exactly** 0.0 and full-band drive seats **exactly** 1.0 (§VII). The **flow phase** integrates per display frame, φ += (0.25 + 3.0·f)·(π/32): a quarter-turn's drift at rest, quickening with the bass. In the drawing, the trails turn by φ · 0.15 · path-distance — §II's register, mechanised.

**Bloom is light, never geometry.** The bloom target drives the heart star's flare, the rose line's weight, and the halo — it never moves a seat, so the figure's endpoints stay the sworn endpoints whatever the music does. The figure itself moves only by s, along primecollapse's own morph law.

## §VI. THE FIGURE AND THE SPLASH

**The figure** (`PrimeRoseFigure.java`) is the studio core's port, line for line: the sieve (303 primes to 2000), the totient and the reel's registers, the Venus rose from its orbital elements (synodic 583.9236 d; conjunction step −144.479°; petals counted 5), the index pairing, the morph law (shortest-turn polar interpolation under smoothstep), the layout, and the 31-node frame with its watch numerals, crown 31. It invents nothing; the host battery holds it against the studio's sworn numbers (§VII), including the containment the phone's smaller canvas still requires: every morph point inside the sphere's disc at every sworn t (worst radius 211.93 of 222.60 px at the battery's canvas).

**The splash** (`SplashCycle.java`, `SplashActivity.java`). The launcher activity is now the splash; the player activity is no longer exported — the splash is its only door. The cycle runs **3,600 ms**: **500 ms** the field stands at the floor, **2,400 ms** the collapse (the cycle parameter t eased by the figure's own smoothstep inside the morph), **700 ms** the rose stands at the heart. A tap on the splash shortens the road, never the destination: the hand-off fires from the rose state either way. **The hand-off**: the splash starts the player with the rose flag set, and the player's VisualizerLaw is **born at the rose** — s = 1, b = 1 before any weighing — thereafter living by the same law as any state: under silence it holds, then settles to the floor; under music it is steered like any rose. No special case exists after birth. The splash's endpoints are the figure's endpoints, sworn by the same battery (t(0) = 0, t(500) = 0, t(1700) = 0.5, t(2900) = 1; complete at 3600 ms, not at 3599).

## §VII. THE BUILD AND ITS PROOF

**The code.** Native: `viztap.hpp` (new), `chain.hpp` (the tap seated; `bands()` getter; reset carries the tap), `player_jni.cpp` (the `bands` export — the library now exports eleven JNI entries). Java: `PrimeRoseFigure.java`, `VisualizerLaw.java`, `SplashCycle.java`, `SphereVisualizerView.java`, `SplashActivity.java` (all new); `NativeChain.java` (the `bands` declaration, its fence documented); `PlayerMainActivity.java` (the view seated over the queue under a VIZ ON/OFF hand; the law seated from the standing theme's table and kept across theme rebuilds; the loop's life tied to onResume/onPause); `AndroidManifest.xml` (the splash exported with MAIN/LAUNCHER; the player unexported; **still zero permissions**). All in the house annotated convention. The view draws its static layer — frame, lattice tile in the studio tile's register (parallels, meridians, the green-field hash of the sphere's own `_hash2`, gold rim), nodes and numerals — once per size into a bitmap, and per frame draws only what moves: the stars (flaring with bloom), the trails, the rose line, the conjunction markers, the caption of live fold readings.

**The batteries** (all run on this box before the strike):

- **Tap battery** (`android/playerapp/host/viz_host_test.cpp`): **10 checks, 0 failures** — silence weighs exactly −120.0; planted tones at 0.5 read −7.26 dB (100 Hz, LOW), −6.65 dB (1000 Hz, MID), −6.65 dB (8000 Hz, HIGH) in their own folds and stay under −35 dB (LOW/MID plants) or at the floor (HIGH plant) in the others; a three-tone program at 0.25 lights all three folds at ≈ −12.7 dB; the stereo roundtrip stays bit-exact with the tap live; reset returns the floor.
- **Figure + law + cycle battery** (`android/playerapp/host/VizLawHostTest.java`, on the vendored JDK, pure classes only): **22 checks, 0 failures** — the figure against the studio's numbers (303 primes; φ(44) = 20 and φ(710) = 280 by both roads; residuals +0.017703 and +0.0000603 rad; synodic and step; 5 petals counted; 31 nodes; endpoints exact; disc containment); the law at its endpoints (silence → exact floor; one full-drive weighing → the bloomed rose; the 18-weighing hold, then the exact floor; a half fold seats the mean, 0.5/3; a rose-born law starts at 1.0 and settles; the phase integrates); the cycle's timing; and the shipped MAGVS table read back as the law's defaults.
- **Unregressed:** the Stage A chain battery **10/10** and the Stage B EQ battery **6/6**, re-run with the tap seated; the studio's primecollapse battery **21/21**; the bench mirror's own battery (`tests/test_studio_playerviz.py`) **10/10**, holding the mirror's weighing against the same planted tones the C++ battery planted (−6.65 dB's neighbourhood for the 1000 Hz plant) and the law's endpoints a second time in a second tongue.

**The strike.** `./build-player.sh 4 0.4-stageC` — the road's hand build entire (NDK r30 → javac → d8 → aapt2 → zipalign → apksigner, house debug key). Verification by the road's standing method: apksigner verifies; badging shows versionCode 4 / versionName 0.4-stageC, launchable activity `SplashActivity`, and **no uses-permission lines**; the export table shows the eleven JNI entries including `Java_…_NativeChain_bands`.

## §VIII. THE DEMO — HIS EYE'S GATE

**The driver** (`resonance/studio/playerviz.py`) mirrors the phone entire on the bench: viztap's weighing (numpy), the mapping law ported line for line, primecollapse's own painter and figure for the drawing, pyramidasphere's encode ladder for the strike. **The master chosen:** the Step 0 sworn master's preview (`studio-runs/step0-sworn-pass/preview.mp3`, 13.385 s) — the house's own sworn audio, already in the ear queue.

**The render** (`studio-runs/player-visualizer-demo/`): 402 frames at 30 fps, 1280 × 720; measured duration **13.4 s**; the audio rode the ladder's first rung — **the master's own stream, copied**; the collapse state ranged **0.000 → 0.749** with the program (the master's fullest passage gathers the field three-quarters of the way to the rose; the figure reports the music, it does not flatter it). MP4 2,202,891 bytes, SHA-256 `064e7286…`. **Three stills:** `still-opening.png` (frame 0 — the field at the floor, folds at −120.0, the lattice standing), `still-mid.png` (frame 101, collapse 0.502 — the field risen, streams turning), `still-bloom.png` (frame 179, collapse 0.749 — the rose line struck gold around the heart, conjunction seats lit). The Grok exhibit stands receipted beside them (§II). The plates appended to this report's PDF are these three stills and the exhibit.

**The unstamped seam, printed.** As with every visualizer render, the demo stands **UNSTAMPED** in the Render-as-Proof ledger — no kind covers a picture — and the ledger is untouched.

## §IX. THE ARTIFACT AND THE RECONCILIATION

**The artifact.** `Resonantia-Player-v0.4-stageC.apk` — **1,667,750 bytes**, SHA-256 `f2e3313efead41ebc3bbce02eb982a472a0a4c74d3524b0afdff5c97f0bdf391` — carrying **A + A2 + B + C** in one strike: the player and theme loader, the parity completion, the EQ seat (machine-proven, §VII of the Stage B record), and now the visualizer and the splash. It installs over v0.2-stageA2 (same package, same house key, versionCode 4).

**The Stage B reconciliation (marked, not vanished).** Stage B's own artifact, v0.3-stageB (1,651,366 B, SHA-256 `22e9bfb7…`), stood built at `~/workspace/your_files/` with its delivery held since 2026-11-29 — the muse.ai upload approval expired unanswered and was never retried unasked. This strike **supersedes that delivery**: B's seat rides inside v0.4-stageC, and no separate v0.3 delivery is pursued. The v0.3 file stands in `~/workspace/your_files/` as the record of its stage's strike; the phone-road ledger (docs/PHONE-ROAD-BUILD-PROGRESS.md) and android/PLAYER-BUILD.md carry the reconciliation in words.

**What remains his.** Install-and-play on the A16 is the founder's tap, as with every stage; the visualizer's beauty is his eye's gate, and the EQ's sound his ear's — the machine has sworn the responses, not the experience. The note→colour canon in the theme table remains a desk proposal at CONSTRUCTED tier awaiting his pen, untouched by this build. Stage D (the vocalizer) and Stage F (TEEPEEMEE flash-verify, Keystore road only, its hard fence standing) wait as the road left them.

## TABLE OF AUTHORITIES (condensed)

- The founder's orders of 2026-12-01 10:42 and 10:43 EST (the visualizer; the splash) — the build's charter.
- The founder's upload of 2026-12-01 10:41 EST (the Grok rendering) — the register exhibit, §II; a picture, not a mechanism, per the Grok rails.
- The Phone Road scope (`docs/THE-PHONE-ROAD-SCOPE.md`) §IV.C and §VI — the visualizer's seat and its token table (fold edges, the dB law, peak hold, smoothing).
- `resonance/studio/primecollapse.py` and `resonance/studio/pyramidasphere.py` — the figure, the frame, the tile, the encode ladder; imported and ported, never forked.
- The Step 0 sworn master (`studio-runs/step0-sworn-pass/`, ledger proof pow-3fc3c11e…) — the demo's driver audio, its stream copied untouched.
- Hann (1898) and Cooley–Tukey (1965) — the window and the transform the tap strikes in its own header.
- SP-ARR-001 v1.2 / EE-ARR-FR 1.2 — the house standard under which this report issues.

## COLOPHON

Generated in-house, Resonantia, I day of December, Anno V:xii e.n. Set in the Lex Stellarrvm Familia (Family-66): the Familia master in the body, LexStellarrvm-ABC at the titles and emphasis runs (the seat where the ABC face appears in the house documents; the Familia seats no bold cut, and the composition is printed here rather than hidden), Liberation Sans in small print. Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice). The demo render stands UNSTAMPED (§VIII). Method of Science. Aim of Religion.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.

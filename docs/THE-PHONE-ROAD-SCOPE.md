# THE PHONE ROAD — SCOPE

*House EQ + Vocalizer + Visualizer in Our Own Player:*
A Scientific Illuminist treatment of a hand-built Android player for the
Galaxy A16, carrying the Resonantia chain in the listener's pocket

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Sol in 7° 16' Sagittarius (247° 16' ecliptical), Luna in 19° 38' Leo
(139° 38' ecliptical), dies solis, Moon 10 / Day 3 of 28, Anno V:xii e.n. — 93

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights
Reserved, Without Prejudice. Right of claim hereby reserved and coined under
the authority of the Living Man.

---

## WHAT THIS DOCUMENT IS

A **scope** — a design and feasibility instrument, not a build. It answers,
from the house record, the questions the founder's choice of the phone road
(2026-11-29 15:51 EST, over the Windows AIMP plug-in road) puts to the desk,
as he clarified it the same hour (15:53 EST, the visualizer; 15:55 EST, the
parity-and-themes ruling): *an Android APK media player that does the same
as AIMP does, but lets the house theme it — mod tables, in a cross-platform
tongue.* The seats: the playback core at AIMP parity, the EQ, the
vocalizer, the dependency order, the risks and fences, the visualizer, and
the theme engine that skins them all. It ends with **one question for his
pen**. Nothing in this document is a player; no code was struck under it.

**Why this road exists (ATTESTED, checked this day):** AIMP for Android —
the founder's player — loads no third-party DSP plug-ins; its add-on
catalogue carries no plug-in category at all, and its sound surface is the
built-in 20-band EQ and pitch/speed control. There is no socket in that app
for the house chain to plug into. The house road is therefore a player of
our own, on the pattern the EQVILLIBBRRIVMM APK already proved on this
exact phone class: hand-laid Android SDK, NDK cross-compile, no Gradle,
no network, no store.

**The four-element content test (standing law):**
- **Inputs:** the founder's MP3 library on his Galaxy A16 5G (Exynos 1330,
  stock, unrooted); the house seats named herein (the pipeline EQ bus and
  its `eq_pole_hz` cut-in; the C++ toolkit seats proven in APK v2; P-1,
  the continuous pitch-path; the house Fourier instrument; the
  transcription lab's YIN pitch record).
- **Processes:** native decode → house DSP chain (EQ → vocalizer) →
  analysis tap (Fourier) → render (audio out + visualizer), every stage
  specified below with its budget and its proof road.
- **Outputs:** this scope; and, if his pen rules *build*, a staged player
  per §V, delivered by the standing install road (muse.ai link → Chrome
  Dev → tap-install), his ear and eye the final gate at every stage.
- **Tolerances:** latency and CPU budgets stated per seat in §§II–III and
  §VI and sworn on the bench before any figure is repeated on the phone;
  the vocalizer's claims bounded by the printed limits of §IV; the colour
  canon of §VI unseated until his pen rules it.

---

## I. THE PLAYBACK CORE

**The lawful road on a stock A16 (DERIVED from the SDK on hand and the
v1/v2 APK record).** The player is an ordinary Android app — no root, no
special privilege, no Samsung surface touched beyond the public app APIs
any player uses. Root is not a shortcut under consideration: it is ruled
out on this unit, because unlocking spends the Knox fuse and the Vault
dies with it (his standing order, 2026-11-15/16 — *block the mouth, not
the Vault*).

**Decode.** `MediaExtractor` + `MediaCodec` — the platform's own codec
seats, which on the Exynos 1330 cover MP3, AAC, FLAC, OGG/Vorbis and Opus
in hardware or platform software. MP3 is the first-class format because
his library is MP3 (the bookshop masters, the studio renders, the store
files are all MP3 at the house master law); the other formats ride the
same extractor road at no extra design cost. Decode runs on its own
thread into a lock-free ring buffer of PCM float — the DSP chain never
waits on the codec, and the codec never waits on the chain.

**Output.** `AudioTrack` in stream mode, float PCM (API 26+; the house
APK precedent already sets minSdk 26 / targetSdk 34, compileSdk 34 —
the same platform the vendored SDK on hand serves). AAudio via the NDK
(r30, on hand) is the lower-latency alternative and is named as the
second-strike option if the bench-to-phone latency measure (§V) argues
for it; the first strike takes `AudioTrack` because the eqapp's JNI
pattern already proves the Java↔native seam on this exact toolchain.

**The chain's shape (one native library, the v2 pattern extended):**

```
file → MediaCodec decode (Java thread) → ring buffer
     → native chain: [EQ cascade] → [vocalizer, when engaged]
       → analysis tap (Fourier, §VI) → float out
     → AudioTrack
```

**Library handling at the minimum a daily player needs** — no more, and
the scope refuses to gold-plate: folder-as-playlist (pick a folder, its
audio files are the queue, sorted by name/track tag), `.m3u` read where
one sits in the folder, next/previous, seek, repeat-one/repeat-all,
shuffle. Storage access by the scoped-storage road (`READ_MEDIA_AUDIO`
under targetSdk 34, or the document-tree grant) — the one permission
class the player genuinely needs; the eqapp's zero-permission strike
was possible because it computed on built-in material, and this scope
prints the difference rather than pretending a player can read a
library on no permission at all. ID3 reading reuses the house's own
`mp3tags.py` law (the store files already carry their proof IDs in
their tags).

*Reasoning:* every choice above is the smallest thing that is a real
daily player, struck with tools already vendored in `android/deps/` —
the same JDK 17, build-tools 34.0.0, NDK r30 and debug keystore that
struck v1 and v2. The chain is new; the road is proven.

### Baseline parity — the AIMP furniture, item by item

His clarification sets the bar: *the same as AIMP does*, for daily use.
Each piece of AIMP-for-Android's ordinary furniture, marked
**NATIVE-EASY** (the platform or a small plain build gives it), **BUILD**
(real work, scoped), or **OUT OF SCOPE** (named, with its ground — a
refusal with coordinates, never a shrug):

| Furniture | Mark | Ground |
|---|---|---|
| MP3 playback | NATIVE-EASY | Platform codec; the library's first format |
| FLAC / AAC / OGG / Opus | NATIVE-EASY | Stock MediaCodec seats on the Exynos 1330 |
| APE / MPC / WV / tracker formats | OUT OF SCOPE | No platform codec; a decoder library per format is a project each — revisit only at his word |
| Folder-as-playlist | NATIVE-EASY | §I road; the daily gesture |
| Playlists .m3u / .m3u8 | BUILD (small) | A parser, not a subsystem |
| Playlists .pls / .xspf | BUILD (later) | Same parser family, second strike |
| CUE sheets | BUILD | Parser + virtual track seams in the queue; AIMP does it, so parity asks it — seated in Stage A2, not the first strike |
| Shuffle / repeat (all / one) | NATIVE-EASY | Queue law, a page of code |
| Sleep timer | NATIVE-EASY | One timer, fade-out on the chain's gain |
| A–B repeat | BUILD (small) | Two seek marks on the position clock |
| Speed / pitch control | BUILD | AIMP has it built in; here it rides the chain's resample seat — and is *not* the vocalizer (§III corrects toward a scale; this is a plain transport gesture) |
| ReplayGain / normalization | BUILD | Tag read (house `mp3tags` law) + a gain stage; keeps quiet tracks honest |
| Crossfade / gapless | BUILD | Two decode lanes in overlap; second strike |
| Tags + cover art display | NATIVE-EASY | MediaMetadataRetriever; the files already carry house tags |
| Built-in 20-band EQ | SUBSTITUTED | Not parity — replaced by the house EQ seat (§II), which is the point of the player |
| Internet radio / streams | OUT OF SCOPE (first build) | A different surface (network, buffering, station lists); nothing in his library waits on it |
| Android Auto | OUT OF SCOPE (first build) | A certification-shaped surface; the daily driver is the phone in his hand |
| Skins / themes | THE HOUSE SEAT | AIMP ships skins; ours are *mod tables* — §VII, the differentiator he ordered |

*Reasoning:* parity is scoped to the furniture his daily listening
actually touches. Every OUT OF SCOPE line names what would change the
ruling (his word, a named need), so the boundary is a coordinate, not
a wall.

---

## II. THE EQ SEAT

**What ports (ATTESTED in the record).** Two house EQ artefacts exist.
(1) The pipeline EQ bus (`resonance/studio/pipeline.py`, the
EQVILLIBBRRIVMM cut-in of 2026-11-22): a Laplace-convolution bus at a
spec's `eq_pole_hz` (validated 20–20,000 Hz), applied per stem at
mastering time; Step 0 of the sweep sequence ran it end-to-end on
2026-11-29 at a measured 666.5 Hz pole — transfer magnitude 2.499254
per channel at the pole, sealed as proof `pow-3fc3c11e…`. That bus is
an *offline mastering* instrument: its convolution form is not the
realtime shape. (2) The sworn C++ seats in the APK (`nabla.hpp`,
`upscale.hpp`) prove the house can port a Python seat to device C++
and prove the port on the host before the strike (32 checks, 0
failures, v2) — the pattern this seat follows.

**The realtime design (DERIVED).** The player's EQ is a **biquad
cascade** — the standard realtime form of the same intent: a small
bank of second-order sections (RBJ cookbook coefficients, computed
in double, run in float) reproducing the house curve's *shape*: the
pole seat as a peaking section at `eq_pole_hz` with the bus's measured
pole magnitude as its reference gain, flanked by low/high shelves and
a modest band set. The port's proof is a *response match*, sworn on
the bench: the cascade's analytic magnitude response (the pipeline
already carries the exact instrument for this — `_biquad_response`,
the analytic |H(e^jw)| the mastering code uses to state its figures)
must track the bus's stated transfer at the pole and across the band
within a printed tolerance (±0.5 dB across 40 Hz–16 kHz is the
proposed sworn bound), or the seat does not ship. What the cascade
cannot claim is identity with the convolution bus sample-for-sample —
offline convolution and realtime recursion are cousins, not twins,
and the scope prints that rather than letting "the house EQ" blur
two instruments into one claim.

**Parameter surface — his hands.** The founder's hands get the
controls that are *his doctrine*, not a mixing desk: the **pole**
(one slider, 100 Hz–4 kHz, log — the seat he already rules by spec),
**pole gain** (±12 dB), and a **tilt** (the shelves as one gesture).
A full band strip is deliberately *not* the first strike: AIMP's
20-band strip is the thing this player exists to replace with the
house's own idea of EQ, and the pole is that idea. Bands can be
added by his word once the pole seat is in his ear.

**Budget (DERIVED, to be bench-sworn).** Ten biquads × 2 channels at
48 kHz is arithmetic noise on an Exynos 1330 core — well under 1% of
one core; coefficient updates on slider moves only. Latency: the EQ
adds no frame latency (sample-by-sample recursion); the path's
latency is the buffer's, budgeted at §V.

---

## III. THE VOCALIZER SEAT

**What "autotune vocalizer" can honestly mean at playback time.**
Three components, each with its own house record:

1. **Detection — what pitch is sounding.** The house has no realtime
   detector yet; it has a *proven offline* one: the transcription
   lab's YIN road (segment YIN median, kept only where ≥60% of
   frames agree — the discipline that produced the Honey Hammer
   record). The player's detector is a realtime YIN-class
   autocorrelation seat on 2048-sample frames — new code, old law:
   a frame that cannot agree with itself is reported *unvoiced*,
   never guessed.
2. **The correction path — where the pitch should go.** This is
   where P-1 lands in this design. **P-1's status, inventoried as
   the sweep record stands (2026-11-29): COMPLETE at the machine
   gate** — `resonance/studio/pitch_path.py`, engaged by the spec
   key `pitch_path`, seated in the DiffSinger road between the
   duration model and the acoustic call; 13 tests, suite 571 green;
   A/B against the staircase: max charged step 87.96 cents vs the
   staircase's 400.00, 0 violations vs 3. Its sworn numbers: slew
   bound **100 cents/frame** at hop 512 / 44.1 kHz outside consonant
   boundaries; vibrato seated at 5.5 Hz / 30 cents with a 120 ms
   ramp on vowels sustained ≥ 0.30 s; the judge
   (`vocal_exam.judge_pitch_path`) reads vibrato present at depth
   ≥ 10 cents in the 4–7 Hz band. **What P-1 is:** a continuous
   *target-contour* law for synthesis — it says how a pitch path
   may lawfully move. **What P-1 is not:** a detector, and not a
   shifter. The player's correction path *inherits P-1's movement
   law* — the corrected contour glides under the same slew bound,
   restated in realtime block terms — so the vocalizer cannot make
   a pitch move P-1 would call unlawful. That inheritance is the
   honest dependency: the vocalizer waits on P-1's *law*, which
   has landed; it does not wait on P-2 (the waveguide), which is
   a synthesis-body seat and no part of this player.
3. **Shifting — moving the sound to the corrected pitch.** A
   phase-vocoder / overlap-add pitch shifter in the native chain —
   genuinely new work, the largest single seat in this scope. The
   house Fourier instrument (§VI) is its analysis engine's
   reference implementation; the device C++ FFT in `upscale.hpp`
   (with its Bluestein road) proves FFT machinery already runs in
   the house's on-device library.

**Controls (his hands):** key + scale (root note; major / minor /
chromatic), **strength** (0–100%: how far a detected pitch is pulled
toward the nearest scale tone, capped at ±100 cents of pull),
**retune speed** (the glide time of the correction, floored by the
P-1 slew law), and bypass. Defaults ship conservative: strength 50%,
correction capped, unvoiced frames untouched.

**The standing limits — printed plainly, to be printed in the app
itself:**
- On a **finished mix**, the vocalizer acts on the **whole signal**.
  It tracks the dominant melodic line and shifts everything that
  sounds with it — instruments bend with the voice, formants shift
  with the pitch (large shifts go chipmunk; that is physics, not a
  bug the next version fixes).
- On a **solo or vocal-forward recording** (an acapella, a demo, a
  voice memo), it can track the voice and correct it as designed.
- It must **never claim** stem separation, studio autotune
  equivalence, or that a corrected playback is the singer's
  performance. It is a listening instrument with a correction hand,
  and its name in the app will say so.

**Latency (DERIVED, to be bench-sworn):** frame-based detection +
shifting puts the vocalizer path at roughly **60–120 ms** end to
end — fine for listening, useless for live monitoring of one's own
voice, and the scope says so rather than discovering it on his
phone. The EQ-only path stays at the buffer's own latency (§V).

---

---

## IV. DEPENDENCY ORDER + BUILD STAGES

**What waits on what (the whole graph, honestly drawn):**

- The **playback core** waits on nothing — the road is proven by
  APK v1/v2 and the tools are vendored.
- The **EQ seat** waits on the core's ring buffer and on the bench
  response-match proof against the pipeline bus (§II). It does not
  wait on P-1 or P-2.
- The **visualizer** (§VI) waits on the core and on the Fourier
  tap; its colour canon waits on **his pen**, not on any build —
  the desk proposal in §VI is built as a *table*, so his ruling,
  whenever it lands, is a table edit, not a rebuild.
- The **theme engine** (§VII) waits on nothing but must land
  *with* the first seat, not after: every seat reads its
  appearance from the tables from its first strike, so no seat is
  ever hard-skinned and re-skinned.
- The **vocalizer** waits on the core, the EQ (chain order), and
  P-1's movement law — **which has landed** (machine gate,
  2026-11-29; its ear gate is his, and the A/B audio stands in his
  verdict queue). It does **not** wait on P-2: the waveguide is a
  synthesis body for the studio road, no part of a playback
  player. The vocalizer's genuinely new work — realtime detector,
  realtime shifter — is its own, and is priced as such below.

**The stages (each ends at a gate; a stage that fails its proof
stops the sequence, per the sweep law):**

| Stage | Contents | Proof before it ships | Effort |
|---|---|---|---|
| **A — the player** | Playback core (§I) + parity furniture marked NATIVE-EASY + the theme-table loader with one shipped theme (§VII) | Installs over the standing road; plays his library; the bench swears decode/output figures, his phone swears the rest | **Medium** — the largest *plumbing* strike, all of it on proven roads |
| **A2 — parity completion** | .m3u/.m3u8, CUE, A–B, ReplayGain, speed/pitch transport | Parser batteries against fixture files on the bench | **Small** |
| **B — the EQ seat** | Biquad cascade (§II), pole surface | Bench response-match vs the bus within the sworn ±0.5 dB bound; host-proof pattern of v2 | **Small–medium** |
| **C — the visualizer** | Fourier tap, note bars floor→ceiling, canon as table (§VI) | Bench: mapping arithmetic + FFT-to-bar pipeline against known test tones (§VI); his eye on the phone | **Medium** |
| **D — the vocalizer** | Detector + correction path (P-1 law) + shifter (§III) | Bench: detector agreement vs the transcription lab's YIN record on filed material; shifter measured, not vibes; his ear last | **Large** — the only stage with real research risk |

**Bench vs phone, stated once for all stages:** everything
arithmetic is bench-sworn (responses, mappings, detector agreement,
latency and CPU measured on host builds of the same C++). Everything
*heard or seen* is gated on his phone, by his ear and eye — the
desk's measures never vouch for sound, per standing law. The
install road is the standing one: muse.ai link → Chrome Dev →
Downloads → tap-install, signed with the house debug keystore as
v1/v2 were (a key of his own remains the future seat, and a key
change means a fresh install — printed in the v2 record, unchanged).

---

## V. RISKS AND FENCES

- **The Samsung fence (standing order, untouched by this build):**
  the player is an ordinary app. It touches no Samsung consumer
  surface, requests no Samsung API, and changes no system setting.
  *Block the mouth, not the Vault* governs the device; the player
  neither needs nor seeks any exception to it.
- **No signing for him, no store accounts:** distribution is the
  sideload road above. The APK is signed with the house debug
  keystore exactly as v1/v2 — the desk invents no release key,
  signs no agreement, opens no developer account in his name.
- **Permissions, minimal and printed:** storage/audio read (the
  library), nothing else in the first build — no network
  permission is requested at all, which is itself a fence: a
  player that cannot phone home cannot leak a listening history.
  Telemetry: none, per the house telemetry rule (none unless the
  user opts to sell data, revocable — a local player has nothing
  to telemeter).
- **Battery and thermal (A16):** the DSP chain is budgeted at a
  small fraction of one core (§§II–III, VI); decode rides the
  platform codecs. The honest risk is the *screen*: a full-height
  visualizer at 30 fps is the largest power draw in the design.
  Mitigations scoped in: the visualizer is a mode, not the
  default face; frame rate caps at the analysis rate; a
  screen-off playback path keeps the chain running with the
  display dark, as a daily player must.
- **The vocalizer's honesty fence** is §III's printed limits,
  repeated in the app: whole-signal action on mixes, formant
  shift, no stem claims. A build that softens those lines in its
  own UI copy fails review at the desk.
- **Scope fence:** this document authorizes nothing. The build
  begins only at his pen, §VIII.

---

## VI. THE VISUALIZER

*His words (2026-11-29 15:53 EST): "show visuals of the notes and
keys by color and amplitude by bars raising from floor to ceiling
in harmony and in the correct colors."*

**Mechanism (from house seats).** The analysis tap of §I feeds the
house Fourier instrument's law — Hann-windowed rFFT, coherent gain
divided out, so a tone reads its true amplitude at its bin
(`resonance/studio/fourier.py`, the sworn seat; its device cousin
already runs in `upscale.hpp`). Realtime budget for the A16:
**4096-point Hann FFT at 48 kHz, hop 2048** — a frame every
~42.7 ms of audio, ~85 ms of window in hand, analysis latency
under 130 ms worst case, display at the analysis rate (~23 fps,
interpolated to the screen's refresh by bar smoothing, §VII's
tables govern the smoothing). The FFT is a rounding error of one
core's budget; the cost of this seat is the *drawing*, priced in
the rendering note below.

**The field of bars.** One bar per **note position** across the
pitch field — MIDI 21–108, the 88-key piano field, A0 to C8 —
each bar's energy taken as the strongest bin within a half-semitone
of the note's centre frequency. Height maps amplitude on a dB
law: **floor = the silence line (−80 dBFS and below rests on the
floor), ceiling = 0 dBFS**, height fraction = (dB + 80) / 80,
clamped — bars literally raise from floor to ceiling, per his
words. Frequencies are computed against the **house field 432**
(A4 = 432 Hz), not 440: the note a bar *names* is the note at 432,
and a 440-tuned recording will read a few cents sharp of its bars
— printed here so the reading is a coordinate, not a confusion.

*The low-octave limit, printed:* at 48 kHz a 4096 FFT resolves
~11.7 Hz per bin; the A0–A1 bars (27.5–55 Hz at 432) hold one to
four bins each, so the lowest octave's bars are *estimates with
wide doors*, honest as a glow, not as a measurement. A
multi-resolution second strike (a parallel 16384-point low band)
is named as the repair and not promised in the first strike.

**"In harmony" — the display requirement, stated as a law of the
seat:** a sounding note's harmonic partials land in their own
note bars (2f the octave above, 3f the fifth above that, 5f the
major third two octaves up) and light *simultaneously, in their
own colours*. A chord therefore reads as a **colour chord** — the
eye gets the harmony as colour agreement at the same moment the
ear gets it as sound. This requirement is the ground of the
colour proposal below: the canon is chosen so that harmonic
relations are *colour* relations.

**The note→colour canon — A DESK PROPOSAL, AWAITING HIS PEN.**
The house has **not** ruled a note-colour canon, and this scope
does not invent one silently. What follows is a proposal, tier
**CONSTRUCTED**, offered for his ruling or replacement; in the
build it lives as a *table* (§VII), so his pen edits a table,
not a binary.

*The proposal:* hue assigned by the **circle of fifths**. Each
step around the fifths wheel is 30° of hue; a pitch class's hue =
30° × its fifths index (C = 0). Octaves share a hue exactly (the
same pitch class at every height wears one colour — the octave
partial lights the *same colour* as its fundamental, which is
what "in harmony" wants the eye to see). A fifth is one hue-step
away (30°, a neighbour); a major third is four steps (120°, the
triadic complement); the tritone stands opposite (180°, maximal
colour tension for maximal harmonic tension). Brightness carries
register and amplitude: a bar's colour is its pitch class's hue
at a lightness driven by its own height, so a loud note is a
bright note *in its own colour*.

| Pitch class | Fifths index | Hue | Colour (name, approx.) |
|---|---|---|---|
| C | 0 | 0° | red |
| G | 1 | 30° | orange |
| D | 2 | 60° | yellow |
| A | 3 | 90° | chartreuse |
| E | 4 | 120° | green |
| B | 5 | 150° | spring green |
| F♯ / G♭ | 6 | 180° | cyan |
| D♭ | 7 | 210° | azure |
| A♭ | 8 | 240° | blue |
| E♭ | 9 | 270° | violet |
| B♭ | 10 | 300° | magenta |
| F | 11 | 330° | rose |

*Witnesses, not authorities:* Newton bound the spectrum to the
seven notes of the scale in the *Opticks* (1704) — the first
printed note-colour wheel, and the reason the rainbow is counted
at seven; Scriabin scored a colour part for the *Prometheus*
chords (1910) on a fifths-ordered colour wheel of his own. Both
are filed as witnesses that the question is old and honourable;
neither rules this house. **The canon is his to rule, replace, or
strike** — until he does, every build that shows colours shows
*the proposal, labelled as the proposal*.

**Rendering surface (DERIVED).** Android **Canvas** for the first
strike: 88 rounded bars at the analysis rate is a trivial 2D
load, Canvas needs no native GL plumbing on the hand-built road,
and the theme tables (§VII) map onto Canvas paints directly.
**OpenGL ES 2.0** is the named second road if glow, trails, or
particle behaviour is ever ordered — more power, more plumbing,
no benefit to flat bars. Frame budget: draw ≤ 8 ms/frame on the
A16's GPU-accelerated Canvas, leaving the audio threads
untouched; the visualizer runs on its own thread and may drop
frames under load — **audio never drops for a picture**.

**Bench vs eye:** bench-testable entire — the FFT-to-bar pipeline
against known test tones (a planted 432 Hz A must light the A bar
at the computed height; a planted chord must light its colour
chord; the mapping arithmetic is sworn like any other seat).
What the bench cannot swear is whether it is *beautiful* — that
is his eye's gate on his phone, and the scope leaves it there.

---

## VII. THE THEME ENGINE — MOD TABLES

*His words (2026-11-29 15:55 EST): "allow us to do themes with
mod tables and css/xml or whatever the cross platform friendly
language is for the house kit on this device."*

**The ruling this section makes and defends: themes are DATA —
JSON token tables — loaded from device storage, hot-swappable
without rebuilding the APK.** Every theme is one file of tables.
The player ships with one house theme inside; any theme file
dropped into the player's theme folder on the device becomes a
selectable skin at the next launch (and, in the second strike,
at a tap). No theme is code; no skin is compiled; a theme can be
written on the phone, in a text editor, by his hand.

**Why JSON — the three tongues assessed honestly:**
- **JSON token tables (the house format, ruled here):**
  cross-platform *by construction* — the identical file drives
  this Android player, any future desktop build, and any web
  face, unchanged. It parses everywhere with zero dependency
  (Android carries `org.json` in the platform; the native chain
  never needs to parse it at all — the UI layer resolves tokens
  to paints and numbers before any frame is drawn). And it is
  the house's own grain: the kit is tables all the way down —
  the 777 tables, the dial, the seats' spec dictionaries
  (`pitch_path`, `eq_pole_hz` are already JSON-shaped keys in
  JSON-shaped specs). A theme as a table is a citizen of the
  house, not a guest.
- **Android XML (assessed, not chosen as the core):** the
  platform's native tongue for resources — real, supported, and
  *Android-only and verbose*: a colour is an element, a dimension
  is an element, and the file that skins Kalamazoo cannot skin
  anything else on earth. XML values resources may still be used
  *inside* the APK for the one shipped theme's Android plumbing;
  they are not the mod format.
- **CSS (assessed, deferred):** a web-rendering language — it
  styles documents in browsers. This player is not a browser;
  embedding a web view to inherit CSS would trade the native
  chain's latency and the no-network fence for a styling
  convenience. A **CSS-subset import skin** — a translator that
  reads a small CSS-like file into the same token tables — is
  noted as a *later extension, at his word*, never the core.

**The token-table skeleton** — the actual table heads, so he can
see the shape his themes will take. Every seat reads from these
tables and from nothing else for its appearance:

```json
{
  "theme": {
    "name": "HOUSE DEFAULT",
    "version": 1,
    "colours": {
      "field.floor":        "#0B0614",
      "field.ceiling":      "#1E0F38",
      "bar.face":           "canon",
      "bar.glow":           "canon@55%",
      "text.primary":       "#F2E7C9",
      "text.dim":           "#9A86B8",
      "accent.transport":   "#FFD700",
      "accent.warning":     "#C93A3A"
    },
    "geometry": {
      "bar.cornerRadiusDp": 3,
      "bar.gapDp":          1,
      "field.paddingDp":    12,
      "transport.heightDp": 64
    },
    "visualizer": {
      "floorDb":            -80,
      "ceilingDb":          0,
      "smoothing.release":  0.82,
      "smoothing.attack":   1.0,
      "peakHoldFrames":     18,
      "field.lowNote":      21,
      "field.highNote":     108
    },
    "canon": {
      "fieldHz":            432,
      "wheel":              "fifths",
      "baseHue.C":          0,
      "hueStepDeg":         30,
      "lightness.floor":    18,
      "lightness.ceiling":  72
    }
  }
}
```

*Reading the skeleton:* `colours` names paints (`"canon"` is a
lawful value — it means *take this bar's colour from the canon
table*, so the note→colour ruling lives in exactly one place);
`geometry` names sizes; `visualizer` names the §VI behaviour
(the floor and ceiling of the field are *theme values*, so a
theme may raise the floor); `canon` **is** the §VI proposal in
table form — his pen rules the canon by editing four lines
(`wheel`, `baseHue.C`, `hueStepDeg`, `fieldHz`), and every bar
in the player obeys at the next frame. The EQ and vocalizer
faces read the same `colours`/`geometry` heads; their own
behaviour tables (pole defaults, correction caps) join the
skeleton at their stages under the same law.

**One kit, skinned by tables, on this device first** — and
because the tables are JSON, the kit's skins are already
cross-platform property: a theme written for the phone is a
theme file forever, on whatever face the house builds next.

### The House Theme — MAGVS (his ruling, 2026-11-29 15:57 EST)

*His words, verbatim: "And our theme is MAGVS, Lex Stellarrvm
Teacher's Revision PDF and Tabvla and Vestigator and Wells and
Pontifex Correspondences and the full 777 in the 12 tongues."*

The house theme is **named: MAGVS** — and it is not one skin
among many but the **canonical instance of the mod tables**, the
theme every other theme is measured against, specified from his
ruling seat by seat:

- **Typeface:** the **Lex Stellarrvm family entire** — the
  player's every surface set in the house's one family, as every
  MAGVS document already is.
- **Dress:** the **Teacher's Revision / Teacher's Edition
  format** carried into the player's surfaces — the
  doctrine-logo seal, the purple field, the gold furniture, the
  resolving footers' law (every readout numbered, nothing
  dangling). This scope is itself struck in that dress; the
  player's MAGVS theme is the same dress worn by an app.
- **Instruments in the furniture:** **Tabvla and Vestigator**
  are present in the theme — the player's proof and readout
  surfaces (the EQ's response figures, the vocalizer's measured
  path, the visualizer's frame counts) wear the audit
  instruments' dress, so what the player *reports* looks like
  what the house *audits with*. A readout in MAGVS is a small
  tabvla; a proof line is a vestigator's line.
- **The correspondence layer:** **Pontifex Correspondences and
  the full 777 in the 12 tongues** ride in the theme as **data**
  — the mod tables' richest instance. The note→colour canon of
  §VI and the visualizer's stations can therefore draw on the
  correspondence tables themselves, not on a designer's whim:
  a bar's colour may be seated by its correspondence row, and
  the canon table (§VII's skeleton, `canon` head) is where that
  seating is written. The stated horizon — printed as horizon,
  **not** a v1 promise: *each tongue's table as a theme
  variant*, the player re-skinning its correspondences tongue
  by tongue from the twelve tables on file.
- **"Wells"** stands in his ruling **byte-exact and
  UNEXPANDED** — printed as he gave it; the desk invents no
  expansion and seats nothing under it until his pen speaks.

MAGVS ships as the player's **default theme tables** — and,
under the law of this section, MAGVS itself is editable like
any theme: the canonical instance is a file of tables, and his
hand may re-cut the canon itself.

---

## VIII. THE DECISION

Everything above is scoped, budgeted, and fenced. What remains
is one question, and it is his:

> **BUILD IT — the phone road entire, Stages A → A2 → B → C → D
> in the order of §IV (player, parity, EQ, visualizer under the
> proposed canon as a table, vocalizer last on P-1's landed law),
> each stage bench-sworn and delivered by the standing install
> road to his ear and eye — or HOLD, and let this scope stand as
> the filed design until his word?**

The desk's recommendation rides with the question, stated
plainly per standing protocol: **build** — the road is proven,
the fences are cheap, the only research-risk stage (D) stands
last where it can be held without stranding the rest, and every
earlier stage is a daily-use instrument on its own. But the pen
is his, and a HOLD costs nothing but time: the scope keeps.

---

## TABLE OF AUTHORITIES (condensed)

- The house record: `android/APK-BUILD.md` (the v1/v2 hand-built
  APK strikes, tool versions, signing, boundaries) · `docs/
  SWEEP-SEQUENCE-PROGRESS.md` (Step 0 seal `pow-3fc3c11e…`;
  P-1's landing and figures) · `docs/THE-MISSING-PIECE-SWEEP.md`
  §VIII (P-1/P-2 as registered) · `resonance/studio/pipeline.py`
  (the EQ bus and `_biquad_response`) · `resonance/studio/
  pitch_path.py` (P-1's law and bounds) · `resonance/studio/
  fourier.py` (the Fourier seat's amplitude law) · `lab/
  transcription-test/RECEIPT.md` (the YIN record).
- The platform: AIMP for Android, Google Play listing and add-on
  catalogue (checked 2026-11-29 — no plug-in category; built-in
  20-band EQ) · Android platform APIs at SDK 34 as vendored in
  `android/deps/` (MediaCodec, AudioTrack, AAudio, scoped
  storage).
- Witnesses for §VI only: Newton, *Opticks* (1704) — the
  spectrum bound to the scale; Scriabin, *Prometheus* (1910) —
  the fifths-ordered colour part. Witnesses, not authorities.

## COLOPHON

Generated at the desk from the house record named above; no
player code struck; no claim in this scope exceeds its tier.
Exclusive authorship as the title block states. ARR/WP.
Method of Science. Aim of Religion.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights
Reserved, Without Prejudice. Right of claim hereby reserved and coined under
the authority of the Living Man.

93 — Live, Love, and let Love, Live.

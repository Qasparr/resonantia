/*
 * =====================================================================
 * 93
 * RESONANTIA PLAYER — vocalizer.hpp — the vocalizer seat: detector,
 * correction path, shifter (Phone Road, Stage D).
 * A Scientific Illuminist component of the Phone Road build.
 *
 * Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
 * (Greek, -ARR, All Rights Reserved, Without Prejudice)
 * Sol in 10° 23' Sagittarius (250° 23' ecliptical), Luna in 26° 28'
 * Virgo (176° 28' ecliptical), dies Mercurii, Moon 10 / Day 6 of 28,
 * Anno V:xii e.n. — 93
 *
 * All Rights Reserved without Prejudice.
 * Under the Authority of the Living Man, standing in his Reservation.
 * EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
 *
 * THE SEAT (the phone-road scope §III, the governing definition).
 * Three components, each with its house record:
 *
 * 1. DETECTION — what pitch is sounding. A realtime YIN-class
 *    seat on the chain's own block (2048 frames): the difference
 *    function and its cumulative-mean normalisation (CMND), the
 *    first period under the voicing threshold taken with
 *    parabolic refinement. The transcription lab's discipline
 *    rides with it, restated for one block: a weighing is VOICED
 *    only when (a) the CMND clarity passes (d'(tau*) at or under
 *    the threshold), (b) the block's RMS stands over the floor,
 *    and (c) BOTH HALF-FRAMES support the same period (each
 *    half's CMND at tau* at or under the agreement bound) — the
 *    lab's "kept only where the frames agree" law, seated at
 *    block scale. A frame that cannot agree with itself is
 *    reported UNVOICED, never guessed.
 *
 * 2. THE CORRECTION PATH — where the pitch should go. The
 *    nearest tone of the chosen key + scale; the pull is the
 *    error times the strength, CAPPED at ±100 cents (the scope's
 *    sworn cap). The applied correction GLIDES to its target
 *    under P-1's movement law (resonance/studio/pitch_path.py —
 *    the law Phase 1 seated in the DiffSinger road at the plug
 *    point): the slew bound of 100 cents per frame at hop 512 /
 *    44.1 kHz, restated per chain block as bound x (block seconds
 *    / P-1's frame seconds), and the founder's retune-speed
 *    glide runs UNDER that bound — the retune can be slower
 *    than the law, never faster. Unvoiced blocks set the target
 *    to zero pull: unvoiced material is not corrected (the scope:
 *    "unvoiced frames untouched"), and the glide home rides the
 *    same law, so a consonant between vowels is not chased.
 *
 * 3. SHIFTING — moving the sound to the corrected pitch. A
 *    dual delay-line overlap-add shifter: two read taps half a
 *    grain apart on a history ring, complementary sin^2 / cos^2
 *    weights, the common delay ramping under the correction
 *    ratio (delay falls for a rise, rises for a fall, wrapping
 *    by the grain) — both channels under the SAME delay state,
 *    so the stereo image never splits. The seat's latency is
 *    its base delay (GRAIN frames) plus the block it rides in;
 *    it is measured by the host battery and printed in the
 *    build instrument, never estimated here.
 *
 * THE STANDING LIMITS (the scope §III's, printed in the app
 * itself as well): on a finished mix this seat acts on the
 * WHOLE signal — it tracks the dominant melodic line and shifts
 * everything that sounds with it; formants shift with the pitch.
 * On a solo or vocal-forward recording it tracks the voice as
 * designed. It never claims stem separation, studio autotune
 * equivalence, or that a corrected playback is the singer's
 * performance. It is a listening instrument with a correction
 * hand, and its name in the app says so.
 *
 * BYPASS IS THE DRY ROAD: with the seat disabled the chain
 * never calls it, and the block crosses bit-exact (the Stage A
 * law). Enabling seats the delay line, whose priming silence
 * is the latency's first instalment — counted, not hidden.
 * =====================================================================
 */
#pragma once

#include <cmath>
#include <cstdint>
#include <cstring>

namespace vocseat {

/* ---- the sworn constants ---- */
constexpr int FRAME = 2048;              // detector frame = chain block
constexpr double FMIN_HZ = 50.0;         // detection floor
constexpr double FMAX_HZ = 1000.0;       // detection ceiling
constexpr double CMND_THRESHOLD = 0.15;  // YIN voicing threshold
constexpr double HALF_AGREE_CMND = 0.30; // half-frame agreement bound
constexpr double RMS_FLOOR_DB = -50.0;   // below this, silence is unvoiced
constexpr int GRAIN = 2048;              // shifter grain, frames
constexpr int HIST = 8192;               // history ring (power of two)
constexpr double P1_BOUND_CENTS = 100.0; // pitch_path.py's sworn bound
constexpr double P1_DT = 512.0 / 44100.0;  // P-1's frame, seconds
constexpr double MAX_PULL_CENTS = 100.0;   // the scope's cap on the pull

struct Detection {
    bool voiced = false;
    double hz = 0.0;        // refined fundamental (0 when unvoiced)
    double clarity = 0.0;   // 1 - CMND(tau*); higher is surer
};

/* The YIN difference function over one window, CMND-normalised
 * at the candidate period. tau range is clamped to the window
 * the caller hands in. Returns the refined period in samples
 * (0 when no period stands under the threshold). */
inline double yinPeriod(const float* x, int n, int tauMin, int tauMax,
                        double* cmndOut) {
    if (tauMax > n - 2) { tauMax = n - 2; }
    if (tauMin < 2) { tauMin = 2; }
    if (tauMax <= tauMin) { return 0.0; }
    // Difference function d(tau), then its running mean for CMND.
    // The windows here are small (<= 2048); the direct sum is the
    // honest arithmetic and the host battery swears its figures.
    static thread_local double d[4096];
    double runSum = 0.0;
    int bestTau = -1;
    double bestCmnd = 1.0;
    for (int tau = 1; tau <= tauMax; tau++) {
        double acc = 0.0;
        const int m = n - tau;
        for (int j = 0; j < m; j++) {
            double diff = (double)x[j] - (double)x[j + tau];
            acc += diff * diff;
        }
        d[tau] = acc;
        runSum += acc;
        if (tau < tauMin) { continue; }
        double cmnd = (runSum > 0.0)
                ? acc * tau / runSum : 1.0;
        if (cmnd < CMND_THRESHOLD) {
            // First tau under the threshold: take the local
            // minimum at or after it, the YIN rule.
            bestTau = tau;
            bestCmnd = cmnd;
            break;
        }
        if (cmnd < bestCmnd) { bestCmnd = cmnd; }
    }
    if (bestTau < 0) {
        if (cmndOut) { *cmndOut = bestCmnd; }
        return 0.0;
    }
    // Walk to the local minimum.
    while (bestTau + 1 <= tauMax) {
        double acc = 0.0;
        const int m = n - (bestTau + 1);
        for (int j = 0; j < m; j++) {
            double diff = (double)x[j] - (double)x[j + bestTau + 1];
            acc += diff * diff;
        }
        double cmndNext = (runSum + acc > 0.0 && bestTau + 1 > 0)
                ? 0.0 : 0.0;  // recomputed properly below
        // Recompute CMND at tau+1 from the stored differences:
        // runSum currently holds sum(d[1..bestTau]); extend it.
        runSum += acc;
        d[bestTau + 1] = acc;
        cmndNext = acc * (bestTau + 1) / runSum;
        if (cmndNext < bestCmnd) {
            bestCmnd = cmndNext;
            bestTau++;
        } else {
            break;
        }
    }
    if (cmndOut) { *cmndOut = bestCmnd; }
    // Parabolic refinement on the CMND's neighbours.
    double shift = 0.0;
    if (bestTau > 1 && bestTau < tauMax) {
        double a = d[bestTau - 1], b = d[bestTau], c = d[bestTau + 1];
        // CMND is monotone-scaled by the same running sums only
        // approximately; refine on d itself, the standard road.
        double denom = a - 2.0 * b + c;
        if (denom != 0.0) { shift = 0.5 * (a - c) / denom; }
        if (shift > 1.0) { shift = 1.0; }
        if (shift < -1.0) { shift = -1.0; }
    }
    return (double)bestTau + shift;
}

/* CMND at one stated period over one window — the half-frame
 * agreement witness: does THIS window support THIS period? */
inline double cmndAt(const float* x, int n, int tau) {
    if (tau < 1 || tau >= n - 1) { return 1.0; }
    double runSum = 0.0;
    double atTau = 0.0;
    for (int t = 1; t <= tau; t++) {
        double acc = 0.0;
        const int m = n - t;
        for (int j = 0; j < m; j++) {
            double diff = (double)x[j] - (double)x[j + t];
            acc += diff * diff;
        }
        runSum += acc;
        if (t == tau) { atTau = acc; }
    }
    if (runSum <= 0.0) { return 1.0; }
    return atTau * tau / runSum;
}

/* The detector entire: one block of mono samples in, a verdict
 * out. The law is the header's three clauses, in order. */
inline Detection detect(const float* mono, int n, int sampleRate) {
    Detection out;
    if (n < 256 || sampleRate <= 0) { return out; }
    // (b) the RMS floor.
    double sq = 0.0;
    for (int i = 0; i < n; i++) { sq += (double)mono[i] * mono[i]; }
    double rms = std::sqrt(sq / n);
    double rmsDb = (rms > 0.0) ? 20.0 * std::log10(rms) : -120.0;
    if (rmsDb < RMS_FLOOR_DB) { return out; }
    int tauMin = (int)std::floor(sampleRate / FMAX_HZ);
    int tauMax = (int)std::ceil(sampleRate / FMIN_HZ);
    double cmnd = 1.0;
    double period = yinPeriod(mono, n, tauMin, tauMax, &cmnd);
    if (period <= 0.0) { return out; }
    /* The octave guard: a sung tone's double period can pass
     * the threshold beside its fundamental (the difference
     * function's minima stand at every multiple). While the
     * half-period ALSO stands under the threshold, the shorter
     * period is the fundamental — take it. The battery's filed
     * hook carries the witness: one note read exactly an octave
     * down before this guard stood. */
    while (period >= 2.0 * tauMin) {
        int cand = (int)std::llround(period / 2.0);
        if (cand < tauMin) { break; }
        double halfCmnd = cmndAt(mono, n, cand);
        if (halfCmnd < CMND_THRESHOLD) {
            period = (double)cand;
            cmnd = halfCmnd;
        } else {
            break;
        }
    }
    out.clarity = 1.0 - cmnd;
    // (c) both half-frames support the same period.
    int tauStar = (int)std::llround(period);
    int half = n / 2;
    double c1 = cmndAt(mono, half, tauStar > half - 2 ? half - 2 : tauStar);
    double c2 = cmndAt(mono + half, half,
                       tauStar > half - 2 ? half - 2 : tauStar);
    if (tauStar >= half - 2 || c1 > HALF_AGREE_CMND
            || c2 > HALF_AGREE_CMND) {
        return out;  // unvoiced: the frame disagrees with itself
    }
    out.voiced = true;
    out.hz = sampleRate / period;
    return out;
}

/* ---- the correction path ---- */

struct Params {
    bool enabled = false;
    int rootMidi = 0;              // pitch class of the key's root (0 = C)
    uint16_t scaleMask = 0xFFF;    // pitch classes in the scale
    double strength = 0.5;         // 0..1 of the error pulled
    double retuneMs = 80.0;        // glide time constant (floored by law)
};

/* The nearest scale tone to a floating MIDI pitch, in cents of
 * pull (target - detected). The search walks the two octaves
 * around the pitch; chromatic (mask all ones) is the identity
 * quantiser. */
inline double nearestPullCents(double midiFloat, const Params& p) {
    int base = (int)std::floor(midiFloat);
    double best = 1e9;
    for (int m = base - 12; m <= base + 13; m++) {
        int pc = ((m % 12) + 12) % 12;
        int rel = ((pc - p.rootMidi) % 12 + 12) % 12;
        if ((p.scaleMask >> rel) & 1u) {
            double cents = (m - midiFloat) * 100.0;
            if (std::fabs(cents) < std::fabs(best)) { best = cents; }
        }
    }
    return best;
}

struct Readout {
    float detectedHz = 0.0f;
    float targetHz = 0.0f;
    float appliedCents = 0.0f;
    float clarity = 0.0f;
    int voiced = 0;
};

/* The shifter: two taps, one delay state, both channels.
 * MECHANISM: the input writes a history ring as it arrives.
 * The read delay d ramps by (1 - ratio) per sample — falling
 * for a rise in pitch, rising for a fall — and wraps by GRAIN;
 * tap B stands half a grain from tap A; the weights are
 * sin^2(pi * d / GRAIN) and its complement, so a tap is silent
 * at its own wrap, where its grain is discontinuous. The
 * output's first BASE frames are the priming silence — the
 * seat's latency, BASE = GRAIN, counted by the battery. */
struct Shifter {
    static constexpr int BASE = GRAIN;
    float hist[2][HIST];
    uint32_t w = 0;          // write position in the ring
    double delay = 0.0;      // tap A's delay, frames, [0, GRAIN)
    uint64_t filled = 0;     // frames ever written since reset

    void reset() {
        std::memset(hist, 0, sizeof(hist));
        w = 0;
        delay = 0.0;
        filled = 0;
    }

    float readTap(int ch, double d) const {
        // Sample at (filled - BASE - d) in stream coordinates.
        double pos = (double)filled - (double)BASE - d;
        if (pos < 0.0) { return 0.0f; }
        uint64_t i0 = (uint64_t)std::floor(pos);
        double frac = pos - (double)i0;
        uint32_t s0 = (uint32_t)(i0 & (HIST - 1));
        uint32_t s1 = (uint32_t)((i0 + 1) & (HIST - 1));
        return (float)(hist[ch][s0] * (1.0 - frac)
                       + hist[ch][s1] * frac);
    }

    /* Push one block in and pull the shifted block out, in
     * place. ratio is fixed within the block (the correction
     * state moves at block rate, under the slew law). */
    void process(float* block, uint32_t frames, double ratio) {
        for (uint32_t i = 0; i < frames; i++) {
            // Write this frame's input to the ring first: the
            // taps read history, never the future.
            hist[0][w] = block[2 * (size_t)i];
            hist[1][w] = block[2 * (size_t)i + 1];
            w = (w + 1) & (HIST - 1);
            filled++;
            double dA = delay;
            double dB = dA + GRAIN / 2.0;
            if (dB >= GRAIN) { dB -= GRAIN; }
            double wA = std::sin(M_PI * dA / GRAIN);
            wA *= wA;
            double wB = 1.0 - wA;
            // The taps read at BASE + d: delay must include the
            // base, so readTap takes (BASE-relative) — handled
            // inside readTap by its own BASE term; here d is
            // the ramp alone and readTap adds nothing else.
            block[2 * (size_t)i] = (float)(
                    wA * readTap(0, dA) + wB * readTap(0, dB));
            block[2 * (size_t)i + 1] = (float)(
                    wA * readTap(1, dA) + wB * readTap(1, dB));
            delay += (1.0 - ratio);
            if (delay >= GRAIN) { delay -= GRAIN; }
            if (delay < 0.0) { delay += GRAIN; }
        }
    }
};

/* The vocalizer entire: detect (on the block as it enters),
 * correct (under P-1's law), shift (the dual delay line). */
struct Vocalizer {
    Params params;
    Shifter shifter;
    double appliedCents = 0.0;
    Detection last;
    double lastTargetHz = 0.0;
    uint64_t blocks = 0;
    uint64_t voicedBlocks = 0;

    void reset() {
        shifter.reset();
        appliedCents = 0.0;
        last = Detection();
        lastTargetHz = 0.0;
        blocks = 0;
        voicedBlocks = 0;
    }

    void setParams(const Params& p) { params = p; }

    /* P-1's bound restated for one chain block: the bound is
     * cents per P-1 frame (hop 512 at 44.1 kHz); a block spans
     * blockSeconds / P1_DT of those frames. */
    static double slewBoundCents(uint32_t frames, int sampleRate) {
        double blockSeconds = (double)frames / (double)sampleRate;
        return P1_BOUND_CENTS * (blockSeconds / P1_DT);
    }

    void process(float* block, uint32_t frames, int sampleRate) {
        blocks++;
        // Detect on the block as it enters the seat (post-EQ,
        // pre-shift), on the mono mix.
        static thread_local float mono[FRAME];
        int n = frames < (uint32_t)FRAME ? (int)frames : FRAME;
        for (int i = 0; i < n; i++) {
            mono[i] = 0.5f * (block[2 * (size_t)i]
                              + block[2 * (size_t)i + 1]);
        }
        last = detect(mono, n, sampleRate);
        double target = 0.0;
        if (last.voiced) {
            voicedBlocks++;
            double midi = 69.0 + 12.0 * std::log2(last.hz / 440.0);
            double pull = nearestPullCents(midi, params);
            target = pull * params.strength;
            if (target > MAX_PULL_CENTS) { target = MAX_PULL_CENTS; }
            if (target < -MAX_PULL_CENTS) { target = -MAX_PULL_CENTS; }
            double targetMidi = midi + target / 100.0;
            lastTargetHz = 440.0 * std::pow(2.0, (targetMidi - 69.0) / 12.0);
        } else {
            lastTargetHz = 0.0;
        }
        // The glide: the retune's exponential approach, capped
        // by the slew law — slower is the founder's hand, faster
        // is refused by P-1.
        double blockSeconds = (double)frames / (double)sampleRate;
        double alpha = 1.0;
        if (params.retuneMs > 0.0) {
            alpha = 1.0 - std::exp(-blockSeconds
                                   / (params.retuneMs / 1000.0));
        }
        double step = (target - appliedCents) * alpha;
        double bound = slewBoundCents(frames, sampleRate);
        if (step > bound) { step = bound; }
        if (step < -bound) { step = -bound; }
        appliedCents += step;
        double ratio = std::pow(2.0, appliedCents / 1200.0);
        shifter.process(block, frames, ratio);
    }

    Readout readout() const {
        Readout r;
        r.detectedHz = (float)last.hz;
        r.targetHz = (float)lastTargetHz;
        r.appliedCents = (float)appliedCents;
        r.clarity = (float)last.clarity;
        r.voiced = last.voiced ? 1 : 0;
        return r;
    }
};

}  // namespace vocseat
/*
 * =====================================================================
 * 93 — Live, Love, and let Love, Live.
 * =====================================================================
 */

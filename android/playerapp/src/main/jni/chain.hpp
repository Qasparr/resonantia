/*
 * =====================================================================
 * 93
 * RESONANTIA PLAYER — chain.hpp — the native chain's spine.
 * A Scientific Illuminist component of the Phone Road build (Stage A).
 *
 * Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
 * (Greek, -ARR, All Rights Reserved, Without Prejudice)
 * Sol in 7° 38' Sagittarius (247° 38' ecliptical), Luna in 19° 31' Leo
 * (139° 31' ecliptical), dies solis, Moon 10 / Day 3 of 28,
 * Anno V:xii e.n. — 93
 *
 * All Rights Reserved without Prejudice.
 * Under the Authority of the Living Man, standing in his Reservation.
 * EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
 *
 * MECHANISM: one lock-free single-producer / single-consumer ring
 * of interleaved stereo float frames (capacity a power of two,
 * positions monotonic, seats masked). The decode thread pushes;
 * the output thread pulls a block at a time. A pull runs the
 * block through processInPlace() — the chain's DSP seat — then
 * through the analysis tap, then out. In Stage A processInPlace
 * is the master gain and nothing else; the EQ cascade (Stage B)
 * and the vocalizer (Stage D) seat inside it, and the tap feeds
 * the visualizer (Stage C), each at its own stage, on this spine,
 * without the spine changing shape.
 *
 * DOCTRINE: the chain never invents samples silently. An underrun
 * (the output asks before the decode has given) writes silence,
 * counts itself, and the count is readable in the stats — the
 * readout shows the figure rather than hiding the gap. A push
 * that finds the ring full drops its excess and counts the drop.
 * The peak meter reads the loudest post-chain sample since the
 * last stats call, so the Vestigator pane can state the chain's
 * own figures.
 * =====================================================================
 */
#pragma once

#include <atomic>
#include <cstdint>
#include <cstring>
#include <mutex>

#include "eq.hpp"
#include "viztap.hpp"
#include "vocalizer.hpp"
#include <vector>

namespace resplayer {

struct Chain {
    static constexpr uint32_t kCapacityFrames = 1u << 18;  // ~5.5 s at 48 k
    static constexpr uint32_t kMask = kCapacityFrames - 1;

    std::vector<float> ring;              // interleaved stereo, 2 * capacity
    std::atomic<uint64_t> pushed{0};      // frames ever pushed
    std::atomic<uint64_t> pulled{0};      // frames ever pulled (incl. silence)
    std::atomic<uint64_t> underruns{0};   // pull-blocks that starved
    std::atomic<uint64_t> dropped{0};     // frames dropped on a full ring
    std::atomic<float> gain{1.0f};        // master gain (transport seat)
    std::atomic<float> rate{1.0f};        // transport rate (Stage A2):
                                          // pull consumes rate x frames,
                                          // linear-interpolated — speed
                                          // and pitch ride together, the
                                          // plain transport gesture the
                                          // scope seats here (NOT the
                                          // vocalizer, which corrects
                                          // toward a scale in Stage D)
    float peak = 0.0f;                    // loudest post-chain |sample|
    int sampleRate = 48000;

    /* ---- Stage C: the analysis tap's seat ----
     * The tap (viztap.hpp) reads each processed block on its way
     * out — the seat this header named at Stage A — and publishes
     * the three folds' dBFS for the visualizer. It reads the
     * chain's own rate, so a track at another rate is weighed on
     * its own axis. */
    viztap::Tap tap;

    Chain() : ring(2 * (size_t)kCapacityFrames, 0.0f) {}

    void reset() {
        pushed.store(0); pulled.store(0);
        underruns.store(0); dropped.store(0);
        peak = 0.0f;
        std::fill(ring.begin(), ring.end(), 0.0f);
        tap.sampleRate = sampleRate;
        tap.reset();
        vox.reset();
    }

    /* The visualizer's door: the latest fold weighing. */
    viztap::Bands bands() const { return tap.bands(); }

    uint64_t available() const {
        return pushed.load() - pulled.load();
    }

    /* Producer: push interleaved frames (channels 1 or 2). Mono is
     * seated in both channels at the door — the chain is stereo
     * inside from its first sample. */
    void push(const float* in, uint32_t frames, int channels) {
        uint64_t w = pushed.load();
        uint64_t space = kCapacityFrames - (w - pulled.load());
        uint32_t n = frames;
        if (n > space) {
            dropped.fetch_add(n - (uint32_t)space);
            n = (uint32_t)space;
        }
        for (uint32_t i = 0; i < n; i++) {
            size_t seat = 2 * (size_t)((w + i) & kMask);
            if (channels == 1) {
                ring[seat] = in[i];
                ring[seat + 1] = in[i];
            } else {
                ring[seat] = in[2 * (size_t)i];
                ring[seat + 1] = in[2 * (size_t)i + 1];
            }
        }
        pushed.store(w + n);
    }

    /* The DSP seat. Stage A: the master gain. The scope §I chain
     * order governs the seats as they land: the EQ cascade first
     * (Stage B), the vocalizer after it (Stage D), the analysis
     * tap reading the processed block for the visualizer
     * (Stage C), the master gain last at the door. */
    /* ---- Stage B: the EQ seat's live state ----
     * Coefficients are designed on the control thread (a user
     * gesture, rare) and swapped under a mutex the pull thread
     * holds only long enough to copy seven small structs when the
     * version has moved — correctness over cleverness, stated.
     * Filter STATE persists across swaps (the standard road:
     * coefficients change, the signal's memory carries). */
    std::mutex eqMutex;
    eqseat::Coeffs eqCoeffs[eqseat::COUNT];
    uint32_t eqVersion = 0;
    uint32_t eqSeen = 0;
    std::atomic<bool> eqEnabled{false};
    eqseat::Section eqL[eqseat::COUNT];
    eqseat::Section eqR[eqseat::COUNT];

    /* ---- Stage D: the vocalizer seat's live state ----
     * Parameters are set on the control thread (a user gesture,
     * rare) and swapped under the same discipline as the EQ's:
     * a mutex, a version, the pull thread copying the small
     * struct when the version has moved. The seat's DSP state
     * (detector history, the delay line, the correction's
     * glide) persists across swaps — the signal's memory
     * carries, as the EQ's filter state does. With the seat
     * disabled the pull never calls it: the dry road is
     * bit-exact, the Stage A law. */
    std::mutex voxMutex;
    vocseat::Params voxParams;
    uint32_t voxVersion = 0;
    uint32_t voxSeen = 0;
    std::atomic<bool> voxEnabled{false};
    vocseat::Vocalizer vox;

    void setVocalizer(const vocseat::Params& p) {
        {
            std::lock_guard<std::mutex> lock(voxMutex);
            voxParams = p;
            voxVersion++;
        }
        voxEnabled.store(p.enabled);
    }

    /* The vocalizer's latest weighing, for the readout. */
    vocseat::Readout voxReadout() const { return vox.readout(); }

    void setEq(const eqseat::Coeffs coeffs[eqseat::COUNT], bool enabled) {
        {
            std::lock_guard<std::mutex> lock(eqMutex);
            for (int i = 0; i < eqseat::COUNT; i++) {
                eqCoeffs[i] = coeffs[i];
            }
            eqVersion++;
        }
        eqEnabled.store(enabled);
    }

    /* The processing seat: the EQ cascade (Stage B) stands first;
     * Stage D's vocalizer enters after it; Stage C's tap reads the
     * block after processing; the master gain (transport /
     * ReplayGain seat) closes the block. */
    void processInPlace(float* block, uint32_t frames) {
        if (eqEnabled.load()) {
            {
                std::lock_guard<std::mutex> lock(eqMutex);
                if (eqSeen != eqVersion) {
                    for (int i = 0; i < eqseat::COUNT; i++) {
                        eqL[i].c = eqCoeffs[i];
                        eqR[i].c = eqCoeffs[i];
                    }
                    eqSeen = eqVersion;
                }
            }
            for (uint32_t i = 0; i < frames; i++) {
                float l = block[2 * (size_t)i];
                float r = block[2 * (size_t)i + 1];
                for (int s = 0; s < eqseat::COUNT; s++) {
                    l = eqL[s].step(l);
                    r = eqR[s].step(r);
                }
                block[2 * (size_t)i] = l;
                block[2 * (size_t)i + 1] = r;
            }
        }
        /* Stage D: the vocalizer stands after the EQ (the
         * scope §I chain order) — detect, correct under P-1's
         * law, shift — on the block as the EQ leaves it. */
        if (voxEnabled.load()) {
            {
                std::lock_guard<std::mutex> lock(voxMutex);
                if (voxSeen != voxVersion) {
                    vox.setParams(voxParams);
                    voxSeen = voxVersion;
                }
            }
            vox.process(block, frames, sampleRate);
        }
        const float g = gain.load();
        for (uint32_t i = 0; i < 2 * (size_t)frames; i++) {
            block[i] *= g;
        }
    }

    /* Consumer: pull one block of interleaved stereo frames.
     * Returns the frames that carried real audio (the rest of the
     * block is silence, counted once per starved block).
     * At rate 1 the block crosses bit-exact (the Stage A law). At
     * any other rate the block is read through a linear
     * interpolator walking the ring at the rate's pace, and the
     * ring position advances by the source frames consumed —
     * the position clock therefore stays honest at any speed. */
    uint32_t pull(float* out, uint32_t frames) {
        uint64_t r = pulled.load();
        uint64_t avail = pushed.load() - r;
        const float rt = rate.load();
        uint32_t real;
        if (rt == 1.0f) {
            real = avail >= frames ? frames : (uint32_t)avail;
            if (real < frames) { underruns.fetch_add(1); }
            for (uint32_t i = 0; i < real; i++) {
                size_t seat = 2 * (size_t)((r + i) & kMask);
                out[2 * (size_t)i] = ring[seat];
                out[2 * (size_t)i + 1] = ring[seat + 1];
            }
            for (uint32_t i = real; i < frames; i++) {
                out[2 * (size_t)i] = 0.0f;
                out[2 * (size_t)i + 1] = 0.0f;
            }
            pulled.store(r + frames);
        } else {
            uint64_t want = (uint64_t)(frames * rt);
            real = avail >= want ? frames
                    : (uint32_t)(avail / rt);
            if (real < frames) { underruns.fetch_add(1); }
            for (uint32_t i = 0; i < real; i++) {
                double src = (double)i * rt;
                uint64_t i0 = (uint64_t)src;
                float frac = (float)(src - (double)i0);
                size_t s0 = 2 * (size_t)((r + i0) & kMask);
                size_t s1 = 2 * (size_t)((r + i0 + 1) & kMask);
                out[2 * (size_t)i] = ring[s0] * (1.0f - frac)
                        + ring[s1] * frac;
                out[2 * (size_t)i + 1] = ring[s0 + 1] * (1.0f - frac)
                        + ring[s1 + 1] * frac;
            }
            for (uint32_t i = real; i < frames; i++) {
                out[2 * (size_t)i] = 0.0f;
                out[2 * (size_t)i + 1] = 0.0f;
            }
            pulled.store(r + (uint64_t)(real * rt));
        }
        processInPlace(out, frames);
        for (uint32_t i = 0; i < 2 * (size_t)frames; i++) {
            float a = out[i] < 0 ? -out[i] : out[i];
            if (a > peak) { peak = a; }
        }
        /* Stage C: the tap reads the processed block — read-only;
         * the samples that leave are the samples that entered. */
        tap.feed(out, frames);
        return real;
    }

    float takePeak() {
        float p = peak;
        peak = 0.0f;
        return p;
    }
};

}  // namespace resplayer
/*
 * =====================================================================
 * 93 — Live, Love, and let Love, Live.
 * =====================================================================
 */

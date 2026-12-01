/*
 * =====================================================================
 * 93
 * RESONANTIA PLAYER — viztap.hpp — the analysis tap (Phone Road,
 * Stage C). A Scientific Illuminist component of the Phone Road build.
 *
 * Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
 * (Greek, -ARR, All Rights Reserved, Without Prejudice)
 * Sol in 9° 27' Sagittarius (249° 27' ecliptical), Luna in 14° 17'
 * Virgo (164° 17' ecliptical), dies Martis, Moon 10 / Day 5 of 28,
 * Anno V:xii e.n. — 93
 *
 * All Rights Reserved without Prejudice.
 * Under the Authority of the Living Man, standing in his Reservation.
 * EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
 *
 * MECHANISM: the tap reads the chain's PROCESSED block (post-EQ,
 * post-gain — the samples the ear actually receives) on the pull
 * thread, exactly where the Stage A chain header seated it:
 * processInPlace() -> the analysis tap -> out. It keeps the last
 * FFT_SIZE mono samples (the channels averaged — the folds weigh
 * the program, not a side) in a circular history; every HOP new
 * samples it weighs the window once:
 *   - Hann window, the house Fourier discipline (the scope §VI
 *     tap: Hann-windowed rFFT, coherent gain divided out, so a
 *     bin-centred tone reads its true amplitude);
 *   - an iterative radix-2 FFT struck in this header — no FFT
 *     library rides the hand build, and none is needed at 4096;
 *   - the three fold bands of the Pyramidasphere family —
 *     LOW 30-240 Hz, MID 240-1920 Hz, HIGH 1920-15360 Hz,
 *     edges shared, partitioning the field — each weighed by
 *     the STRONGEST BIN within it (the scope §VI law for the
 *     tap: a note's energy is its strongest bin, not a sum its
 *     width would inflate);
 *   - the result published as dBFS per fold (0 dBFS = a full-
 *     scale bin) into atomics the UI thread reads without a
 *     lock, with a frame counter so the reader can tell a fresh
 *     weighing from a stale one.
 * The budget is the scope's own: 4096-point FFT at a 2048 hop —
 * one weighing per ~42.7 ms of audio at 48 kHz, a rounding error
 * of one core. The tap NEVER touches the audio: it reads a copy
 * of the block's samples into its history and nothing else; the
 * chain's bit-exact road at rate 1 / gain 1 is unregressed by
 * its presence (the host battery swears it).
 *
 * DOCTRINE — THE PERMISSION FENCE, printed: this tap exists
 * because the system Visualizer API demands RECORD_AUDIO, a
 * permission the house does not take. The player analyses ONLY
 * its own decoded stream, inside its own process, from samples
 * it already lawfully holds for playback. No microphone is
 * opened, no other app's audio is read, and the manifest keeps
 * its zero permissions. The founder's Stage C order is served
 * entire without the fenced permission.
 *
 * DOCTRINE — SILENCE IS A READING: digital silence weighs
 * exactly the floor (kFloorDb). The tap does not invent a
 * noise floor to look alive; the visualizer's floor state IS
 * the silence state, and the mapping law's endpoint swears it.
 * =====================================================================
 */
#pragma once

#include <atomic>
#include <cmath>
#include <cstdint>

#ifndef M_PI
#define M_PI 3.14159265358979323846
#endif

namespace viztap {

static constexpr int kFftSize = 4096;    // the scope §VI seat
static constexpr int kHop = 2048;        // one weighing per hop
static constexpr float kFloorDb = -120.0f;  // silence's own reading

/* The fold bands of the Pyramidasphere family (pyramidasphere.py
 * FOLD_BANDS): three octaves each, geometric, edges shared. */
static constexpr double kFoldEdges[4] = {30.0, 240.0, 1920.0, 15360.0};
enum Fold { LOW = 0, MID = 1, HIGH = 2, kFoldCount = 3 };

/* One weighing's output: dBFS per fold, strongest-bin law. */
struct Bands {
    float db[kFoldCount];
    uint64_t frame;   // weighings since reset
};

/* The tap's state. Written only by the pull thread (feed/weigh);
 * read by any thread through the atomics (bands). */
struct Tap {
    float history[kFftSize];       // mono history, circular
    uint32_t head = 0;             // next write seat
    uint64_t total = 0;            // samples ever fed
    uint64_t sinceWeigh = 0;       // samples since the last weighing
    int sampleRate = 48000;

    std::atomic<float> outDb[kFoldCount];
    std::atomic<uint64_t> outFrame{0};

    Tap() { reset(); }

    void reset() {
        for (int i = 0; i < kFftSize; i++) { history[i] = 0.0f; }
        head = 0;
        total = 0;
        sinceWeigh = 0;
        for (int f = 0; f < kFoldCount; f++) {
            outDb[f].store(kFloorDb);
        }
        outFrame.store(0);
    }

    /* Feed one processed block of interleaved stereo frames.
     * The block is READ ONLY — the tap's whole footprint on the
     * audio path is the copy of each frame's mean into history. */
    void feed(const float* block, uint32_t frames) {
        for (uint32_t i = 0; i < frames; i++) {
            float mono = 0.5f * (block[2 * (size_t)i]
                                 + block[2 * (size_t)i + 1]);
            history[head] = mono;
            head = (head + 1) & (kFftSize - 1);
            total++;
            if (++sinceWeigh >= (uint64_t)kHop && total >= (uint64_t)kFftSize) {
                sinceWeigh = 0;
                weigh();
            }
        }
    }

    /* The latest weighing, read lock-free. */
    Bands bands() const {
        Bands b;
        for (int f = 0; f < kFoldCount; f++) { b.db[f] = outDb[f].load(); }
        b.frame = outFrame.load();
        return b;
    }

  private:
    /* Hann-window the history (oldest first), FFT it, and weigh
     * the folds by their strongest bin. The window's coherent
     * gain (0.5 for Hann) is divided out: a bin-centred sine of
     * amplitude A reads A, so dBFS is the tone's own figure. */
    void weigh() {
        static thread_local double re[kFftSize];
        static thread_local double im[kFftSize];
        for (int i = 0; i < kFftSize; i++) {
            // History seat of the i-th oldest sample.
            float s = history[(head + i) & (kFftSize - 1)];
            double w = 0.5 - 0.5 * std::cos(2.0 * M_PI * i
                                            / (kFftSize - 1));
            re[i] = s * w;
            im[i] = 0.0;
        }
        fft(re, im, kFftSize);
        const double ampScale = 4.0 / kFftSize;  // 2 / (N * 0.5)
        float best[kFoldCount] = {0.0f, 0.0f, 0.0f};
        const int half = kFftSize / 2;
        for (int k = 1; k < half; k++) {
            double hz = (double)k * sampleRate / kFftSize;
            int fold = -1;
            if (hz >= kFoldEdges[0] && hz < kFoldEdges[1]) { fold = LOW; }
            else if (hz >= kFoldEdges[1] && hz < kFoldEdges[2]) { fold = MID; }
            else if (hz >= kFoldEdges[2] && hz < kFoldEdges[3]) { fold = HIGH; }
            if (fold < 0) { continue; }
            double amp = ampScale * std::sqrt(re[k] * re[k] + im[k] * im[k]);
            if (amp > best[fold]) { best[fold] = (float)amp; }
        }
        for (int f = 0; f < kFoldCount; f++) {
            float db = best[f] > 0.0f
                    ? (float)(20.0 * std::log10(best[f])) : kFloorDb;
            if (db < kFloorDb) { db = kFloorDb; }
            outDb[f].store(db);
        }
        outFrame.fetch_add(1);
    }

    /* Iterative radix-2 Cooley-Tukey, in place, size a power of
     * two. Struck here because the hand build carries no FFT
     * library; the algorithm is the textbook one and the host
     * battery holds its readings against planted tones. */
    static void fft(double* re, double* im, int n) {
        for (int i = 1, j = 0; i < n; i++) {
            int bit = n >> 1;
            for (; j & bit; bit >>= 1) { j ^= bit; }
            j ^= bit;
            if (i < j) {
                double tr = re[i]; re[i] = re[j]; re[j] = tr;
                double ti = im[i]; im[i] = im[j]; im[j] = ti;
            }
        }
        for (int len = 2; len <= n; len <<= 1) {
            double ang = -2.0 * M_PI / len;
            double wr = std::cos(ang), wi = std::sin(ang);
            for (int i = 0; i < n; i += len) {
                double cwr = 1.0, cwi = 0.0;
                for (int k = 0; k < len / 2; k++) {
                    int a = i + k, b = i + k + len / 2;
                    double br = re[b] * cwr - im[b] * cwi;
                    double bi = re[b] * cwi + im[b] * cwr;
                    re[b] = re[a] - br; im[b] = im[a] - bi;
                    re[a] += br;        im[a] += bi;
                    double nwr = cwr * wr - cwi * wi;
                    cwi = cwr * wi + cwi * wr;
                    cwr = nwr;
                }
            }
        }
    }
};

}  // namespace viztap
/*
 * =====================================================================
 * 93 — Live, Love, and let Love, Live.
 * =====================================================================
 */

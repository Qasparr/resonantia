/*
 * =====================================================================
 * 93
 * RESONANTIA PLAYER — vocalizer_host_test.cpp — the host proof of
 * the Stage D vocalizer seat. NOT part of the APK; run before the
 * strike.
 *
 * Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
 * (Greek, -ARR, All Rights Reserved, Without Prejudice)
 * Sol in 10° 23' Sagittarius (250° 23' ecliptical), Luna in 26° 28'
 * Virgo (176° 28' ecliptical), dies Mercurii, Moon 10 / Day 6 of
 * 28, Anno V:xii e.n. — 93
 *
 * All Rights Reserved without Prejudice.
 * Under the Authority of the Living Man, standing in his Reservation.
 * EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
 *
 * THE BATTERY, in the scope §III's own order:
 *  (0) BYPASS: with the seat disabled the chain's block crosses
 *      bit-exact — the Stage A law, unregressed by the new seat.
 *  (1) DETECTION on planted tones: pure tones across the range
 *      and a harmonic stack read within tolerance; silence and
 *      white noise read UNVOICED — never guessed.
 *  (2) DETECTION on FILED MATERIAL: the DiffSinger Phase 1
 *      phase-proof render (studio-runs/mugetsu-hook-engine-run1/
 *      mugetsu-hook.wav) against the run's REALIZED sequence
 *      (sequence-realized.ds — the duration model's own grid,
 *      extracted to a fixture by the runner), weighed the lab's
 *      way: five windows per note, the median of the voiced
 *      reads, a note standing where at least 60% of its windows
 *      agree; the battery's tolerance is the lab's discipline —
 *      at least 60% of the sustained notes within 50 cents.
 *  (3) CORRECTION: a tone 30 cents flat is pulled to its tone
 *      (output re-detected within ±15 cents; the applied figure
 *      reads +30 ± 3); strength halves the pull; a tone 200
 *      cents flat meets the ±100-cent CAP, not its full error.
 *  (4) THE SLEW LAW: over a violent program (planted tones
 *      jumping 300 cents block to block) the applied correction
 *      never steps past P-1's bound restated per block, and
 *      never past the cap.
 *  (5) UNVOICED UNTOUCHED: noise through the live seat leaves
 *      the applied correction at zero and the level honest.
 *  (6) LATENCY: the seat's delay measured from a burst's edge,
 *      printed — the figure the instrument carries.
 *
 * The output pitch is measured by the seat's OWN detector on
 * the shifted stream — the instrument judging its own work by
 * its own law, with the planted figures known beforehand.
 * =====================================================================
 */
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>

#include "../src/main/jni/chain.hpp"

static int checks = 0, failures = 0;
static void check(const char* name, bool ok, const char* got) {
    checks++;
    if (!ok) { failures++; }
    std::printf("%s %s  [%s]\n", ok ? "PASS" : "FAIL", name, got);
}

static const int SR = 48000;
static const int BLK = 2048;

static double centsBetween(double a, double b) {
    return 1200.0 * std::log2(a / b);
}

static void fillTone(float* block, int frames, double hz, double amp,
                     double& phase) {
    for (int i = 0; i < frames; i++) {
        double v = amp * std::sin(phase);
        block[2 * (size_t)i] = (float)v;
        block[2 * (size_t)i + 1] = (float)v;
        phase += 2.0 * M_PI * hz / SR;
        if (phase > 2.0 * M_PI) { phase -= 2.0 * M_PI; }
    }
}

static void monoOf(const float* block, int frames, float* mono) {
    for (int i = 0; i < frames; i++) {
        mono[i] = 0.5f * (block[2 * (size_t)i] + block[2 * (size_t)i + 1]);
    }
}

/* Deterministic noise (a fixed LCG — the battery's plant, the
 * same every run). */
static float noiseNext(uint32_t& s) {
    s = s * 1664525u + 1013904223u;
    return ((s >> 8) & 0xFFFF) / 32768.0f - 1.0f;
}

int main(int argc, char** argv) {
    char buf[256];
    std::vector<float> block(2 * BLK), mono(BLK);

    /* ---- (0) bypass bit-exact through the chain ---- */
    {
        resplayer::Chain chain;
        chain.sampleRate = SR;
        chain.reset();
        std::vector<float> in(2 * BLK), out(2 * BLK);
        uint32_t s = 93;
        for (int i = 0; i < 2 * BLK; i++) { in[i] = 0.4f * noiseNext(s); }
        chain.push(in.data(), BLK, 2);
        chain.pull(out.data(), BLK);
        bool exact = std::memcmp(in.data(), out.data(),
                                 sizeof(float) * 2 * BLK) == 0;
        check("bypass: disabled seat, block bit-exact", exact,
              exact ? "memcmp 0" : "bytes differ");
    }

    /* ---- (1) detection on planted tones ---- */
    {
        const double tones[] = {110.0, 220.0, 261.63, 440.0, 880.0};
        bool allOk = true;
        double worst = 0.0;
        for (double hz : tones) {
            double phase = 0.0;
            fillTone(block.data(), BLK, hz, 0.5, phase);
            monoOf(block.data(), BLK, mono.data());
            vocseat::Detection d = vocseat::detect(mono.data(), BLK, SR);
            double err = d.voiced ? std::fabs(centsBetween(d.hz, hz))
                                  : 1e9;
            if (!d.voiced || err > 10.0) { allOk = false; }
            if (err > worst && err < 1e8) { worst = err; }
        }
        std::snprintf(buf, sizeof(buf), "worst %.2f cents (bound 10)",
                      worst);
        check("detector: pure tones 110-880 Hz", allOk, buf);

        // A harmonic stack: the fundamental carries the pitch.
        for (int i = 0; i < BLK; i++) {
            double t = (double)i / SR;
            double v = 0.4 * std::sin(2 * M_PI * 196.0 * t)
                     + 0.2 * std::sin(2 * M_PI * 392.0 * t)
                     + 0.12 * std::sin(2 * M_PI * 588.0 * t)
                     + 0.06 * std::sin(2 * M_PI * 784.0 * t);
            mono[i] = (float)v;
        }
        vocseat::Detection d = vocseat::detect(mono.data(), BLK, SR);
        double err = d.voiced ? std::fabs(centsBetween(d.hz, 196.0)) : 1e9;
        std::snprintf(buf, sizeof(buf), "read %.2f Hz, err %.2f cents",
                      d.hz, err);
        check("detector: harmonic stack reads its fundamental",
              d.voiced && err <= 10.0, buf);

        std::memset(mono.data(), 0, sizeof(float) * BLK);
        d = vocseat::detect(mono.data(), BLK, SR);
        check("detector: silence is unvoiced", !d.voiced, "voiced=0");

        uint32_t s = 41;
        for (int i = 0; i < BLK; i++) { mono[i] = 0.5f * noiseNext(s); }
        d = vocseat::detect(mono.data(), BLK, SR);
        std::snprintf(buf, sizeof(buf), "voiced=%d clarity=%.3f",
                      d.voiced ? 1 : 0, d.clarity);
        check("detector: white noise is unvoiced", !d.voiced, buf);
    }

    /* ---- (2) detection on filed material (optional fixture) ----
     * argv[1] = the hook WAV's mono samples as raw float32,
     * argv[2] = the note fixture: lines of "startSec durSec midi"
     * extracted from the filed spec by the runner. Skipped with
     * a printed line when the fixture is not handed in — the
     * runner in the build record hands it in. */
    if (argc >= 3) {
        FILE* fw = std::fopen(argv[1], "rb");
        FILE* fn = std::fopen(argv[2], "r");
        if (fw && fn) {
            std::vector<float> wav;
            float v;
            while (std::fread(&v, sizeof(float), 1, fw) == 1) {
                wav.push_back(v);
            }
            std::fclose(fw);
            struct Note { double start, dur; int midi; };
            std::vector<Note> notes;
            double st, du; int mi;
            while (std::fscanf(fn, "%lf %lf %d", &st, &du, &mi) == 3) {
                notes.push_back({st, du, mi});
            }
            std::fclose(fn);
            const int HSR = 44100;
            int agreed = 0, weighed = 0;
            double worstErr = 0.0;
            for (const Note& nt : notes) {
                if (nt.midi <= 0 || nt.dur < 0.15) { continue; }
                /* The lab's own weighing, restated: a segment
                 * is read on five windows across its span; the
                 * segment's pitch is the MEDIAN of the voiced
                 * reads, and the segment stands only where at
                 * least 60% of its windows agree — the
                 * transcription discipline that produced the
                 * filed record. A note whose span centres on a
                 * consonant is not failed for its consonants:
                 * the unvoiced windows drop out of the median,
                 * exactly as the lab's frames do. */
                double reads[5];
                int nReads = 0;
                for (int k = 0; k < 5; k++) {
                    double atSec = nt.start
                            + nt.dur * (0.15 + 0.175 * k);
                    long begin = (long)(atSec * HSR) - BLK / 2;
                    if (begin < 0 || begin + BLK > (long)wav.size()) {
                        continue;
                    }
                    vocseat::Detection d = vocseat::detect(
                            wav.data() + begin, BLK, HSR);
                    if (d.voiced) { reads[nReads++] = d.hz; }
                }
                double want = 440.0 * std::pow(2.0, (nt.midi - 69) / 12.0);
                weighed++;
                if (nReads >= 3) {
                    std::sort(reads, reads + nReads);
                    double median = reads[nReads / 2];
                    double err = std::fabs(centsBetween(median, want));
                    if (err > worstErr) { worstErr = err; }
                    if (err <= 50.0) { agreed++; }
                }
            }
            double frac = weighed ? (double)agreed / weighed : 0.0;
            std::snprintf(buf, sizeof(buf),
                          "%d/%d notes within 50 cents (%.0f%%, "
                          "lab discipline 60%%), worst %.0f cents",
                          agreed, weighed, 100.0 * frac, worstErr);
            check("detector: filed hook render vs its filed score",
                  weighed >= 20 && frac >= 0.60, buf);
        }
    } else {
        std::printf("SKIP detector: filed material (no fixture)\n");
    }

    /* ---- (3) correction ---- */
    {
        vocseat::Vocalizer vox;
        vocseat::Params p;
        p.enabled = true;
        p.rootMidi = 0;
        p.scaleMask = 0xFFF;         // chromatic
        p.strength = 1.0;
        p.retuneMs = 0.0;            // the slew law alone paces it
        vox.setParams(p);
        double flat30 = 440.0 * std::pow(2.0, -30.0 / 1200.0);
        double phase = 0.0;
        vocseat::Detection lastOut;
        for (int b = 0; b < 60; b++) {
            fillTone(block.data(), BLK, flat30, 0.5, phase);
            vox.process(block.data(), BLK, SR);
            if (b >= 50) {
                monoOf(block.data(), BLK, mono.data());
                vocseat::Detection d = vocseat::detect(mono.data(), BLK, SR);
                if (d.voiced) { lastOut = d; }
            }
        }
        double err = lastOut.voiced
                ? centsBetween(lastOut.hz, 440.0) : 1e9;
        std::snprintf(buf, sizeof(buf),
                      "applied %.2f cents, out err %.2f cents",
                      vox.appliedCents, err);
        check("correction: 30 cents flat pulled to the tone",
              std::fabs(vox.appliedCents - 30.0) <= 3.0
                      && std::fabs(err) <= 15.0, buf);

        // Strength halves the pull.
        vox.reset();
        p.strength = 0.5;
        vox.setParams(p);
        double flat40 = 440.0 * std::pow(2.0, -40.0 / 1200.0);
        phase = 0.0;
        for (int b = 0; b < 40; b++) {
            fillTone(block.data(), BLK, flat40, 0.5, phase);
            vox.process(block.data(), BLK, SR);
        }
        std::snprintf(buf, sizeof(buf), "applied %.2f cents (want 20)",
                      vox.appliedCents);
        check("correction: strength 0.5 halves the pull",
              std::fabs(vox.appliedCents - 20.0) <= 3.0, buf);

        // The cap: on a root-only scale (the mask's widest
        // lawful gap) a tone 150 cents above the root stands
        // 150 cents from its nearest tone — the pull meets the
        // 100-cent cap, not the full error. (In chromatic the
        // cap can never bind: no pitch stands more than 50
        // cents from a semitone. The cap's seat is the gap.)
        vox.reset();
        p.strength = 1.0;
        p.rootMidi = 0;              // C
        p.scaleMask = 0x001;         // the root alone
        vox.setParams(p);
        double sharp150 = 261.63 * std::pow(2.0, 150.0 / 1200.0);
        phase = 0.0;
        for (int b = 0; b < 40; b++) {
            fillTone(block.data(), BLK, sharp150, 0.5, phase);
            vox.process(block.data(), BLK, SR);
        }
        std::snprintf(buf, sizeof(buf), "applied %.2f cents (cap -100)",
                      vox.appliedCents);
        check("correction: the pull caps at 100 cents",
              std::fabs(vox.appliedCents + 100.0) <= 2.0, buf);
        p.rootMidi = 0;
        p.scaleMask = 0xFFF;
    }

    /* ---- (4) the slew law over a violent program ---- */
    {
        vocseat::Vocalizer vox;
        vocseat::Params p;
        p.enabled = true;
        p.rootMidi = 9;              // A
        p.scaleMask = 0x001;         // the root alone: wide gaps
        p.strength = 1.0;
        p.retuneMs = 0.0;
        vox.setParams(p);
        double bound = vocseat::Vocalizer::slewBoundCents(BLK, SR);
        double prev = 0.0, worstStep = 0.0;
        bool overCap = false;
        double phase = 0.0;
        for (int b = 0; b < 120; b++) {
            // Alternate the root (pull 0) with a tone 300 cents
            // over it (pull capped at -100), block to block:
            // the applied correction must swing its full lawful
            // travel every block without once stepping past the
            // bound — and the swing must be real (step > 0).
            double hz = (b % 2 == 0)
                    ? 220.0
                    : 220.0 * std::pow(2.0, 300.0 / 1200.0);
            fillTone(block.data(), BLK, hz, 0.5, phase);
            vox.process(block.data(), BLK, SR);
            double step = std::fabs(vox.appliedCents - prev);
            if (step > worstStep) { worstStep = step; }
            if (std::fabs(vox.appliedCents) > vocseat::MAX_PULL_CENTS + 1e-9) {
                overCap = true;
            }
            prev = vox.appliedCents;
        }
        std::snprintf(buf, sizeof(buf),
                      "worst step %.2f cents/block (bound %.1f), "
                      "cap held %s", worstStep, bound,
                      overCap ? "NO" : "yes");
        check("slew law: no step past P-1's bound, cap holds",
              worstStep > 0.0 && worstStep <= bound + 1e-9 && !overCap,
              buf);
    }

    /* ---- (5) unvoiced untouched ---- */
    {
        vocseat::Vocalizer vox;
        vocseat::Params p;
        p.enabled = true;
        p.scaleMask = 0xFFF;
        p.strength = 1.0;
        p.retuneMs = 30.0;
        vox.setParams(p);
        uint32_t s = 7;
        double inSq = 0.0, outSq = 0.0;
        long count = 0;
        for (int b = 0; b < 80; b++) {
            for (int i = 0; i < BLK; i++) {
                float v = 0.5f * noiseNext(s);
                block[2 * (size_t)i] = v;
                block[2 * (size_t)i + 1] = v;
                inSq += (double)v * v;
            }
            vox.process(block.data(), BLK, SR);
            if (b >= 40) {  // past the priming + glide home
                for (int i = 0; i < 2 * BLK; i++) {
                    outSq += (double)block[i] * block[i];
                }
                count += 2 * BLK;
            }
        }
        double inRms = std::sqrt(inSq / (80.0 * BLK));
        double outRms = count ? std::sqrt(outSq / count) : 0.0;
        double db = 20.0 * std::log10(outRms / inRms);
        std::snprintf(buf, sizeof(buf),
                      "applied %.3f cents, level %+.2f dB",
                      vox.appliedCents, db);
        check("unvoiced: noise uncorrected, level honest",
              std::fabs(vox.appliedCents) <= 1.0
                      && std::fabs(db) <= 1.5, buf);
    }

    /* ---- (6) latency, measured ---- */
    {
        vocseat::Vocalizer vox;
        vocseat::Params p;
        p.enabled = true;
        p.scaleMask = 0xFFF;
        p.strength = 0.0;            // ratio 1: the pure delay road
        p.retuneMs = 0.0;
        vox.setParams(p);
        // Three silent blocks, then a tone burst; find the first
        // output frame past the burst's edge that sounds.
        std::vector<float> stream;
        double phase = 0.0;
        long burstStart = 3L * BLK;
        for (int b = 0; b < 10; b++) {
            if (b < 3) {
                std::memset(block.data(), 0, sizeof(float) * 2 * BLK);
            } else {
                fillTone(block.data(), BLK, 440.0, 0.5, phase);
            }
            vox.process(block.data(), BLK, SR);
            for (int i = 0; i < 2 * BLK; i++) {
                stream.push_back(block[i]);
            }
        }
        long firstSound = -1;
        for (long i = burstStart * 2; i < (long)stream.size(); i += 2) {
            if (std::fabs(stream[i]) > 0.01f) {
                firstSound = i / 2;
                break;
            }
        }
        long latency = firstSound - burstStart;
        std::snprintf(buf, sizeof(buf), "latency %ld frames (%.1f ms "
                      "at 48 kHz)", latency,
                      latency * 1000.0 / SR);
        check("latency: the seat's delay, measured",
              latency >= vocseat::GRAIN
                      && latency <= vocseat::GRAIN + BLK, buf);
    }

    std::printf("VOCALIZER BATTERY: %d checks, %d failures\n",
                checks, failures);
    return failures ? 1 : 0;
}
/*
 * =====================================================================
 * 93 — Live, Love, and let Love, Live.
 * =====================================================================
 */

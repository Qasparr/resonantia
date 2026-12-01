/*
 * =====================================================================
 * 93
 * RESONANTIA PLAYER — viz_host_test.cpp — the host proof of the
 * analysis tap (Stage C). NOT part of the APK; the same headers
 * the library carries, compiled with the bench's g++ and run
 * before the strike, by the v2 host-proof pattern.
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
 * THE BATTERY: silence weighs exactly the floor; a planted tone
 * reads its own amplitude in its own fold and stays out of the
 * others; a three-tone program lights all three folds at once;
 * the tap's presence does not bend the chain's bit-exact road;
 * a reset returns the tap to the floor. Tones are planted at
 * amplitude 0.5 (-6.02 dBFS) — the reading the battery expects
 * is the tone's own figure, the coherent gain divided out, per
 * the scope §VI discipline.
 * =====================================================================
 */
#include <cmath>
#ifndef M_PI
#define M_PI 3.14159265358979323846
#endif
#include <cstdio>
#include <vector>

#include "../src/main/jni/chain.hpp"

static int checks = 0, failures = 0;
static void check(const char* name, bool ok, const char* got) {
    checks++;
    if (!ok) { failures++; }
    std::printf("%s %s  [%s]\n", ok ? "PASS" : "FAIL", name, got);
}

/* Push n frames of a stereo signal (both channels the same mono
 * wave) through a chain in engine-sized blocks, pulling as we go,
 * and return the tap's final weighing. */
static viztap::Bands runSignal(resplayer::Chain& c,
                               const std::vector<float>& mono) {
    const uint32_t block = 2048;
    std::vector<float> in(2 * block), out(2 * block);
    size_t at = 0;
    while (at < mono.size()) {
        uint32_t n = (uint32_t)std::min<size_t>(block, mono.size() - at);
        for (uint32_t i = 0; i < n; i++) {
            in[2 * i] = mono[at + i];
            in[2 * i + 1] = mono[at + i];
        }
        c.push(in.data(), n, 2);
        c.pull(out.data(), n);
        at += n;
    }
    return c.bands();
}

static std::vector<float> tone(double hz, double amp, size_t frames,
                               int sr) {
    std::vector<float> v(frames);
    for (size_t i = 0; i < frames; i++) {
        v[i] = (float)(amp * std::sin(2.0 * M_PI * hz * (double)i / sr));
    }
    return v;
}

int main() {
    using resplayer::Chain;
    char buf[256];
    const int sr = 48000;
    const size_t frames = 16384;

    {   // Silence weighs exactly the floor, and weighings happen.
        Chain c;
        c.sampleRate = sr;
        c.reset();
        std::vector<float> zeros(frames, 0.0f);
        viztap::Bands b = runSignal(c, zeros);
        std::snprintf(buf, sizeof(buf), "db=%.1f,%.1f,%.1f frame=%llu",
                      b.db[0], b.db[1], b.db[2],
                      (unsigned long long)b.frame);
        check("silence weighs the floor on all three folds",
              b.db[0] == viztap::kFloorDb && b.db[1] == viztap::kFloorDb
                      && b.db[2] == viztap::kFloorDb && b.frame >= 3,
              buf);
    }
    {   // A 100 Hz tone at 0.5 reads -6 dB in LOW, out of the rest.
        Chain c;
        c.sampleRate = sr;
        c.reset();
        viztap::Bands b = runSignal(c, tone(100.0, 0.5, frames, sr));
        std::snprintf(buf, sizeof(buf), "db=%.2f,%.2f,%.2f",
                      b.db[0], b.db[1], b.db[2]);
        check("100 Hz @ 0.5: LOW reads its own -6 dB",
              b.db[0] > -8.0f && b.db[0] < -4.0f, buf);
        check("100 Hz @ 0.5: MID and HIGH stay at the sidelobe floor",
              b.db[1] < -35.0f && b.db[2] < -35.0f, buf);
    }
    {   // A 1000 Hz tone at 0.5 reads -6 dB in MID alone.
        Chain c;
        c.sampleRate = sr;
        c.reset();
        viztap::Bands b = runSignal(c, tone(1000.0, 0.5, frames, sr));
        std::snprintf(buf, sizeof(buf), "db=%.2f,%.2f,%.2f",
                      b.db[0], b.db[1], b.db[2]);
        check("1000 Hz @ 0.5: MID reads its own -6 dB",
              b.db[1] > -8.0f && b.db[1] < -4.0f, buf);
        check("1000 Hz @ 0.5: LOW and HIGH stay low",
              b.db[0] < -35.0f && b.db[2] < -35.0f, buf);
    }
    {   // An 8000 Hz tone at 0.5 reads -6 dB in HIGH alone.
        Chain c;
        c.sampleRate = sr;
        c.reset();
        viztap::Bands b = runSignal(c, tone(8000.0, 0.5, frames, sr));
        std::snprintf(buf, sizeof(buf), "db=%.2f,%.2f,%.2f",
                      b.db[0], b.db[1], b.db[2]);
        check("8000 Hz @ 0.5: HIGH reads its own -6 dB",
              b.db[2] > -8.0f && b.db[2] < -4.0f, buf);
        check("8000 Hz @ 0.5: LOW and MID stay low",
              b.db[0] < -35.0f && b.db[1] < -35.0f, buf);
    }
    {   // A three-tone program lights all three folds at once.
        Chain c;
        c.sampleRate = sr;
        c.reset();
        std::vector<float> mix(frames, 0.0f);
        const double parts[3] = {100.0, 1000.0, 8000.0};
        for (int p = 0; p < 3; p++) {
            std::vector<float> t = tone(parts[p], 0.25, frames, sr);
            for (size_t i = 0; i < frames; i++) { mix[i] += t[i]; }
        }
        viztap::Bands b = runSignal(c, mix);
        std::snprintf(buf, sizeof(buf), "db=%.2f,%.2f,%.2f",
                      b.db[0], b.db[1], b.db[2]);
        check("three tones @ 0.25: every fold reads ~-12 dB",
              b.db[0] > -14.5f && b.db[0] < -9.5f
                      && b.db[1] > -14.5f && b.db[1] < -9.5f
                      && b.db[2] > -14.5f && b.db[2] < -9.5f,
              buf);
    }
    {   // The tap does not bend the audio: bit-exact roundtrip
        // with the tap live, as the Stage A law swears.
        Chain c;
        c.sampleRate = sr;
        c.reset();
        const uint32_t n = 1000;
        std::vector<float> in(2 * n), out(2 * n);
        for (uint32_t i = 0; i < n; i++) {
            in[2 * i] = (float)i / 32768.0f - 0.5f;
            in[2 * i + 1] = 0.25f - (float)i / 65536.0f;
        }
        c.push(in.data(), n, 2);
        uint32_t real = c.pull(out.data(), n);
        bool exact = real == n;
        for (uint32_t i = 0; i < 2 * n && exact; i++) {
            exact = out[i] == in[i];
        }
        std::snprintf(buf, sizeof(buf), "real=%u exact=%d", real,
                      (int)exact);
        check("tap live: stereo roundtrip still bit-exact", exact, buf);
    }
    {   // A reset returns the tap to the floor.
        Chain c;
        c.sampleRate = sr;
        c.reset();
        runSignal(c, tone(1000.0, 0.5, frames, sr));
        c.reset();
        viztap::Bands b = c.bands();
        std::snprintf(buf, sizeof(buf), "db=%.1f frame=%llu", b.db[1],
                      (unsigned long long)b.frame);
        check("reset returns the tap to the floor",
              b.db[1] == viztap::kFloorDb && b.frame == 0, buf);
    }

    std::printf("viz_host_test: %d checks, %d failures\n", checks, failures);
    return failures > 0 ? 1 : 0;
}
/*
 * =====================================================================
 * 93 — Live, Love, and let Love, Live.
 * =====================================================================
 */

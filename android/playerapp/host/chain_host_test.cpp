/*
 * =====================================================================
 * 93
 * RESONANTIA PLAYER — chain_host_test.cpp — the host proof of the
 * native chain's spine (Stage A). NOT part of the APK; the same
 * header the library carries, compiled with the bench's g++ and
 * run before the strike, by the v2 host-proof pattern.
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
 * THE BATTERY: a stereo ramp crosses the ring bit-exact at gain 1;
 * the gain halves what it should; a mono push seats both channels;
 * a starved pull writes silence and counts itself; the peak meter
 * reads the loudest sample it carried; a wrap of the ring keeps
 * the order of the world.
 * =====================================================================
 */
#include <cmath>
#ifndef M_PI
#define M_PI 3.14159265358979323846
#endif
#include <cstdio>

#include "../src/main/jni/chain.hpp"

static int checks = 0, failures = 0;
static void check(const char* name, bool ok, const char* got) {
    checks++;
    if (!ok) { failures++; }
    std::printf("%s %s  [%s]\n", ok ? "PASS" : "FAIL", name, got);
}

int main() {
    using resplayer::Chain;
    char buf[128];

    {   // Stereo roundtrip, bit-exact at gain 1.
        Chain c;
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
        std::snprintf(buf, sizeof(buf), "real=%u exact=%d", real, (int)exact);
        check("stereo roundtrip bit-exact at gain 1", exact, buf);
    }
    {   // Gain halves.
        Chain c;
        c.gain.store(0.5f);
        float in[2] = {0.8f, -0.4f};
        float out[2] = {0.0f, 0.0f};
        c.push(in, 1, 2);
        c.pull(out, 1);
        bool ok = std::fabs(out[0] - 0.4f) < 1e-7f
               && std::fabs(out[1] + 0.2f) < 1e-7f;
        std::snprintf(buf, sizeof(buf), "out=%.4f,%.4f", out[0], out[1]);
        check("gain 0.5 halves the block", ok, buf);
    }
    {   // Mono seats both channels.
        Chain c;
        float in[3] = {0.1f, 0.2f, 0.3f};
        float out[6] = {0};
        c.push(in, 3, 1);
        c.pull(out, 3);
        bool ok = out[0] == 0.1f && out[1] == 0.1f
               && out[2] == 0.2f && out[3] == 0.2f
               && out[4] == 0.3f && out[5] == 0.3f;
        check("mono push seats both channels", ok, "L==R per frame");
    }
    {   // Starved pull: silence, counted.
        Chain c;
        float out[8] = {9, 9, 9, 9, 9, 9, 9, 9};
        uint32_t real = c.pull(out, 4);
        bool silent = true;
        for (int i = 0; i < 8; i++) { silent = silent && out[i] == 0.0f; }
        std::snprintf(buf, sizeof(buf), "real=%u underruns=%llu",
                      real, (unsigned long long)c.underruns.load());
        check("starved pull writes silence and counts itself",
              real == 0 && silent && c.underruns.load() == 1, buf);
    }
    {   // Peak meter reads the loudest post-chain sample.
        Chain c;
        float in[4] = {0.1f, -0.75f, 0.2f, 0.05f};
        float out[4];
        c.push(in, 2, 2);
        c.pull(out, 2);
        float p = c.takePeak();
        std::snprintf(buf, sizeof(buf), "peak=%.2f", p);
        check("peak meter reads 0.75", std::fabs(p - 0.75f) < 1e-7f, buf);
        check("peak meter clears on read", c.takePeak() == 0.0f, "0 after take");
    }
    {   // Ring wrap keeps order: push/pull in chunks past capacity.
        Chain c;
        const uint32_t chunk = 5000;
        std::vector<float> in(2 * chunk), out(2 * chunk);
        uint64_t frameNo = 0;
        bool ok = true;
        for (int round = 0; round < 200 && ok; round++) {
            for (uint32_t i = 0; i < chunk; i++) {
                float v = (float)((frameNo + i) % 100000) / 100000.0f;
                in[2 * i] = v; in[2 * i + 1] = v;
            }
            c.push(in.data(), chunk, 2);
            uint32_t real = c.pull(out.data(), chunk);
            if (real != chunk) { ok = false; break; }
            for (uint32_t i = 0; i < chunk && ok; i++) {
                float want = (float)((frameNo + i) % 100000) / 100000.0f;
                if (out[2 * i] != want) { ok = false; }
            }
            frameNo += chunk;
        }
        std::snprintf(buf, sizeof(buf), "frames=%llu dropped=%llu",
                      (unsigned long long)frameNo,
                      (unsigned long long)c.dropped.load());
        check("1,000,000 frames across the wrap, in order, none dropped",
              ok && c.dropped.load() == 0, buf);
    }

    {   // Stage A2: rate 2.0 consumes two source frames per output
        // frame, and the pulled counter advances by source frames.
        Chain c;
        c.rate.store(2.0f);
        const uint32_t n = 2000;
        std::vector<float> in(2 * n), out(2 * 1000);
        for (uint32_t i = 0; i < n; i++) {
            float v = (float)i / 2000.0f;
            in[2 * i] = v; in[2 * i + 1] = v;
        }
        c.push(in.data(), n, 2);
        uint32_t real = c.pull(out.data(), 1000);
        bool ok = real == 1000 && c.pulled.load() == 2000
               && std::fabs(out[2 * 500] - 0.5f) < 0.001f;
        std::snprintf(buf, sizeof(buf), "real=%u pulled=%llu mid=%.3f",
                      real, (unsigned long long)c.pulled.load(),
                      out[2 * 500]);
        check("rate 2.0: 1000 out frames consume 2000 source frames", ok, buf);
    }
    {   // Stage A2: a 440 Hz sine pulled at rate 2.0 crosses zero
        // at ~880 Hz — speed and pitch ride together, as printed.
        Chain c;
        c.rate.store(2.0f);
        const int sr = 48000;
        const uint32_t n = 48000;
        std::vector<float> in(2 * n), out(2 * (n / 2));
        for (uint32_t i = 0; i < n; i++) {
            float v = std::sin(2.0 * M_PI * 440.0 * i / sr);
            in[2 * i] = v; in[2 * i + 1] = v;
        }
        c.push(in.data(), n, 2);
        c.pull(out.data(), n / 2);
        int crossings = 0;
        for (uint32_t i = 1; i < n / 2; i++) {
            if ((out[2 * (i - 1)] < 0) != (out[2 * i] < 0)) { crossings++; }
        }
        // The output block is 24000 frames = 0.5 s of output holding
        // the source's whole second: cycles = crossings / 2 in that
        // half second, so Hz = crossings exactly for this fixture.
        double hz = (crossings / 2.0) / 0.5;
        std::snprintf(buf, sizeof(buf), "measured %.1f Hz", hz);
        check("rate 2.0: 440 Hz reads ~880 Hz", hz > 860 && hz < 900, buf);
    }
    {   // Stage A2: rate 0.5 — 1000 source frames serve 2000 out.
        Chain c;
        c.rate.store(0.5f);
        std::vector<float> in(2 * 1000), out(2 * 2000);
        for (int i = 0; i < 1000; i++) {
            in[2 * i] = 0.25f; in[2 * i + 1] = 0.25f;
        }
        c.push(in.data(), 1000, 2);
        uint32_t real = c.pull(out.data(), 2000);
        std::snprintf(buf, sizeof(buf), "real=%u pulled=%llu",
                      real, (unsigned long long)c.pulled.load());
        check("rate 0.5: 2000 out frames from 1000 source frames",
              real == 2000 && c.pulled.load() == 1000, buf);
    }

    std::printf("chain_host_test: %d checks, %d failures\n", checks, failures);
    return failures > 0 ? 1 : 0;
}
/*
 * =====================================================================
 * 93 — Live, Love, and let Love, Live.
 * =====================================================================
 */

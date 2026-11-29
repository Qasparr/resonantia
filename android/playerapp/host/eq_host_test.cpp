/*
 * =====================================================================
 * 93
 * RESONANTIA PLAYER — eq_host_test.cpp — the host proof of the
 * Stage B EQ seat. NOT part of the APK; run before the strike.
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
 * THE BATTERY re-derives the sworn match from eq.hpp's own
 * coefficients: at 48 kHz and 44.1 kHz, for fitted and
 * interleaved poles across 100 Hz-4 kHz, the cascade's response
 * (the pipeline's _biquad_response formula) against the bus's
 * analog |H(jw)| on a 240-point grid, 40 Hz-16 kHz, wherever the
 * reference stands at or above -60 dB — worst deviation must
 * stand inside the proposed +/-0.5 dB. The full-band figure is
 * printed beside it (the deep stopband, where the cascade falls
 * faster — a printed coordinate, not a hidden one). Then: his
 * hand's sections are exact identity at 0; the pole-gain section
 * moves the response at the pole by its dialled figure; every
 * section is stable at every corner of the slider cube; and a
 * real sine through the live chain measures what the analysis
 * promises.
 * =====================================================================
 */
#include <cmath>
#include <complex>
#include <cstdio>
#include <vector>

#include "../src/main/jni/chain.hpp"

static int checks = 0, failures = 0;
static void check(const char* name, bool ok, const char* got) {
    checks++;
    if (!ok) { failures++; }
    std::printf("%s %s  [%s]\n", ok ? "PASS" : "FAIL", name, got);
}

static double cascadeDb(const eqseat::Coeffs c[eqseat::COUNT],
                        double f, double sr) {
    double mag = 1.0;
    for (int i = 0; i < eqseat::COUNT; i++) {
        mag *= eqseat::responseMag(c[i], f, sr);
    }
    return 20.0 * std::log10(mag);
}

int main() {
    char buf[256];
    const double poles[] = {100, 120, 140, 177, 250, 300, 350, 420,
                            500, 550, 666.5, 750, 850, 1000, 1100,
                            1250, 1500, 1680, 1800, 2000, 2350, 2500,
                            2800, 3300, 3600, 4000};
    for (double sr : {48000.0, 44100.0}) {
        double worstMasked = 0, worstPole = 0, worstFull = 0;
        for (double pole : poles) {
            eqseat::Coeffs c[eqseat::COUNT];
            eqseat::design(c, sr, pole, 0.0, 0.0);
            for (int i = 0; i < 240; i++) {
                double f = 40.0 * std::pow(16000.0 / 40.0, i / 239.0);
                double ref = 20.0 * std::log10(eqseat::busMag(f, pole));
                double dev = std::fabs(cascadeDb(c, f, sr) - ref);
                if (dev > worstFull) { worstFull = dev; }
                if (ref >= -60.0 && dev > worstMasked) {
                    worstMasked = dev;
                    worstPole = pole;
                }
            }
        }
        std::snprintf(buf, sizeof(buf),
                      "sr %.0f: worst masked %.3f dB at pole %.0f Hz; "
                      "full-band worst %.2f dB",
                      sr, worstMasked, worstPole, worstFull);
        check("sworn match inside +/-0.5 dB (ref >= -60 dB)",
              worstMasked <= 0.5, buf);
    }
    {   // His hand at 0: the gain and tilt sections are identity.
        eqseat::Coeffs c[eqseat::COUNT];
        eqseat::design(c, 48000.0, 666.5, 0.0, 0.0);
        bool ident = true;
        for (int s : {eqseat::POLE_GAIN, eqseat::TILT_LOW,
                      eqseat::TILT_HIGH}) {
            ident = ident && c[s].b0 == 1 && c[s].b1 == 0
                    && c[s].b2 == 0 && c[s].a1 == 0 && c[s].a2 == 0;
        }
        check("gain/tilt at 0 are exact identity sections", ident, "");
    }
    {   // The pole-gain hand moves the pole by its figure.
        eqseat::Coeffs c0[eqseat::COUNT], c12[eqseat::COUNT];
        eqseat::design(c0, 48000.0, 666.5, 0.0, 0.0);
        eqseat::design(c12, 48000.0, 666.5, 12.0, 0.0);
        double lift = cascadeDb(c12, 666.5, 48000.0)
                - cascadeDb(c0, 666.5, 48000.0);
        std::snprintf(buf, sizeof(buf), "lift at pole %.2f dB", lift);
        check("pole gain +12 dB lifts the pole by ~12 dB",
              lift > 10.5 && lift < 12.5, buf);
    }
    {   // Stability at every corner of the slider cube.
        bool stable = true;
        for (double sr : {44100.0, 48000.0}) {
            for (double pole : {100.0, 4000.0}) {
                for (double g : {-12.0, 12.0}) {
                    for (double t : {-12.0, 12.0}) {
                        eqseat::Coeffs c[eqseat::COUNT];
                        eqseat::design(c, sr, pole, g, t);
                        for (int s = 0; s < eqseat::COUNT; s++) {
                            std::complex<double> a1(c[s].a1, 0),
                                    a2(c[s].a2, 0);
                            std::complex<double> disc =
                                    std::sqrt(a1 * a1 - 4.0 * a2);
                            double r1 = std::abs((-a1 + disc) / 2.0);
                            double r2 = std::abs((-a1 - disc) / 2.0);
                            if (r1 >= 1.0 || r2 >= 1.0) {
                                stable = false;
                            }
                        }
                    }
                }
            }
        }
        check("every section stable at every slider-cube corner",
              stable, "");
    }
    {   // A real sine through the live chain at the heart pole.
        resplayer::Chain chain;
        chain.sampleRate = 48000;
        eqseat::Coeffs c[eqseat::COUNT];
        eqseat::design(c, 48000.0, 666.5, 0.0, 0.0);
        chain.setEq(c, true);
        const int sr = 48000, n = 48000;
        std::vector<float> in(2 * n), out(2 * 4096);
        for (int i = 0; i < n; i++) {
            float v = 0.5f * std::sin(2.0 * M_PI * 666.5 * i / sr);
            in[2 * i] = v; in[2 * i + 1] = v;
        }
        chain.push(in.data(), n, 2);
        double peak = 0;
        for (int blk = 0; blk < 8; blk++) {
            chain.pull(out.data(), 4096);
            if (blk >= 6) {  // settled tail
                for (float v : out) {
                    if (std::fabs(v) > peak) { peak = std::fabs(v); }
                }
            }
        }
        double measured = 20.0 * std::log10(peak / 0.5);
        double promised = cascadeDb(c, 666.5, 48000.0);
        std::snprintf(buf, sizeof(buf),
                      "measured %.2f dB vs analytic %.2f dB",
                      measured, promised);
        check("live chain sine at the pole matches the analysis",
              std::fabs(measured - promised) < 0.35, buf);
    }

    std::printf("eq_host_test: %d checks, %d failures\n",
                checks, failures);
    return failures > 0 ? 1 : 0;
}
/*
 * =====================================================================
 * 93 — Live, Love, and let Love, Live.
 * =====================================================================
 */

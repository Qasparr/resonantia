/*
 * =====================================================================
 * 93
 * RESONANTIA PLAYER — eq.hpp — the EQ seat (Phone Road, Stage B).
 * A Scientific Illuminist component of the Phone Road build.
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
 * MECHANISM: seven biquad sections in cascade.
 *   [0] THE BUS — an RBJ lowpass at (pole x 1.00040), Q 2.47868:
 *       the pipeline bus H(s) = w0^2/(s^2 + (w0/Q)s + w0^2), Q = 2.5,
 *       carried onto the device by the bilinear road.
 *   [1..3] THE WARP CORRECTORS — the bilinear road reads the
 *       analog curve on a warped frequency axis; the error is a
 *       function of f/fs, not of the pole, so ONE corrector bank
 *       serves every pole: peaking 9242 Hz Q 0.825 +0.357 dB,
 *       peaking 13908 Hz Q 0.744 +4.712 dB, high shelf 16830 Hz
 *       +13.508 dB, corners scaled by sr/48000. Fitted on the bench
 *       (scipy least_squares, masked grid 40 Hz-16 kHz, reference
 *       floor -60 dB, poles 100 Hz-4 kHz) jointly at 48k and 44.1k.
 *   [4] THE POLE GAIN — his hand: a peaking section at the pole,
 *       Q 1.2, gain -12..+12 dB. At 0 dB it is exact identity.
 *   [5..6] THE TILT — his hand: low shelf 250 Hz at +tilt/2 and
 *       high shelf 4 kHz at -tilt/2. At 0 both are exact identity.
 *
 * DOCTRINE — THE SWORN MATCH: with gain and tilt at 0, the
 * cascade's |H(e^jw)| (the pipeline's own _biquad_response
 * formula) stands within the scope's proposed +/-0.5 dB of the
 * bus's |H(jw)| over 40 Hz-16 kHz wherever the reference stands
 * at or above -60 dB, at 48 kHz and 44.1 kHz, for every pole in
 * 100 Hz-4 kHz. Bench worst: 0.304 dB (48k) / 0.378 dB (44.1k).
 * The host battery re-derives the whole claim from THESE
 * coefficients before any strike. Below the -60 dB floor the
 * cascade falls faster than the analog tail (every RBJ section
 * carries a Nyquist zero) — printed in the build record, not
 * hidden. Rates below 44.1 kHz run the same law but stand
 * OUTSIDE the sworn band, and the record says so.
 * =====================================================================
 */
#pragma once

#include <cmath>

#ifndef M_PI
#define M_PI 3.14159265358979323846
#endif

namespace eqseat {

struct Coeffs { double b0, b1, b2, a1, a2; };  // a0 normalized to 1

struct Section {
    Coeffs c{1, 0, 0, 0, 0};
    double s1 = 0, s2 = 0;  // DF-II transposed state, per channel
    inline float step(float x) {
        double y = c.b0 * x + s1;
        s1 = c.b1 * x - c.a1 * y + s2;
        s2 = c.b2 * x - c.a2 * y;
        return (float)y;
    }
    void reset() { s1 = 0; s2 = 0; }
};

enum Seat {
    BUS_LP = 0, CORRECT_PK_A, CORRECT_PK_B, CORRECT_HS,
    POLE_GAIN, TILT_LOW, TILT_HIGH, COUNT
};

/* The fitted warp-corrector law (bench record: /tmp fits of
 * 2026-11-29, re-derived by the host battery from these numbers). */
static const double kLpMult = 1.00040;
static const double kLpQ = 2.47868;
static const double kPkAF = 9241.97157, kPkAQ = 0.82513, kPkAGain = 0.35713;
static const double kPkBF = 13907.87939, kPkBQ = 0.74406, kPkBGain = 4.71230;
static const double kHsF = 16829.97058, kHsGain = 13.50762;
static const double kPoleGainQ = 1.2;
static const double kTiltLowF = 250.0, kTiltHighF = 4000.0;

inline Coeffs rbjLowpass(double fc, double q, double sr) {
    double w0 = 2 * M_PI * fc / sr;
    double alpha = std::sin(w0) / (2 * q);
    double cw = std::cos(w0);
    double a0 = 1 + alpha;
    return {(1 - cw) / 2 / a0, (1 - cw) / a0, (1 - cw) / 2 / a0,
            -2 * cw / a0, (1 - alpha) / a0};
}

inline Coeffs rbjPeaking(double fc, double q, double gainDb, double sr) {
    if (gainDb == 0.0) { return {1, 0, 0, 0, 0}; }  // exact identity
    double w0 = 2 * M_PI * fc / sr;
    double alpha = std::sin(w0) / (2 * q);
    double cw = std::cos(w0);
    double A = std::pow(10.0, gainDb / 40.0);
    double a0 = 1 + alpha / A;
    return {(1 + alpha * A) / a0, -2 * cw / a0, (1 - alpha * A) / a0,
            -2 * cw / a0, (1 - alpha / A) / a0};
}

inline Coeffs rbjShelf(bool high, double fc, double gainDb, double sr) {
    if (gainDb == 0.0) { return {1, 0, 0, 0, 0}; }  // exact identity
    double w0 = 2 * M_PI * fc / sr;
    double alpha = std::sin(w0) / (2 * 0.9);
    double cw = std::cos(w0);
    double A = std::pow(10.0, gainDb / 40.0);
    double sq = 2 * std::sqrt(A) * alpha;
    double b0, b1, b2, a0, a1, a2;
    if (high) {
        b0 = A * ((A + 1) + (A - 1) * cw + sq);
        b1 = -2 * A * ((A - 1) + (A + 1) * cw);
        b2 = A * ((A + 1) + (A - 1) * cw - sq);
        a0 = (A + 1) - (A - 1) * cw + sq;
        a1 = 2 * ((A - 1) - (A + 1) * cw);
        a2 = (A + 1) - (A - 1) * cw - sq;
    } else {
        b0 = A * ((A + 1) - (A - 1) * cw + sq);
        b1 = 2 * A * ((A - 1) - (A + 1) * cw);
        b2 = A * ((A + 1) - (A - 1) * cw - sq);
        a0 = (A + 1) + (A - 1) * cw + sq;
        a1 = -2 * ((A - 1) + (A + 1) * cw);
        a2 = (A + 1) + (A - 1) * cw - sq;
    }
    return {b0 / a0, b1 / a0, b2 / a0, a1 / a0, a2 / a0};
}

/* Design the whole cascade for one (rate, pole, gain, tilt). */
inline void design(Coeffs out[COUNT], double sr, double poleHz,
                   double gainDb, double tiltDb) {
    double k = sr / 48000.0;
    out[BUS_LP] = rbjLowpass(kLpMult * poleHz, kLpQ, sr);
    out[CORRECT_PK_A] = rbjPeaking(kPkAF * k, kPkAQ, kPkAGain, sr);
    out[CORRECT_PK_B] = rbjPeaking(kPkBF * k, kPkBQ, kPkBGain, sr);
    out[CORRECT_HS] = rbjShelf(true, kHsF * k, kHsGain, sr);
    out[POLE_GAIN] = rbjPeaking(poleHz, kPoleGainQ, gainDb, sr);
    out[TILT_LOW] = rbjShelf(false, kTiltLowF, tiltDb / 2, sr);
    out[TILT_HIGH] = rbjShelf(true, kTiltHighF, -tiltDb / 2, sr);
}

/* |H(e^jw)| of one section — the pipeline's yardstick formula. */
inline double responseMag(const Coeffs& c, double f, double sr) {
    double w = 2 * M_PI * f / sr;
    double c1 = std::cos(w), s1 = std::sin(w);
    double c2 = std::cos(2 * w), s2 = std::sin(2 * w);
    double nr = c.b0 + c.b1 * c1 + c.b2 * c2;
    double ni = -(c.b1 * s1 + c.b2 * s2);
    double dr = 1 + c.a1 * c1 + c.a2 * c2;
    double di = -(c.a1 * s1 + c.a2 * s2);
    return std::sqrt((nr * nr + ni * ni) / (dr * dr + di * di));
}

/* The bus's analog |H(jw)| — the reference the match swears to. */
inline double busMag(double f, double poleHz) {
    double w0 = 2 * M_PI * (poleHz < 20.0 ? 20.0 : poleHz);
    double w = 2 * M_PI * f;
    double re = w0 * w0 - w * w;
    double im = (w0 / 2.5) * w;
    return (w0 * w0) / std::sqrt(re * re + im * im);
}

}  // namespace eqseat
/*
 * =====================================================================
 * 93 — Live, Love, and let Love, Live.
 * =====================================================================
 */

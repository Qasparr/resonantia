/*
 * =====================================================================
 * 93
 * RESONANTIA PLAYER — player_jni.cpp — the JNI bridge to chain.hpp.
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
 * MECHANISM: one Chain stands in this library for the player's
 * life. Each entry below is a thin, honest door: arrays cross by
 * direct copy (GetFloatArrayRegion), counters cross as a formatted
 * string the readout prints verbatim. No policy lives here — the
 * law is in chain.hpp; this file only carries samples and figures
 * across the seam, by the pattern the eqapp's bridges established.
 * =====================================================================
 */
#include <jni.h>

#include <cstdio>

#include "chain.hpp"

static resplayer::Chain g_chain;

extern "C" {

JNIEXPORT void JNICALL
Java_com_qasparr_resonantia_player_NativeChain_init(
        JNIEnv* /*env*/, jclass /*cls*/, jint sampleRate) {
    g_chain.sampleRate = sampleRate;
    g_chain.reset();
}

JNIEXPORT void JNICALL
Java_com_qasparr_resonantia_player_NativeChain_reset(
        JNIEnv* /*env*/, jclass /*cls*/) {
    g_chain.reset();
}

JNIEXPORT void JNICALL
Java_com_qasparr_resonantia_player_NativeChain_push(
        JNIEnv* env, jclass /*cls*/, jfloatArray interleaved,
        jint frames, jint channels) {
    jfloat* buf = env->GetFloatArrayElements(interleaved, nullptr);
    if (buf == nullptr) { return; }
    g_chain.push(buf, (uint32_t)frames, (int)channels);
    env->ReleaseFloatArrayElements(interleaved, buf, JNI_ABORT);
}

JNIEXPORT jint JNICALL
Java_com_qasparr_resonantia_player_NativeChain_pull(
        JNIEnv* env, jclass /*cls*/, jfloatArray outInterleaved,
        jint frames) {
    jfloat* buf = env->GetFloatArrayElements(outInterleaved, nullptr);
    if (buf == nullptr) { return 0; }
    uint32_t real = g_chain.pull(buf, (uint32_t)frames);
    env->ReleaseFloatArrayElements(outInterleaved, buf, 0);
    return (jint)real;
}

JNIEXPORT jlong JNICALL
Java_com_qasparr_resonantia_player_NativeChain_pulledFrames(
        JNIEnv* /*env*/, jclass /*cls*/) {
    return (jlong)g_chain.pulled.load();
}

JNIEXPORT jlong JNICALL
Java_com_qasparr_resonantia_player_NativeChain_availableFrames(
        JNIEnv* /*env*/, jclass /*cls*/) {
    return (jlong)g_chain.available();
}

JNIEXPORT void JNICALL
Java_com_qasparr_resonantia_player_NativeChain_setGain(
        JNIEnv* /*env*/, jclass /*cls*/, jfloat gain) {
    g_chain.gain.store(gain);
}

JNIEXPORT void JNICALL
Java_com_qasparr_resonantia_player_NativeChain_setRate(
        JNIEnv* /*env*/, jclass /*cls*/, jfloat rate) {
    g_chain.rate.store(rate);
}

JNIEXPORT void JNICALL
Java_com_qasparr_resonantia_player_NativeChain_setEq(
        JNIEnv* /*env*/, jclass /*cls*/, jdouble poleHz, jdouble gainDb,
        jdouble tiltDb, jboolean enabled) {
    eqseat::Coeffs coeffs[eqseat::COUNT];
    eqseat::design(coeffs, g_chain.sampleRate, poleHz, gainDb, tiltDb);
    g_chain.setEq(coeffs, enabled == JNI_TRUE);
}

/* Stage D: the vocalizer's surface — key root (pitch class),
 * scale mask (pitch classes, bit per class relative to the
 * root), strength (0..1), retune (ms), and the on/off hand. */
JNIEXPORT void JNICALL
Java_com_qasparr_resonantia_player_NativeChain_setVocalizer(
        JNIEnv* /*env*/, jclass /*cls*/, jint rootPitchClass,
        jint scaleMask, jdouble strength, jdouble retuneMs,
        jboolean enabled) {
    vocseat::Params p;
    p.enabled = enabled == JNI_TRUE;
    p.rootMidi = (int)rootPitchClass;
    p.scaleMask = (uint16_t)scaleMask;
    p.strength = (double)strength;
    p.retuneMs = (double)retuneMs;
    g_chain.setVocalizer(p);
}

/* Stage D: the vocalizer's latest weighing — {detectedHz,
 * targetHz, appliedCents, clarity, voiced} as floats, for the
 * readout (the Vestigator habit: measured, printed). */
JNIEXPORT jfloatArray JNICALL
Java_com_qasparr_resonantia_player_NativeChain_vocalizerState(
        JNIEnv* env, jclass /*cls*/) {
    vocseat::Readout r = g_chain.voxReadout();
    jfloat out[5];
    out[0] = r.detectedHz;
    out[1] = r.targetHz;
    out[2] = r.appliedCents;
    out[3] = r.clarity;
    out[4] = (jfloat)r.voiced;
    jfloatArray arr = env->NewFloatArray(5);
    if (arr == nullptr) { return nullptr; }
    env->SetFloatArrayRegion(arr, 0, 5, out);
    return arr;
}

/* Stage C: the analysis tap's latest weighing — {lowDb, midDb,
 * highDb, frame} as floats (the frame count rides as a float; it
 * is exact to 2^24 weighings, ~8 days of continuous play, and the
 * reader only compares it for freshness). */
JNIEXPORT jfloatArray JNICALL
Java_com_qasparr_resonantia_player_NativeChain_bands(
        JNIEnv* env, jclass /*cls*/) {
    viztap::Bands b = g_chain.bands();
    jfloat out[4];
    out[0] = b.db[viztap::LOW];
    out[1] = b.db[viztap::MID];
    out[2] = b.db[viztap::HIGH];
    out[3] = (jfloat)b.frame;
    jfloatArray arr = env->NewFloatArray(4);
    if (arr == nullptr) { return nullptr; }
    env->SetFloatArrayRegion(arr, 0, 4, out);
    return arr;
}

JNIEXPORT jstring JNICALL
Java_com_qasparr_resonantia_player_NativeChain_stats(
        JNIEnv* env, jclass /*cls*/) {
    char text[256];
    std::snprintf(text, sizeof(text),
                  "pushed=%llu pulled=%llu underruns=%llu dropped=%llu "
                  "peak=%.4f",
                  (unsigned long long)g_chain.pushed.load(),
                  (unsigned long long)g_chain.pulled.load(),
                  (unsigned long long)g_chain.underruns.load(),
                  (unsigned long long)g_chain.dropped.load(),
                  (double)g_chain.takePeak());
    return env->NewStringUTF(text);
}

}  // extern "C"
/*
 * =====================================================================
 * 93 — Live, Love, and let Love, Live.
 * =====================================================================
 */

/*
 * =====================================================================
 * 93
 * RESONANTIA PLAYER — NativeChain.java — the JNI door to chain.hpp.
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
 * MECHANISM: the Java half of the chain's door. The decode thread
 * pushes interleaved float frames; the output thread pulls blocks
 * the AudioTrack's size; the native side (chain.hpp) holds the
 * ring, the DSP seats, and the counters. Every figure the readout
 * prints about the chain comes through stats() — measured on the
 * native side, never estimated in Java.
 * =====================================================================
 */
package com.qasparr.resonantia.player;

public final class NativeChain {
    static {
        System.loadLibrary("resplayer");
    }

    private NativeChain() {}

    public static native void init(int sampleRate);
    public static native void reset();
    public static native void push(float[] interleaved, int frames, int channels);
    /** Pull one block; returns frames that carried real audio. */
    public static native int pull(float[] outInterleaved, int frames);
    public static native void setGain(float gain);
    /** Transport rate (Stage A2): 1.0 is the bit-exact road; any
     *  other rate resamples the pull — speed and pitch together. */
    public static native void setRate(float rate);
    /** The EQ seat (Stage B): design the sworn cascade for the
     *  chain's current sample rate and seat it. Coefficients are
     *  computed natively from the fitted law in eq.hpp. */
    public static native void setEq(double poleHz, double gainDb,
                                    double tiltDb, boolean enabled);
    /** Frames the output has consumed since init/reset — the
     *  position clock's native seat. */
    public static native long pulledFrames();
    /** Frames waiting in the ring (pushed − pulled) — the decode
     *  thread's throttle reads it so the ring never overruns. */
    public static native long availableFrames();
    /** The vocalizer seat (Stage D): key root pitch class
     *  (0 = C), scale mask (one bit per pitch class relative to
     *  the root), strength 0..1, retune glide in ms, and the
     *  on/off hand. Disabled is the dry road — bit-exact. */
    public static native void setVocalizer(int rootPitchClass,
            int scaleMask, double strength, double retuneMs,
            boolean enabled);
    /** The vocalizer's latest weighing (Stage D): {detectedHz,
     *  targetHz, appliedCents, clarity, voiced} — measured on
     *  the native side, printed by the readout. */
    public static native float[] vocalizerState();
    /** The analysis tap's latest weighing (Stage C): {lowDb,
     *  midDb, highDb, frame} — the three folds in dBFS from the
     *  player's own processed stream (viztap.hpp; no permission,
     *  no system Visualizer API), frame counting weighings so the
     *  reader can tell fresh from stale. */
    public static native float[] bands();
    /** "pushed=… pulled=… underruns=… dropped=… peak=…" — the chain's
     *  own counters, formatted on the native side. */
    public static native String stats();
}
/*
 * =====================================================================
 * 93 — Live, Love, and let Love, Live.
 * =====================================================================
 */

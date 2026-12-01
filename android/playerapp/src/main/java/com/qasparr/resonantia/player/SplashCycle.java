/*
 * =====================================================================
 * 93
 * RESONANTIA PLAYER — SplashCycle.java — the boot animation's
 * timing law (Phone Road, Stage C; the founder's addition).
 * A Scientific Illuminist component of the Phone Road build.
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
 * THE FOUNDER'S ADDITION (2026-12-01 10:43 EST, verbatim): "Also
 * the full cycle to be the splash screen that animates boot" —
 * the player's boot splash animates THE FULL CYCLE of the prime-
 * collapse figure: the prime field at the floor -> the collapse
 * inside the sphere -> the Venus rose at the heart, completing
 * the cycle and handing off to the player from the rose state.
 *
 * THE TIMING LAW, stated entire (this class is the whole of it):
 * the cycle runs DURATION_MS = 3600 ms of wall clock from the
 * splash's first frame:
 *     0 .. 500 ms      the field stands at the floor   (t = 0)
 *     500 .. 2900 ms   the collapse                    (t: 0 -> 1,
 *                      linear in the cycle parameter — the
 *                      figure's own smoothstep eases the motion,
 *                      the studio morph law, not a second easing)
 *     2900 .. 3600 ms  the rose stands at the heart    (t = 1)
 * At 3600 ms the splash hands off: the player opens with its
 * visualizer law BORN AT THE ROSE (VisualizerLaw's hand-off
 * seat), so the figure the splash completed is the figure the
 * player opens on — no cut, no restart of the cycle. A tap on
 * the splash skips to the hand-off at once (the rose state is
 * the destination either way; the tap only shortens the road).
 *
 * The class is PURE (java.lang only); the host battery swears
 * the cycle's endpoints and its ramp.
 * =====================================================================
 */
package com.qasparr.resonantia.player;

public final class SplashCycle {

    public static final long FLOOR_HOLD_MS = 500;
    public static final long COLLAPSE_MS = 2400;
    public static final long ROSE_HOLD_MS = 700;
    public static final long DURATION_MS =
            FLOOR_HOLD_MS + COLLAPSE_MS + ROSE_HOLD_MS;   // 3600

    private SplashCycle() {}

    /** The morph parameter at an elapsed time in the cycle:
     *  0 through the floor hold, linear across the collapse,
     *  1 through the rose hold and forever after. Pure. */
    public static double tAt(long elapsedMs) {
        if (elapsedMs <= FLOOR_HOLD_MS) { return 0.0; }
        if (elapsedMs >= FLOOR_HOLD_MS + COLLAPSE_MS) { return 1.0; }
        return (elapsedMs - FLOOR_HOLD_MS) / (double) COLLAPSE_MS;
    }

    /** True when the cycle has completed and the hand-off is due. */
    public static boolean isComplete(long elapsedMs) {
        return elapsedMs >= DURATION_MS;
    }
}
/*
 * =====================================================================
 * 93 — Live, Love, and let Love, Live.
 * =====================================================================
 */

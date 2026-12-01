/*
 * =====================================================================
 * 93
 * RESONANTIA PLAYER — VisualizerLaw.java — the mapping law: the
 * folds steer the figure (Phone Road, Stage C).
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
 * THE LAW, stated entire — this class is the whole of it:
 *
 *   Inputs, per analysis weighing (the tap's frame, ~23/s):
 *   the three folds in dBFS — LOW 30-240 Hz, MID 240-1920 Hz,
 *   HIGH 1920-15360 Hz — from the player's own processed stream.
 *
 *   1. NORMALISE each fold on the theme table's dB law (the
 *      scope §VI floor->ceiling law, read from the visualizer
 *      table, never hard-coded here):
 *          e_b = clamp((dB_b - floorDb) / (ceilingDb - floorDb))
 *      With the shipped table (floor -80, ceiling 0): silence
 *      and everything under -80 dBFS reads exactly 0.
 *
 *   2. THE PROGRAM ENERGY is the folds' mean — ONE shared
 *      reference (all three folds stand on the same dBFS axis,
 *      so the mean weighs them against each other honestly, as
 *      the Pyramidasphere folds are weighed under one reference
 *      in the studio):
 *          E = (e_LOW + e_MID + e_HIGH) / 3
 *
 *   3. THE TARGETS — each fold steers one seat of the figure:
 *          collapse target  s* = E        (the program entire)
 *          bloom target     b* = e_HIGH   (the apex fold opens
 *                                          the rose at the heart)
 *          flow drive       f  = e_LOW    (the base fold moves
 *                                          the streams)
 *          stream light     l  = e_MID    (the formant body
 *                                          carries the streams'
 *                                          brightness)
 *
 *   4. SMOOTHING, the theme table's own constants (visualizer
 *      .smoothing.attack / .release, peakHoldFrames), defined
 *      here once: a rising state moves attack of the remaining
 *      distance per weighing (the shipped attack 1.0 = the
 *      state seats on its target in one weighing — the figure
 *      answers the music at once); a falling state keeps
 *      release of its distance per weighing (0.82 — an
 *      exponential fall, time constant ~5 weighings). Before
 *      a state may fall at all, its PEAK is held for
 *      peakHoldFrames weighings (the shipped 18, ~0.78 s):
 *      the rose does not flicker shut between notes.
 *      The flow phase is not smoothed — it INTEGRATES:
 *          phase += (0.25 + 3.0 * f) * (pi / 32)  per display
 *      frame (~30/s: a 0.74 rad/s crawl at the floor, ~9.6
 *      rad/s under a full base fold), so the streams crawl at
 *      silence's remnant and run under a sounding bass. (At
 *      the floor f = 0 the phase still creeps at the base
 *      rate — the field at the floor is a standing field, its
 *      streams' crawl the register's own motion, the Grok
 *      plate's streams never quite still. The FIGURE's seat
 *      at silence is exact — s = 0 — whatever the phase does
 *      along the paths: the view's trail drift is proportional
 *      to path distance, which is 0 at the floor.)
 *
 *   THE ENDPOINTS, sworn by the host battery:
 *   - SILENCE (every fold at the floor): every target is 0;
 *     the states fall to 0 and STAY (the peak-hold drains in
 *     18 weighings, the fall is exponential to the printed
 *     epsilon) — the figure rests at the field at the floor,
 *     s = 0 exactly once the state is within epsilon and the
 *     law snaps it shut (the snap is part of the law: below
 *     1e-3 the state IS 0, so the endpoint is a seat, not an
 *     asymptote).
 *   - FULL-BAND DRIVE (every fold at the ceiling, 0 dBFS):
 *     every target is 1; with the table's attack the states
 *     seat at 1 in ONE weighing — the rose stands bloomed,
 *     s = 1, b = 1, exactly.
 *
 *   THE HAND-OFF: the law can be BORN AT THE ROSE (the splash
 *   screen's completion state — the founder's addition: the
 *   splash animates the full cycle and hands the player a law
 *   already standing at s = 1, b = 1). From there the same law
 *   governs: silence lets the rose settle back to the floor;
 *   music holds it open. No special case anywhere after birth.
 *
 * The class is PURE (java.lang only); the host battery drives
 * it with planted weighings and swears the endpoints.
 * =====================================================================
 */
package com.qasparr.resonantia.player;

public final class VisualizerLaw {

    /** Below this distance a falling state snaps to its target —
     *  the endpoint is a seat, not an asymptote (see header). */
    public static final double SNAP = 1e-3;

    private final double floorDb;
    private final double ceilingDb;
    private final double attack;
    private final double release;
    private final int peakHoldFrames;

    // The states.
    private double collapse;      // s — the morph's seat
    private double bloom;         // b — the rose's opening
    private double light;         // l — the streams' brightness
    private double flowDrive;     // f — the base fold, smoothed
    private double phase;         // the streams' flow phase

    // Peak-hold bookkeeping, one seat per smoothed state.
    private final PeakHold collapseHold = new PeakHold();
    private final PeakHold bloomHold = new PeakHold();
    private final PeakHold lightHold = new PeakHold();
    private final PeakHold flowHold = new PeakHold();

    private static final class PeakHold {
        double peak = 0.0;
        int held = 0;
    }

    /** The law under the theme table's constants. bornAtRose
     *  seats the states at the rose (the splash hand-off). */
    public VisualizerLaw(double floorDb, double ceilingDb,
                         double attack, double release,
                         int peakHoldFrames, boolean bornAtRose) {
        this.floorDb = floorDb;
        this.ceilingDb = ceilingDb;
        this.attack = attack;
        this.release = release;
        this.peakHoldFrames = peakHoldFrames;
        double born = bornAtRose ? 1.0 : 0.0;
        this.collapse = born;
        this.bloom = born;
        this.light = born;
        this.flowDrive = 0.0;   // the phase is born still either way
        this.phase = 0.0;
        collapseHold.peak = born;
        bloomHold.peak = born;
        lightHold.peak = born;
    }

    /** The shipped MAGVS table's constants, for callers without
     *  a table in hand (the splash; the host battery). */
    public static VisualizerLaw magvsDefault(boolean bornAtRose) {
        return new VisualizerLaw(-80.0, 0.0, 1.0, 0.82, 18, bornAtRose);
    }

    /** One fold normalised on the dB law. Pure. */
    public double normalise(double db) {
        double e = (db - floorDb) / (ceilingDb - floorDb);
        if (e < 0.0) { return 0.0; }
        if (e > 1.0) { return 1.0; }
        return e;
    }

    /** The program energy: the folds' mean under one reference. */
    public double programEnergy(double lowDb, double midDb, double highDb) {
        return (normalise(lowDb) + normalise(midDb) + normalise(highDb))
                / 3.0;
    }

    /** Advance one smoothed state toward its target under the
     *  attack / peak-hold / release law: a rise moves attack of
     *  the remaining distance at once and re-seats the peak; a
     *  fall first HOLDS the peak for peakHoldFrames weighings,
     *  then falls by the release retention, snapping shut within
     *  SNAP of the target. */
    private double step(PeakHold hold, double state, double target) {
        if (target >= state) {
            state += attack * (target - state);
            hold.peak = state;
            hold.held = 0;
        } else if (hold.held < peakHoldFrames) {
            hold.held++;
            hold.peak = state;
        } else {
            state = target + (state - target) * release;
            if (state - target < SNAP) { state = target; }
            hold.peak = state;
        }
        if (state < 0.0) { state = 0.0; }
        if (state > 1.0) { state = 1.0; }
        return state;
    }

    /** One analysis weighing arrives: the folds in dBFS. */
    public void onBands(double lowDb, double midDb, double highDb) {
        double eLow = normalise(lowDb);
        double eMid = normalise(midDb);
        double eHigh = normalise(highDb);
        double energy = (eLow + eMid + eHigh) / 3.0;
        collapse = step(collapseHold, collapse, energy);
        bloom = step(bloomHold, bloom, eHigh);
        light = step(lightHold, light, eMid);
        flowDrive = step(flowHold, flowDrive, eLow);
    }

    /** One display frame: the flow phase integrates under the
     *  base fold's drive. Display frames run faster than
     *  weighings; the phase is the only per-frame motion. */
    public void onDisplayFrame() {
        phase += (0.25 + 3.0 * flowDrive) * (Math.PI / 8.0) / 4.0;
    }

    public double collapse() { return collapse; }
    public double bloom() { return bloom; }
    public double light() { return light; }
    public double flowDrive() { return flowDrive; }
    public double phase() { return phase; }
}
/*
 * =====================================================================
 * 93 — Live, Love, and let Love, Live.
 * =====================================================================
 */

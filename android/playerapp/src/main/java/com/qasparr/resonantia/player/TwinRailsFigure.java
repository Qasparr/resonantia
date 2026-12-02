/*
 * =====================================================================
 * 93
 * RESONANTIA PLAYER — TwinRailsFigure.java — the Twin Rails
 * figure, seated on the phone (Phone Road, Stage D).
 * A Scientific Illuminist component of the Phone Road build.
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
 * MECHANISM: this class is the studio figure's own mathematics,
 * carried to the phone WITHOUT FORKING IT — a line-for-line port
 * of the pure geometry core of resonance/studio/twinrails.py
 * (the scene sealed 2026-12-01, resonantia 0ced651; its seal
 * named this seat: "player integration = Stage D, his word").
 * The filed fractions (outer 10/6, inner 7/4, key 13/8) closing
 * over their LCM grand cycle of 24 to the forced turns 40 / 42 /
 * 39; the numerators as the gem counts (10 outer, 7 inner); the
 * rails' radii from the sphere's by the sworn ratios (equatorial
 * 1.08, inner 1.16, outer = inner x 404/356, the Chrono render's
 * own); the tilts (outer +52° about the vertical; inner -52°
 * and a further 24° about the horizontal); the key's slide law
 * carried in radius (rho = mid + amp cos(2 pi 3 t) — at the
 * outer rail exactly at t = 0, at the inner exactly at t = 1/6,
 * three arrivals per cycle, 39 circuits); the view elevation
 * 24° — every constant and every formula is the studio's, and
 * the host battery (host/RailsHostTest.java) holds this port
 * against the studio's sworn numbers, as VizLawHostTest holds
 * the Stage C port.
 *
 * The class is PURE (java.lang only) so the battery runs it on
 * any JVM; the Android drawing lives in SphereVisualizerView.
 * The sphere's seat is PrimeRoseFigure's — the family's seat,
 * shared with the studio's primecollapse sphere_seat, not
 * forked a second time.
 *
 * THE ONE PARTING, printed: the studio scene seats its 31-node
 * frame INSIDE the sphere (twinrails R3); the phone's standing
 * static layer (Stage C) seats its frame around the sphere and
 * is not re-struck by this stage. The rails, gems, and key —
 * the figure this stage was assigned — are exact; the frame
 * register is the app's own, and the build instrument says so.
 * =====================================================================
 */
package com.qasparr.resonantia.player;

public final class TwinRailsFigure {

    // ---- the studio's sworn constants (twinrails.py) ----
    public static final int FILED_OUTER_NUM = 10, FILED_OUTER_DEN = 6;
    public static final int FILED_INNER_NUM = 7, FILED_INNER_DEN = 4;
    public static final int FILED_KEY_NUM = 13, FILED_KEY_DEN = 8;
    public static final int GRAND_CYCLE_UNITS = 24;      // LCM(3,4,8)
    public static final int TURNS_OUTER = 40;            // (10/6) x 24
    public static final int TURNS_INNER = 42;            // (7/4) x 24
    public static final int TURNS_KEY = 39;              // (13/8) x 24
    public static final int GEMS_OUTER = 10;
    public static final int GEMS_INNER = 7;
    public static final int SLIDES_PER_CYCLE = 3;
    public static final int KEY_CIRCUITS_PER_SLIDE = 13; // 39 / 3

    public static final double R_EQ_RATIO = 1.08;
    public static final double R_IN_RATIO = 1.16;
    public static final double RAIL_RATIO = 404.0 / 356.0;  // Chrono's

    public static final double TILT_OUTER_Y_DEG = 52.0;
    public static final double TILT_OUTER_X_DEG = 0.0;
    public static final double TILT_INNER_Y_DEG = -52.0;
    public static final double TILT_INNER_X_DEG = 24.0;

    public static final double VIEW_ELEV_DEG = 24.0;

    /** The grand cycle's duration on the render's clock, seconds
     *  (the sealed render: 24 s of cycle inside its 28 s). The
     *  live figure keeps the render's clock. */
    public static final double CYCLE_SECONDS = 24.0;

    private TwinRailsFigure() {}

    // ---- rotations (twinrails._rot_x / _rot_y) ----

    public static double[] rotX(double[] p, double deg) {
        double a = Math.toRadians(deg);
        return new double[]{p[0],
                p[1] * Math.cos(a) - p[2] * Math.sin(a),
                p[1] * Math.sin(a) + p[2] * Math.cos(a)};
    }

    public static double[] rotY(double[] p, double deg) {
        double a = Math.toRadians(deg);
        return new double[]{p[0] * Math.cos(a) + p[2] * Math.sin(a),
                p[1],
                -p[0] * Math.sin(a) + p[2] * Math.cos(a)};
    }

    private static double[] carry(double[] p, double tiltY, double tiltX) {
        return rotX(rotY(p, tiltY), tiltX);
    }

    /** A ring plane's basis {u, v, normal} (twinrails.ring_basis):
     *  the equatorial plane tipped first about the vertical by
     *  tiltY, then about the horizontal by tiltX. */
    public static double[][] ringBasis(double tiltY, double tiltX) {
        return new double[][]{
                carry(new double[]{1, 0, 0}, tiltY, tiltX),
                carry(new double[]{0, 0, 1}, tiltY, tiltX),
                carry(new double[]{0, 1, 0}, tiltY, tiltX)};
    }

    /** A point at angle a on a tilted ring, 3D (twinrails
     *  .ring_point): radius x (cos a u + sin a v). */
    public static double[] ringPoint(double radius, double tiltY,
                                     double tiltX, double a) {
        double[][] b = ringBasis(tiltY, tiltX);
        double ca = Math.cos(a), sa = Math.sin(a);
        return new double[]{
                radius * (ca * b[0][0] + sa * b[1][0]),
                radius * (ca * b[0][1] + sa * b[1][1]),
                radius * (ca * b[0][2] + sa * b[1][2])};
    }

    /** Project a 3D point: the view rotation (VIEW_ELEV about
     *  the horizontal), then orthographic (twinrails.project).
     *  Returns {sx, sy, depth}; depth < 0 is the far side. */
    public static double[] project(double[] p, double cx, double cy) {
        double[] q = rotX(p, VIEW_ELEV_DEG);
        return new double[]{cx + q[0], cy - q[1], q[2]};
    }

    /** The three rails' radii {rEq, rIn, rOut} for a canvas
     *  (twinrails.rail_radii), from the shared sphere seat. */
    public static double[] railRadii(double w, double h) {
        double[] seat = PrimeRoseFigure.sphereSeat(w, h);
        double rIn = seat[2] * R_IN_RATIO;
        return new double[]{seat[2] * R_EQ_RATIO, rIn, rIn * RAIL_RATIO};
    }

    /** Sampled 3D points around one rail ("outer" | "inner" |
     *  "equatorial") — twinrails.ring_samples. */
    public static double[][] ringSamples(String which, double w,
                                         double h, int n) {
        double[] radii = railRadii(w, h);
        double radius, ty, tx;
        if ("outer".equals(which)) {
            radius = radii[2]; ty = TILT_OUTER_Y_DEG; tx = TILT_OUTER_X_DEG;
        } else if ("inner".equals(which)) {
            radius = radii[1]; ty = TILT_INNER_Y_DEG; tx = TILT_INNER_X_DEG;
        } else {
            radius = radii[0]; ty = 0.0; tx = 0.0;
        }
        double[][] out = new double[n][];
        for (int k = 0; k < n; k++) {
            out[k] = ringPoint(radius, ty, tx, 2.0 * Math.PI * k / n);
        }
        return out;
    }

    /** The gems of one rail at cycle phase t, 3D (twinrails
     *  .gem_positions): gem k at angle 2 pi (turns t + k/gems)
     *  on its ring. At t = 1 every gem stands where it stood at
     *  t = 0 — the turns are integers, the cycle closed. */
    public static double[][] gemPositions(double t, double w, double h,
                                          boolean outer) {
        double[] radii = railRadii(w, h);
        double radius = outer ? radii[2] : radii[1];
        int turns = outer ? TURNS_OUTER : TURNS_INNER;
        int gems = outer ? GEMS_OUTER : GEMS_INNER;
        double ty = outer ? TILT_OUTER_Y_DEG : TILT_INNER_Y_DEG;
        double tx = outer ? TILT_OUTER_X_DEG : TILT_INNER_X_DEG;
        double[][] out = new double[gems][];
        for (int k = 0; k < gems; k++) {
            out[k] = ringPoint(radius, ty, tx,
                    2.0 * Math.PI * (turns * t + (double) k / gems));
        }
        return out;
    }

    /** The key's radius at cycle phase t (twinrails.key_radius):
     *  rho = mid + amp cos(2 pi x SLIDES x t) — at the outer rail
     *  exactly at t = 0, at the inner exactly at t = 1/6, three
     *  arrivals at the inner rail per grand cycle. */
    public static double keyRadius(double t, double rIn, double rOut) {
        double mid = (rIn + rOut) / 2.0;
        double amp = (rOut - rIn) / 2.0;
        return mid + amp * Math.cos(2.0 * Math.PI * SLIDES_PER_CYCLE * t);
    }

    /** The key's 3D position at cycle phase t (twinrails
     *  .key_point): the equatorial plane, TURNS_KEY circuits per
     *  cycle, at the slide law's radius. */
    public static double[] keyPoint(double t, double w, double h) {
        double[] radii = railRadii(w, h);
        double rho = keyRadius(t, radii[1], radii[2]);
        double b = 2.0 * Math.PI * TURNS_KEY * t;
        return new double[]{rho * Math.cos(b), 0.0, rho * Math.sin(b)};
    }
}
/*
 * =====================================================================
 * 93 — Live, Love, and let Love, Live.
 * =====================================================================
 */

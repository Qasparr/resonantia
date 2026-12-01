/*
 * =====================================================================
 * 93
 * RESONANTIA PLAYER — PrimeRoseFigure.java — the prime-collapse
 * figure, seated on the phone (Phone Road, Stage C).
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
 * MECHANISM: this class is the studio figure's own mathematics,
 * carried to the phone WITHOUT FORKING IT — a line-for-line port
 * of the pure core of resonance/studio/primecollapse.py (the
 * scene the founder ordered 2026-12-01 10:11 EST and clarified
 * the same hour: "inside this sphere"). The sieve, the reel's
 * registers, the Venus rose from the relative-orbit elements,
 * the pairing by index, the morph law, the layout — every
 * constant and every formula is the studio's, and the host
 * battery (host/VizLawHostTest.java) holds this port against
 * the studio's sworn numbers: 303 primes to 2,000; phi(44) = 20
 * and phi(710) = 280 by both roads; the turn residuals; five
 * petals counted from the construction; the morph's endpoints
 * exact; the frame at exactly 31 nodes.
 *
 * The class is PURE (java.lang only) so the battery runs it on
 * any JVM; the Android drawing lives in SphereVisualizerView.
 *
 * THE FIGURE, in the studio's own words: the prime field stands
 * at the floor INSIDE the lattice sphere — each prime p at
 * angle p radians, radius p, the reel's plot — and collapses
 * by the morph law to the Venus rose at the sphere's heart:
 * the geocentric trace of Venus under the circular coplanar
 * model (224.701 d / 0.723332 AU against 365.256 d / 1 AU),
 * five synodic cycles, five petals counted from the distance
 * minima, never asserted from the picture.
 *
 * THE MORPH LAW (the studio's, stated exactly): the field's N
 * points and the rose's N samples are paired by index. With
 * s = smoothstep(t) = t^2 (3 - 2t): the angle walks the
 * shortest turn by s; the screen radius, the centre height,
 * and the squash lerp by s. At t = 0 the figure IS the field
 * at the floor; at t = 1 it IS the rose at the heart. No
 * crossfade anywhere: every state is the law evaluated.
 * =====================================================================
 */
package com.qasparr.resonantia.player;

public final class PrimeRoseFigure {

    // ---- the studio's sworn constants (primecollapse.py) ----
    public static final int PRIME_BOUND = 2000;
    public static final int ARM_CLOSE = 44;    // phi(44) = 20
    public static final int ARM_FAR = 710;     // phi(710) = 280

    public static final double VENUS_PERIOD_D = 224.701;
    public static final double EARTH_PERIOD_D = 365.256;
    public static final double VENUS_AXIS_AU = 0.723332;
    public static final double EARTH_AXIS_AU = 1.0;
    public static final int ROSE_CYCLES = 5;

    public static final double SPHERE_CY_FRAC = 0.56;
    public static final double SPHERE_R_FRAC = 0.265;
    public static final double FLOOR_DROP_FRAC = 0.58;
    public static final double FIELD_R_FRAC = 0.734;
    public static final double FLOOR_SQUASH = 0.36;
    public static final double ROSE_R_FRAC = 0.52;

    private PrimeRoseFigure() {}

    // ---------------- the primes ----------------

    /** All primes <= n, ascending, by the sieve. Pure. */
    public static int[] primesUpto(int n) {
        if (n < 2) { return new int[0]; }
        boolean[] sieve = new boolean[n + 1];
        java.util.Arrays.fill(sieve, true);
        sieve[0] = false;
        sieve[1] = false;
        for (int p = 2; (long) p * p <= n; p++) {
            if (sieve[p]) {
                for (int m = p * p; m <= n; m += p) { sieve[m] = false; }
            }
        }
        int count = 0;
        for (int i = 2; i <= n; i++) { if (sieve[i]) { count++; } }
        int[] out = new int[count];
        int at = 0;
        for (int i = 2; i <= n; i++) { if (sieve[i]) { out[at++] = i; } }
        return out;
    }

    /** Euler's totient by factorisation. Pure. */
    public static int totient(int n) {
        int result = n;
        int m = n;
        for (int p = 2; (long) p * p <= m; p++) {
            if (m % p == 0) {
                while (m % p == 0) { m /= p; }
                result -= result / p;
            }
        }
        if (m > 1) { result -= result / m; }
        return result;
    }

    /** The literal eligible-arm count: residues coprime to m. */
    public static int eligibleArms(int m) {
        int count = 0;
        for (int a = 1; a <= m; a++) {
            if (gcd(a, m) == 1) { count++; }
        }
        return count;
    }

    private static int gcd(int a, int b) {
        while (b != 0) { int t = a % b; a = b; b = t; }
        return a;
    }

    /** The field at the floor: rows of (theta, rho) — theta the
     *  prime itself in radians, whole; rho normalised by the
     *  bound. The reel's plot, exactly. */
    public static double[][] primeField(int bound) {
        int[] primes = primesUpto(bound);
        double[][] rows = new double[primes.length][2];
        for (int i = 0; i < primes.length; i++) {
            rows[i][0] = primes[i];
            rows[i][1] = (double) primes[i] / bound;
        }
        return rows;
    }

    // ---------------- the Venus rose ----------------

    /** The synodic period in days, from the seated elements. */
    public static double synodicPeriod() {
        return 1.0 / (1.0 / VENUS_PERIOD_D - 1.0 / EARTH_PERIOD_D);
    }

    /** Venus's geocentric position (x, y) in AU at t = days. */
    public static double[] geocentricVenus(double days) {
        double thV = 2.0 * Math.PI * days / VENUS_PERIOD_D;
        double thE = 2.0 * Math.PI * days / EARTH_PERIOD_D;
        return new double[]{
                VENUS_AXIS_AU * Math.cos(thV) - EARTH_AXIS_AU * Math.cos(thE),
                VENUS_AXIS_AU * Math.sin(thV) - EARTH_AXIS_AU * Math.sin(thE)};
    }

    /** The rose sampled: (theta, rho) rows over the cycles, the
     *  distance mapped from [1 - a_v, 1 + a_v] onto [0.18, 1.0]
     *  — the studio's mapping, printed there and kept here. */
    public static double[][] venusRose(int nSamples, int cycles) {
        double span = cycles * synodicPeriod();
        double dLo = EARTH_AXIS_AU - VENUS_AXIS_AU;
        double dHi = EARTH_AXIS_AU + VENUS_AXIS_AU;
        double[][] rows = new double[nSamples][2];
        for (int i = 0; i < nSamples; i++) {
            double[] xy = geocentricVenus(span * i / nSamples);
            double d = Math.hypot(xy[0], xy[1]);
            rows[i][0] = Math.atan2(xy[1], xy[0]);
            rows[i][1] = 0.18 + 0.82 * (d - dLo) / (dHi - dLo);
        }
        return rows;
    }

    /** The petal count, counted from the construction: the
     *  local minima of the geocentric distance over the cycles
     *  (the window opens on a conjunction, counted; its far
     *  edge is the next, not counted). Five cycles, five. */
    public static int rosePetals(int nSamples, int cycles) {
        double span = cycles * synodicPeriod();
        double[] dists = new double[nSamples];
        for (int i = 0; i < nSamples; i++) {
            double[] xy = geocentricVenus(span * i / nSamples);
            dists[i] = Math.hypot(xy[0], xy[1]);
        }
        int count = dists[0] <= dists[1] ? 1 : 0;
        for (int i = 1; i < nSamples - 1; i++) {
            if (dists[i] < dists[i - 1] && dists[i] <= dists[i + 1]) {
                count++;
            }
        }
        return count;
    }

    /** Successive conjunctions' longitude step, signed degrees
     *  in (-180, 180]: -144.479 — the pentagram step. */
    public static double conjunctionStepDeg() {
        double step = (360.0 * synodicPeriod() / EARTH_PERIOD_D) % 360.0;
        return step > 180.0 ? step - 360.0 : step;
    }

    /** The sample indices nearest each inferior conjunction. */
    public static int[] conjunctionIndices(int nSamples, int cycles) {
        double span = cycles * synodicPeriod();
        int per = nSamples / cycles;
        int[] out = new int[cycles];
        for (int k = 0; k < cycles; k++) {
            int lo = k * per;
            int hi = Math.min((k + 1) * per, nSamples);
            int best = lo;
            double bestD = Double.MAX_VALUE;
            for (int i = lo; i < hi; i++) {
                double[] xy = geocentricVenus(span * i / nSamples);
                double d = Math.hypot(xy[0], xy[1]);
                if (d < bestD) { bestD = d; best = i; }
            }
            out[k] = best;
        }
        return out;
    }

    // ---------------- the pairing and the morph law ----------------

    /** Field and rose paired by index: {field, rose}, each rows
     *  of (theta, rho), the same N. */
    public static double[][][] pairedFigures(int bound) {
        double[][] field = primeField(bound);
        double[][] rose = venusRose(field.length, ROSE_CYCLES);
        return new double[][][]{field, rose};
    }

    /** The morph's easing: t^2 (3 - 2t), clamped to [0, 1]. */
    public static double smoothstep(double t) {
        t = Math.min(1.0, Math.max(0.0, t));
        return t * t * (3.0 - 2.0 * t);
    }

    /** The shortest signed form of an angle, in (-pi, pi]. */
    public static double wrap(double angle) {
        double w = (angle + Math.PI) % (2.0 * Math.PI);
        if (w < 0) { w += 2.0 * Math.PI; }
        return w - Math.PI;
    }

    /** One pair carried by the morph law, in polar form: at
     *  t = 0 the field row, at t = 1 the rose row (theta by its
     *  shortest form), exactly. Returns {theta, rho}. */
    public static double[] morphPolar(double[] fieldRow,
                                      double[] roseRow, double t) {
        double s = smoothstep(t);
        double theta = fieldRow[0] + s * wrap(roseRow[0] - fieldRow[0]);
        double rho = (1.0 - s) * fieldRow[1] + s * roseRow[1];
        return new double[]{theta, rho};
    }

    // ---------------- the layout ----------------

    /** The lattice sphere's seat: {cx, cy, r}. */
    public static double[] sphereSeat(double w, double h) {
        return new double[]{w / 2.0, h * SPHERE_CY_FRAC, h * SPHERE_R_FRAC};
    }

    /** The field's floor centre inside the sphere: {cx, cy}. */
    public static double[] floorCentre(double w, double h) {
        double[] s = sphereSeat(w, h);
        return new double[]{s[0], s[1] + FLOOR_DROP_FRAC * s[2]};
    }

    /** Polar (theta, rPx) to a screen point {x, y}: y subtracted
     *  (the screen's y grows downward) and squashed — the plot
     *  keeps the reel's mathematical orientation. */
    public static double[] screenMap(double theta, double rPx,
                                     double cy, double squash, double cx) {
        return new double[]{cx + rPx * Math.cos(theta),
                cy - squash * rPx * Math.sin(theta)};
    }

    /** Every paired point's screen seat at morph time t — the
     *  law entire, evaluated. At t = 0 this IS fieldScreen; at
     *  t = 1, roseScreen (the battery holds both equalities). */
    public static double[][] morphScreen(double t, double w, double h,
                                         double[][] field, double[][] rose) {
        double s = smoothstep(t);
        double[] seat = sphereSeat(w, h);
        double cx = seat[0], heartCy = seat[1], r = seat[2];
        double floorCy = floorCentre(w, h)[1];
        double cy = (1.0 - s) * floorCy + s * heartCy;
        double squash = (1.0 - s) * FLOOR_SQUASH + s * 1.0;
        double rF = FIELD_R_FRAC * r;
        double rR = ROSE_R_FRAC * r;
        double[][] pts = new double[field.length][2];
        for (int i = 0; i < field.length; i++) {
            double[] mp = morphPolar(field[i], rose[i], t);
            double rPx = (1.0 - s) * field[i][1] * rF + s * rose[i][1] * rR;
            pts[i] = screenMap(mp[0], rPx, cy, squash, cx);
        }
        return pts;
    }

    /** The prime field at the floor (the morph at t = 0). */
    public static double[][] fieldScreen(double w, double h,
                                         double[][] field) {
        double[] seat = sphereSeat(w, h);
        double cx = seat[0];
        double floorCy = floorCentre(w, h)[1];
        double rF = FIELD_R_FRAC * seat[2];
        double[][] pts = new double[field.length][2];
        for (int i = 0; i < field.length; i++) {
            pts[i] = screenMap(field[i][0], field[i][1] * rF,
                    floorCy, FLOOR_SQUASH, cx);
        }
        return pts;
    }

    /** The Venus rose at the heart (the morph at t = 1). */
    public static double[][] roseScreen(double w, double h,
                                        double[][] rose) {
        double[] seat = sphereSeat(w, h);
        double cx = seat[0], heartCy = seat[1];
        double rR = ROSE_R_FRAC * seat[2];
        double[][] pts = new double[rose.length][2];
        for (int i = 0; i < rose.length; i++) {
            pts[i] = screenMap(rose[i][0], rose[i][1] * rR,
                    heartCy, 1.0, cx);
        }
        return pts;
    }

    // ---------------- the 31-node frame ----------------

    /** The pyramid frame's rows, crown first — the port of
     *  pyramidasphere.pyramid_rows: tiers of 1, 4, 9, 16 at one
     *  constant pitch, crowned by the thirty-first node. */
    public static double[][][] pyramidRows(double w, double h) {
        double cx = w / 2.0;
        double pitch = w * 0.040625;
        double[][] crown = new double[][]{{cx, h * 0.4583}};
        int[] counts = {1, 4, 9, 16};
        double[] yFracs = {0.5333, 0.6139, 0.6972, 0.7806};
        double[][][] rows = new double[5][][];
        rows[0] = crown;
        for (int tier = 0; tier < 4; tier++) {
            int count = counts[tier];
            double y = h * yFracs[tier];
            double x0 = cx - (count - 1) * pitch / 2.0;
            rows[tier + 1] = new double[count][2];
            for (int k = 0; k < count; k++) {
                rows[tier + 1][k] = new double[]{x0 + k * pitch, y};
            }
        }
        return rows;
    }

    /** The frame's node count, counted from the layout: 31. */
    public static int nodeCount(double w, double h) {
        int n = 0;
        for (double[][] row : pyramidRows(w, h)) { n += row.length; }
        return n;
    }

    /** The frame's members: which nodes a line joins — the port
     *  of pyramidasphere.node_edges. Within a row, consecutive
     *  nodes; between rows, each node to the nearest node(s) of
     *  the row above by horizontal distance, ties taking both.
     *  Rows of {x1, y1, x2, y2}. */
    public static double[][] nodeEdges(double w, double h) {
        double[][][] rows = pyramidRows(w, h);
        java.util.List<double[]> edges = new java.util.ArrayList<double[]>();
        for (double[][] row : rows) {
            for (int i = 0; i + 1 < row.length; i++) {
                edges.add(new double[]{row[i][0], row[i][1],
                        row[i + 1][0], row[i + 1][1]});
            }
        }
        for (int r = 0; r + 1 < rows.length; r++) {
            double[][] upper = rows[r];
            double[][] lower = rows[r + 1];
            for (double[] node : lower) {
                double best = Double.MAX_VALUE;
                for (double[] u : upper) {
                    best = Math.min(best, Math.abs(node[0] - u[0]));
                }
                for (double[] u : upper) {
                    if (Math.abs(node[0] - u[0]) == best) {
                        edges.add(new double[]{u[0], u[1],
                                node[0], node[1]});
                    }
                }
            }
        }
        return edges.toArray(new double[0][]);
    }

    /** The frame's nodes with their watch-ring numerals 1..31,
     *  base tier first so the crown carries 31 — the studio's
     *  node_numerals. Rows of {numeral, x, y}. */
    public static double[][] nodeNumerals(double w, double h) {
        double[][][] rows = pyramidRows(w, h);
        double[][] out = new double[31][3];
        int n = 0;
        for (int ri = rows.length - 1; ri >= 1; ri--) {
            for (double[] node : rows[ri]) {
                out[n] = new double[]{n + 1, node[0], node[1]};
                n++;
            }
        }
        out[n] = new double[]{31, rows[0][0][0], rows[0][0][1]};
        return out;
    }
}
/*
 * =====================================================================
 * 93 — Live, Love, and let Love, Live.
 * =====================================================================
 */

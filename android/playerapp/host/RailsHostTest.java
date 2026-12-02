/*
 * =====================================================================
 * 93
 * RESONANTIA PLAYER — RailsHostTest.java — the host proof of the
 * Stage D Twin Rails figure port. NOT part of the APK; run
 * before the strike.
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
 * THE BATTERY holds the phone's TwinRailsFigure against the
 * studio's sworn numbers (resonance/studio/twinrails.py, sealed
 * 2026-12-01; its own battery tests/test_studio_twinrails.py,
 * 19/19 at the seal), check for check where the studio battery
 * weighs the same ground: the filed fractions and their closures
 * (the LCM grand cycle recomputed from the fractions; the turns
 * 40 / 42 / 39 forced, not chosen; the numerators the gem
 * counts); the rings (closed; every sampled point at its rail's
 * radius; the equatorial normal exact; the two rails' planes
 * differing); the key's slide law (endpoints exact at the two
 * rails' radii; three arrivals at the inner rail per cycle; 39
 * circuits; never outside the rails); the gems (counts as filed;
 * at their rails' radii; the whole moving figure at t = 1 where
 * it stood at t = 0); and the containment (every element inside
 * the outer rail). The canvas is the studio battery's own:
 * 1280 x 720.
 * =====================================================================
 */
import com.qasparr.resonantia.player.TwinRailsFigure;

public final class RailsHostTest {

    private static int checks = 0, failures = 0;
    private static void check(String name, boolean ok, String got) {
        checks++;
        if (!ok) { failures++; }
        System.out.printf("%s %s  [%s]%n", ok ? "PASS" : "FAIL", name, got);
    }

    private static final double W = 1280, H = 720;
    private static final double TOL = 1e-9;

    private static double norm(double[] p) {
        return Math.sqrt(p[0] * p[0] + p[1] * p[1] + p[2] * p[2]);
    }

    private static int gcd(int a, int b) {
        return b == 0 ? a : gcd(b, a % b);
    }

    private static int lcm(int a, int b) { return a / gcd(a, b) * b; }

    public static void main(String[] args) {
        // ---- the fractions and their closures ----
        int dOuter = TwinRailsFigure.FILED_OUTER_DEN
                / gcd(TwinRailsFigure.FILED_OUTER_NUM,
                      TwinRailsFigure.FILED_OUTER_DEN);
        int dInner = TwinRailsFigure.FILED_INNER_DEN
                / gcd(TwinRailsFigure.FILED_INNER_NUM,
                      TwinRailsFigure.FILED_INNER_DEN);
        int dKey = TwinRailsFigure.FILED_KEY_DEN
                / gcd(TwinRailsFigure.FILED_KEY_NUM,
                      TwinRailsFigure.FILED_KEY_DEN);
        int cycle = lcm(lcm(dOuter, dInner), dKey);
        check("grand cycle is the LCM of the reduced denominators",
                cycle == 24 && TwinRailsFigure.GRAND_CYCLE_UNITS == 24,
                "lcm(" + dOuter + "," + dInner + "," + dKey + ") = " + cycle);
        boolean turnsForced =
                (TwinRailsFigure.FILED_OUTER_NUM * 24)
                                % TwinRailsFigure.FILED_OUTER_DEN == 0
                        && TwinRailsFigure.TURNS_OUTER
                                == TwinRailsFigure.FILED_OUTER_NUM * 24
                                        / TwinRailsFigure.FILED_OUTER_DEN
                        && (TwinRailsFigure.FILED_INNER_NUM * 24)
                                % TwinRailsFigure.FILED_INNER_DEN == 0
                        && TwinRailsFigure.TURNS_INNER
                                == TwinRailsFigure.FILED_INNER_NUM * 24
                                        / TwinRailsFigure.FILED_INNER_DEN
                        && (TwinRailsFigure.FILED_KEY_NUM * 24)
                                % TwinRailsFigure.FILED_KEY_DEN == 0
                        && TwinRailsFigure.TURNS_KEY
                                == TwinRailsFigure.FILED_KEY_NUM * 24
                                        / TwinRailsFigure.FILED_KEY_DEN
                        && TwinRailsFigure.TURNS_OUTER == 40
                        && TwinRailsFigure.TURNS_INNER == 42
                        && TwinRailsFigure.TURNS_KEY == 39;
        check("turns 40 / 42 / 39 are forced by the fractions",
                turnsForced, "10/6, 7/4, 13/8 over 24");
        check("the numerators are the gem counts",
                TwinRailsFigure.GEMS_OUTER == TwinRailsFigure.FILED_OUTER_NUM
                        && TwinRailsFigure.GEMS_INNER
                                == TwinRailsFigure.FILED_INNER_NUM,
                "gems " + TwinRailsFigure.GEMS_OUTER + " / "
                        + TwinRailsFigure.GEMS_INNER);
        check("one slide per 13 key circuits",
                TwinRailsFigure.KEY_CIRCUITS_PER_SLIDE
                        == TwinRailsFigure.TURNS_KEY
                                / TwinRailsFigure.SLIDES_PER_CYCLE
                        && TwinRailsFigure.KEY_CIRCUITS_PER_SLIDE == 13,
                "39 / 3 = 13");

        // ---- the radii ----
        double[] radii = TwinRailsFigure.railRadii(W, H);
        double[] seat = com.qasparr.resonantia.player.PrimeRoseFigure
                .sphereSeat(W, H);
        check("radii rise eq < inner < outer at the sworn ratios",
                radii[0] < radii[1] && radii[1] < radii[2]
                        && Math.abs(radii[0] / seat[2] - 1.08) < 1e-12
                        && Math.abs(radii[1] / seat[2] - 1.16) < 1e-12
                        && Math.abs(radii[2] / radii[1] - 404.0 / 356.0)
                                < 1e-12,
                String.format("r=%.1f eq=%.2f in=%.2f out=%.2f",
                        seat[2], radii[0], radii[1], radii[2]));

        // ---- the rings ----
        boolean closed = true;
        String[] rails = {"outer", "inner", "equatorial"};
        double[] railR = {radii[2], radii[1], radii[0]};
        double[][] tilts = {
                {TwinRailsFigure.TILT_OUTER_Y_DEG,
                 TwinRailsFigure.TILT_OUTER_X_DEG},
                {TwinRailsFigure.TILT_INNER_Y_DEG,
                 TwinRailsFigure.TILT_INNER_X_DEG},
                {0.0, 0.0}};
        for (int r = 0; r < 3; r++) {
            double[] p0 = TwinRailsFigure.ringPoint(
                    railR[r], tilts[r][0], tilts[r][1], 0.0);
            double[] p1 = TwinRailsFigure.ringPoint(
                    railR[r], tilts[r][0], tilts[r][1], 2.0 * Math.PI);
            for (int i = 0; i < 3; i++) {
                if (Math.abs(p0[i] - p1[i]) > TOL) { closed = false; }
            }
        }
        check("every ring is closed (a=0 is a=2pi to 1e-9)", closed,
                "three rails");

        boolean atRadius = true;
        boolean contained = true;
        for (int r = 0; r < 3; r++) {
            double[][] pts = TwinRailsFigure.ringSamples(rails[r], W, H, 72);
            for (double[] p : pts) {
                if (Math.abs(norm(p) - railR[r]) > TOL * railR[r]) {
                    atRadius = false;
                }
                if (norm(p) > radii[2] + TOL * radii[2]) {
                    contained = false;
                }
            }
        }
        check("every ring sample stands at its rail's radius", atRadius,
                "72 samples x 3 rails");
        check("every element is contained in the outer rail", contained,
                "max |p| <= rOut");

        double[][] eqBasis = TwinRailsFigure.ringBasis(0.0, 0.0);
        double[][] outBasis = TwinRailsFigure.ringBasis(
                TwinRailsFigure.TILT_OUTER_Y_DEG,
                TwinRailsFigure.TILT_OUTER_X_DEG);
        double[][] inBasis = TwinRailsFigure.ringBasis(
                TwinRailsFigure.TILT_INNER_Y_DEG,
                TwinRailsFigure.TILT_INNER_X_DEG);
        boolean normalsOk =
                Math.abs(eqBasis[2][0]) < TOL
                        && Math.abs(eqBasis[2][1] - 1.0) < TOL
                        && Math.abs(eqBasis[2][2]) < TOL
                        && Math.abs(norm(outBasis[2]) - 1.0) < TOL
                        && Math.abs(norm(inBasis[2]) - 1.0) < TOL;
        double dotOI = outBasis[2][0] * inBasis[2][0]
                + outBasis[2][1] * inBasis[2][1]
                + outBasis[2][2] * inBasis[2][2];
        check("normals: equatorial exact, rails unit and differing",
                normalsOk && Math.abs(dotOI) < 0.999,
                String.format("outer.inner normal dot %.4f", dotOI));

        // ---- the key's slide law ----
        double rIn = radii[1], rOut = radii[2];
        check("key endpoints exact at the two rails' radii",
                Math.abs(TwinRailsFigure.keyRadius(0.0, rIn, rOut) - rOut)
                                < 1e-9
                        && Math.abs(TwinRailsFigure.keyRadius(
                                1.0 / 6.0, rIn, rOut) - rIn) < 1e-9,
                String.format("rho(0)=%.4f rho(1/6)=%.4f",
                        TwinRailsFigure.keyRadius(0.0, rIn, rOut),
                        TwinRailsFigure.keyRadius(1.0 / 6.0, rIn, rOut)));
        boolean arrivals =
                Math.abs(TwinRailsFigure.keyRadius(1.0 / 6.0, rIn, rOut)
                                - rIn) < 1e-9
                        && Math.abs(TwinRailsFigure.keyRadius(
                                0.5, rIn, rOut) - rIn) < 1e-9
                        && Math.abs(TwinRailsFigure.keyRadius(
                                5.0 / 6.0, rIn, rOut) - rIn) < 1e-9;
        check("three arrivals at the inner rail per cycle", arrivals,
                "t = 1/6, 1/2, 5/6");
        boolean inside = true;
        for (int i = 0; i <= 1000; i++) {
            double rho = TwinRailsFigure.keyRadius(i / 1000.0, rIn, rOut);
            if (rho < rIn - 1e-9 || rho > rOut + 1e-9) { inside = false; }
        }
        check("the key never leaves the rails", inside, "1001 phases");
        double[] k0 = TwinRailsFigure.keyPoint(0.0, W, H);
        double[] k1 = TwinRailsFigure.keyPoint(1.0, W, H);
        double[] k39 = TwinRailsFigure.keyPoint(1.0 / 39.0, W, H);
        boolean circuits = true;
        for (int i = 0; i < 3; i++) {
            if (Math.abs(k0[i] - k1[i]) > 1e-9 * Math.max(1.0, rOut)) {
                circuits = false;
            }
        }
        // At t = 1/39 the key has run exactly one circuit: its
        // direction from the centre equals its t=0 direction.
        double d0 = norm(k0), d39 = norm(k39);
        double dirDot = (k0[0] * k39[0] + k0[2] * k39[2]) / (d0 * d39);
        check("39 circuits: the figure at t=1 stands at t=0; one "
                        + "circuit per 1/39 of the cycle",
                circuits && Math.abs(dirDot - 1.0) < 1e-9,
                String.format("dir dot %.12f", dirDot));

        // ---- the gems ----
        double[][] g0 = TwinRailsFigure.gemPositions(0.0, W, H, true);
        double[][] g1 = TwinRailsFigure.gemPositions(1.0, W, H, true);
        double[][] gi = TwinRailsFigure.gemPositions(0.37, W, H, false);
        boolean gemsOk = g0.length == 10 && gi.length == 7;
        for (int k = 0; k < g0.length; k++) {
            for (int i = 0; i < 3; i++) {
                if (Math.abs(g0[k][i] - g1[k][i]) > 1e-9 * rOut) {
                    gemsOk = false;
                }
            }
            if (Math.abs(norm(g0[k]) - rOut) > TOL * rOut) {
                gemsOk = false;
            }
        }
        for (double[] p : gi) {
            if (Math.abs(norm(p) - rIn) > TOL * rIn) { gemsOk = false; }
        }
        check("gems: counts as filed, at their radii, closed at t=1",
                gemsOk, "10 outer / 7 inner");

        System.out.printf("RAILS BATTERY: %d checks, %d failures%n",
                checks, failures);
        if (failures > 0) { System.exit(1); }
    }
}
/*
 * =====================================================================
 * 93 — Live, Love, and let Love, Live.
 * =====================================================================
 */

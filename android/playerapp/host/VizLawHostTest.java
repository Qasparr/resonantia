/*
 * =====================================================================
 * 93
 * RESONANTIA PLAYER — VizLawHostTest.java — the host proof of
 * Stage C's pure seats: the figure (PrimeRoseFigure), the
 * mapping law (VisualizerLaw), and the splash cycle
 * (SplashCycle). NOT part of the APK; the same classes the app
 * carries, compiled with the bench's javac and run before the
 * strike, by the v2 host-proof pattern.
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
 * THE BATTERY: the figure is held against the studio's sworn
 * numbers (primecollapse.py's own battery figures, recomputed
 * here in Java): 303 primes; both totient roads at both of the
 * reel's registers; the turn residuals; the synodic period and
 * the pentagram step; five petals COUNTED; 31 nodes counted;
 * the morph's endpoints exact at both ends; the figure inside
 * the sphere's disc at every sworn t. The law is held at its
 * endpoints: silence seats the field at the floor (exactly),
 * full-band drive seats the rose bloomed (in one weighing, at
 * the table's attack), the peak holds for the table's frames
 * and then falls to the exact floor, and a law born at the
 * rose (the splash hand-off) starts at s = 1. The cycle is
 * held at its holds and its ramp. And the shipped MAGVS
 * table's visualizer constants are the law's defaults — the
 * table governs, the code obeys.
 *
 * USAGE: java VizLawHostTest <path-to-magvs.json>
 * =====================================================================
 */
import com.qasparr.resonantia.player.PrimeRoseFigure;
import com.qasparr.resonantia.player.SplashCycle;
import com.qasparr.resonantia.player.Theme;
import com.qasparr.resonantia.player.VisualizerLaw;

import java.nio.file.Files;
import java.nio.file.Paths;

public final class VizLawHostTest {

    private static int checks = 0;
    private static int failures = 0;

    private static void check(String name, boolean ok, String got) {
        checks++;
        if (!ok) { failures++; }
        System.out.printf("%s %s  [%s]%n", ok ? "PASS" : "FAIL", name, got);
    }

    private static boolean near(double a, double b, double tol) {
        return Math.abs(a - b) <= tol;
    }

    public static void main(String[] args) throws Exception {
        // ---------- the figure ----------
        int[] primes = PrimeRoseFigure.primesUpto(2000);
        check("303 primes to 2000, 2 first, 1999 last",
                primes.length == 303 && primes[0] == 2
                        && primes[302] == 1999,
                "count=" + primes.length + " last=" + primes[302]);
        check("phi(44) = 20 by factorisation and by the literal count",
                PrimeRoseFigure.totient(44) == 20
                        && PrimeRoseFigure.eligibleArms(44) == 20,
                "phi=" + PrimeRoseFigure.totient(44));
        check("phi(710) = 280 by both roads",
                PrimeRoseFigure.totient(710) == 280
                        && PrimeRoseFigure.eligibleArms(710) == 280,
                "phi=" + PrimeRoseFigure.totient(710));
        check("turn residuals: 44 - 14pi = +0.0177, 710 - 226pi = +0.0000603",
                near(44 - 14 * Math.PI, 0.017703, 1e-4)
                        && near(710 - 226 * Math.PI, 0.0000603, 1e-5),
                String.format("%.6f / %.7f", 44 - 14 * Math.PI,
                        710 - 226 * Math.PI));
        check("synodic period 583.9237 d, conjunction step -144.479 deg",
                near(PrimeRoseFigure.synodicPeriod(), 583.9237, 0.01)
                        && near(PrimeRoseFigure.conjunctionStepDeg(),
                                -144.479, 0.01),
                String.format("%.4f d / %.3f deg",
                        PrimeRoseFigure.synodicPeriod(),
                        PrimeRoseFigure.conjunctionStepDeg()));
        int petals = PrimeRoseFigure.rosePetals(20000, 5);
        check("the rose's petals, counted from the construction: 5",
                petals == 5, "petals=" + petals);
        check("the frame counts exactly 31 nodes",
                PrimeRoseFigure.nodeCount(1080, 840) == 31,
                "nodes=" + PrimeRoseFigure.nodeCount(1080, 840));
        double[][] numerals = PrimeRoseFigure.nodeNumerals(1080, 840);
        double[][][] rows = PrimeRoseFigure.pyramidRows(1080, 840);
        check("numerals 1..31 base-first, the crown carrying 31",
                numerals.length == 31 && numerals[30][0] == 31
                        && numerals[30][1] == rows[0][0][0]
                        && numerals[30][2] == rows[0][0][1]
                        && numerals[0][0] == 1,
                "crown numeral=" + (int) numerals[30][0]);

        double[][][] figures = PrimeRoseFigure.pairedFigures(2000);
        double[][] field = figures[0], rose = figures[1];
        double w = 1080, h = 840;
        double[][] at0 = PrimeRoseFigure.morphScreen(0.0, w, h, field, rose);
        double[][] want0 = PrimeRoseFigure.fieldScreen(w, h, field);
        double[][] at1 = PrimeRoseFigure.morphScreen(1.0, w, h, field, rose);
        double[][] want1 = PrimeRoseFigure.roseScreen(w, h, rose);
        double worst0 = 0, worst1 = 0;
        for (int i = 0; i < field.length; i++) {
            worst0 = Math.max(worst0, Math.hypot(
                    at0[i][0] - want0[i][0], at0[i][1] - want0[i][1]));
            worst1 = Math.max(worst1, Math.hypot(
                    at1[i][0] - want1[i][0], at1[i][1] - want1[i][1]));
        }
        check("morph endpoint t=0 IS the field at the floor",
                worst0 < 1e-9, "worst=" + worst0);
        check("morph endpoint t=1 IS the rose at the heart",
                worst1 < 1e-6, "worst=" + worst1);
        double[] seat = PrimeRoseFigure.sphereSeat(w, h);
        double worstDisc = 0;
        for (double t : new double[]{0.0, 0.25, 0.5, 0.75, 1.0}) {
            double[][] pts = PrimeRoseFigure.morphScreen(t, w, h,
                    field, rose);
            for (double[] p : pts) {
                worstDisc = Math.max(worstDisc,
                        Math.hypot(p[0] - seat[0], p[1] - seat[1]));
            }
        }
        check("the figure stays inside the sphere's disc at every sworn t",
                worstDisc <= seat[2] + 1e-6,
                String.format("worst r=%.2f of %.2f", worstDisc, seat[2]));

        // ---------- the mapping law ----------
        VisualizerLaw law = VisualizerLaw.magvsDefault(false);
        check("normalise: floor 0, ceiling 1, -40 dB half, below-floor 0",
                law.normalise(-80) == 0.0 && law.normalise(0) == 1.0
                        && law.normalise(-40) == 0.5
                        && law.normalise(-120) == 0.0,
                "n(-40)=" + law.normalise(-40));
        for (int i = 0; i < 200; i++) { law.onBands(-120, -120, -120); }
        check("silence: the law rests at the floor, exactly",
                law.collapse() == 0.0 && law.bloom() == 0.0
                        && law.light() == 0.0,
                "s=" + law.collapse());
        VisualizerLaw drive = VisualizerLaw.magvsDefault(false);
        drive.onBands(0, 0, 0);
        check("full-band drive: the rose stands bloomed in one weighing",
                drive.collapse() == 1.0 && drive.bloom() == 1.0
                        && drive.light() == 1.0,
                "s=" + drive.collapse() + " b=" + drive.bloom());
        for (int i = 0; i < 18; i++) { drive.onBands(-120, -120, -120); }
        check("the peak holds for the table's 18 weighings",
                drive.collapse() == 1.0, "s=" + drive.collapse());
        for (int i = 0; i < 200; i++) { drive.onBands(-120, -120, -120); }
        check("after the hold, silence returns the figure to the exact floor",
                drive.collapse() == 0.0 && drive.bloom() == 0.0,
                "s=" + drive.collapse());
        VisualizerLaw partial = VisualizerLaw.magvsDefault(false);
        partial.onBands(-40, -80, -80);
        check("one fold at half: the program energy is the folds' mean",
                near(partial.collapse(), 0.5 / 3.0, 1e-12)
                        && partial.bloom() == 0.0
                        && partial.light() == 0.0,
                "s=" + partial.collapse());
        VisualizerLaw roseBorn = VisualizerLaw.magvsDefault(true);
        check("born at the rose (the splash hand-off): s = 1 before any weighing",
                roseBorn.collapse() == 1.0 && roseBorn.bloom() == 1.0,
                "s=" + roseBorn.collapse());
        for (int i = 0; i < 200; i++) { roseBorn.onBands(-120, -120, -120); }
        check("a rose-born law under silence settles to the floor",
                roseBorn.collapse() == 0.0, "s=" + roseBorn.collapse());
        VisualizerLaw flow = VisualizerLaw.magvsDefault(false);
        flow.onBands(0, 0, 0);
        double phase0 = flow.phase();
        for (int i = 0; i < 60; i++) { flow.onDisplayFrame(); }
        check("the flow phase integrates under a sounding bass",
                flow.phase() - phase0 > 1.0,
                "phase=" + flow.phase());

        // ---------- the splash cycle ----------
        check("the cycle: 3600 ms — floor hold, ramp, rose hold",
                SplashCycle.DURATION_MS == 3600
                        && SplashCycle.tAt(0) == 0.0
                        && SplashCycle.tAt(500) == 0.0
                        && SplashCycle.tAt(1700) == 0.5
                        && SplashCycle.tAt(2900) == 1.0
                        && SplashCycle.tAt(3600) == 1.0
                        && !SplashCycle.isComplete(3599)
                        && SplashCycle.isComplete(3600),
                "t(1700)=" + SplashCycle.tAt(1700));

        // ---------- the table governs ----------
        String magvs = new String(Files.readAllBytes(Paths.get(args[0])),
                "UTF-8");
        Theme theme = Theme.parse(magvs);
        check("the shipped MAGVS visualizer table is the law's defaults",
                theme.numberToken("visualizer", "floorDb") == -80.0
                        && theme.numberToken("visualizer", "ceilingDb") == 0.0
                        && theme.numberToken("visualizer",
                                "smoothing.attack") == 1.0
                        && theme.numberToken("visualizer",
                                "smoothing.release") == 0.82
                        && theme.numberToken("visualizer",
                                "peakHoldFrames") == 18.0,
                "floorDb=" + theme.numberToken("visualizer", "floorDb"));

        System.out.printf("VizLawHostTest: %d checks, %d failures%n",
                checks, failures);
        System.exit(failures > 0 ? 1 : 0);
    }
}
/*
 * =====================================================================
 * 93 — Live, Love, and let Love, Live.
 * =====================================================================
 */

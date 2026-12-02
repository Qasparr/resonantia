/*
 * =====================================================================
 * 93
 * RESONANTIA PLAYER — SphereVisualizerView.java — the prime-
 * collapse sphere, drawn live (Phone Road, Stage C).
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
 * MECHANISM: an Android Canvas view holding the founder's figure
 * — the lattice sphere standing in the 31-node pyramid frame,
 * the prime field inside it as FLOWING STREAMS, the Venus rose
 * at its heart — in two drivings:
 *
 *   LIVE (the player's visualizer, the founder's order of
 *   2026-12-01 10:42 EST: "I want a visualizer for it to use
 *   during media player use"): a ~30 fps loop reads the
 *   analysis tap's latest weighing (NativeChain.bands() — the
 *   player's OWN processed stream, viztap.hpp; no permission,
 *   no system Visualizer API), feeds the mapping law
 *   (VisualizerLaw), and draws the figure at the law's state.
 *   The loop is the view's own; it starts and stops with the
 *   view's visibility, and audio never waits on it — a dropped
 *   picture frame is a dropped picture frame (the scope's law).
 *
 *   SPLASH (the founder's addition, 10:43 EST: "the full cycle
 *   to be the splash screen that animates boot"): the same
 *   drawing driven by SplashCycle's timing law from the view's
 *   first frame — field at the floor, collapse, rose at the
 *   heart — firing its completion hand at the cycle's end.
 *   One figure, two drivers; the geometry is PrimeRoseFigure's
 *   in both.
 *
 * THE STREAMS (the Grok register, translated): the founder's
 * uploaded Grok rendering (2026-12-01 10:41 EST) shows the field
 * as flowing streams, not points. The translation into the
 * house renderer: each paired point is drawn with a TRAIL of
 * ghost seats behind it along its own morph path (the morph
 * evaluated at t - lag), each ghost turned about the sphere's
 * centre by the law's flow phase times its PATH DISTANCE
 * behind the primary (phase * 0.15 * (t - lagT)) — the streams
 * run along the paths the collapse itself travels, their speed
 * the base fold's drive through the law's phase integrator.
 * The PRIMARY seat of every point is the morph law's seat
 * exactly; and at t = 0 every ghost's lag and path distance
 * are 0, so the trails coincide with the field points and the
 * floor state is the sworn field entire; at t = 1 the primary
 * seats ARE the rose, its trails streaming behind it along the
 * road it came by. The endpoints are the figure's, sworn in
 * the host battery; the trails are light along the road, never
 * a second figure.
 *
 * BLOOM IS LIGHT, NEVER GEOMETRY: the apex fold's bloom state
 * drives the heart star's flare, the rose line's weight, and a
 * halo at the heart — it never moves a seat, so the mapping
 * law's endpoints stay the figure's own.
 *
 * THE STATIC LAYER (the frame's members, the sphere's body,
 * lattice, green field, and rim) is struck once per size into
 * an offscreen bitmap — the studio tile's own road (drawn once,
 * pasted per frame) — and the per-frame draw is: the bitmap,
 * the heart's stars, the streams, the rose line, the 31 nodes
 * struck last over all, on the family's precedent.
 * =====================================================================
 */
package com.qasparr.resonantia.player;

import android.content.Context;
import android.graphics.Bitmap;
import android.graphics.Canvas;
import android.graphics.Color;
import android.graphics.Paint;
import android.graphics.RectF;
import android.graphics.Typeface;
import android.os.Handler;
import android.os.Looper;
import android.os.SystemClock;
import android.view.View;

public final class SphereVisualizerView extends View {

    // The family's colours (pyramidasphere.py / primecollapse.py,
    // taken from the visualizer's field — the same seats).
    private static final int COLOUR_FIELD = 0xFF0B0614;
    private static final int COLOUR_SPHERE_BODY = 0xFF260E3E;  // (38,16,62)
    private static final int COLOUR_LATTICE = 0xFF966EE6;      // (150,110,230)
    private static final int COLOUR_LATTICE_DOT = 0xFFC6A4FF;  // (198,164,255)
    private static final int COLOUR_GREEN = 0xFF24CD7A;        // (36,205,122)
    private static final int COLOUR_GREEN_DEEP = 0xFF12965C;   // (18,150,92)
    private static final int COLOUR_FRAME = 0xFF462C6E;        // (70,44,110)
    private static final int COLOUR_GOLD = 0xFFFFD700;
    private static final int COLOUR_DIM = 0xFF6E5A94;
    private static final int COLOUR_FAINT = 0xFF9A86B8;

    private static final int TRAIL = 4;          // ghosts per point
    private static final double TRAIL_LAG = 0.035;

    private final Paint paint = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final RectF oval = new RectF();

    private double[][] field;
    private double[][] rose;
    private int[] conjunctions;
    private Bitmap staticLayer;
    private Typeface face;
    private String caption = "";

    // LIVE driving.
    private VisualizerLaw law;
    private boolean live = false;
    private boolean running = false;
    private long lastFrame = -1;
    private double lastLowDb = -120, lastMidDb = -120, lastHighDb = -120;

    // Stage D: the second figure — the Twin Rails around the
    // same sphere (TwinRailsFigure, the sealed studio geometry).
    // FIGURE_SPHERE is the Stage C figure; FIGURE_RAILS draws
    // the rails, their gems, and the travelling key on the
    // render's own clock (the 24 s grand cycle), not the tap's:
    // the sealed scene's cycle is time's, and the phone keeps
    // the same clock. The depth split governs brightness (far
    // side dimmer), as the studio's draw splits by depth; the
    // static layer stands under both halves — the app's layer
    // is struck once per size, where the studio re-strikes its
    // tile per frame; the geometry is the figure's own either
    // way, and the build instrument prints the difference.
    public static final int FIGURE_SPHERE = 0;
    public static final int FIGURE_RAILS = 1;
    private int figureMode = FIGURE_SPHERE;
    private long railsStartMs = -1;
    private static final int COLOUR_RAIL_PURPLE = 0xFF9E5CF0;
    private static final int COLOUR_RAIL_PURPLE_DIM = 0xFF683AA8;
    private static final int COLOUR_GOLD_DIM = 0xFFA88A14;

    /** Seat the figure the live view draws. Entering the rails
     *  restarts their cycle clock at t = 0. */
    public void setFigureMode(int mode) {
        figureMode = mode;
        if (mode == FIGURE_RAILS) {
            railsStartMs = SystemClock.uptimeMillis();
        }
        invalidate();
    }

    public int figureMode() { return figureMode; }

    /** The rails' cycle phase on the render's clock. */
    private double railsT() {
        if (railsStartMs < 0) { return 0.0; }
        double elapsed = (SystemClock.uptimeMillis() - railsStartMs)
                / 1000.0;
        double t = (elapsed / TwinRailsFigure.CYCLE_SECONDS) % 1.0;
        return t < 0 ? t + 1.0 : t;
    }

    // SPLASH driving.
    private boolean splash = false;
    private long splashStart = -1;
    private Runnable onSplashComplete;

    private final Handler ui = new Handler(Looper.getMainLooper());
    private final Runnable tick = new Runnable() {
        @Override public void run() {
            if (!running) { return; }
            stepFrame();
            invalidate();
            ui.postDelayed(this, 33);
        }
    };

    public SphereVisualizerView(Context ctx) {
        super(ctx);
        double[][][] figures = PrimeRoseFigure.pairedFigures(
                PrimeRoseFigure.PRIME_BOUND);
        field = figures[0];
        rose = figures[1];
        conjunctions = PrimeRoseFigure.conjunctionIndices(
                field.length, PrimeRoseFigure.ROSE_CYCLES);
        setBackgroundColor(COLOUR_FIELD);
    }

    public void setFace(Typeface face) { this.face = face; }

    /** Seat the live law (the player's) — born at the floor, or
     *  at the rose when the splash hands off. */
    public void seatLaw(VisualizerLaw law) { this.law = law; }

    /** Run as the boot splash: the full cycle, then the hand. */
    public void runSplash(Runnable onComplete) {
        splash = true;
        live = false;
        onSplashComplete = onComplete;
        splashStart = SystemClock.uptimeMillis();
        startLoop();
    }

    /** Run live, driven by the tap through the law. */
    public void runLive() {
        live = true;
        splash = false;
        startLoop();
    }

    public void stopLoop() {
        running = false;
        ui.removeCallbacks(tick);
    }

    private void startLoop() {
        if (running) { return; }
        running = true;
        ui.post(tick);
    }

    @Override
    protected void onDetachedFromWindow() {
        super.onDetachedFromWindow();
        stopLoop();
    }

    // ---------------- the drivers ----------------

    private void stepFrame() {
        if (splash) {
            long elapsed = SystemClock.uptimeMillis() - splashStart;
            if (SplashCycle.isComplete(elapsed)) {
                stopLoop();
                if (onSplashComplete != null) {
                    Runnable hand = onSplashComplete;
                    onSplashComplete = null;
                    hand.run();
                }
            }
            return;
        }
        if (live && law != null) {
            float[] b = NativeChain.bands();
            if (b != null && b.length >= 4) {
                lastLowDb = b[0];
                lastMidDb = b[1];
                lastHighDb = b[2];
                long frame = (long) b[3];
                if (frame != lastFrame) {
                    lastFrame = frame;
                    law.onBands(b[0], b[1], b[2]);
                }
            }
            law.onDisplayFrame();
        }
    }

    /** The morph parameter the drawing reads this frame. */
    private double morphT() {
        if (splash) {
            long elapsed = SystemClock.uptimeMillis() - splashStart;
            return SplashCycle.tAt(elapsed);
        }
        return law != null ? law.collapse() : 0.0;
    }

    // ---------------- the drawing ----------------

    @Override
    protected void onSizeChanged(int w, int h, int oldW, int oldH) {
        super.onSizeChanged(w, h, oldW, oldH);
        if (w > 0 && h > 0) { staticLayer = buildStaticLayer(w, h); }
    }

    /** The static layer: frame members, the sphere's body, its
     *  lattice (parallels with their grid dots, meridians), the
     *  green field rising in the lower hemisphere, the gold rim
     *  — the studio tile's register, struck once per size. */
    private Bitmap buildStaticLayer(int w, int h) {
        Bitmap bmp = Bitmap.createBitmap(w, h, Bitmap.Config.ARGB_8888);
        Canvas c = new Canvas(bmp);
        paint.setStyle(Paint.Style.FILL);
        paint.setColor(COLOUR_FIELD);
        c.drawRect(0, 0, w, h, paint);

        // The frame's members.
        paint.setStyle(Paint.Style.STROKE);
        paint.setStrokeWidth(1.5f);
        paint.setColor(COLOUR_FRAME);
        double[][][] rows = PrimeRoseFigure.pyramidRows(w, h);
        float cx = w / 2.0f;
        c.drawLine(cx, (float) rows[0][0][1], (float) (w * 0.1906),
                (float) (h * 0.8556), paint);
        c.drawLine(cx, (float) rows[0][0][1], (float) (w * 0.8094),
                (float) (h * 0.8556), paint);
        c.drawLine((float) (w * 0.1906), (float) (h * 0.8556),
                (float) (w * 0.8094), (float) (h * 0.8556), paint);
        paint.setStrokeWidth(1f);
        for (double[] e : PrimeRoseFigure.nodeEdges(w, h)) {
            c.drawLine((float) e[0], (float) e[1],
                    (float) e[2], (float) e[3], paint);
        }

        // The sphere: body, green field, lattice, rim.
        double[] seat = PrimeRoseFigure.sphereSeat(w, h);
        float sx = (float) seat[0], sy = (float) seat[1], sr = (float) seat[2];
        paint.setStyle(Paint.Style.FILL);
        paint.setColor(COLOUR_SPHERE_BODY);
        c.drawCircle(sx, sy, sr, paint);

        // The green field: dots in the lower hemisphere, denser
        // and brighter with depth (the tile's law; the phone's
        // grid is coarser, printed in the build record).
        float step = Math.max(5f, sr / 12f);
        for (float gy = -sr + 4; gy < sr - 2; gy += step) {
            for (float gx = -sr + 4; gx < sr - 2; gx += step) {
                if (gx * gx + gy * gy > (sr - 5) * (sr - 5)) { continue; }
                double depth = gy / sr;
                if (depth < -0.05) { continue; }
                double density = 0.10 + 0.85
                        * Math.pow((depth + 0.05) / 1.05, 1.5);
                if (hash2(gx, gy) < density) {
                    double t = Math.min(1.0, (depth + 0.3) / 1.3);
                    paint.setColor(lerpColour(COLOUR_GREEN_DEEP,
                            COLOUR_GREEN, t));
                    c.drawCircle(sx + gx, sy + gy, 1.6f, paint);
                }
            }
        }

        // Parallels with their glowing grid dots.
        paint.setStyle(Paint.Style.STROKE);
        int[] lats = {-62, -42, -22, 0, 22, 42, 62};
        for (int latDeg : lats) {
            double lat = Math.toRadians(latDeg);
            float off = (float) (sr * Math.sin(lat));
            float halfChord = (float) (sr * Math.cos(lat));
            float eh = 0.20f * halfChord;
            paint.setColor(COLOUR_LATTICE);
            paint.setStrokeWidth(latDeg == 0 ? 2f : 1f);
            oval.set(sx - halfChord, sy + off - eh,
                    sx + halfChord, sy + off + eh);
            c.drawOval(oval, paint);
            paint.setStyle(Paint.Style.FILL);
            paint.setColor(COLOUR_LATTICE_DOT);
            for (int k = 0; k < 15; k++) {
                double t = k * 2.0 * Math.PI / 15.0;
                float px = (float) (sx + halfChord * Math.cos(t));
                float py = (float) (sy + off + eh * Math.sin(t));
                c.drawCircle(px, py, 1.4f, paint);
            }
            paint.setStyle(Paint.Style.STROKE);
        }
        // Meridians and the axis.
        paint.setColor(COLOUR_LATTICE);
        paint.setStrokeWidth(1f);
        for (double frac : new double[]{0.30, 0.58, 0.84}) {
            float a = (float) (sr * frac);
            oval.set(sx - a, sy - sr, sx + a, sy + sr);
            c.drawOval(oval, paint);
        }
        c.drawLine(sx, sy - sr, sx, sy + sr, paint);
        // The rim: the plate's gold ring of light.
        paint.setColor(COLOUR_GOLD);
        paint.setStrokeWidth(3f);
        c.drawCircle(sx, sy, sr - 1.5f, paint);
        paint.setColor(COLOUR_DIM);
        paint.setStrokeWidth(1f);
        c.drawCircle(sx, sy, sr - 4f, paint);
        return bmp;
    }

    /** The tile's positional hash, the studio's own (_hash2):
     *  the same sphere every time the same code draws it. */
    private static double hash2(float i, float j) {
        int v = ((int) i * 73856093) ^ ((int) j * 19349663) ^ 0x93;
        return ((v * 2654435761L) % 100000) / 100000.0;
    }

    private static int lerpColour(int a, int b, double t) {
        int r = (int) Math.round(Color.red(a)
                + (Color.red(b) - Color.red(a)) * t);
        int g = (int) Math.round(Color.green(a)
                + (Color.green(b) - Color.green(a)) * t);
        int bl = (int) Math.round(Color.blue(a)
                + (Color.blue(b) - Color.blue(a)) * t);
        return Color.rgb(r, g, bl);
    }

    @Override
    protected void onDraw(Canvas c) {
        super.onDraw(c);
        int w = getWidth(), h = getHeight();
        if (w == 0 || h == 0) { return; }
        if (staticLayer != null) { c.drawBitmap(staticLayer, 0, 0, null); }

        if (figureMode == FIGURE_RAILS && !splash) {
            drawRails(c, w, h);
            return;
        }

        double t = morphT();
        double s = PrimeRoseFigure.smoothstep(t);
        double bloom = splash ? s : (law != null ? law.bloom() : 0.0);
        double light = splash ? 0.85 : (law != null ? law.light() : 0.0);
        double phase = splash
                ? (SystemClock.uptimeMillis() - splashStart) / 1000.0 * 0.6
                : (law != null ? law.phase() : 0.0);
        double[] seat = PrimeRoseFigure.sphereSeat(w, h);
        float sx = (float) seat[0], sy = (float) seat[1];

        // The heart's stars: the watch's eight-pointed lattice
        // star, and the gold five-pointed star flaring with the
        // bloom (light, never geometry).
        double starR = PrimeRoseFigure.ROSE_R_FRAC * seat[2] * 1.30;
        paint.setStyle(Paint.Style.STROKE);
        paint.setColor(COLOUR_LATTICE);
        paint.setStrokeWidth(1f);
        drawStar(c, sx, sy, starR, starR * 0.62, 8);
        int gold = lerpColour(COLOUR_DIM, COLOUR_GOLD, 0.30 + 0.70 * bloom);
        paint.setColor(gold);
        paint.setStrokeWidth(2f);
        drawStar(c, sx, sy, starR * 0.90, starR * 0.90 * 0.45, 5);
        if (bloom > 0.02) {
            // The halo at the heart, the bloom's own light.
            paint.setStyle(Paint.Style.STROKE);
            paint.setColor(COLOUR_GOLD);
            paint.setAlpha((int) (90 * bloom));
            paint.setStrokeWidth(2f);
            c.drawCircle(sx, sy, (float) (starR * (1.05 + 0.25 * bloom)),
                    paint);
            paint.setAlpha(255);
        }

        // The streams: trails behind each primary seat along its
        // morph path, turned by the flow phase; then the primary
        // seats themselves, exact.
        int dotColour = lerpColour(COLOUR_LATTICE_DOT, COLOUR_GREEN, s);
        int bright = (int) Math.round(90 + 165 * light);
        paint.setStyle(Paint.Style.FILL);
        for (int k = TRAIL; k >= 1; k--) {
            double lagT = Math.max(0.0, t - k * TRAIL_LAG);
            double[][] pts = PrimeRoseFigure.morphScreen(
                    lagT, w, h, field, rose);
            int alpha = (int) Math.round(bright
                    * (1.0 - k / (TRAIL + 1.0)) * 0.55);
            paint.setColor(dotColour);
            paint.setAlpha(alpha);
            // The flow: the ghost turns about the sphere's
            // centre by phase * 0.15 * its path distance behind
            // the primary — zero at the floor, so the floor
            // state stays the sworn field entire.
            double drift = phase * 0.15 * (t - lagT);
            double cosD = Math.cos(drift), sinD = Math.sin(drift);
            for (int i = 0; i < pts.length; i++) {
                double dx = pts[i][0] - sx, dy = pts[i][1] - sy;
                float px = (float) (sx + dx * cosD - dy * sinD);
                float py = (float) (sy + dx * sinD + dy * cosD);
                c.drawCircle(px, py, 1.3f, paint);
            }
        }
        paint.setAlpha(255);
        double[][] primary = PrimeRoseFigure.morphScreen(t, w, h, field, rose);
        // The rose's connecting line, deepening with s (the
        // studio's law: past the midpoint the line stands).
        if (s > 0.5) {
            paint.setStyle(Paint.Style.STROKE);
            paint.setStrokeWidth(1f + (float) (1.5 * bloom));
            paint.setColor(lerpColour(COLOUR_FIELD, COLOUR_GOLD,
                    (s - 0.5) / 0.5));
            paint.setAlpha((int) Math.round(120 + 135 * bloom));
            android.graphics.Path path = new android.graphics.Path();
            path.moveTo((float) primary[0][0], (float) primary[0][1]);
            for (int i = 1; i < primary.length; i++) {
                path.lineTo((float) primary[i][0], (float) primary[i][1]);
            }
            path.close();
            c.drawPath(path, paint);
            paint.setAlpha(255);
        }
        paint.setStyle(Paint.Style.FILL);
        paint.setColor(dotColour);
        for (double[] p : primary) {
            c.drawCircle((float) p[0], (float) p[1], 1.8f, paint);
        }
        if (s > 0.85) {
            paint.setColor(COLOUR_GOLD);
            for (int idx : conjunctions) {
                c.drawCircle((float) primary[idx][0],
                        (float) primary[idx][1], 3.4f, paint);
            }
        }

        // The 31 nodes struck last, over sphere and action alike
        // (the family's precedent), their watch numerals with
        // them, the crown's 31 in gold.
        paint.setStyle(Paint.Style.FILL);
        if (face != null) { paint.setTypeface(face); }
        paint.setTextSize(11f * getResources().getDisplayMetrics().density
                / 2f);
        for (double[] node : PrimeRoseFigure.nodeNumerals(w, h)) {
            int numeral = (int) node[0];
            float nx = (float) node[1], ny = (float) node[2];
            paint.setColor(numeral == 31 ? COLOUR_GOLD : COLOUR_DIM);
            c.drawCircle(nx, ny, numeral == 31 ? 4.5f : 3f, paint);
            paint.setColor(numeral == 31 ? COLOUR_GOLD : COLOUR_FAINT);
            c.drawText(Integer.toString(numeral), nx + 7, ny - 5, paint);
        }

        // The caption: the phase in the splash; the folds' own
        // figures live (the Vestigator habit — measured, printed).
        paint.setColor(COLOUR_FAINT);
        paint.setTextSize(12f * getResources().getDisplayMetrics().density
                / 2f);
        String line;
        if (splash) {
            line = t == 0.0 ? "THE FIELD AT THE FLOOR"
                    : t == 1.0 ? "THE ROSE AT THE HEART" : "THE COLLAPSE";
        } else {
            line = String.format(java.util.Locale.US,
                    "LOW %.1f · MID %.1f · HIGH %.1f dBFS",
                    lastLowDb, lastMidDb, lastHighDb);
            if (!caption.isEmpty()) { line = caption + " — " + line; }
        }
        float tw = paint.measureText(line);
        c.drawText(line, (w - tw) / 2f, h - 10f, paint);
    }

    /** The Twin Rails, drawn live (Stage D): the three rails as
     *  depth-split polylines around the standing sphere, the
     *  gems riding their rings at the filed rates, the key
     *  travelling the equatorial road between the rails' radii
     *  — TwinRailsFigure's geometry entire, on the render's
     *  24-second clock. */
    private void drawRails(Canvas c, int w, int h) {
        double t = railsT();
        double[] seat = PrimeRoseFigure.sphereSeat(w, h);
        double cx = seat[0], cy = seat[1];
        double[] radii = TwinRailsFigure.railRadii(w, h);

        String[] rails = {"outer", "inner", "equatorial"};
        int[] nearColour = {COLOUR_GOLD, COLOUR_RAIL_PURPLE, COLOUR_GREEN};
        int[] farColour = {COLOUR_GOLD_DIM, COLOUR_RAIL_PURPLE_DIM,
                COLOUR_GREEN_DEEP};
        paint.setStyle(Paint.Style.STROKE);
        for (int r = 0; r < 3; r++) {
            double[][] pts3 = TwinRailsFigure.ringSamples(rails[r], w, h, 180);
            double[][] proj = new double[pts3.length][];
            for (int i = 0; i < pts3.length; i++) {
                proj[i] = TwinRailsFigure.project(pts3[i], cx, cy);
            }
            for (int half = 0; half < 2; half++) {
                boolean far = half == 0;
                paint.setColor(far ? farColour[r] : nearColour[r]);
                paint.setStrokeWidth(far ? 1.2f : 2.2f);
                android.graphics.Path path = new android.graphics.Path();
                boolean pen = false;
                for (int i = 0; i <= proj.length; i++) {
                    double[] a = proj[i % proj.length];
                    double[] b = proj[(i + 1) % proj.length];
                    boolean segFar = (a[2] + b[2]) < 0;
                    if (segFar != far) { pen = false; continue; }
                    if (!pen) {
                        path.moveTo((float) a[0], (float) a[1]);
                        pen = true;
                    }
                    path.lineTo((float) b[0], (float) b[1]);
                }
                c.drawPath(path, paint);
            }
        }

        // The gems: gold on the outer rail, light purple on the
        // inner, at the filed counts and rates.
        paint.setStyle(Paint.Style.FILL);
        double[][] gemsOut = TwinRailsFigure.gemPositions(t, w, h, true);
        double[][] gemsIn = TwinRailsFigure.gemPositions(t, w, h, false);
        paint.setColor(COLOUR_GOLD);
        for (double[] g : gemsOut) {
            double[] p = TwinRailsFigure.project(g, cx, cy);
            c.drawCircle((float) p[0], (float) p[1], 3.6f, paint);
        }
        paint.setColor(COLOUR_RAIL_PURPLE);
        for (double[] g : gemsIn) {
            double[] p = TwinRailsFigure.project(g, cx, cy);
            c.drawCircle((float) p[0], (float) p[1], 3.2f, paint);
        }

        // The key: green with a white heart, on the equatorial
        // road at the slide law's radius.
        double[] key = TwinRailsFigure.keyPoint(t, w, h);
        double[] kp = TwinRailsFigure.project(key, cx, cy);
        paint.setColor(COLOUR_GREEN);
        c.drawCircle((float) kp[0], (float) kp[1], 5.2f, paint);
        paint.setColor(0xFFE8FFF2);
        c.drawCircle((float) kp[0], (float) kp[1], 2.2f, paint);

        // The 31 nodes over all, the family's precedent.
        paint.setStyle(Paint.Style.FILL);
        if (face != null) { paint.setTypeface(face); }
        paint.setTextSize(11f * getResources().getDisplayMetrics().density
                / 2f);
        for (double[] node : PrimeRoseFigure.nodeNumerals(w, h)) {
            int numeral = (int) node[0];
            float nx = (float) node[1], ny = (float) node[2];
            paint.setColor(numeral == 31 ? COLOUR_GOLD : COLOUR_DIM);
            c.drawCircle(nx, ny, numeral == 31 ? 4.5f : 3f, paint);
            paint.setColor(numeral == 31 ? COLOUR_GOLD : COLOUR_FAINT);
            c.drawText(Integer.toString(numeral), nx + 7, ny - 5, paint);
        }

        // The caption: the cycle's own figures, measured from
        // the figure (the Vestigator habit).
        double rho = TwinRailsFigure.keyRadius(t, radii[1], radii[2]);
        paint.setColor(COLOUR_FAINT);
        paint.setTextSize(12f * getResources().getDisplayMetrics().density
                / 2f);
        String line = String.format(java.util.Locale.US,
                "TWIN RAILS · CYCLE %.3f · KEY %.3f R · TURNS 40/42/39",
                t, rho / seat[2]);
        float tw = paint.measureText(line);
        c.drawText(line, (w - tw) / 2f, h - 10f, paint);
    }

    private void drawStar(Canvas c, float cx, float cy,
                          double rOuter, double rInner, int points) {
        android.graphics.Path path = new android.graphics.Path();
        for (int k = 0; k < 2 * points; k++) {
            double r = k % 2 == 0 ? rOuter : rInner;
            double a = -Math.PI / 2.0 + k * Math.PI / points;
            float x = (float) (cx + r * Math.cos(a));
            float y = (float) (cy + r * Math.sin(a));
            if (k == 0) { path.moveTo(x, y); } else { path.lineTo(x, y); }
        }
        path.close();
        c.drawPath(path, paint);
    }
}
/*
 * =====================================================================
 * 93 — Live, Love, and let Love, Live.
 * =====================================================================
 */

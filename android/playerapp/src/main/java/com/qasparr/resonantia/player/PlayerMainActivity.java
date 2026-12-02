/*
 * =====================================================================
 * 93
 * RESONANTIA PLAYER — PlayerMainActivity.java — the player's face.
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
 * MECHANISM: every view is built in code (the eqapp's pattern — no
 * layout XML, so the hand build needs no resource compilation) and
 * every colour, size, and face is read from the active theme's mod
 * tables (Theme.java) — no seat is hard-skinned. The library is a
 * folder the founder grants once by the document-tree road; its
 * audio files are the queue. The readout pane at the foot is the
 * Vestigator surface: theme loads, decode formats, chain counters,
 * and every refusal print there, in the open.
 *
 * DOCTRINE: the face wears the MAGVS dress because the tables say
 * so, not because the code insists — drop another theme file in
 * the player's themes folder and the THEME control re-skins the
 * player from data. A theme that fails to parse is refused by
 * name in the readout and the standing theme keeps the seat.
 * =====================================================================
 */
package com.qasparr.resonantia.player;

import android.app.Activity;
import android.content.Intent;
import android.content.SharedPreferences;
import android.content.res.AssetManager;
import android.database.Cursor;
import android.graphics.Typeface;
import android.media.MediaMetadataRetriever;
import android.net.Uri;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.provider.DocumentsContract;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.widget.ArrayAdapter;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.ListView;
import android.widget.ScrollView;
import android.widget.SeekBar;
import android.widget.TextView;

import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.FileInputStream;
import java.io.InputStream;
import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.List;
import java.util.Random;

public final class PlayerMainActivity extends Activity
        implements PlaybackEngine.Listener {

    private static final int REQ_PICK_FOLDER = 93;
    private static final String PREFS = "resplayer";
    private static final String PREF_TREE = "libraryTreeUri";

    // The queue: one entry per audio document in the granted folder.
    // Stage A2 seats two more kinds: playlist files (.m3u/.cue) that
    // expand into the queue, and CUE tracks — virtual entries that
    // ride one audio file between startMs and endMs.
    private static final class Entry {
        static final int AUDIO = 0, M3U = 1, CUE = 2, CUE_TRACK = 3;
        final Uri uri;
        final String name;
        final int kind;
        final long startMs;   // CUE_TRACK: the seat in the file
        final long endMs;     // CUE_TRACK: the next seat, or -1
        Entry(Uri uri, String name, int kind, long startMs, long endMs) {
            this.uri = uri; this.name = name; this.kind = kind;
            this.startMs = startMs; this.endMs = endMs;
        }
        Entry(Uri uri, String name) { this(uri, name, AUDIO, 0, -1); }
        @Override public String toString() { return name; }
    }

    private Theme theme;                 // active theme (merged)
    private Theme bundledTheme;          // MAGVS, from assets
    private final List<Theme> themeRing = new ArrayList<Theme>();
    private int themeIndex = 0;
    private Typeface houseFace;

    private PlaybackEngine engine;
    private final List<Entry> queue = new ArrayList<Entry>();
    private final List<Entry> allAudio = new ArrayList<Entry>();
    private final List<Entry> allPlaylists = new ArrayList<Entry>();
    private boolean showingPlaylists = false;
    private ArrayAdapter<Entry> queueAdapter;
    private int currentIndex = -1;

    // Stage C seats: the visualizer — the sphere view and its
    // mapping law. The law is an activity field so a theme
    // rebuild (which re-strikes the face) never resets the
    // figure's state.
    private SphereVisualizerView vizView;
    private VisualizerLaw vizLaw;
    private Button vizButton;
    private boolean vizOn = true;

    // Stage B seats: the EQ surface — pole, pole gain, tilt.
    private Button eqButton;
    private SeekBar poleBar, gainBar, tiltBar;
    private TextView poleText, gainText, tiltText;
    private boolean eqOn = true;
    private double eqPole = 666.5, eqGainDb = 0.0, eqTiltDb = 0.0;

    // Stage D seats: the vocalizer surface — the on/off hand,
    // key + scale, strength, retune — and the figure hand that
    // seats the Twin Rails beside the Stage C sphere. The seat
    // ships OFF (a desk decision, printed in the build
    // instrument): the founder's hand seats it, with the
    // scope's conservative defaults standing in the surface —
    // strength 50%, retune 80 ms, chromatic over C.
    private Button vocButton, keyButton, scaleButton, figureButton;
    private SeekBar strengthBar, retuneBar;
    private TextView strengthText, retuneText, vocText;
    private boolean vocOn = false;
    private int vocRoot = 0;             // pitch class, 0 = C
    private int vocScale = 0;            // 0 chromatic, 1 major, 2 minor
    private static final String[] NOTE_NAMES = {
            "C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"};
    private static final String[] SCALE_NAMES = {
            "CHROMATIC", "MAJOR", "MINOR"};
    private static final int[] SCALE_MASKS = {0xFFF, 0xAB5, 0x5AD};

    // Stage A2 seats: A–B loop, transport speed, ReplayGain.
    private long abA = -1, abB = -1;
    private Button abButton, speedButton, rgButton, listsButton;
    private static final float[] SPEEDS = {1.0f, 0.5f, 0.75f, 1.25f, 1.5f, 2.0f};
    private int speedIndex = 0;
    private boolean rgEnabled = true;
    private final java.util.Map<Uri, Double> rgCache =
            new java.util.HashMap<Uri, Double>();
    private final java.util.Set<Uri> rgRead =
            new java.util.HashSet<Uri>();

    private TextView titleText, metaText, timeText, readoutText, themeText;
    private SeekBar seekBar;
    private Button playButton, repeatButton, shuffleButton, sleepButton;
    private boolean seeking = false;

    private enum Repeat { OFF, ALL, ONE }
    private Repeat repeat = Repeat.ALL;
    private boolean shuffle = false;
    private final Random rng = new Random();
    private int sleepMinutes = 0;
    private final Handler ui = new Handler(Looper.getMainLooper());
    private Runnable sleepRunnable;

    // -----------------------------------------------------------------

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        engine = new PlaybackEngine(this, this);
        loadThemes();
        seatVizLaw();
        buildUi();
        applyThemeToUi();
        restoreLibrary();
        ui.post(poll);
    }

    /** Stage C: seat the mapping law under the standing theme's
     *  visualizer table (floor/ceiling dB, attack, release, peak
     *  hold — read from the table, the printed fallbacks the
     *  shipped MAGVS values). The splash's hand-off (the
     *  founder's addition) births the law AT THE ROSE; a direct
     *  seat births it at the floor. */
    private void seatVizLaw() {
        double floorDb = -80.0, ceilingDb = 0.0;
        double attack = 1.0, release = 0.82;
        int peakHold = 18;
        if (theme != null) {
            floorDb = theme.numberToken("visualizer", "floorDb", floorDb);
            ceilingDb = theme.numberToken("visualizer", "ceilingDb",
                    ceilingDb);
            attack = theme.numberToken("visualizer", "smoothing.attack",
                    attack);
            release = theme.numberToken("visualizer", "smoothing.release",
                    release);
            peakHold = (int) theme.numberToken("visualizer",
                    "peakHoldFrames", peakHold);
        }
        boolean fromRose = getIntent() != null && getIntent()
                .getBooleanExtra(SplashActivity.EXTRA_FROM_ROSE, false);
        vizLaw = new VisualizerLaw(floorDb, ceilingDb, attack, release,
                peakHold, fromRose);
        pendingReadout.add("visualizer law seated: floor " + floorDb
                + " dB, ceiling " + ceilingDb + " dB, attack " + attack
                + ", release " + release + ", peak hold " + peakHold
                + (fromRose
                        ? " — born AT THE ROSE (the splash hand-off)"
                        : " — born at the floor"));
    }

    // ---------------- themes ----------------

    private String readAsset(String path) throws Exception {
        AssetManager am = getAssets();
        InputStream in = am.open(path);
        try {
            ByteArrayOutputStream bos = new ByteArrayOutputStream();
            byte[] buf = new byte[8192];
            int n;
            while ((n = in.read(buf)) > 0) { bos.write(buf, 0, n); }
            return bos.toString("UTF-8");
        } finally { in.close(); }
    }

    private void loadThemes() {
        themeRing.clear();
        try {
            bundledTheme = Theme.parse(readAsset("themes/magvs.json"));
            themeRing.add(bundledTheme);
        } catch (Exception e) {
            // The bundled theme failing is a build fault, printed raw.
            bundledTheme = null;
            pendingReadout.add("REFUSED bundled MAGVS theme: " + e.getMessage());
        }
        // External themes: files in the player's themes folder ride
        // over the bundled default seat by seat (the merge law).
        File dir = themesDir();
        if (dir != null) {
            File[] files = dir.listFiles();
            if (files != null) {
                for (File f : files) {
                    if (!f.getName().toLowerCase().endsWith(".json")) { continue; }
                    try {
                        String text = readFile(f);
                        Theme t = Theme.parse(text).over(bundledTheme);
                        themeRing.add(t);
                        pendingReadout.add("theme loaded from storage: "
                                + f.getName() + " -> " + t.name());
                    } catch (Exception e) {
                        pendingReadout.add("REFUSED theme " + f.getName()
                                + ": " + e.getMessage());
                    }
                }
            }
        }
        themeIndex = 0;
        theme = themeRing.isEmpty() ? null : themeRing.get(0);
        if (bundledTheme != null) {
            try {
                houseFace = Typeface.createFromAsset(getAssets(),
                        bundledTheme.stringToken("typeface", "asset"));
            } catch (Exception e) {
                pendingReadout.add("typeface asset refused: " + e.getMessage()
                        + " — platform face stands");
                houseFace = null;
            }
        }
    }

    private File themesDir() {
        File base = getExternalFilesDir(null);
        if (base == null) { return null; }
        File dir = new File(base, "themes");
        if (!dir.exists()) { dir.mkdirs(); }
        return dir;
    }

    private static String readFile(File f) throws Exception {
        FileInputStream in = new FileInputStream(f);
        try {
            ByteArrayOutputStream bos = new ByteArrayOutputStream();
            byte[] buf = new byte[8192];
            int n;
            while ((n = in.read(buf)) > 0) { bos.write(buf, 0, n); }
            return bos.toString("UTF-8");
        } finally { in.close(); }
    }

    private final List<String> pendingReadout = new ArrayList<String>();

    // ---------------- UI ----------------

    private int colour(String token, int fallback) {
        if (theme == null) { return fallback; }
        try { return theme.colourToken(token); }
        catch (Theme.ThemeError e) { return fallback; }
    }

    private TextView label(String text, float sizeSp, int colour) {
        TextView t = new TextView(this);
        t.setText(text);
        t.setTextSize(sizeSp);
        t.setTextColor(colour);
        if (houseFace != null) { t.setTypeface(houseFace); }
        return t;
    }

    private Button transportButton(String text) {
        Button b = new Button(this);
        b.setText(text);
        b.setTextColor(colour("accent.transport", 0xFFFFD700));
        b.setBackgroundColor(colour("field.ceiling", 0xFF1E0F38));
        if (houseFace != null) { b.setTypeface(houseFace); }
        return b;
    }

    private void buildUi() {
        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setPadding(24, 24, 24, 24);
        root.setBackgroundColor(colour("field.floor", 0xFF0B0614));

        TextView seal = label("TVRRIS VERITATIS", 11,
                colour("text.dim", 0xFF9A86B8));
        seal.setGravity(Gravity.CENTER);
        root.addView(seal);
        TextView title = label("RESONANTIA PLAYER", 22,
                colour("seal.gold", 0xFFFFD700));
        title.setGravity(Gravity.CENTER);
        root.addView(title);
        themeText = label("", 12, colour("text.dim", 0xFF9A86B8));
        themeText.setGravity(Gravity.CENTER);
        root.addView(themeText);

        titleText = label("(no track)", 16,
                colour("text.primary", 0xFFF2E7C9));
        root.addView(titleText);
        metaText = label("", 12, colour("text.dim", 0xFF9A86B8));
        root.addView(metaText);

        // Stage C: the visualizer — the prime-collapse sphere,
        // live during playback. A mode, not a must (the scope's
        // law): VIZ seats and lifts it; the audio never waits.
        vizView = new SphereVisualizerView(this);
        if (houseFace != null) { vizView.setFace(houseFace); }
        vizView.seatLaw(vizLaw);
        int vizHeight = (int) (330 * getResources()
                .getDisplayMetrics().density);
        root.addView(vizView, new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, vizHeight));
        vizView.setVisibility(vizOn ? View.VISIBLE : View.GONE);
        if (vizOn) { vizView.runLive(); }

        seekBar = new SeekBar(this);
        seekBar.setMax(1000);
        seekBar.setOnSeekBarChangeListener(new SeekBar.OnSeekBarChangeListener() {
            @Override public void onProgressChanged(SeekBar sb, int p, boolean user) {}
            @Override public void onStartTrackingTouch(SeekBar sb) { seeking = true; }
            @Override public void onStopTrackingTouch(SeekBar sb) {
                seeking = false;
                long dur = engine.durationMs();
                if (dur > 0) { engine.seekTo(dur * sb.getProgress() / 1000L); }
            }
        });
        root.addView(seekBar);
        timeText = label("0:00 / 0:00", 12, colour("text.dim", 0xFF9A86B8));
        root.addView(timeText);

        LinearLayout transport = new LinearLayout(this);
        transport.setOrientation(LinearLayout.HORIZONTAL);
        Button prev = transportButton("PREV");
        playButton = transportButton("PLAY");
        Button next = transportButton("NEXT");
        prev.setOnClickListener(v -> step(-1));
        playButton.setOnClickListener(v -> togglePlay());
        next.setOnClickListener(v -> step(1));
        LinearLayout.LayoutParams tp = new LinearLayout.LayoutParams(
                0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f);
        transport.addView(prev, tp);
        transport.addView(playButton, tp);
        transport.addView(next, tp);
        root.addView(transport);

        LinearLayout row2 = new LinearLayout(this);
        row2.setOrientation(LinearLayout.HORIZONTAL);
        Button library = transportButton("LIBRARY");
        Button themeBtn = transportButton("THEME");
        repeatButton = transportButton("REPEAT ALL");
        shuffleButton = transportButton("SHUFFLE OFF");
        sleepButton = transportButton("SLEEP OFF");
        library.setOnClickListener(v -> pickFolder());
        themeBtn.setOnClickListener(v -> cycleTheme());
        repeatButton.setOnClickListener(v -> cycleRepeat());
        shuffleButton.setOnClickListener(v -> {
            shuffle = !shuffle;
            shuffleButton.setText(shuffle ? "SHUFFLE ON" : "SHUFFLE OFF");
            readout("shuffle " + (shuffle ? "on" : "off"));
        });
        sleepButton.setOnClickListener(v -> cycleSleep());
        row2.addView(library, tp);
        row2.addView(themeBtn, tp);
        row2.addView(repeatButton, tp);
        row2.addView(shuffleButton, tp);
        row2.addView(sleepButton, tp);
        root.addView(row2);

        LinearLayout row3 = new LinearLayout(this);
        row3.setOrientation(LinearLayout.HORIZONTAL);
        listsButton = transportButton("FILES");
        abButton = transportButton("A-B OFF");
        speedButton = transportButton("SPEED 1.0");
        rgButton = transportButton("RG ON");
        listsButton.setOnClickListener(v -> toggleLists());
        abButton.setOnClickListener(v -> cycleAb());
        speedButton.setOnClickListener(v -> cycleSpeed());
        rgButton.setOnClickListener(v -> {
            rgEnabled = !rgEnabled;
            rgButton.setText(rgEnabled ? "RG ON" : "RG OFF");
            readout("ReplayGain " + (rgEnabled ? "on" : "off")
                    + " — applies at the next track seat");
        });
        row3.addView(listsButton, tp);
        row3.addView(abButton, tp);
        row3.addView(speedButton, tp);
        row3.addView(rgButton, tp);
        root.addView(row3);

        // Stage B: the EQ surface. Three sliders over the sworn
        // cascade: the pole (log, 100 Hz-4 kHz), the pole gain and
        // the tilt (-12..+12 dB each), under an on/off hand.
        LinearLayout eqRow = new LinearLayout(this);
        eqRow.setOrientation(LinearLayout.HORIZONTAL);
        eqButton = transportButton("EQ ON");
        eqButton.setOnClickListener(v -> {
            eqOn = !eqOn;
            eqButton.setText(eqOn ? "EQ ON" : "EQ OFF");
            applyEq();
            readout("EQ " + (eqOn ? "seated" : "lifted — the chain runs dry"));
        });
        eqRow.addView(eqButton, tp);
        vizButton = transportButton(vizOn ? "VIZ ON" : "VIZ OFF");
        vizButton.setOnClickListener(v -> {
            vizOn = !vizOn;
            vizButton.setText(vizOn ? "VIZ ON" : "VIZ OFF");
            if (vizView != null) {
                vizView.setVisibility(vizOn ? View.VISIBLE : View.GONE);
                if (vizOn) { vizView.runLive(); } else { vizView.stopLoop(); }
            }
            readout("visualizer " + (vizOn
                    ? "seated — the sphere stands over the queue"
                    : "lifted — the player runs dark, audio untouched"));
        });
        eqRow.addView(vizButton, tp);
        figureButton = transportButton("FIGURE SPHERE");
        figureButton.setOnClickListener(v -> {
            if (vizView == null) { return; }
            int nextMode = vizView.figureMode()
                    == SphereVisualizerView.FIGURE_SPHERE
                    ? SphereVisualizerView.FIGURE_RAILS
                    : SphereVisualizerView.FIGURE_SPHERE;
            vizView.setFigureMode(nextMode);
            figureButton.setText(nextMode
                    == SphereVisualizerView.FIGURE_RAILS
                    ? "FIGURE RAILS" : "FIGURE SPHERE");
            readout(nextMode == SphereVisualizerView.FIGURE_RAILS
                    ? "figure: the Twin Rails stand around the sphere "
                            + "— the sealed geometry, on the render's "
                            + "24-second clock"
                    : "figure: the prime-collapse sphere stands");
        });
        eqRow.addView(figureButton, tp);
        root.addView(eqRow);
        poleBar = eqSlider(0, 1000, 514);  // log seat of 666.5 Hz
        gainBar = eqSlider(0, 240, 120);
        tiltBar = eqSlider(0, 240, 120);
        poleText = eqLabel("");
        gainText = eqLabel("");
        tiltText = eqLabel("");
        root.addView(eqLine("POLE", poleBar, poleText));
        root.addView(eqLine("GAIN", gainBar, gainText));
        root.addView(eqLine("TILT", tiltBar, tiltText));
        SeekBar.OnSeekBarChangeListener eqListen =
                new SeekBar.OnSeekBarChangeListener() {
            @Override public void onProgressChanged(SeekBar bar,
                    int progress, boolean fromUser) {
                readEqSurface();
                applyEq();
            }
            @Override public void onStartTrackingTouch(SeekBar bar) {}
            @Override public void onStopTrackingTouch(SeekBar bar) {}
        };
        poleBar.setOnSeekBarChangeListener(eqListen);
        gainBar.setOnSeekBarChangeListener(eqListen);
        tiltBar.setOnSeekBarChangeListener(eqListen);
        readEqSurface();

        // Stage D: the vocalizer surface. Key + scale choose the
        // tones the correction may land on; PULL is the strength
        // (how far a detected pitch is drawn toward its tone,
        // the pull itself capped at ±100 cents by the seat's
        // law); RETUNE is the glide time of the correction,
        // floored by P-1's slew law on the native side.
        LinearLayout vocRow = new LinearLayout(this);
        vocRow.setOrientation(LinearLayout.HORIZONTAL);
        vocButton = transportButton("VOC OFF");
        vocButton.setOnClickListener(v -> {
            vocOn = !vocOn;
            vocButton.setText(vocOn ? "VOC ON" : "VOC OFF");
            applyVocalizer();
            readout(vocOn
                    ? "vocalizer seated — detector, correction under "
                            + "P-1's law, shifter; the whole signal "
                            + "rides with the voice (the limits stand "
                            + "below the surface)"
                    : "vocalizer lifted — the chain runs dry, bit-exact");
        });
        vocRow.addView(vocButton, tp);
        keyButton = transportButton("KEY C");
        keyButton.setOnClickListener(v -> {
            vocRoot = (vocRoot + 1) % 12;
            keyButton.setText("KEY " + NOTE_NAMES[vocRoot]);
            applyVocalizer();
            readout("vocalizer key: " + NOTE_NAMES[vocRoot]);
        });
        vocRow.addView(keyButton, tp);
        scaleButton = transportButton("CHROMATIC");
        scaleButton.setOnClickListener(v -> {
            vocScale = (vocScale + 1) % SCALE_NAMES.length;
            scaleButton.setText(SCALE_NAMES[vocScale]);
            applyVocalizer();
            readout("vocalizer scale: " + SCALE_NAMES[vocScale]);
        });
        vocRow.addView(scaleButton, tp);
        root.addView(vocRow);
        strengthBar = eqSlider(0, 100, 50);
        retuneBar = eqSlider(0, 300, 80);
        strengthText = eqLabel("");
        retuneText = eqLabel("");
        root.addView(eqLine("PULL", strengthBar, strengthText));
        root.addView(eqLine("RETUNE", retuneBar, retuneText));
        SeekBar.OnSeekBarChangeListener vocListen =
                new SeekBar.OnSeekBarChangeListener() {
            @Override public void onProgressChanged(SeekBar bar,
                    int progress, boolean fromUser) {
                readVocSurface();
                applyVocalizer();
            }
            @Override public void onStartTrackingTouch(SeekBar bar) {}
            @Override public void onStopTrackingTouch(SeekBar bar) {}
        };
        strengthBar.setOnSeekBarChangeListener(vocListen);
        retuneBar.setOnSeekBarChangeListener(vocListen);
        readVocSurface();
        // The standing limits, printed in the app itself (the
        // scope §III's order): what this seat is, and is not.
        TextView vocLimits = label("VOCALIZER — a listening instrument "
                + "with a correction hand. On a finished mix it bends "
                + "the whole signal with the voice; formants shift "
                + "with the pitch. It does not separate stems, and a "
                + "corrected playback is not the singer's performance.",
                10, colour("text.dim", 0xFF9A86B8));
        root.addView(vocLimits);
        vocText = label("", 11, colour("text.dim", 0xFF9A86B8));
        root.addView(vocText);

        ListView list = new ListView(this);
        queueAdapter = new ArrayAdapter<Entry>(this,
                android.R.layout.simple_list_item_1, queue);
        list.setAdapter(queueAdapter);
        list.setOnItemClickListener((parent, view, pos, id) -> {
            Entry e = queue.get(pos);
            if (e.kind == Entry.M3U || e.kind == Entry.CUE) {
                expandPlaylist(e);
            } else {
                playAt(pos);
            }
        });
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, 0, 1f);
        root.addView(list, lp);

        ScrollView scroll = new ScrollView(this);
        readoutText = new TextView(this);
        readoutText.setTextSize(10);
        readoutText.setTextColor(colour("text.dim", 0xFF9A86B8));
        readoutText.setTypeface(Typeface.MONOSPACE);
        scroll.addView(readoutText);
        LinearLayout.LayoutParams rp = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, 220);
        root.addView(scroll, rp);

        setContentView(root);
        for (String line : pendingReadout) { readout(line); }
        pendingReadout.clear();
        if (theme != null) {
            readout("theme standing: " + theme.name()
                    + " (table " + (themeIndex + 1) + " of "
                    + themeRing.size() + ")");
        }
    }

    private void applyThemeToUi() {
        if (themeText != null && theme != null) {
            themeText.setText("THEME: " + theme.name()
                    + " — the mod tables govern this face");
        }
    }

    private void readout(String line) {
        if (readoutText == null) { pendingReadout.add(line); return; }
        CharSequence old = readoutText.getText();
        String text = (old == null ? "" : old.toString());
        String[] lines = text.split("\n");
        StringBuilder sb = new StringBuilder();
        int from = Math.max(0, lines.length - 120);
        for (int i = from; i < lines.length; i++) {
            if (lines[i].length() > 0) { sb.append(lines[i]).append("\n"); }
        }
        sb.append(line);
        readoutText.setText(sb.toString());
    }

    // ---------------- library ----------------

    private void pickFolder() {
        Intent intent = new Intent(Intent.ACTION_OPEN_DOCUMENT_TREE);
        startActivityForResult(intent, REQ_PICK_FOLDER);
    }

    @Override
    protected void onActivityResult(int requestCode, int resultCode, Intent data) {
        super.onActivityResult(requestCode, resultCode, data);
        if (requestCode == REQ_PICK_FOLDER && resultCode == RESULT_OK
                && data != null && data.getData() != null) {
            Uri treeUri = data.getData();
            try {
                getContentResolver().takePersistableUriPermission(treeUri,
                        Intent.FLAG_GRANT_READ_URI_PERMISSION);
            } catch (Exception e) {
                readout("grant refused: " + e.getMessage());
            }
            SharedPreferences.Editor ed =
                    getSharedPreferences(PREFS, MODE_PRIVATE).edit();
            ed.putString(PREF_TREE, treeUri.toString());
            ed.apply();
            loadLibrary(treeUri);
        }
    }

    private void restoreLibrary() {
        String saved = getSharedPreferences(PREFS, MODE_PRIVATE)
                .getString(PREF_TREE, null);
        if (saved != null) {
            try { loadLibrary(Uri.parse(saved)); }
            catch (Exception e) {
                readout("library restore refused: " + e.getMessage());
            }
        } else {
            readout("no library granted yet — LIBRARY picks the folder");
        }
    }

    private void loadLibrary(Uri treeUri) {
        queue.clear();
        allAudio.clear();
        allPlaylists.clear();
        String treeId = DocumentsContract.getTreeDocumentId(treeUri);
        walk(treeUri, treeId, 0);
        Collections.sort(allAudio, Comparator.comparing(e -> e.name.toLowerCase()));
        Collections.sort(allPlaylists, Comparator.comparing(e -> e.name.toLowerCase()));
        queue.addAll(allAudio);
        showingPlaylists = false;
        queueAdapter.notifyDataSetChanged();
        readout("library: " + allAudio.size() + " audio files, "
                + allPlaylists.size() + " playlist sheets seated");
    }

    private void walk(Uri treeUri, String parentDocId, int depth) {
        if (depth > 4 || queue.size() >= 2000) { return; }
        Uri children = DocumentsContract.buildChildDocumentsUriUsingTree(
                treeUri, parentDocId);
        String[] cols = new String[]{
                DocumentsContract.Document.COLUMN_DOCUMENT_ID,
                DocumentsContract.Document.COLUMN_DISPLAY_NAME,
                DocumentsContract.Document.COLUMN_MIME_TYPE};
        Cursor c = null;
        try {
            c = getContentResolver().query(children, cols, null, null, null);
            if (c == null) { return; }
            while (c.moveToNext()) {
                String docId = c.getString(0);
                String name = c.getString(1);
                String mime = c.getString(2);
                if (DocumentsContract.Document.MIME_TYPE_DIR.equals(mime)) {
                    walk(treeUri, docId, depth + 1);
                } else if (isAudio(name, mime)) {
                    Uri docUri = DocumentsContract.buildDocumentUriUsingTree(
                            treeUri, docId);
                    allAudio.add(new Entry(docUri, name));
                } else if (isPlaylist(name)) {
                    Uri docUri = DocumentsContract.buildDocumentUriUsingTree(
                            treeUri, docId);
                    int kind = name.toLowerCase().endsWith(".cue")
                            ? Entry.CUE : Entry.M3U;
                    allPlaylists.add(new Entry(docUri, name, kind, 0, -1));
                }
            }
        } catch (Exception e) {
            readout("folder read refused at depth " + depth + ": "
                    + e.getMessage());
        } finally {
            if (c != null) { c.close(); }
        }
    }

    private static boolean isPlaylist(String name) {
        if (name == null) { return false; }
        String n = name.toLowerCase();
        return n.endsWith(".m3u") || n.endsWith(".m3u8") || n.endsWith(".cue");
    }

    private static boolean isAudio(String name, String mime) {
        if (mime != null && mime.startsWith("audio/")) { return true; }
        if (name == null) { return false; }
        String n = name.toLowerCase();
        return n.endsWith(".mp3") || n.endsWith(".flac") || n.endsWith(".ogg")
                || n.endsWith(".m4a") || n.endsWith(".wav") || n.endsWith(".opus")
                || n.endsWith(".aac");
    }

    // ---------------- transport law ----------------

    private void playAt(int index) {
        if (index < 0 || index >= queue.size()) { return; }
        currentIndex = index;
        Entry e = queue.get(index);
        titleText.setText(e.name);
        metaText.setText(describe(e.uri));
        abA = -1; abB = -1;
        abButton.setText("A-B OFF");
        applyReplayGain(e);
        engine.play(e.uri);
        applyEq();
        applyVocalizer();
        if (e.kind == Entry.CUE_TRACK && e.startMs > 0) {
            engine.seekTo(e.startMs);
        }
        playButton.setText("PAUSE");
        readout("playing seat " + (index + 1) + " of " + queue.size()
                + ": " + e.name);
    }

    /** The RG seat: read the track's ID3v2 TXXX gain once (cached),
     *  apply it at the chain's master gain, and print the figure.
     *  No tag, or RG off, seats unity gain — printed either way. */
    private void applyReplayGain(Entry e) {
        if (!rgEnabled) {
            NativeChain.setGain(1.0f);
            return;
        }
        if (!e.name.toLowerCase().endsWith(".mp3")) {
            NativeChain.setGain(1.0f);
            readout("RG: the seat reads ID3v2 — " + e.name
                    + " carries no seat here; unity gain");
            return;
        }
        Double db = rgCache.get(e.uri);
        if (!rgRead.contains(e.uri)) {
            rgRead.add(e.uri);
            db = readRgFromFile(e.uri);
            if (db != null) { rgCache.put(e.uri, db); }
        }
        if (db != null) {
            NativeChain.setGain(ReplayGain.dbToLinear(db));
            readout(String.format("RG: %+.2f dB applied at the master seat",
                    db));
        } else {
            NativeChain.setGain(1.0f);
            readout("RG: no REPLAYGAIN_TRACK_GAIN in " + e.name
                    + " — unity gain");
        }
    }

    private Double readRgFromFile(Uri uri) {
        try {
            InputStream in = getContentResolver().openInputStream(uri);
            if (in == null) { return null; }
            try {
                ByteArrayOutputStream bos = new ByteArrayOutputStream();
                byte[] buf = new byte[65536];
                int total = 0;
                int n;
                while (total < 512 * 1024
                        && (n = in.read(buf, 0,
                                Math.min(buf.length, 512 * 1024 - total))) > 0) {
                    bos.write(buf, 0, n);
                    total += n;
                }
                return ReplayGain.trackGainDb(bos.toByteArray());
            } finally { in.close(); }
        } catch (Exception ex) {
            readout("RG read refused: " + ex.getMessage());
            return null;
        }
    }

    // ---------------- Stage A2: playlists, A–B, speed ----------------

    private void toggleLists() {
        showingPlaylists = !showingPlaylists;
        queue.clear();
        queue.addAll(showingPlaylists ? allPlaylists : allAudio);
        listsButton.setText(showingPlaylists ? "LISTS" : "FILES");
        queueAdapter.notifyDataSetChanged();
        readout(showingPlaylists
                ? "playlist sheets in view — tap one to expand it"
                : "audio files in view");
    }

    /** Expand a playlist sheet into the queue. Entries resolve by
     *  file name against the granted library; anything the library
     *  does not hold is refused BY NAME in the readout. */
    private void expandPlaylist(Entry sheet) {
        String text;
        try {
            InputStream in = getContentResolver().openInputStream(sheet.uri);
            if (in == null) {
                readout("REFUSED playlist " + sheet.name + ": cannot open");
                return;
            }
            try {
                ByteArrayOutputStream bos = new ByteArrayOutputStream();
                byte[] buf = new byte[8192];
                int n;
                while ((n = in.read(buf)) > 0) { bos.write(buf, 0, n); }
                text = bos.toString("UTF-8");
            } finally { in.close(); }
        } catch (Exception ex) {
            readout("REFUSED playlist " + sheet.name + ": " + ex.getMessage());
            return;
        }
        java.util.Map<String, Entry> byName =
                new java.util.HashMap<String, Entry>();
        for (Entry a : allAudio) {
            byName.put(a.name.toLowerCase(), a);
        }
        List<Entry> expanded = new ArrayList<Entry>();
        if (sheet.kind == Entry.M3U) {
            PlaylistParser.Result<PlaylistParser.M3uItem> r =
                    PlaylistParser.parseM3u(text);
            for (String refusal : r.refusals) {
                readout("playlist line refused: " + refusal);
            }
            for (PlaylistParser.M3uItem item : r.items) {
                Entry hit = byName.get(item.fileName().toLowerCase());
                if (hit == null) {
                    readout("REFUSED playlist entry (not in library): "
                            + item.path);
                } else {
                    String label = item.title != null && !item.title.isEmpty()
                            ? item.title : hit.name;
                    expanded.add(new Entry(hit.uri, label));
                }
            }
        } else {
            PlaylistParser.Result<PlaylistParser.CueTrack> r =
                    PlaylistParser.parseCue(text);
            for (String refusal : r.refusals) {
                readout("cue line refused: " + refusal);
            }
            for (int i = 0; i < r.items.size(); i++) {
                PlaylistParser.CueTrack t = r.items.get(i);
                Entry hit = byName.get(t.file.toLowerCase());
                if (hit == null) {
                    readout("REFUSED cue file (not in library): " + t.file);
                    continue;
                }
                long end = (i + 1 < r.items.size()
                        && r.items.get(i + 1).file.equals(t.file))
                        ? r.items.get(i + 1).startMs : -1;
                String label = (t.title != null && !t.title.isEmpty())
                        ? t.title : ("Cue track " + (i + 1));
                expanded.add(new Entry(hit.uri, label + "  ·  " + hit.name,
                        Entry.CUE_TRACK, t.startMs, end));
            }
        }
        if (expanded.isEmpty()) {
            readout("playlist " + sheet.name + " expanded to nothing — "
                    + "the standing queue keeps its seat");
            return;
        }
        queue.clear();
        queue.addAll(expanded);
        showingPlaylists = false;
        listsButton.setText("FILES");
        currentIndex = -1;
        queueAdapter.notifyDataSetChanged();
        readout("playlist " + sheet.name + " expanded: " + expanded.size()
                + " seats in the queue");
    }

    private void cycleAb() {
        long pos = engine.positionMs();
        if (abA < 0) {
            abA = pos;
            abButton.setText("A SET — TAP FOR B");
            readout("A-B: A seated at " + fmtTime(abA));
        } else if (abB < 0) {
            if (pos > abA) {
                abB = pos;
                abButton.setText("A-B LOOPING");
                readout("A-B: B seated at " + fmtTime(abB) + " — looping");
            } else {
                readout("A-B refused: B must stand after A");
            }
        } else {
            abA = -1; abB = -1;
            abButton.setText("A-B OFF");
            readout("A-B cleared");
        }
    }

    private void cycleSpeed() {
        speedIndex = (speedIndex + 1) % SPEEDS.length;
        float r = SPEEDS[speedIndex];
        NativeChain.setRate(r);
        speedButton.setText("SPEED " + r);
        readout("transport rate " + r
                + " — speed and pitch ride together (the plain "
                + "transport gesture — not the vocalizer, whose "
                + "seat stands below)");
    }

    // ---------------- Stage B: the EQ surface ----------------

    private SeekBar eqSlider(int min, int max, int seat) {
        SeekBar bar = new SeekBar(this);
        bar.setMax(max - min);
        bar.setProgress(seat - min);
        return bar;
    }

    private TextView eqLabel(String text) {
        TextView t = new TextView(this);
        t.setText(text);
        t.setTextSize(12);
        return t;
    }

    private LinearLayout eqLine(String name, SeekBar bar, TextView value) {
        LinearLayout line = new LinearLayout(this);
        line.setOrientation(LinearLayout.HORIZONTAL);
        TextView label = eqLabel(name);
        label.setMinWidth(110);
        line.addView(label);
        line.addView(bar, new LinearLayout.LayoutParams(0,
                LinearLayout.LayoutParams.WRAP_CONTENT, 1f));
        value.setMinWidth(200);
        line.addView(value);
        return line;
    }

    /** Read the three sliders into the EQ state and print them. */
    private void readEqSurface() {
        double frac = poleBar.getProgress() / 1000.0;
        eqPole = 100.0 * Math.pow(40.0, frac);  // 100 Hz .. 4 kHz, log
        eqGainDb = (gainBar.getProgress() - 120) / 10.0;
        eqTiltDb = (tiltBar.getProgress() - 120) / 10.0;
        poleText.setText(String.format("%.0f Hz", eqPole));
        gainText.setText(String.format("%+.1f dB", eqGainDb));
        tiltText.setText(String.format("%+.1f dB", eqTiltDb));
    }

    /** Seat the cascade at the chain's current rate. Called on
     *  every surface change and at every track seat (the rate can
     *  change with the track; the design follows it). */
    private void applyEq() {
        NativeChain.setEq(eqPole, eqGainDb, eqTiltDb, eqOn);
    }

    // ---------------- Stage D: the vocalizer surface ----------------

    /** Read the two sliders into the vocalizer's figures and
     *  print them beside their seats. */
    private void readVocSurface() {
        strengthText.setText(strengthBar.getProgress() + " %");
        retuneText.setText(retuneBar.getProgress() + " ms");
    }

    /** Seat the vocalizer's parameters at the chain. Called on
     *  every surface change and at every track seat, as the EQ's
     *  design is — the parameters are the surface's, the law is
     *  the seat's (the pull's cap and the glide's floor stand on
     *  the native side, out of the surface's reach). */
    private void applyVocalizer() {
        NativeChain.setVocalizer(vocRoot, SCALE_MASKS[vocScale],
                strengthBar.getProgress() / 100.0,
                retuneBar.getProgress(), vocOn);
    }

    private String describe(Uri uri) {
        MediaMetadataRetriever mmr = new MediaMetadataRetriever();
        try {
            mmr.setDataSource(this, uri);
            String artist = mmr.extractMetadata(
                    MediaMetadataRetriever.METADATA_KEY_ARTIST);
            String album = mmr.extractMetadata(
                    MediaMetadataRetriever.METADATA_KEY_ALBUM);
            StringBuilder sb = new StringBuilder();
            if (artist != null) { sb.append(artist); }
            if (album != null) {
                if (sb.length() > 0) { sb.append(" — "); }
                sb.append(album);
            }
            return sb.toString();
        } catch (Exception e) {
            return "(tags unreadable: " + e.getMessage() + ")";
        } finally {
            try { mmr.release(); } catch (Exception ignored) {}
        }
    }

    private void togglePlay() {
        if (currentIndex < 0) {
            if (!queue.isEmpty()) { playAt(0); }
            return;
        }
        if (engine.isPlaying()) {
            engine.pause();
            playButton.setText("PLAY");
        } else {
            engine.resume();
            playButton.setText("PAUSE");
        }
    }

    private void step(int dir) {
        if (queue.isEmpty()) { return; }
        int next;
        if (shuffle && dir > 0) {
            next = rng.nextInt(queue.size());
        } else {
            next = currentIndex + dir;
            if (next < 0) { next = 0; }
            if (next >= queue.size()) {
                if (repeat == Repeat.ALL) { next = 0; }
                else { return; }
            }
        }
        playAt(next);
    }

    private void cycleRepeat() {
        switch (repeat) {
            case ALL: repeat = Repeat.ONE; repeatButton.setText("REPEAT ONE"); break;
            case ONE: repeat = Repeat.OFF; repeatButton.setText("REPEAT OFF"); break;
            default: repeat = Repeat.ALL; repeatButton.setText("REPEAT ALL"); break;
        }
        readout("repeat: " + repeat.name());
    }

    private void cycleTheme() {
        if (themeRing.size() <= 1) {
            readout("one theme table stands — drop .json themes in "
                    + "the player's themes folder to seat more");
            return;
        }
        themeIndex = (themeIndex + 1) % themeRing.size();
        theme = themeRing.get(themeIndex);
        // Rebuild the face under the new tables, then report on the
        // fresh readout (a line written to the old face is lost).
        buildUi();
        applyThemeToUi();
        queueAdapter.notifyDataSetChanged();
        readout("theme standing: " + theme.name() + " (table "
                + (themeIndex + 1) + " of " + themeRing.size() + ")");
    }

    private void cycleSleep() {
        int[] steps = {0, 15, 30, 60};
        int idx = 0;
        for (int i = 0; i < steps.length; i++) {
            if (steps[i] == sleepMinutes) { idx = i; }
        }
        sleepMinutes = steps[(idx + 1) % steps.length];
        sleepButton.setText(sleepMinutes == 0 ? "SLEEP OFF"
                : "SLEEP " + sleepMinutes + "M");
        if (sleepRunnable != null) { ui.removeCallbacks(sleepRunnable); }
        if (sleepMinutes > 0) {
            sleepRunnable = () -> {
                readout("sleep timer fired — the chain rests");
                engine.pause();
                playButton.setText("PLAY");
            };
            ui.postDelayed(sleepRunnable, sleepMinutes * 60000L);
            readout("sleep timer set: " + sleepMinutes + " minutes");
        }
    }

    // ---------------- engine listener ----------------

    @Override
    public void onEnded() {
        ui.post(() -> {
            readout("track ended — the queue law decides");
            if (repeat == Repeat.ONE && currentIndex >= 0) {
                playAt(currentIndex);
            } else {
                step(1);
            }
        });
    }

    @Override
    public void onError(String seat, String what) {
        ui.post(() -> readout("REFUSED at " + seat + ": " + what));
    }

    @Override
    public void onFormat(int sampleRate, int channels, long durationMs) {
        ui.post(() -> readout("decode: " + sampleRate + " Hz, "
                + channels + " ch, duration "
                + (durationMs > 0 ? fmtTime(durationMs) : "unknown")));
    }

    // ---------------- poll ----------------

    private final Runnable poll = new Runnable() {
        @Override public void run() {
            long pos = engine.positionMs();
            long dur = engine.durationMs();
            timeText.setText(fmtTime(pos) + " / "
                    + (dur > 0 ? fmtTime(dur) : "--:--"));
            if (!seeking && dur > 0) {
                seekBar.setProgress((int) (pos * 1000L / dur));
            }
            // Stage D: the vocalizer's weighing, printed live
            // while its seat stands (the Vestigator habit —
            // measured on the native side, never estimated here).
            if (vocText != null) {
                if (vocOn) {
                    float[] vs = NativeChain.vocalizerState();
                    if (vs != null && vs.length >= 5) {
                        vocText.setText(vs[4] > 0
                                ? String.format(java.util.Locale.US,
                                        "VOC %.1f → %.1f Hz · %+.0f cents "
                                                + "· clarity %.2f",
                                        vs[0], vs[1], vs[2], vs[3])
                                : "VOC listening — no pitch stands "
                                        + "(unvoiced passes uncorrected)");
                    }
                } else if (vocText.getText().length() > 0) {
                    vocText.setText("");
                }
            }
            // Stage A2 laws, judged on the position clock: a CUE
            // track ends at its seat; an A–B loop returns to A.
            if (engine.isPlaying() && currentIndex >= 0
                    && currentIndex < queue.size()) {
                Entry e = queue.get(currentIndex);
                if (e.kind == Entry.CUE_TRACK && e.endMs > 0
                        && pos >= e.endMs) {
                    readout("cue seat reached — the queue law decides");
                    if (repeat == Repeat.ONE) { playAt(currentIndex); }
                    else { step(1); }
                } else if (abB > 0 && pos >= abB) {
                    engine.seekTo(abA);
                }
            }
            ui.postDelayed(this, 500);
        }
    };

    private static String fmtTime(long ms) {
        if (ms < 0) { return "--:--"; }
        long s = ms / 1000;
        return (s / 60) + ":" + String.format("%02d", s % 60);
    }

    @Override
    protected void onPause() {
        super.onPause();
        if (vizView != null) { vizView.stopLoop(); }
    }

    @Override
    protected void onResume() {
        super.onResume();
        if (vizView != null && vizOn) { vizView.runLive(); }
    }

    @Override
    protected void onDestroy() {
        super.onDestroy();
        if (vizView != null) { vizView.stopLoop(); }
        engine.stop();
        ui.removeCallbacks(poll);
    }
}
/*
 * =====================================================================
 * 93 — Live, Love, and let Love, Live.
 * =====================================================================
 */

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
    private static final class Entry {
        final Uri uri;
        final String name;
        Entry(Uri uri, String name) { this.uri = uri; this.name = name; }
        @Override public String toString() { return name; }
    }

    private Theme theme;                 // active theme (merged)
    private Theme bundledTheme;          // MAGVS, from assets
    private final List<Theme> themeRing = new ArrayList<Theme>();
    private int themeIndex = 0;
    private Typeface houseFace;

    private PlaybackEngine engine;
    private final List<Entry> queue = new ArrayList<Entry>();
    private ArrayAdapter<Entry> queueAdapter;
    private int currentIndex = -1;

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
        buildUi();
        applyThemeToUi();
        restoreLibrary();
        ui.post(poll);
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

        ListView list = new ListView(this);
        queueAdapter = new ArrayAdapter<Entry>(this,
                android.R.layout.simple_list_item_1, queue);
        list.setAdapter(queueAdapter);
        list.setOnItemClickListener((parent, view, pos, id) -> playAt(pos));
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
        String treeId = DocumentsContract.getTreeDocumentId(treeUri);
        walk(treeUri, treeId, 0);
        Collections.sort(queue, Comparator.comparing(e -> e.name.toLowerCase()));
        queueAdapter.notifyDataSetChanged();
        readout("library: " + queue.size() + " audio files seated");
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
                    queue.add(new Entry(docUri, name));
                }
            }
        } catch (Exception e) {
            readout("folder read refused at depth " + depth + ": "
                    + e.getMessage());
        } finally {
            if (c != null) { c.close(); }
        }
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
        engine.play(e.uri);
        playButton.setText("PAUSE");
        readout("playing seat " + (index + 1) + " of " + queue.size()
                + ": " + e.name);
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
            ui.postDelayed(this, 500);
        }
    };

    private static String fmtTime(long ms) {
        if (ms < 0) { return "--:--"; }
        long s = ms / 1000;
        return (s / 60) + ":" + String.format("%02d", s % 60);
    }

    @Override
    protected void onDestroy() {
        super.onDestroy();
        engine.stop();
        ui.removeCallbacks(poll);
    }
}
/*
 * =====================================================================
 * 93 — Live, Love, and let Love, Live.
 * =====================================================================
 */

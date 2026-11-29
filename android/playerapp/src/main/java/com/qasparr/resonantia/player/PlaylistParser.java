/*
 * =====================================================================
 * 93
 * RESONANTIA PLAYER — PlaylistParser.java — .m3u/.m3u8 and .cue.
 * A Scientific Illuminist component of the Phone Road build (Stage A2).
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
 * MECHANISM: two plain-text parsers, pure Java, no Android seat —
 * the bench swears them against fixtures before the phone sees
 * them. The .m3u road reads #EXTINF durations/titles and bare
 * path lines (relative, absolute, or file:// — backslashes
 * normalized, since half the world's playlists were written on
 * Windows). The .cue road reads FILE / TRACK / INDEX 01 with
 * the cue sheet's own clock (mm:ss:ff at 75 frames per second)
 * and seats each track's start; a track's end is the next
 * track's start, which the caller closes against the file's
 * duration.
 *
 * DOCTRINE: a line the parser cannot seat is not silently
 * dropped — it is counted and named in the result's refusals,
 * and the Activity prints the refusals in the readout when a
 * playlist expands. What a playlist names and the library does
 * not hold is refused at expansion, by file name.
 * =====================================================================
 */
package com.qasparr.resonantia.player;

import java.util.ArrayList;
import java.util.List;

public final class PlaylistParser {

    public static final class M3uItem {
        public final String path;        // as written, normalized
        public final long durationSec;   // -1 when the sheet is silent
        public final String title;       // "" when the sheet is silent
        M3uItem(String path, long durationSec, String title) {
            this.path = path; this.durationSec = durationSec; this.title = title;
        }
        /** The trailing file name — the library resolution key. */
        public String fileName() {
            int slash = path.lastIndexOf('/');
            return slash >= 0 ? path.substring(slash + 1) : path;
        }
    }

    public static final class CueTrack {
        public final String file;        // the FILE the track rides
        public final long startMs;       // INDEX 01 on the cue clock
        public final String title;
        public final String performer;
        CueTrack(String file, long startMs, String title, String performer) {
            this.file = file; this.startMs = startMs;
            this.title = title; this.performer = performer;
        }
    }

    public static final class Result<T> {
        public final List<T> items = new ArrayList<T>();
        public final List<String> refusals = new ArrayList<String>();
    }

    private PlaylistParser() {}

    // ---------------- .m3u / .m3u8 ----------------

    public static Result<M3uItem> parseM3u(String text) {
        Result<M3uItem> out = new Result<M3uItem>();
        long pendingDur = -1;
        String pendingTitle = "";
        String[] lines = text.split("\r\n|\r|\n");
        for (String raw : lines) {
            String line = raw.trim();
            if (line.isEmpty()) { continue; }
            if (line.startsWith("#EXTINF:")) {
                String rest = line.substring("#EXTINF:".length());
                int comma = rest.indexOf(',');
                if (comma < 0) {
                    out.refusals.add("EXTINF without a comma: " + line);
                    continue;
                }
                try {
                    pendingDur = Long.parseLong(rest.substring(0, comma).trim());
                } catch (NumberFormatException nfe) {
                    out.refusals.add("EXTINF with an unreadable duration: " + line);
                    pendingDur = -1;
                }
                pendingTitle = rest.substring(comma + 1).trim();
                continue;
            }
            if (line.startsWith("#")) { continue; }  // other directives ride past
            String path = line.replace('\\', '/');
            if (path.startsWith("file://")) {
                path = path.substring("file://".length());
                // file:///x and file://host/x both seat at their path.
                if (!path.startsWith("/")) {
                    int slash = path.indexOf('/');
                    path = slash >= 0 ? path.substring(slash) : path;
                }
                try {
                    path = java.net.URLDecoder.decode(path, "UTF-8");
                } catch (Exception ignored) {
                    // An undecodable escape leaves the path as written;
                    // resolution will refuse it by name if it misses.
                }
            }
            out.items.add(new M3uItem(path, pendingDur, pendingTitle));
            pendingDur = -1;
            pendingTitle = "";
        }
        return out;
    }

    // ---------------- .cue ----------------

    /** The cue clock: mm:ss:ff, 75 frames per second — exact ms. */
    static long cueTimeMs(String token) {
        String[] parts = token.split(":");
        if (parts.length != 3) { return -1; }
        try {
            long mm = Long.parseLong(parts[0]);
            long ss = Long.parseLong(parts[1]);
            long ff = Long.parseLong(parts[2]);
            return ((mm * 60) + ss) * 1000L + (ff * 1000L) / 75L;
        } catch (NumberFormatException nfe) {
            return -1;
        }
    }

    private static String cueQuoted(String line) {
        int a = line.indexOf('"');
        int b = line.lastIndexOf('"');
        return (a >= 0 && b > a) ? line.substring(a + 1, b) : "";
    }

    public static Result<CueTrack> parseCue(String text) {
        Result<CueTrack> out = new Result<CueTrack>();
        String currentFile = "";
        String albumPerformer = "";
        String trackTitle = "";
        String trackPerformer = "";
        boolean inTrack = false;
        String[] lines = text.split("\r\n|\r|\n");
        for (String raw : lines) {
            String line = raw.trim();
            if (line.isEmpty()) { continue; }
            if (line.startsWith("FILE ")) {
                currentFile = cueQuoted(line);
                inTrack = false;
            } else if (line.startsWith("TRACK ")) {
                inTrack = true;
                trackTitle = "";
                trackPerformer = "";
            } else if (line.startsWith("TITLE ")) {
                if (inTrack) { trackTitle = cueQuoted(line); }
            } else if (line.startsWith("PERFORMER ")) {
                if (inTrack) { trackPerformer = cueQuoted(line); }
                else { albumPerformer = cueQuoted(line); }
            } else if (line.startsWith("INDEX 01 ")) {
                String token = line.substring("INDEX 01 ".length()).trim();
                long start = cueTimeMs(token);
                if (start < 0) {
                    out.refusals.add("INDEX 01 with an unreadable time: " + line);
                    continue;
                }
                if (currentFile.isEmpty()) {
                    out.refusals.add("track before any FILE: " + line);
                    continue;
                }
                String who = !trackPerformer.isEmpty()
                        ? trackPerformer : albumPerformer;
                out.items.add(new CueTrack(currentFile, start, trackTitle, who));
            }
        }
        return out;
    }
}
/*
 * =====================================================================
 * 93 — Live, Love, and let Love, Live.
 * =====================================================================
 */

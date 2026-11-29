/*
 * =====================================================================
 * 93
 * RESONANTIA PLAYER — Theme.java — the mod-table resolver.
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
 * MECHANISM: a theme is one JSON file of tables under a single
 * "theme" object (the scope's §VII skeleton: colours / geometry /
 * visualizer / canon, with typeface and the seats' own behaviour
 * heads joining at their stages). This class parses the file with
 * the house Json parser, and resolves tokens for the seats:
 *   - colours: "#RRGGBB" paints, or the lawful word "canon" (the
 *     bar takes its colour from the canon table — resolved by
 *     hueForPitchClass, never by a second copy of the canon);
 *   - numbers: read as double from whichever table names them.
 * A theme dropped over the bundled MAGVS default MERGES: its
 * tables override the default's seat by seat, so a hand theme may
 * change one colour and inherit the rest. A token missing from
 * both themes refuses BY NAME (ThemeError) — the UI prints the
 * refusal; nothing is silently invented.
 *
 * DOCTRINE — THE CANON: the note→colour canon lives in the canon
 * table and nowhere else. hueForPitchClass reads the table's own
 * numbers (fieldHz, baseHue.C, hueStepDeg, wheel). The shipped
 * default table carries the scope §VI desk proposal — hue by the
 * circle of fifths, 30° per step, C at 0° — at CONSTRUCTED tier,
 * marked in the table itself as awaiting the founder's pen. His
 * ruling, whenever it lands, is an edit to four numbers in a
 * table; this code does not change.
 * =====================================================================
 */
package com.qasparr.resonantia.player;

import java.util.Map;

public final class Theme {

    /** A token refusal, named (which token, in which theme). */
    public static final class ThemeError extends Exception {
        ThemeError(String msg) { super(msg); }
    }

    private final Map<String, Object> root;   // the "theme" object
    private final Theme base;                  // merged beneath, or null

    private Theme(Map<String, Object> root, Theme base) {
        this.root = root;
        this.base = base;
    }

    /** Parse one theme file's text into a Theme standing alone. */
    @SuppressWarnings("unchecked")
    public static Theme parse(String jsonText) throws Json.JsonError, ThemeError {
        Object doc = Json.parse(jsonText);
        if (!(doc instanceof Map)) {
            throw new ThemeError("theme file's root is not an object");
        }
        Object theme = ((Map<String, Object>) doc).get("theme");
        if (!(theme instanceof Map)) {
            throw new ThemeError("theme file carries no \"theme\" table");
        }
        return new Theme((Map<String, Object>) theme, null);
    }

    /** This theme standing over a base theme (the bundled default). */
    public Theme over(Theme baseTheme) {
        return new Theme(this.root, baseTheme);
    }

    public String name() {
        Object n = lookup("name");
        return n instanceof String ? (String) n : "(unnamed theme)";
    }

    /** Raw lookup: this theme first, then the base beneath it. */
    private Object lookup(String key) {
        if (root.containsKey(key)) { return root.get(key); }
        return base != null ? base.lookup(key) : null;
    }

    /** A sub-table ("colours", "canon", ...) as a raw map, or null. */
    @SuppressWarnings("unchecked")
    private Map<String, Object> table(String tableName) {
        Object t = lookup(tableName);
        return t instanceof Map ? (Map<String, Object>) t : null;
    }

    /** A token within a table: this theme's table first; if the
     *  seat is absent there, the base theme's same table answers —
     *  the merge is seat by seat WITHIN each table, so a hand theme
     *  that names one colour inherits the table's other colours. */
    private Object token(String tableName, String token) {
        Map<String, Object> t = table(tableName);
        if (t != null && t.containsKey(token)) { return t.get(token); }
        return base != null ? base.token(tableName, token) : null;
    }

    /** A string token, or a refusal naming it. */
    public String stringToken(String tableName, String token) throws ThemeError {
        Object v = token(tableName, token);
        if (v instanceof String) { return (String) v; }
        throw new ThemeError("token " + tableName + "." + token
                + " missing or not a string in theme " + name());
    }

    /** A numeric token, or a refusal naming it. */
    public double numberToken(String tableName, String token) throws ThemeError {
        Object v = token(tableName, token);
        if (v instanceof Double) { return ((Double) v).doubleValue(); }
        throw new ThemeError("token " + tableName + "." + token
                + " missing or not a number in theme " + name());
    }

    /** A numeric token with a printed fallback (the fallback is law,
     *  stated at the call site, never a silent invention). */
    public double numberToken(String tableName, String token, double fallback) {
        Object v = token(tableName, token);
        return v instanceof Double ? ((Double) v).doubleValue() : fallback;
    }

    /**
     * A colour token resolved to an Android ARGB int. "#RRGGBB" and
     * "#AARRGGBB" are paints. The word "canon" is lawful only where a
     * pitch class is in hand — this overload refuses it by name; the
     * visualizer calls colourForPitchClass instead.
     */
    public int colourToken(String token) throws ThemeError {
        String v = stringToken("colours", token);
        if ("canon".equals(v) || v.startsWith("canon@")) {
            throw new ThemeError("colour token colours." + token
                    + " is \"canon\" — it resolves per pitch class, "
                    + "not as a flat paint");
        }
        return parseColour(v, token);
    }

    static int parseColour(String v, String tokenForError) throws ThemeError {
        try {
            String hex = v.startsWith("#") ? v.substring(1) : v;
            long argb = Long.parseLong(hex, 16);
            if (hex.length() == 6) { argb |= 0xFF000000L; }
            return (int) argb;
        } catch (NumberFormatException nfe) {
            throw new ThemeError("colour '" + v + "' (token " + tokenForError
                    + ") is not a hex paint");
        }
    }

    // -----------------------------------------------------------------
    // THE CANON — read from the canon table, nowhere else.
    // -----------------------------------------------------------------

    /** Fifths index by pitch class, the scope §VI table read
     *  directly: around the wheel stand C G D A E B F# Db Ab Eb
     *  Bb F at indices 0..11; a pitch class's index is its seat in
     *  that order (Db and C# share the seat at 7, as the scope's
     *  table prints the flat name). */
    private static final int[] FIFTHS_INDEX_BY_PC = {
        // C  C#   D  Eb   E   F  F#   G  Ab   A  Bb   B
           0,  7,   2,  9,   4, 11,  6,   1,  8,   3, 10,   5
    };

    /** The house field the canon computes pitches against (Hz of A4). */
    public double fieldHz() {
        return numberToken("canon", "fieldHz", 432.0);
    }

    /** Hue in degrees [0,360) for a pitch class 0..11, from the table. */
    public double hueForPitchClass(int pitchClass) throws ThemeError {
        String wheel = stringToken("canon", "wheel");
        if (!"fifths".equals(wheel)) {
            throw new ThemeError("canon.wheel '" + wheel
                    + "' is not a wheel this build knows (fifths stands)");
        }
        double base = numberToken("canon", "baseHue.C");
        double step = numberToken("canon", "hueStepDeg");
        int idx = FIFTHS_INDEX_BY_PC[((pitchClass % 12) + 12) % 12];
        double hue = (base + step * idx) % 360.0;
        return hue < 0 ? hue + 360.0 : hue;
    }

    /** Centre frequency of a MIDI note at the canon's field. */
    public double noteFreqHz(int midi) {
        double a4 = fieldHz();
        return a4 * Math.pow(2.0, (midi - 69) / 12.0);
    }
}
/*
 * =====================================================================
 * 93 — Live, Love, and let Love, Live.
 * =====================================================================
 */

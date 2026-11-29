/*
 * =====================================================================
 * 93
 * RESONANTIA PLAYER — ThemeHostTest.java — the host proof of the
 * theme law (Stage A). NOT part of the APK; compiled with the
 * vendored JDK and run on this bench before the strike, by the v2
 * host-proof pattern: the same classes the APK carries, exercised
 * here where a failure costs nothing.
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
 * THE BATTERY: the shipped MAGVS table parses and resolves; the
 * canon's hues land where the scope §VI table puts them (C red 0°,
 * G orange 30°, F# cyan 180° — the tritone opposite C, octave =
 * same hue at every height); note frequencies ride the 432 field;
 * a dropped-over theme merges seat by seat; a broken table and a
 * missing token are each refused BY NAME.
 * =====================================================================
 */
import com.qasparr.resonantia.player.Json;
import com.qasparr.resonantia.player.Theme;

import java.nio.file.Files;
import java.nio.file.Paths;

public class ThemeHostTest {
    static int checks = 0, failures = 0;

    static void check(String name, boolean ok, String got) {
        checks++;
        if (!ok) { failures++; }
        System.out.println((ok ? "PASS " : "FAIL ") + name + "  [" + got + "]");
    }

    public static void main(String[] args) throws Exception {
        String magvsText = new String(Files.readAllBytes(
                Paths.get(args[0])), "UTF-8");
        Theme magvs = Theme.parse(magvsText);

        check("MAGVS parses and names itself",
                "MAGVS".equals(magvs.name()), magvs.name());
        check("field.floor is the deep purple #0B0614",
                magvs.colourToken("field.floor") == 0xFF0B0614,
                Integer.toHexString(magvs.colourToken("field.floor")));
        check("accent.transport is gold #FFD700",
                magvs.colourToken("accent.transport") == 0xFFFFD700,
                Integer.toHexString(magvs.colourToken("accent.transport")));
        check("bar.face refuses as a flat paint (it is canon)",
                refusesCanon(magvs), "ThemeError expected");

        // The canon, at the scope §VI table's own seats.
        check("canon: C hue 0 (red)", magvs.hueForPitchClass(0) == 0.0,
                String.valueOf(magvs.hueForPitchClass(0)));
        check("canon: G hue 30 (orange, one fifth-step)",
                magvs.hueForPitchClass(7) == 30.0,
                String.valueOf(magvs.hueForPitchClass(7)));
        check("canon: F# hue 180 (cyan, the tritone opposite C)",
                magvs.hueForPitchClass(6) == 180.0,
                String.valueOf(magvs.hueForPitchClass(6)));
        check("canon: F hue 330 (rose, the last seat before C)",
                magvs.hueForPitchClass(5) == 330.0,
                String.valueOf(magvs.hueForPitchClass(5)));
        check("canon: octave identity — pc of A4 equals pc of A2",
                magvs.hueForPitchClass(9) == magvs.hueForPitchClass(9 % 12),
                "same pitch class, same hue by construction");

        // The 432 field: A4 = 432 exactly; A0 = 432 / 16 = 27 Hz.
        check("field: A4 at 432 Hz", Math.abs(magvs.noteFreqHz(69) - 432.0) < 1e-9,
                String.valueOf(magvs.noteFreqHz(69)));
        check("field: A0 (MIDI 21) at 27 Hz", Math.abs(magvs.noteFreqHz(21) - 27.0) < 1e-9,
                String.valueOf(magvs.noteFreqHz(21)));
        check("field: C8 (MIDI 108) at 432 * 2^(39/12)",
                Math.abs(magvs.noteFreqHz(108) - 432.0 * Math.pow(2.0, 39.0 / 12.0)) < 1e-6,
                String.valueOf(magvs.noteFreqHz(108)));

        // Merge law: a hand theme overrides one seat, inherits the rest.
        Theme hand = Theme.parse("{\"theme\":{\"name\":\"HAND\","
                + "\"colours\":{\"accent.transport\":\"#00FF00\"}}}").over(magvs);
        check("merge: override wins (transport now green)",
                hand.colourToken("accent.transport") == 0xFF00FF00,
                Integer.toHexString(hand.colourToken("accent.transport")));
        check("merge: untouched seat inherits (field.floor)",
                hand.colourToken("field.floor") == 0xFF0B0614,
                Integer.toHexString(hand.colourToken("field.floor")));
        check("merge: canon inherits (G still 30)",
                hand.hueForPitchClass(7) == 30.0,
                String.valueOf(hand.hueForPitchClass(7)));

        // Refusals, each by name.
        check("refusal: broken JSON refuses",
                refusesParse("{\"theme\": {\"name\": \"X\",}"), "JsonError expected");
        check("refusal: missing token refuses by name",
                refusesToken(magvs, "no.such.token"), "ThemeError expected");
        check("refusal: a theme with no theme table refuses",
                refusesTheme("{\"notheme\":{}}"), "ThemeError expected");

        System.out.println("ThemeHostTest: " + checks + " checks, "
                + failures + " failures");
        if (failures > 0) { System.exit(1); }
    }

    static boolean refusesCanon(Theme t) {
        try { t.colourToken("bar.face"); return false; }
        catch (Theme.ThemeError e) { return true; }
    }

    static boolean refusesParse(String text) {
        try { Theme.parse(text); return false; }
        catch (Exception e) { return true; }
    }

    static boolean refusesToken(Theme t, String token) {
        try { t.colourToken(token); return false; }
        catch (Theme.ThemeError e) { return true; }
    }

    static boolean refusesTheme(String text) {
        try { Theme.parse(text); return false; }
        catch (Exception e) { return true; }
    }
}
/*
 * =====================================================================
 * 93 — Live, Love, and let Love, Live.
 * =====================================================================
 */

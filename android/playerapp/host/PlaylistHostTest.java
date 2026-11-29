/*
 * =====================================================================
 * 93
 * RESONANTIA PLAYER — PlaylistHostTest.java — the host proof of
 * the Stage A2 parsers (.m3u/.m3u8, .cue) and the ReplayGain tag
 * seat. NOT part of the APK; run on the vendored JVM before the
 * strike, by the v2 host-proof pattern.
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
 * THE BATTERY: an .m3u with EXTINF, a Windows path, a file://
 * line, and a broken EXTINF (refused by name); a .cue sheet whose
 * INDEX times land on the cue clock's exact milliseconds; an
 * ID3v2.3 tag built byte by byte in this file carrying a TXXX
 * REPLAYGAIN_TRACK_GAIN of -7.03 dB, read back to the cent; a
 * file with no tag reads null (no RG seat), never a guess.
 * =====================================================================
 */
import com.qasparr.resonantia.player.PlaylistParser;
import com.qasparr.resonantia.player.ReplayGain;

import java.io.ByteArrayOutputStream;

public class PlaylistHostTest {
    static int checks = 0, failures = 0;

    static void check(String name, boolean ok, String got) {
        checks++;
        if (!ok) { failures++; }
        System.out.println((ok ? "PASS " : "FAIL ") + name + "  [" + got + "]");
    }

    public static void main(String[] args) throws Exception {
        // ---------------- .m3u ----------------
        String m3u = "#EXTM3U\n"
                + "#EXTINF:187,Artist — First Song\n"
                + "music/first.mp3\n"
                + "#EXTINF:-1,Second\n"
                + "C:\\Music\\second.flac\n"
                + "file:///storage/emulated/0/Music/third%20song.ogg\n"
                + "#EXTINF:abc,Broken\n"
                + "fourth.mp3\n";
        PlaylistParser.Result<PlaylistParser.M3uItem> m =
                PlaylistParser.parseM3u(m3u);
        check("m3u seats 4 items", m.items.size() == 4,
                String.valueOf(m.items.size()));
        check("m3u EXTINF duration + title ride the first item",
                m.items.get(0).durationSec == 187
                        && "Artist — First Song".equals(m.items.get(0).title),
                m.items.get(0).durationSec + " / " + m.items.get(0).title);
        check("m3u windows path normalized to slashes",
                "C:/Music/second.flac".equals(m.items.get(1).path),
                m.items.get(1).path);
        check("m3u file:// path decoded",
                "/storage/emulated/0/Music/third song.ogg"
                        .equals(m.items.get(2).path),
                m.items.get(2).path);
        check("m3u fileName is the resolution key",
                "first.mp3".equals(m.items.get(0).fileName()),
                m.items.get(0).fileName());
        check("m3u broken EXTINF refused by name, item still seats",
                m.refusals.size() == 1 && m.items.get(3).durationSec == -1,
                m.refusals.toString());

        // ---------------- .cue ----------------
        String cue = "PERFORMER \"The House\"\n"
                + "TITLE \"One File, Three Tracks\"\n"
                + "FILE \"album.wav\" WAVE\n"
                + "  TRACK 01 AUDIO\n"
                + "    TITLE \"Opening\"\n"
                + "    INDEX 01 00:00:00\n"
                + "  TRACK 02 AUDIO\n"
                + "    TITLE \"Middle\"\n"
                + "    INDEX 01 03:25:50\n"
                + "  TRACK 03 AUDIO\n"
                + "    TITLE \"Close\"\n"
                + "    INDEX 01 07:00:37\n";
        PlaylistParser.Result<PlaylistParser.CueTrack> c =
                PlaylistParser.parseCue(cue);
        check("cue seats 3 tracks on album.wav",
                c.items.size() == 3 && "album.wav".equals(c.items.get(0).file),
                c.items.size() + " tracks");
        check("cue track 1 starts at 0",
                c.items.get(0).startMs == 0, String.valueOf(c.items.get(0).startMs));
        // 03:25:50 -> (3*60+25) s + 50/75 s = 205 s + 666.67 ms -> 205666 ms (int div)
        check("cue track 2 start on the cue clock (205666 ms)",
                c.items.get(1).startMs == 205666,
                String.valueOf(c.items.get(1).startMs));
        // 07:00:37 -> 420 s + 37*1000/75 = 420000 + 493 = 420493
        check("cue track 3 start on the cue clock (420493 ms)",
                c.items.get(2).startMs == 420493,
                String.valueOf(c.items.get(2).startMs));
        check("cue titles and album performer ride the tracks",
                "Middle".equals(c.items.get(1).title)
                        && "The House".equals(c.items.get(1).performer),
                c.items.get(1).title + " / " + c.items.get(1).performer);

        // ---------------- ReplayGain ----------------
        byte[] tag = buildId3WithRg(-7.03);
        Double gain = ReplayGain.trackGainDb(tag);
        check("RG: TXXX track gain read to the cent",
                gain != null && Math.abs(gain - (-7.03)) < 1e-9,
                String.valueOf(gain));
        check("RG: -7.03 dB is linear 0.4453",
                Math.abs(ReplayGain.dbToLinear(-7.03) - 0.4453) < 0.001,
                String.valueOf(ReplayGain.dbToLinear(-7.03)));
        check("RG: no tag -> null (no seat), never a guess",
                ReplayGain.trackGainDb(new byte[]{1, 2, 3}) == null,
                "null");
        byte[] tagNoRg = buildId3WithTxxx("COMMENT", "hello");
        check("RG: a TXXX that is not RG reads null",
                ReplayGain.trackGainDb(tagNoRg) == null, "null");

        System.out.println("PlaylistHostTest: " + checks + " checks, "
                + failures + " failures");
        if (failures > 0) { System.exit(1); }
    }

    /** An ID3v2.3 head carrying one TXXX frame, built byte by byte. */
    static byte[] buildId3WithRg(double db) throws Exception {
        return buildId3WithTxxx("REPLAYGAIN_TRACK_GAIN",
                String.format("%.2f dB", db));
    }

    static byte[] buildId3WithTxxx(String desc, String value) throws Exception {
        ByteArrayOutputStream frame = new ByteArrayOutputStream();
        frame.write(3);  // UTF-8 encoding byte
        frame.write(desc.getBytes("UTF-8"));
        frame.write(0);
        frame.write(value.getBytes("UTF-8"));
        byte[] payload = frame.toByteArray();

        ByteArrayOutputStream tag = new ByteArrayOutputStream();
        tag.write(new byte[]{'I', 'D', '3', 3, 0, 0});
        int tagBody = 10 + payload.length;
        // synchsafe size of the frame region
        tag.write((tagBody >> 21) & 0x7F);
        tag.write((tagBody >> 14) & 0x7F);
        tag.write((tagBody >> 7) & 0x7F);
        tag.write(tagBody & 0x7F);
        tag.write(new byte[]{'T', 'X', 'X', 'X'});
        tag.write((payload.length >> 24) & 0xFF);
        tag.write((payload.length >> 16) & 0xFF);
        tag.write((payload.length >> 8) & 0xFF);
        tag.write(payload.length & 0xFF);
        tag.write(new byte[]{0, 0});  // frame flags
        tag.write(payload);
        // A little audio-looking tail the reader must not need.
        tag.write(new byte[]{(byte) 0xFF, (byte) 0xFB, 0, 0, 0, 0});
        return tag.toByteArray();
    }
}
/*
 * =====================================================================
 * 93 — Live, Love, and let Love, Live.
 * =====================================================================
 */

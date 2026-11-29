/*
 * =====================================================================
 * 93
 * RESONANTIA PLAYER — ReplayGain.java — the RG tag seat for MP3.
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
 * MECHANISM: ReplayGain lives in an MP3's ID3v2 tag as a TXXX
 * frame named REPLAYGAIN_TRACK_GAIN (value like "-7.03 dB"), the
 * tag the house's own mp3tags law already writes and reads on the
 * Python side. This seat reads the tag's head bytes (the caller
 * supplies up to the first 512 KiB of the file), walks the v2.3 /
 * v2.4 frame table, and returns the track gain in dB — or null,
 * printed as "no RG seat", when the file carries none. Pure Java
 * over a byte array: the bench swears it against a synthetic tag
 * built byte by byte in the host battery.
 *
 * DOCTRINE: the gain a tag asks for is applied at the chain's
 * master-gain seat and PRINTED in the readout per track — quiet
 * tracks are made honest out loud, not by stealth. A malformed
 * tag yields null and a printed refusal, never a guessed gain.
 * =====================================================================
 */
package com.qasparr.resonantia.player;

import java.io.UnsupportedEncodingException;

public final class ReplayGain {

    private ReplayGain() {}

    /** Track gain in dB from an ID3v2 head, or null when unseated. */
    public static Double trackGainDb(byte[] head) {
        if (head == null || head.length < 10) { return null; }
        if (head[0] != 'I' || head[1] != 'D' || head[2] != '3') { return null; }
        int version = head[3] & 0xFF;
        if (version < 3 || version > 4) { return null; }
        // Tag size is synchsafe (7 bits per byte) in the header.
        int tagSize = ((head[6] & 0x7F) << 21) | ((head[7] & 0x7F) << 14)
                | ((head[8] & 0x7F) << 7) | (head[9] & 0x7F);
        int end = Math.min(head.length, 10 + tagSize);
        int pos = 10;
        // An extended header (flag 0x40) is skipped by its own size.
        if ((head[5] & 0x40) != 0) {
            if (pos + 4 > end) { return null; }
            int ext = version == 4
                    ? synchsafe(head, pos)
                    : (int) u32(head, pos);
            pos += version == 4 ? ext : 4 + ext;
        }
        while (pos + 10 <= end) {
            String id = ascii(head, pos, 4);
            if (id.charAt(0) == 0) { break; }  // padding
            long size = version == 4 ? synchsafe(head, pos + 4)
                    : u32(head, pos + 4);
            if (size <= 0 || pos + 10 + size > end + 10) {
                // A frame claiming more than the tag holds: refuse.
                if (pos + 10 + size > head.length) { return null; }
            }
            if ("TXXX".equals(id)) {
                Double gain = readTxxx(head, pos + 10,
                        (int) Math.min(size, end - (pos + 10)));
                if (gain != null) { return gain; }
            }
            pos += 10 + (int) size;
        }
        return null;
    }

    private static long u32(byte[] b, int off) {
        return ((b[off] & 0xFFL) << 24) | ((b[off + 1] & 0xFFL) << 16)
                | ((b[off + 2] & 0xFFL) << 8) | (b[off + 3] & 0xFFL);
    }

    private static int synchsafe(byte[] b, int off) {
        return ((b[off] & 0x7F) << 21) | ((b[off + 1] & 0x7F) << 14)
                | ((b[off + 2] & 0x7F) << 7) | (b[off + 3] & 0x7F);
    }

    private static String ascii(byte[] b, int off, int len) {
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < len; i++) { sb.append((char) (b[off + i] & 0xFF)); }
        return sb.toString();
    }

    /** One TXXX frame: encoding byte, description, NUL, value.
     *  Returns the dB when the description is the RG track gain. */
    private static Double readTxxx(byte[] b, int off, int len) {
        if (len < 2 || off + len > b.length) { return null; }
        int encoding = b[off] & 0xFF;
        String charset;
        int termLen;
        switch (encoding) {
            case 0: charset = "ISO-8859-1"; termLen = 1; break;
            case 1: charset = "UTF-16"; termLen = 2; break;
            case 2: charset = "UTF-16BE"; termLen = 2; break;
            case 3: charset = "UTF-8"; termLen = 1; break;
            default: return null;
        }
        int descEnd = -1;
        for (int i = off + 1; i + termLen <= off + len; i++) {
            boolean zero = true;
            for (int k = 0; k < termLen; k++) {
                if (b[i + k] != 0) { zero = false; break; }
            }
            if (zero && (termLen == 1 || ((i - (off + 1)) % 2 == 0))) {
                descEnd = i;
                break;
            }
        }
        if (descEnd < 0) { return null; }
        try {
            String desc = new String(b, off + 1, descEnd - (off + 1), charset);
            if (!"REPLAYGAIN_TRACK_GAIN".equalsIgnoreCase(desc.trim())) {
                return null;
            }
            int vOff = descEnd + termLen;
            int vLen = (off + len) - vOff;
            if (vLen <= 0) { return null; }
            String value = new String(b, vOff, vLen, charset).trim();
            value = value.replace("dB", "").replace("DB", "").trim();
            return Double.valueOf(value);
        } catch (UnsupportedEncodingException | NumberFormatException e) {
            return null;
        }
    }

    /** dB to the chain's linear master gain. */
    public static float dbToLinear(double db) {
        return (float) Math.pow(10.0, db / 20.0);
    }
}
/*
 * =====================================================================
 * 93 — Live, Love, and let Love, Live.
 * =====================================================================
 */

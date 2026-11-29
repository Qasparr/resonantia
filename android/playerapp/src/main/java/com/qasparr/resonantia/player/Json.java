/*
 * =====================================================================
 * 93
 * RESONANTIA PLAYER — Json.java — a small self-contained JSON parser.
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
 * MECHANISM: a recursive-descent parser for the JSON the theme
 * tables are written in — objects, arrays, strings (with the
 * standard escapes and four-hex-digit unicode escapes), numbers
 * (read as double), booleans,
 * null. It depends on nothing outside java.lang / java.util, so the
 * theme law that rides on it is testable on any JVM, this bench's
 * included — the scope's "parses everywhere with zero dependency"
 * made true of the player's own code, not only of the format.
 *
 * DOCTRINE: a malformed table is refused BY NAME — the parser
 * throws JsonError carrying the offset and the offending seat, and
 * the theme loader prints the refusal in the readout rather than
 * half-applying a broken skin. No silent repairs, no guessed
 * values: a table that cannot be read cannot skin the player.
 * =====================================================================
 */
package com.qasparr.resonantia.player;

import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

public final class Json {

    /** A parse refusal, named at its seat (offset + what stood there). */
    public static final class JsonError extends Exception {
        JsonError(String msg) { super(msg); }
    }

    private final String text;
    private int pos;

    private Json(String text) { this.text = text; this.pos = 0; }

    /** Parse a whole document; trailing matter after the value refuses. */
    public static Object parse(String text) throws JsonError {
        Json j = new Json(text);
        j.skipWs();
        Object v = j.readValue();
        j.skipWs();
        if (j.pos != j.text.length()) {
            throw new JsonError("trailing matter at offset " + j.pos);
        }
        return v;
    }

    private void skipWs() {
        while (pos < text.length()) {
            char c = text.charAt(pos);
            if (c == ' ' || c == '\t' || c == '\n' || c == '\r') { pos++; }
            else { break; }
        }
    }

    private char peek() throws JsonError {
        if (pos >= text.length()) {
            throw new JsonError("unexpected end of table at offset " + pos);
        }
        return text.charAt(pos);
    }

    private Object readValue() throws JsonError {
        char c = peek();
        switch (c) {
            case '{': return readObject();
            case '[': return readArray();
            case '"': return readString();
            case 't': expect("true"); return Boolean.TRUE;
            case 'f': expect("false"); return Boolean.FALSE;
            case 'n': expect("null"); return null;
            default:
                if (c == '-' || (c >= '0' && c <= '9')) { return readNumber(); }
                throw new JsonError("unexpected character '" + c
                        + "' at offset " + pos);
        }
    }

    private void expect(String word) throws JsonError {
        if (!text.startsWith(word, pos)) {
            throw new JsonError("expected '" + word + "' at offset " + pos);
        }
        pos += word.length();
    }

    private Map<String, Object> readObject() throws JsonError {
        Map<String, Object> out = new LinkedHashMap<String, Object>();
        pos++; // '{'
        skipWs();
        if (peek() == '}') { pos++; return out; }
        while (true) {
            skipWs();
            if (peek() != '"') {
                throw new JsonError("object key must be a string at offset " + pos);
            }
            String key = readString();
            skipWs();
            if (peek() != ':') {
                throw new JsonError("expected ':' after key '" + key
                        + "' at offset " + pos);
            }
            pos++;
            skipWs();
            out.put(key, readValue());
            skipWs();
            char c = peek();
            if (c == ',') { pos++; continue; }
            if (c == '}') { pos++; return out; }
            throw new JsonError("expected ',' or '}' at offset " + pos);
        }
    }

    private List<Object> readArray() throws JsonError {
        List<Object> out = new ArrayList<Object>();
        pos++; // '['
        skipWs();
        if (peek() == ']') { pos++; return out; }
        while (true) {
            skipWs();
            out.add(readValue());
            skipWs();
            char c = peek();
            if (c == ',') { pos++; continue; }
            if (c == ']') { pos++; return out; }
            throw new JsonError("expected ',' or ']' at offset " + pos);
        }
    }

    private String readString() throws JsonError {
        StringBuilder sb = new StringBuilder();
        pos++; // opening quote
        while (true) {
            if (pos >= text.length()) {
                throw new JsonError("unterminated string at offset " + pos);
            }
            char c = text.charAt(pos++);
            if (c == '"') { return sb.toString(); }
            if (c == '\\') {
                if (pos >= text.length()) {
                    throw new JsonError("dangling escape at offset " + pos);
                }
                char e = text.charAt(pos++);
                switch (e) {
                    case '"': sb.append('"'); break;
                    case '\\': sb.append('\\'); break;
                    case '/': sb.append('/'); break;
                    case 'b': sb.append('\b'); break;
                    case 'f': sb.append('\f'); break;
                    case 'n': sb.append('\n'); break;
                    case 'r': sb.append('\r'); break;
                    case 't': sb.append('\t'); break;
                    case 'u':
                        if (pos + 4 > text.length()) {
                            throw new JsonError("short \\u escape at offset " + pos);
                        }
                        String hex = text.substring(pos, pos + 4);
                        try {
                            sb.append((char) Integer.parseInt(hex, 16));
                        } catch (NumberFormatException nfe) {
                            throw new JsonError("bad \\u escape '" + hex
                                    + "' at offset " + pos);
                        }
                        pos += 4;
                        break;
                    default:
                        throw new JsonError("unknown escape '\\" + e
                                + "' at offset " + (pos - 1));
                }
            } else {
                sb.append(c);
            }
        }
    }

    private Double readNumber() throws JsonError {
        int start = pos;
        if (peek() == '-') { pos++; }
        while (pos < text.length()) {
            char c = text.charAt(pos);
            if ((c >= '0' && c <= '9') || c == '.' || c == 'e' || c == 'E'
                    || c == '+' || c == '-') { pos++; }
            else { break; }
        }
        String num = text.substring(start, pos);
        try {
            return Double.valueOf(num);
        } catch (NumberFormatException nfe) {
            throw new JsonError("bad number '" + num + "' at offset " + start);
        }
    }
}
/*
 * =====================================================================
 * 93 — Live, Love, and let Love, Live.
 * =====================================================================
 */

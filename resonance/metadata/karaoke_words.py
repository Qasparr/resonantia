# 93
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
"""resonance/metadata/karaoke_words.py -- word-level karaoke timing.

MECHANISM: the line seat (karaoke.py) knew lines only. Enhanced
LRC carries word tags inline: [mm:ss.xx]<mm:ss.xx>word <mm:ss.xx>
word. This module parses that form (and plain LRC as fallback,
words untimed), and answers word_at(t) / progress(t) as pure
functions of time -- no clock, no network, no terminal, same
discipline as karaoke.py. Inputs: LRC text. Outputs: WordTrack.
Tolerances: malformed tags are skipped and counted in
parse_report, never guessed; a word's end is the next word's
start, the line end, or +2.0 s for a final untimed tail.

DOCTRINE: timing is data, not interpretation. Where the source
has no word timing, this module says so (timed=False) instead
of fabricating a sweep.
"""
import bisect
import re

__all__ = ["Word", "WordTrack", "parse_enhanced_lrc"]

_LINE = re.compile(r"\[(\d+):(\d+(?:\.\d+)?)\]")
_WORD = re.compile(r"<(\d+):(\d+(?:\.\d+)?)>")


class Word:
    __slots__ = ("start_s", "end_s", "text", "line_index", "timed")

    def __init__(self, start_s, end_s, text, line_index, timed=True):
        self.start_s, self.end_s = float(start_s), float(end_s)
        self.text, self.line_index, self.timed = text, line_index, timed

    def __repr__(self):
        return f"Word({self.start_s:.2f}-{self.end_s:.2f}, {self.text!r})"


class WordTrack:
    """Sorted words with time lookup; pure function of t."""

    def __init__(self, words, parse_report=None):
        self.words = sorted(words, key=lambda w: w.start_s)
        self._starts = [w.start_s for w in self.words]
        self.parse_report = parse_report or {}

    def word_at(self, t):
        """Index of current word at t, -1 before the first."""
        return bisect.bisect_right(self._starts, float(t)) - 1

    def progress(self, t):
        """(word_index, fraction_through_word 0..1) at t."""
        i = self.word_at(t)
        if i < 0:
            return (-1, 0.0)
        w = self.words[i]
        span = max(w.end_s - w.start_s, 1e-9)
        return (i, min(max((float(t) - w.start_s) / span, 0.0), 1.0))

    def render_terminal(self, t):
        """Current line with the current word bracketed. Pure."""
        i = self.word_at(t)
        if i < 0 or not self.words:
            return "[intro]" if self.words else "[no synced lyrics]"
        line = self.words[i].line_index
        parts = [f"[{w.text}]" if j == i else w.text
                 for j, w in enumerate(self.words)
                 if w.line_index == line]
        return " ".join(parts)


def parse_enhanced_lrc(text):
    """Parse enhanced or plain LRC text into a WordTrack."""
    words, skipped, timed_lines, plain_lines = [], 0, 0, 0
    line_index = -1
    for raw in str(text).splitlines():
        m = _LINE.search(raw)
        if not m:
            if raw.strip():
                skipped += 1
            continue
        line_start = int(m.group(1)) * 60 + float(m.group(2))
        body = raw[m.end():]
        tags = list(_WORD.finditer(body))
        line_index += 1
        if tags:
            timed_lines += 1
            for k, tag in enumerate(tags):
                start = int(tag.group(1)) * 60 + float(tag.group(2))
                end_body = tags[k + 1].start() if k + 1 < len(tags) else len(body)
                word_text = body[tag.end():end_body].strip()
                if not word_text:
                    skipped += 1
                    continue
                end = (int(tags[k + 1].group(1)) * 60 +
                       float(tags[k + 1].group(2))
                       if k + 1 < len(tags) else start + 2.0)
                words.append(Word(start, max(end, start), word_text,
                                  line_index, timed=True))
        else:
            plain_lines += 1
            # MECHANISM: plain LRC -- words share the line start and
            # are marked untimed; no sweep is fabricated.
            for word_text in body.split():
                words.append(Word(line_start, line_start + 2.0,
                                  word_text, line_index, timed=False))
    report = {"timed_lines": timed_lines, "plain_lines": plain_lines,
              "skipped": skipped, "words": len(words),
              "word_timing": "attested in source" if timed_lines
              else "absent -- line timing only, marked untimed"}
    return WordTrack(words, report)


# 93 — Live, Love, and let Love, Live.

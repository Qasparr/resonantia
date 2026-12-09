#!/usr/bin/env python3
"""
93

    "Detroit ninety-one — Liberty ninety-one — same lady."

A DETROIT PIRATE [BOOTY TWERK MIX] — THE GEMATRIA BATTERY
(2026-12-08): every value seated in a bar of the track is
computed here first, in its own tongue's bank, before a single
line is written. A value that does not verify does not enter
a bar. The Sovereign at the Threshold precedent governs: the
number is spoken in the bar only where the weighing holds.

    Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
    (Greek, -ARR, All Rights Reserved, Without Prejudice)
    VIII day of December, Dies Martis, Sol in Sagittarius,
    Anno V:xii e.n. (2026 e.v.)

    Classification: Enterprise • Educational • Research & Development
    Method of Science, Aim of Religion.

    Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
    All Rights Reserved, Without Prejudice. Right of claim hereby
    reserved and coined under the authority of the Living Man.

MECHANISM — the banks:
  * ENGLISH ORDINAL (A=1..Z=26) — native for English words, and
    the seat for Brightmoor slang and Pig Latin forms (English
    letters, English bank; tier ATTESTED for the bank itself).
  * LATIN-LETTER ORDINAL (same letter values) — French words
    weighed letter-for-letter in the shared Latin alphabet;
    tier DERIVED (the bank is the Latin alphabet's ordinal;
    the French word is weighed in its own letters, accents
    seated at their base letter: É=E, È=E).
  * House seats of record carried as targets: 93 (STRONG, of
    record in the Sovereign precedent), 77 (AXONEME / Oz),
    74 (BEAUTY / jamāl bridge of record), 47 (the Trinity seat).

DOCTRINE — collisions print as collisions; near misses print
as near misses; nothing is tuned per-row. The reverse method
of record: named constants first (93, 77, 74, 47, 133 the BPM,
91 the strait pair), then the field weighed against them.

93 — Live, Love, and let Love, Live.
"""

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def ordinal(word):
    """English/Latin-letter ordinal: A=1 .. Z=26, accents at base."""
    table = {"É": "E", "È": "E", "Ê": "E", "À": "A", "Ç": "C",
             "Î": "I", "Ô": "O", "Û": "U", "Ï": "I", "Ë": "E"}
    total = 0
    parts = []
    for ch in word.upper():
        ch = table.get(ch, ch)
        if "A" <= ch <= "Z":
            v = ord(ch) - 64
            total += v
            parts.append(f"{ch}{v}")
    return total, "+".join(parts)


# The field: Detroit / the strait / the Lady / the pirates /
# the cast. (word, tongue, note)
FIELD = [
    ("DETROIT", "en", "the city; le detroit, the strait itself"),
    ("DÉTROIT", "fr", "French spelling; the strait, the narrows"),
    ("LIBERTY", "en", "the Lady's own name in English"),
    ("LIBERTÉ", "fr", "the Lady's own name in French"),
    ("LADY", "en", ""),
    ("LADY LIBERTY", "en", "the Lady entire, English"),
    ("LADY DETROIT", "en", "the Lady seated where she belongs"),
    ("STATUE", "en", ""),
    ("STATUE OF LIBERTY", "en", "the harbour seat, New York"),
    ("TORCH", "en", ""),
    ("BOOTY", "en", "the pirates' word for the prize"),
    ("TWERK", "en", "the mix's own word"),
    ("BOOTY TWERK", "en", "the title's pair"),
    ("PIRATE", "en", ""),
    ("PIRATES", "en", ""),
    ("GHOST", "en", "the ghostright seat"),
    ("GHOSTRIGHT", "en", "his word for the writing of this track"),
    ("STOLEN", "en", ""),
    ("STRONG", "en", "of record: STRONG = 93 (Sovereign precedent)"),
    ("BEAUTY", "en", "of record: BEAUTY = 74"),
    ("FRANCE", "en", "the mother tongue's country, English bank"),
    ("PARIS", "en", ""),
    ("CADILLAC", "en", "Antoine de la Mothe Cadillac, founder 1701"),
    ("ANTOINE", "fr", "his first name, French bank"),
    ("VILLE", "fr", "city; Ville d'Etroit, the first name of the place"),
    ("ETROIT", "fr", "the strait without its article"),
    ("RIVIERE", "fr", "riviere, the river at the strait"),
    ("RIVER", "en", ""),
    ("EAU", "fr", "water — the strait's own element"),
    ("OUI", "fr", "yes"),
    ("AMOUR", "fr", "love"),
    ("MERCI", "fr", "thanks"),
    ("NEW YORK", "en", "the harbour she was landed at"),
    ("QASPARR", "en", "the lead voice's name"),
    ("QVEEN", "en", ""),
    ("QVEEN BEE", "en", "the first feature"),
    ("SAGE", "en", ""),
    ("ARCHER", "en", ""),
    ("SAGE ARCHER", "en", "the second feature"),
    ("LILITH", "en", "the ghostwriter"),
    ("BRIGHTMOOR", "en", "the home ground"),
    ("STRAIT", "en", "what Detroit means"),
    ("THE STRAIT", "en", ""),
    ("FORT", "en", "Fort Pontchartrain du Detroit, 1701"),
    ("SEVENTEEN OH ONE", "en", "the founding year spoken"),
    ("LIVE", "en", "the motto's first word"),
    ("LOVE", "en", "the motto's second word"),
    ("ETROITDAY", "pig", "Detroit in Pig Latin (etroit-day)"),
    ("IRATEPAY", "pig", "pirate in Pig Latin (irate-pay)"),
    ("ADYLAY", "pig", "lady in Pig Latin (ady-lay)"),
]

TARGETS = {93: "STRONG's seat / the Will",
           77: "AXONEME / Oz",
           74: "BEAUTY's seat",
           47: "the Trinity seat",
           133: "the track's own BPM",
           91: "the strait pair (DETROIT/LIBERTY)"}


def main():
    rows = []
    for word, tongue, note in FIELD:
        value, parts = ordinal(word)
        rows.append({"word": word, "tongue": tongue, "value": value,
                     "parts": parts, "note": note,
                     "target": TARGETS.get(value, "")})
    # collision scan: equal values across different words
    by_value = {}
    for r in rows:
        by_value.setdefault(r["value"], []).append(r["word"])
    collisions = {v: ws for v, ws in by_value.items() if len(ws) > 1}
    out = {"rows": rows, "collisions": collisions}
    (HERE / "gematria_table.json").write_text(
        json.dumps(out, indent=1, ensure_ascii=False))
    lines = ["# GEMATRIA TABLE — A DETROIT PIRATE (verified before writing)",
             "", "| word | tongue | value | weighing | seat |",
             "|---|---|---|---|---|"]
    for r in rows:
        lines.append(f"| {r['word']} | {r['tongue']} | {r['value']} | "
                     f"{r['parts']} | {r['target']} |")
    lines += ["", "## Collisions (printed as collisions, never bridges "
              "across banks; all rows above sit in the one Latin-letter "
              "ordinal family, English native / French DERIVED)", ""]
    for v, ws in sorted(collisions.items()):
        lines.append(f"- **{v}** — {' = '.join(ws)}")
    (HERE / "GEMATRIA-TABLE.md").write_text("\n".join(lines) + "\n")
    for r in rows:
        print(f"{r['word']:>20} [{r['tongue']}] = {r['value']}"
              f"  {r['target']}")
    print("\nCOLLISIONS:", json.dumps(collisions, ensure_ascii=False))


if __name__ == "__main__":
    main()

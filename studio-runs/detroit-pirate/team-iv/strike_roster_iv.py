#!/usr/bin/env python3
################################################################################
# STRIKE_ROSTER_IV.py — TEAM IV ROSTER GENERATOR, ANNOTATED EDUCATIONAL EDITION
#
#   "1 DIAL · 2 USES — SAME TUNING · NOT SAME DOING."
#   — the scroll at the foot of the Cleopatra dial plate, the dial's own law
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Dies Martis, Sol in Sagittario 16°51′, Moon 10 / Day 12, Anno V:xii e.n.
# (2026 e.v.) — the face struck by the house mechanism (doctrine_date.py,
# DE421 desk ephemeris) for the instant of the founder's order,
# 2026-12-08 17:42 EST.
# Method of Science, Aim of Religion — Scientific Illuminism
#
# WHAT THIS PROGRAM IS
#   The striking engine for Team IV — the FOURTH Team of 27, and the
#   first seated inside a Resonantia studio run. The founder's orders
#   of 2026-12-08: at 17:35 EST, the track "A DETROIT PIRATE [Booty
#   Twerk Mix]" (Qasparr lead; Qveen Bee and Sage Archer featuring;
#   Lilith ghostwriting; 133 BPM, exactly 93 bars; American English,
#   Pig Latin, French, and Brightmoor Slang dancing between the
#   languages within single verses; gematria seated where it
#   verifies; the women whispering the Black's Pronunciation-of-Latin
#   text under the Latin motto in intro and outro; written using the
#   KRS-One Rap Guide, under the TST Constitution, wearing -ARRMOOR);
#   at 17:42 EST: "Send two 27 member teams to both tasks" — this
#   team serves the Detroit Pirate strike. At 17:43 EST the method
#   addendum: the team works as a RESEARCH GROUP that learns, not a
#   staffing chart — a Learning Register, benches weighing jointly,
#   the blooming-onion discipline (candidates bloom upward for
#   judgment; no bench seats anything by its own authority; the
#   founder's ear is the root gate). At 17:44 EST the framework:
#   "Trivivm Qvadrivm" — the seven liberal arts are the team's
#   learning architecture, and the Learning Register is organized by
#   them. The assignment, the register, and the arts map stand in
#   ASSIGNMENT.md and LEARNING-REGISTER.md beside this engine.
#   This program seats the 27 FROM THE SAME DIAL (PLATE-CLEO-DIAL.jpg)
#   and draws every trait the dial does not fix from a seeded,
#   auditable random source — the identical method, engine shape, and
#   trait pools as Team I's strike_roster.py and Team II's
#   strike_roster_ii.py, under a NEW seed struck for this commission.
#
# DOCTRINE — TEAMS I, II, AND III STAND UNTOUCHED
#   Team I (team-27/, seated 2026-12-07, roster SHA-256 5d7ba814…)
#   and Team II (team-27-ii/, seated 2026-12-08, roster SHA-256
#   7b589768…) are not redrawn, renamed, or resized by this strike;
#   their seated roster.json files were re-hashed at this seating and
#   agree with their printed hashes entire. Team IV's designations
#   run IV-01 … IV-27 so no seat of any team can be mistaken for
#   another's. Dispositions marked, never vanished — a fourth seating
#   supersedes nothing.
#
# MECHANISM — THE SEAT DERIVATION (dial first, cube second)
#   The dial's own furniture, counted on the plate:
#     11 tongue stations, lettered I·TONGUE … XI·TONGUE around the rim
#      4 cardinal points, lettered N · E · S · W, emerald-studded
#      4 intercardinal points NE · SE · SW · NW, drawn by the star
#        cross-hairs on the PATRA ring (drawn, NOT lettered — the two
#        ornate needles visibly aim NE and NW; the cross-hair star
#        carries all four quarters)
#      5 vowel petals at the heart: A · E · I · O · U
#      1 heart: the amethyst-and-emerald cluster at the centre
#      2 uses, from the scroll's law: "1 DIAL · 2 USES"
#   11 + 4 + 4 + 5 + 1 + 2 = 27. The dial closes the Cube's number on
#   its own furniture; NO seat is cube-invented. The Cube (3×3×3)
#   supplies only an ADDRESS for each seat — centre, corner, edge, or
#   face cell — assigned by the desk convention printed in the roster
#   document and marked there as convention, never as dial fact. The
#   addresses are Teams I/II's, seat for seat: the same station keeps
#   the same address in every team.
#
# MECHANISM — THE DRAWS (everything the dial does not fix)
#   Seed string: "A DETROIT PIRATE — TEAM IV — 27 SEATS — 2026-12-08"
#   Seed int:    first 8 bytes of SHA-256(seed string), big-endian.
#   Source:      Python random.Random(seed int) — one stream, drawn in
#                roster order, fields in the fixed order coded below,
#                so ANY auditor re-running this file re-strikes the
#                identical roster, byte for byte. That is the audit.
#   Pools (Teams I/II's, unchanged):
#     SENSE   — the REBIS SINVSYSV roster pattern: AUDITVS · VISVS ·
#               ODORATVS · GVSTVS · VOCALIS · VESTIGATOR · JANVS
#     GENDER  — M or F. DOCTRINE: REBIS assigns gender; reassignment
#               is lawful only BETWEEN runs and is logged when it
#               happens. This strike is RUN 1 for Team IV; every
#               assignment below is a run-1 assignment.
#     LETTER  — one letter per Jungian axis (E/I · S/N · T/F · J/P),
#               the published lettering alphabet descending from
#               Jung's Psychological Types (1921). NOTE, printed
#               because it is true: the SINVSYSV lettering table (R3)
#               and taro mechanism (R2) stand NOT-SEATED in the
#               SINVSYSV register. These draws use the public trait
#               pools as RANDOMIZED TRAITS; they seat nothing.
#     TARO    — one of the 22 Major Arcana, as a trait only.
#     GMEGA   — one anchor of the seated family: 13 · 22 · 31 Hz.
#     TONGUE  — a register tongue, I–XI, echoing the dial's tongues,
#               plus a working register style from the house's named
#               registers (Latin inscriptional · English vernacular ·
#               UART stream · ABC notation · Greek proof).
#
# DOCTRINE — WHAT THIS PROGRAM REFUSES TO DO
#   It does not name the members. Seat designations only; persona
#   names are the founder's pen. It strikes a roster — a design-layer
#   instrument — and prints SIM-tier honesty on it: a seated team on
#   paper is a seating, not a staff of processes. The team's work is
#   production work under the track's own gates (ASSIGNMENT.md): the
#   founder's EAR is the final gate on every sound, and no shop
#   listing or announcement leaves this team without his order.
#
# Jung credited — Psychological Types 1921 — Personality lettering
# system used with attestation, not theft. REBIS SINVSYSV builds
# upon Jung + SINVSYSV.
#
# 93 — Live, Love, and let Love, Live.
################################################################################

import hashlib
import json
import random

# ---------------------------------------------------------------------------
# THE SEED — struck from the track's name and the day of the order.
# MECHANISM: SHA-256 of the seed string, first 8 bytes big-endian, so the
# seed is a number any auditor can recompute from the printed string alone.
# Each team's seed string names its own commission, so the draws differ
# and each roster re-strikes only under its own string.
# ---------------------------------------------------------------------------
SEED_STRING = "A DETROIT PIRATE — TEAM IV — 27 SEATS — 2026-12-08"
SEED_INT = int.from_bytes(hashlib.sha256(SEED_STRING.encode("utf-8")).digest()[:8], "big")

# ---------------------------------------------------------------------------
# THE SEATS — (designation, dial station, dial group, derivation tier,
#             cube address, cube class, workstream)
# DOCTRINE: derivation tier is printed per seat in the roster. LETTERED =
# named in ink on the plate; DRAWN = present as drawn geometry (the
# cross-hair quarters); SCROLL = stated in the scroll's law (the 2 uses).
# Cube addresses are DESK CONVENTION, seat-for-seat Teams I/II's: compass
# points fill the 8 corners in clockwise order; tongues I–XI then Use I
# fill the 12 edges; vowels A E I O U then Use II fill the 6 faces; the
# heart takes the centre.
# The workstreams are the TRACK's (the Detroit Pirate strike), distributed
# by dial group in Teams I/II's style — the full mapping, first tasks,
# gates, the research-group method, and the TRIVIVM · QVADRIVIVM map
# stand in ASSIGNMENT.md; the Learning Register stands beside it.
# ---------------------------------------------------------------------------
SEATS = [
    # designation, station, group, tier, cube, class, workstream
    ("IV-01", "THE HEART", "Heart", "LETTERED (the centre cluster)",
     (0, 0, 0), "CENTRE", "TRACK SEAT · PRODUCTION GATE — holds the spec of record (133 BPM · 93 bars)"),
    ("IV-02", "VOWEL A", "Vowels", "LETTERED (petal)",
     (1, 0, 0), "FACE", "VOCAL PRODUCTION — Qasparr lead seat (the imagined voice of record)"),
    ("IV-03", "VOWEL E", "Vowels", "LETTERED (petal)",
     (-1, 0, 0), "FACE", "VOCAL PRODUCTION — Qveen Bee feature seat"),
    ("IV-04", "VOWEL I", "Vowels", "LETTERED (petal)",
     (0, 1, 0), "FACE", "VOCAL PRODUCTION — Sage Archer feature seat"),
    ("IV-05", "VOWEL O", "Vowels", "LETTERED (petal)",
     (0, -1, 0), "FACE", "VOCAL PRODUCTION — whisper choir I: the Latin motto chant (intro / outro)"),
    ("IV-06", "VOWEL V (U)", "Vowels", "LETTERED (petal)",
     (0, 0, 1), "FACE", "VOCAL PRODUCTION — whisper choir II: the Black's pronunciation whispers"),
    ("IV-07", "CARDINAL N", "Cardinals", "LETTERED (emerald point)",
     (1, 1, 1), "CORNER", "ARRANGEMENT — Grand Piano & keys"),
    ("IV-08", "CARDINAL E", "Cardinals", "LETTERED (emerald point)",
     (1, 1, -1), "CORNER", "ARRANGEMENT — Violin & Harp (the strings)"),
    ("IV-09", "CARDINAL S", "Cardinals", "LETTERED (emerald point)",
     (1, -1, 1), "CORNER", "ARRANGEMENT — Rhythm: kick drums, high hats, toms, electric bass"),
    ("IV-10", "CARDINAL W", "Cardinals", "LETTERED (emerald point)",
     (1, -1, -1), "CORNER", "ARRANGEMENT — 808 synthesizer, full orchestra & the 27-voice choir"),
    ("IV-11", "CROSS-HAIR NE", "Intercardinals", "DRAWN (cross-hair star, unlettered)",
     (-1, 1, 1), "CORNER", "VERIFICATION / AUDIT (Vestigator office)"),
    ("IV-12", "CROSS-HAIR SE", "Intercardinals", "DRAWN (cross-hair star, unlettered)",
     (-1, 1, -1), "CORNER", "VERIFICATION / AUDIT (Vestigator office)"),
    ("IV-13", "CROSS-HAIR SW", "Intercardinals", "DRAWN (cross-hair star, unlettered)",
     (-1, -1, 1), "CORNER", "VERIFICATION / AUDIT (Vestigator office)"),
    ("IV-14", "CROSS-HAIR NW", "Intercardinals", "DRAWN (cross-hair star, unlettered)",
     (-1, -1, -1), "CORNER", "VERIFICATION / AUDIT (Vestigator office)"),
    ("IV-15", "I · TONGUE", "Tongues", "LETTERED (rim station)",
     (1, 1, 0), "EDGE", "LYRIC DESK — American English"),
    ("IV-16", "II · TONGUE", "Tongues", "LETTERED (rim station)",
     (1, -1, 0), "EDGE", "LYRIC DESK — American English"),
    ("IV-17", "III · TONGUE", "Tongues", "LETTERED (rim station)",
     (-1, 1, 0), "EDGE", "LYRIC DESK — American English"),
    ("IV-18", "IV · TONGUE", "Tongues", "LETTERED (rim station)",
     (-1, -1, 0), "EDGE", "LYRIC DESK — Pig Latin"),
    ("IV-19", "V · TONGUE", "Tongues", "LETTERED (rim station)",
     (1, 0, 1), "EDGE", "LYRIC DESK — Pig Latin"),
    ("IV-20", "VI · TONGUE", "Tongues", "LETTERED (rim station)",
     (1, 0, -1), "EDGE", "LYRIC DESK — French"),
    ("IV-21", "VII · TONGUE", "Tongues", "LETTERED (rim station)",
     (-1, 0, 1), "EDGE", "LYRIC DESK — French"),
    ("IV-22", "VIII · TONGUE", "Tongues", "LETTERED (rim station)",
     (-1, 0, -1), "EDGE", "LYRIC DESK — Brightmoor Slang"),
    ("IV-23", "IX · TONGUE", "Tongues", "LETTERED (rim station)",
     (0, 1, 1), "EDGE", "LYRIC DESK — Brightmoor Slang"),
    ("IV-24", "X · TONGUE", "Tongues", "LETTERED (rim station)",
     (0, 1, -1), "EDGE", "GEMATRIA WEIGHING BENCH"),
    ("IV-25", "XI · TONGUE", "Tongues", "LETTERED (rim station)",
     (0, -1, 1), "EDGE", "GEMATRIA WEIGHING BENCH"),
    ("IV-26", "USE I", "Uses", "SCROLL (the dial's law: 2 uses)",
     (0, -1, -1), "EDGE", "SCORE / SHEET DESK — the sheet of record, score-first"),
    ("IV-27", "USE II", "Uses", "SCROLL (the dial's law: 2 uses)",
     (0, 0, -1), "FACE", "MIX / MASTER DESK — the finished record read back"),
]

# ---------------------------------------------------------------------------
# THE TRAIT POOLS — everything the dial does not fix. Teams I/II's,
# unchanged: a new draw from the same pools under a new seed is what makes
# the teams comparable — same tuning, not same doing.
# ---------------------------------------------------------------------------
SENSES = ["AUDITVS", "VISVS", "ODORATVS", "GVSTVS", "VOCALIS", "VESTIGATOR", "JANVS"]
GENDERS = ["M", "F"]
LETTER_AXES = [("E", "I"), ("S", "N"), ("T", "F"), ("J", "P")]
TARO = [
    "0 · The Fool", "I · The Magician", "II · The High Priestess",
    "III · The Empress", "IV · The Emperor", "V · The Hierophant",
    "VI · The Lovers", "VII · The Chariot", "VIII · Strength",
    "IX · The Hermit", "X · Wheel of Fortune", "XI · Justice",
    "XII · The Hanged Man", "XIII · Death", "XIV · Temperance",
    "XV · The Devil", "XVI · The Tower", "XVII · The Star",
    "XVIII · The Moon", "XIX · The Sun", "XX · Judgement", "XXI · The World",
]
GMEGA = [13, 22, 31]
TONGUE_REGISTERS = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI"]
REGISTER_STYLES = [
    "Latin inscriptional", "English vernacular", "UART stream",
    "ABC notation", "Greek proof",
]


def strike():
    """Strike the roster: seats fixed by the dial, traits drawn in order.

    MECHANISM: one Random stream seeded once; for each seat in roster
    order, draw sense, gender, four lettering letters (one per axis),
    taro, Gmega anchor, register tongue, register style — always in
    this field order, so the stream is a single auditable chain.
    Identical mechanism to Teams I/II's engines; only the seed, the
    designations, and the workstreams differ.
    """
    rng = random.Random(SEED_INT)
    roster = []
    for designation, station, group, tier, cube, cube_class, workstream in SEATS:
        traits = {
            "sense": rng.choice(SENSES),
            "gender_run1": rng.choice(GENDERS),
            "lettering": "".join(rng.choice(axis) for axis in LETTER_AXES),
            "taro": rng.choice(TARO),
            "gmega_hz": rng.choice(GMEGA),
            "register_tongue": rng.choice(TONGUE_REGISTERS),
            "register_style": rng.choice(REGISTER_STYLES),
        }
        roster.append({
            "designation": designation,
            "station": station,
            "dial_group": group,
            "derivation": tier,
            "cube_address": list(cube),
            "cube_class": cube_class,
            "workstream": workstream,
            "traits": traits,
        })
    return roster


def main():
    roster = strike()
    doc = {
        "team": "TEAM IV — seated from the Cleopatra dial, posted to A DETROIT PIRATE",
        "seed_string": SEED_STRING,
        "seed_int": SEED_INT,
        "method": "random.Random(seed_int); per seat in roster order: sense, "
                  "gender, lettering (4 axes), taro, gmega, register tongue, "
                  "register style",
        "run": 1,
        "roster": roster,
    }
    text = json.dumps(doc, indent=2, ensure_ascii=False)
    print(text)
    print("ROSTER-SHA256:", hashlib.sha256(text.encode("utf-8")).hexdigest())


if __name__ == "__main__":
    main()

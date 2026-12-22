#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  HALE_KALI.PY — THE 44/61/105 MIRROR, SEATED AS DATA
#
#  "Method of Science, Aim of Religion."
#  XXI day of December, Dies Lunae, Sol in Sagittario,
#  Anno V:xii e.n. (2026 e.v.) — 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  Scientific Illuminism: Enterprise • Educational •
#  Research & Development.
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#  Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
#  All Rights Reserved, Without Prejudice. Right of claim hereby
#  reserved and coined under the authority of the Living Man.
#
#  MECHANISM: a data instrument, no audio claim. Greek isopsephy
#  recomputes the seal ΗΑΛΕ 44 + ΚΑΛΙ 61 = 105; a mirror operator
#  H↔K, E↔I (A/L fixed) turns HALE to KALI and back; the number
#  banks 44/61/105/93/113 carry their joints and per-tongue words
#  with attestation flags; the three version structures are bar
#  lists whose totals and durations are computed, never copied;
#  the 8-bar hook map carries a rule checker; the prompt exporter
#  preserves the founder's three original prompts verbatim and
#  beside them prints a desk-completed form adding the two seats
#  the court found missing — the 432 Hz tuning seat and the
#  canonical ARR lines — plus the attestation flag.
#  Court of record: pontifex/research/meta-ai-arsenal-2026-12-21/
#  COURT-A.md §§II, V.1. Source pack: the founder-supplied HALE
#  KALI JSON (63,604 bytes, SHA-256 6c48ab4f…486f as courted).
#
#  DOCTRINE — tiers printed, none promoted by resonance:
#  * The seal arithmetic is VERIFIED on the Greek bank. English
#    ordinal is a different bank (HALE 26, KALI 33) and this
#    module keeps the two banks in separate functions so they
#    can never be conflated silently.
#  * The mirror is a constructed substitution operator under the
#    Flagpole — exact and reversible as an operator, seating no
#    phonetics and no etymology.
#  * Punjabi and Swahili ("Swaheli" preserved as supplied) forms
#    and number words are NOT-SEATED pending speaker attestation,
#    exactly as the source file itself states. Every such word
#    below carries attested=False; the lift is named Detroit/
#    Milwaukee Punjabi speakers plus a Swahili speaker sign-off
#    per line. English and Greek-numeral seats are attested.
#  * "77 bars without hooks" is the non-hook remainder
#    (93 − 16), not a playable arrangement — printed as PARTED.
#    The house radio edit's 77 bars are unspecified: NOT-SEATED,
#    lift is a bar list. The orchestra version's "instrumental"
#    label FAILS against its own sung-hook structure; the
#    relabel seat is the founder's pen, marked, never rewritten.
#  * A prompt is not a render. No audio is claimed here; any
#    third-party render is the founder's call under his
#    2026-12-02 ruling, and the vocal render waits on the house
#    voicebank road (Qveen bank training not yet started).
#
#  FOUR-ELEMENT CONTENT TEST:
#    Inputs:     Greek/Latin mirror words, hook-map rows,
#                a version id for the prompt exporter.
#    Processes:  isopsephy, ordinal weighing, mirror, structure
#                summation, hook-rule checking, prompt export.
#    Outputs:    integers, bank/structure/hook records,
#                violation lists, original + desk-completed
#                prompt pairs, diagnostics.
#    Tolerances: integer arithmetic exact (zero tolerance);
#                durations exact quotients, mm:ss rounded to
#                the nearest second as the source prints them.
# ═══════════════════════════════════════════════════════════════════

import math
from copy import deepcopy

# ---------------------------------------------------------------------------
# CONSTANTS — the seats of record.
# MECHANISM: canonical ARR lines byte-for-byte per SP-ARR-001 v1.2;
# 432 is the Engine/Tritonal Master per pen seat 6B, printed at the
# crossing with its −31.77-cent relation to the 440 default elsewhere.
# ---------------------------------------------------------------------------

ARR_LINES = ("All Rights Reserved without Prejudice.",
             "Under the Authority of the Living Man, "
             "standing in his Reservation.")
TUNING_HZ = 432.0
DEFAULT_ELSEWHERE_HZ = 440.0
# 1200*log2(432/440) = −31.7667… — computed, not copied.
RELATION_432_VS_440_CENTS = round(
    1200.0 * math.log2(TUNING_HZ / DEFAULT_ELSEWHERE_HZ), 2)
KEY = "A minor"
CHORD_LOOP = ("Am9", "Fmaj7", "Cmaj7", "E7#5")
# Chord spellings as spec (court §II: E7#5 = E G♯ B♯/C D, dominant
# function in A minor). No score in hand: voicing is not verified.
CHORD_NOTES = {
    "Am9": ("A", "C", "E", "G", "B"),
    "Fmaj7": ("F", "A", "C", "E"),
    "Cmaj7": ("C", "E", "G", "B"),
    "E7#5": ("E", "G#", "B#/C", "D"),
}
LEAD = {"artist": "Qveen", "male_lead": False,
        "mirror_harmony": "a third above on HALE, unison on KALI",
        "exact_pitches": "NOT-SEATED — no sheet in hand; house law "
                         "is sheets ship with tracks"}
# Choir 27 = 14F + 13M = 7S + 7A + 7T + 6B (court §II, internal V).
CHOIR = {"total": 27, "female": 14, "male": 13,
         "voicing": {"S": 7, "A": 7, "T": 7, "B": 6}}
ATTESTATION_GATE = (
    "Punjabi and Swahili lines and number words pending speaker "
    "attestation, correction, or rejection — lift: named Detroit/"
    "Milwaukee Punjabi speakers plus Swahili speaker sign-off "
    "per line (COURT-A §II).")


class HaleKaliError(ValueError):
    """A gate of this instrument, with reasoning/proof/lift.

    Per the founder's standing order of 2026-12-14: a gate
    without reasoning and proof is a claim, not a finding.
    """

    def __init__(self, reasoning, proof, lift):
        super().__init__(f"{reasoning} | proof: {proof} | lift: {lift}")
        self.reasoning, self.proof, self.lift = reasoning, proof, lift


# ---------------------------------------------------------------------------
# I. THE SEAL — Greek isopsephy, and the English bank kept apart.
# MECHANISM: standard Greek numeral values (units/tens/hundreds,
# with koppa ϟ = 90 for the 93 numeral ϟγʹ). ΗΑΛΕ = 8+1+30+5 = 44;
# ΚΑΛΙ = 20+1+30+10 = 61; HAL in Greek dress ΗΑΛ = 39, ΚΑΛ = 51.
# DOCTRINE: each word weighed in its own tongue; the bridge is the
# shared number across honest banks, never a blended bank.
# ---------------------------------------------------------------------------

GREEK_ISOPSEPHY = {
    "Α": 1, "Β": 2, "Γ": 3, "Δ": 4, "Ε": 5, "Ϛ": 6, "Ζ": 7,
    "Η": 8, "Θ": 9, "Ι": 10, "Κ": 20, "Λ": 30, "Μ": 40, "Ν": 50,
    "Ξ": 60, "Ο": 70, "Π": 80, "ϟ": 90, "Ρ": 100, "Σ": 200,
    "Τ": 300, "Υ": 400, "Φ": 500, "Χ": 600, "Ψ": 700, "Ω": 800,
    "ϡ": 900,
    # Archaic numeral letters have no single upper-case form in
    # Unicode (ϟ upper-cases to Ϟ); both dresses seat the value.
    "Ϟ": 90, "Ϡ": 900,
}


def isopsephy(word):
    """Greek isopsephy of a Greek word. Fail-closed on other letters."""
    if not isinstance(word, str) or not word.strip():
        raise HaleKaliError("isopsephy takes a non-empty Greek word",
                            f"got {word!r}",
                            "pass Greek letters, e.g. 'ΗΑΛΕ'")
    total = 0
    for ch in word.upper():
        if ch.isspace():
            continue
        if ch not in GREEK_ISOPSEPHY:
            raise HaleKaliError(
                "letter outside the Greek numeral alphabet refuses",
                f"{ch!r} in {word!r} has no isopsephy seat here",
                "spell the word in Greek; Latin dress weighs on "
                "the English ordinal bank instead (english_ordinal)")
        total += GREEK_ISOPSEPHY[ch]
    return total


def english_ordinal(word):
    """English ordinal bank (A=1..Z=26) — a DIFFERENT bank.

    HALE weighs 26 and KALI 33 here, not 44/61. The function
    exists so the parting prints in code, not just in prose.
    """
    return sum(ord(c) - 64 for c in word.upper() if "A" <= c <= "Z")


SEAL = {
    "hale_greek": "ΗΑΛΕ", "kali_greek": "ΚΑΛΙ",
    "hale": 44, "kali": 61, "whole": 105,
    "hal_greek": "ΗΑΛ", "kal_greek": "ΚΑΛ",
    "hal_acronym": "HAL = Hardware Abstraction Layer; "
                   "HAL + E = HALE, KAL + I = KALI (constructed joint)",
    "tier": "VERIFIED arithmetic on the Greek bank; the "
            "decomposition and mirror are constructed",
}


def seal():
    """The seal recomputed from the Greek letters, every call."""
    hale = isopsephy(SEAL["hale_greek"])
    kali = isopsephy(SEAL["kali_greek"])
    return {"hale_greek": SEAL["hale_greek"], "hale": hale,
            "kali_greek": SEAL["kali_greek"], "kali": kali,
            "whole": hale + kali,
            "hal_greek_value": isopsephy(SEAL["hal_greek"]),
            "kal_greek_value": isopsephy(SEAL["kal_greek"]),
            "english_bank": {"HALE": english_ordinal("HALE"),
                             "KALI": english_ordinal("KALI"),
                             "HAL": english_ordinal("HAL")},
            "tier": SEAL["tier"]}


# ---------------------------------------------------------------------------
# II. THE MIRROR OPERATOR — H↔K, E↔I, A/L fixed.
# MECHANISM: a substitution on the four-letter seat {H, K, E, I}
# with A and L as fixed points; spaces pass as separators. Any
# other letter refuses fail-closed: the operator seats nothing
# outside its stated alphabet, and a silent pass-through would
# counterfeit a mirroring that never happened.
# DOCTRINE: constructed under the Flagpole. Exact and reversible
# as an operator (an involution); no phonetics, no etymology.
# ---------------------------------------------------------------------------

_MIRROR = {"H": "K", "K": "H", "E": "I", "I": "E",
           "A": "A", "L": "L"}
MIRROR_ALPHABET = tuple(sorted(_MIRROR))


def mirror(word):
    """Mirror a word: HALE -> KALI, KALI -> HALE. Involution.

    Refuses any letter outside {A, E, H, I, K, L} with
    reasoning/proof/lift; case is normalised to upper, spaces
    are preserved as separators.
    """
    if not isinstance(word, str) or not word.strip():
        raise HaleKaliError("mirror takes a non-empty word",
                            f"got {word!r}",
                            "pass a word over {A,E,H,I,K,L}, "
                            "e.g. 'HALE'")
    out = []
    for ch in word.upper():
        if ch == " ":
            out.append(" ")
        elif ch in _MIRROR:
            out.append(_MIRROR[ch])
        else:
            raise HaleKaliError(
                "letter outside the mirror alphabet refuses",
                f"{ch!r} in {word!r}; the operator seats only "
                f"H↔K, E↔I with A/L fixed",
                "spell over {A,E,H,I,K,L}, or seat a wider "
                "operator by the founder's pen first")
    return "".join(out)


# ---------------------------------------------------------------------------
# III. THE BANKS 44/61/105/93/113 — joints exact, words flagged.
# MECHANISM: words transcribed from the source pack's
# banks_of_the_measure; each carries attested True/False by
# tongue. Greek numerals μδʹ/ξαʹ/ρεʹ/ϟγʹ/ριγʹ recompute through
# isopsephy() in diagnostics; joints recompute as arithmetic.
# DOCTRINE: arithmetic VERIFIED; Punjabi/Swahili words NOT-SEATED
# behind the attestation gate — plausibility is not attestation.
# ---------------------------------------------------------------------------

def _word(text, attested, reasoning):
    return {"word": text, "attested": attested,
            "reasoning": reasoning}


_EN = "English number word, attested in ordinary use"
_GRE = "Greek numeral, recomputed by isopsephy() in diagnostics"
_PUN = "Punjabi form as supplied; NOT-SEATED pending speaker " \
       "attestation (COURT-A §II gate)"
_SWA = "Swahili form as supplied ('Swaheli' preserved); " \
       "NOT-SEATED pending speaker attestation (COURT-A §II gate)"

BANKS = {
    44: {"seat": "ΗΑΛΕ HALE",
         "words": {"en": _word("forty-four", True, _EN),
                   "pun": _word("chutaali", False, _PUN),
                   "swa": _word("arobaini na nne", False, _SWA),
                   "gre": _word("μδʹ tessarakonta tessera", True, _GRE)},
         "greek_numeral": "ΜΔ", "math": "4 × 11 • HAL 39 + E 5"},
    61: {"seat": "ΚΑΛΙ KALI",
         "words": {"en": _word("sixty-one", True, _EN),
                   "pun": _word("ikaahath", False, _PUN),
                   "swa": _word("sitini na moja", False, _SWA),
                   "gre": _word("ξαʹ exikonta en", True, _GRE)},
         "greek_numeral": "ΞΑ",
         "math": "PRIME • KAL 51 + I 10 • FOVR/PRIME seat"},
    105: {"seat": "THE WHOLE • BPM",
          "words": {"en": _word("one hundred five", True, _EN),
                    "pun": _word("ikk sau panj", False, _PUN),
                    "swa": _word("mia moja na tano", False, _SWA),
                    "gre": _word("ρεʹ ekaton pente", True, _GRE)},
          "greek_numeral": "ΡΕ", "math": "44 + 61 • 3 × 5 × 7 • T14"},
    93: {"seat": "R&B + ORCHESTRA BARS, HOOKS COUNTED",
         "words": {"en": _word("ninety-three", True, _EN),
                   "pun": _word("tiranve", False, _PUN),
                   "swa": _word("tisini na tatu", False, _SWA),
                   "gre": _word("ϟγʹ enenikonta tria", True, _GRE)},
         "greek_numeral": "ϟΓ",
         "math": "77 + 16 hooks • 3 × 31 • 17 + 76"},
    113: {"seat": "HOVSE CLVB BARS",
          "words": {"en": _word("one hundred thirteen", True, _EN),
                    "pun": _word("ikk sau terah", False, _PUN),
                    "swa": _word("mia moja na kumi na tatu", False, _SWA),
                    "gre": _word("ριγʹ ekaton dekatria", True, _GRE)},
          "greek_numeral": "ΡΙΓ",
          "math": "PRIME • 93 + 20 • 105 + 8 hook"},
}

# Joints of record, each recomputed in diagnostics — a joint that
# does not recompute does not print as a joint.
JOINTS = ("44 + 61 = 105", "105 - 93 = 12", "113 - 105 = 8",
          "113 - 93 = 20", "93 = 77 + 8 + 8", "113 = 93 + 20")


def banks():
    """The five banks entire, deep-copied so callers cannot drift them."""
    return deepcopy(BANKS)


# ---------------------------------------------------------------------------
# IV. THE THREE VERSION STRUCTURES — bar lists, totals computed.
# MECHANISM: sections transcribed from the source pack; totals,
# hook bars, non-hook remainder and durations are computed from
# the list at 4 beats/bar. 93 bars at 105 BPM = 212.571… s (3:33
# rounded); 113 at 124 = 218.710… s (3:39 rounded).
# DOCTRINE: structure arithmetic VERIFIED; the "77 without hooks"
# wording PARTED (remainder, not arrangement); radio-edit bars
# NOT-SEATED; orchestra "instrumental" label FAILS as labelled.
# ---------------------------------------------------------------------------

def _section(bars, name, count, hook=False):
    return {"bars": bars, "section": name, "count": count,
            "hook": hook}


VERSIONS = {
    "rnb_full_length_single": {
        "genre": "R&B, Detroit soul, mirror duet in one female voice",
        "bpm": 105,
        "bpm_note": "44 + 61 = 105, the whole is the tempo seal",
        "structure": [
            _section("1-4", "Intro Ouroboros", 4),
            _section("5-12", "Hook Hale Kali", 8, hook=True),
            _section("13-28", "Verse 1 Detroit native Punjabi", 16),
            _section("29-32", "Pre-Hook", 4),
            _section("33-48",
                     "Verse 2 Milwaukee native Punjabi and Swahili", 16),
            _section("49-56", "Bridge HAL", 8),
            _section("57-72", "Violin Capriccio solo", 16),
            _section("73-80", "Final Hook Kali Hale", 8, hook=True),
            _section("81-93", "Seal Outro, 13 bars OVRROVBVRROVS", 13),
        ],
        "seats": {"without_hooks_wording":
                  "PARTED — 77 is the non-hook remainder "
                  "(93 − 16 hook bars), not a playable "
                  "77-bar arrangement; none is specified"},
    },
    "detroit_house_version": {
        "genre": "Detroit house, deep house, soulful house, club single",
        "bpm": 124,
        "bpm_note": "Club tempo render. Seal numbers 44 and 61 "
                    "sung in outro, A minor retained.",
        "structure": [
            _section("1-16", "DJ Intro, piano and violin arpeggio, "
                             "choir HALE chops", 16),
            _section("17-24", "Hook Hale Kali", 8, hook=True),
            _section("25-40", "Verse 1 Detroit native Punjabi", 16),
            _section("41-48", "Drop, violin Capriccio riff and "
                              "choir KALI chops", 8),
            _section("49-64",
                     "Verse 2 Milwaukee native Punjabi and Swahili", 16),
            _section("65-72", "Breakdown Bridge HAL, piano and "
                              "full choir", 8),
            _section("73-88", "Final Drop and Final Hook Kali Hale",
                     16, hook=True),
            _section("89-97", "Seal Outro, 44 61 chant", 9),
            _section("98-113", "DJ Outro, drums piano violin loop", 16),
        ],
        "seats": {"radio_house_edit_bars":
                  {"bars": 77, "tier": "NOT-SEATED",
                   "reasoning": "which 77 of the 113 bars form "
                                "the radio edit is unspecified",
                   "lift": "supply the radio-edit bar list"}},
    },
    "grand_orchestra_instrumental_masterpiece": {
        "genre": "Full grand orchestra instrumental masterpiece "
                 "with multilingual choir hook, concert hall, "
                 "cinematic virtuoso",
        "bpm": 105,
        "bpm_note": "44 + 61 = 105, the whole is the tempo seal",
        "structure": [
            _section("1-4", "Intro Ouroboros, celesta harp piano, "
                            "solo violin harmonic", 4),
            _section("5-12", "Hook Hale Kali, Qveen and multilingual "
                             "Dowap choir, full orchestra", 8, hook=True),
            _section("13-28", "Detroit Theme, brass cellos piano, "
                              "Punjabi melody in oboe and English horn", 16),
            _section("29-32", "Pre-Hook, trombone mirror slides, "
                              "female choir enters", 4),
            _section("33-48", "Milwaukee Theme, woodwinds harp high "
                              "cellos, Swaheli melody in flutes", 16),
            _section("49-56", "Bridge HAL, French horn call, full "
                              "choir, timpani half-time", 8),
            _section("57-72", "Violin Capriccio, solo Paganini "
                              "arpeggio over full orchestra", 16),
            _section("73-80", "Final Hook Kali Hale, multilingual "
                              "Dowap choir, full orchestra tutti",
                     8, hook=True),
            _section("81-93", "Seal Outro 13 bars, tubular bells "
                              "44 61 105, tam-tam, final A", 13),
        ],
        "seats": {"instrumental_label":
                  "FAILS as labelled / PARTED in substance — its "
                  "own structure seats sung hook bars 5–12 and "
                  "73–80; relabel is the founder's pen"},
    },
}


def _mmss(seconds):
    whole = int(round(seconds))
    return f"{whole // 60}:{whole % 60:02d}"


def structure(version_id):
    """One version's structure with totals/duration computed."""
    try:
        version = VERSIONS[version_id]
    except KeyError:
        raise HaleKaliError(
            "unknown version id refuses",
            f"{version_id!r} is not seated",
            f"name one of {sorted(VERSIONS)}") from None
    sections = deepcopy(version["structure"])
    total = sum(s["count"] for s in sections)
    hook_bars = sum(s["count"] for s in sections if s["hook"])
    seconds = total * 4 * 60 / version["bpm"]   # 4 beats per bar
    return {"version_id": version_id, "genre": version["genre"],
            "bpm": version["bpm"], "bpm_note": version["bpm_note"],
            "key": KEY, "chord_loop": list(CHORD_LOOP),
            "sections": sections, "total_bars": total,
            "hook_bars": hook_bars,
            "non_hook_remainder": total - hook_bars,
            "duration_s": seconds, "duration_mmss": _mmss(seconds),
            "seats": deepcopy(version["seats"])}


# ---------------------------------------------------------------------------
# V. THE 8-BAR HOOK MAP AND ITS RULE CHECKER.
# MECHANISM: odd bars English lead, males Dowap Swaheli support,
# females pad, no full choir; even bars Punjabi lead, full choir
# Swaheli chant. Bar 8 is the boundary coordinate — English frame,
# Punjabi seal ("sach gall"), ruled Punjabi — flagged, never
# smoothed. The checker reads rule fields, not lyric text, so a
# swapped bar fails on its rule seat even if its words travel.
# DOCTRINE: map internal consistency VERIFIED (court §II); the
# Punjabi/Swahili lines themselves ride the attestation gate.
# ---------------------------------------------------------------------------

def _hook_bar(bar, lead, language, males, females, full,
              boundary=False):
    return {"bar": bar, "qveen_lead": lead,
            "lead_language_class": language,
            "males_13": males, "females_14": females,
            "full_choir_27": full, "boundary": boundary,
            "attested": False if language == "punjabi" else None,
            "attestation_note": ATTESTATION_GATE
            if language == "punjabi" else
            "English lead; choir Swaheli support rides the gate"}


HOOK_MAP = [
    _hook_bar(1, "Hale Kali, still Kali, what up doe, say it pretty",
              "english",
              "doo-wop, hali yangu kali (my condition is fierce), "
              "low, beats 2 and 4",
              "ooh pad on HALE, A minor third above Qveen", None),
    _hook_bar(2, "Ki haal aa, hale vi kali aan", "punjabi",
              "inside full choir chant, bass root A",
              "inside full choir chant, top harmony E and C",
              "Habari yako, hali yangu kali (how are you, my "
              "condition is fierce), Dowap chant, doo-wop "
              "shoo-wop rhythm"),
    _hook_bar(3, "Detroit in my diction, Milwaukee in me, aina "
                 "hey, you feel me?", "english",
              "doo-wop, moyo wangu unasema (my heart is speaking), "
              "low call under Qveen",
              "ooh pad on KALI, unison color", None),
    _hook_bar(4, "Kidda, thonnu gall sunavaan", "punjabi",
              "inside full choir chant, tenor answer",
              "inside full choir chant, soprano lead of the chant",
              "Habari, sikiliza neno langu (hello, listen to my "
              "word), Dowap chant"),
    _hook_bar(5, "H turn K and the E turn I, baby, watch the "
                 "mirror move", "english",
              "doo-wop, ukweli ni nyota (truth is a star), "
              "staccato Dowap hits",
              "mirror ooh, HALE to KALI slide", None),
    _hook_bar(6, "Naam mera sheesha, gall meri sachchi", "punjabi",
              "inside full choir chant, bass and tenor in thirds",
              "inside full choir chant, alto and soprano in thirds",
              "Jina langu ni kioo, neno langu ni kweli (my name "
              "is a mirror, my word is truth), Dowap chant"),
    _hook_bar(7, "A and L hold the middle, Qveen singing in the "
                 "groove", "english",
              "doo-wop, sauti yangu, pole pole (my voice, "
              "slowly), laid back behind the snare",
              "ooh pad on HAL, center harmony", None),
    _hook_bar(8, "Hale Kali, Kali Hale, sach gall, sing it true",
              "punjabi",
              "inside full choir chant, final Dowap hit on beat 4",
              "inside full choir chant, final HALE harmony",
              "Hale Kali, Kali Hale, neno la kweli (word of "
              "truth), Dowap chant into verse or drop",
              boundary=True),
]


def hook_map():
    """The 8-bar hook map entire, deep-copied."""
    return deepcopy(HOOK_MAP)


def check_hook_map(rows):
    """Rule-check hook rows; returns a list of violations ([] = holds).

    Rules (court §II): bars 1..8 in order; odd = English lead,
    males Dowap, females pad, full choir silent; even = Punjabi
    lead, full choir chant seated; bar 8 carries the boundary
    flag and is ruled Punjabi. A swapped bar breaks at least two
    rules and prints both coordinates.
    """
    violations = []
    if len(rows) != 8:
        violations.append(
            f"hook map holds {len(rows)} bars; the seat is 8")
    for position, row in enumerate(rows, start=1):
        bar = row.get("bar")
        if bar != position:
            violations.append(
                f"position {position} carries bar {bar!r}; "
                f"bars run 1..8 in order")
            continue
        language = row.get("lead_language_class")
        if bar % 2 == 1:
            if language != "english":
                violations.append(
                    f"bar {bar} (odd) lead is {language!r}; "
                    f"odd bars are English, males Dowap")
            if row.get("full_choir_27"):
                violations.append(
                    f"bar {bar} (odd) seats the full choir; "
                    f"odd bars are males Dowap + females pad")
            if not row.get("males_13") or not row.get("females_14"):
                violations.append(
                    f"bar {bar} (odd) lacks males/females seats")
        else:
            if language != "punjabi":
                violations.append(
                    f"bar {bar} (even) lead is {language!r}; "
                    f"even bars are Punjabi, full-choir Swaheli")
            if not row.get("full_choir_27"):
                violations.append(
                    f"bar {bar} (even) lacks the full-choir chant")
        if bar == 8 and not row.get("boundary"):
            violations.append(
                "bar 8 boundary flag missing; English frame, "
                "Punjabi seal, ruled Punjabi — printed, not smoothed")
        if bar != 8 and row.get("boundary"):
            violations.append(
                f"bar {bar} carries the boundary flag; only "
                f"bar 8 is the boundary coordinate")
    return violations


def assert_hook_map(rows):
    """check_hook_map as a gate: holds, or refuses with proof/lift."""
    violations = check_hook_map(rows)
    if violations:
        raise HaleKaliError(
            "hook map breaks the Dowap rules",
            "; ".join(violations),
            "restore odd=English/males-Dowap, even=Punjabi/"
            "full-choir, bar 8 boundary ruled Punjabi")
    return True


# ---------------------------------------------------------------------------
# VI. THE PROMPT EXPORTER — originals verbatim, additions marked.
# MECHANISM: ORIGINAL_PROMPTS below are the founder's three Gemini
# prompts and negative prompts transcribed byte-for-byte from the
# source pack (the court measured: 432 Hz present once in the JSON,
# in none of the three prompt strings; ARR absent). The exporter
# never edits them; it appends a clearly fenced desk-completed
# block carrying the 432 seat, the attestation flag, and the
# canonical ARR lines, and marks the whole desk-completed.
# DOCTRINE: issued forms stand marked, never rewritten (ARR
# doctrine, prospective only). A prompt is not a render.
# ---------------------------------------------------------------------------

ORIGINAL_PROMPTS = {'rnb_full_length_single': {'prompt': 'Create a full-length R&B single '
                                      'in A minor at 105 BPM, sung '
                                      'entirely by Qveen, a soulful '
                                      'female lead vocal with her own '
                                      'mirror harmony a third above on '
                                      'HALE and unison on KALI. '
                                      'Detroit soul meets Milwaukee '
                                      'lake wind. Grand piano plays '
                                      'Am9, Fmaj7, Cmaj7, E7#5, one '
                                      'bar each. 808 super kick with '
                                      'long sub tail, crisp 16th '
                                      'hihats with open hat at bar '
                                      'tail, dry snare on 2 and 4, '
                                      'descending toms fill every '
                                      'fourth bar, cymbal crashes on '
                                      'section heads. Solo violin '
                                      'plays Paganini quality arpeggio '
                                      'virtuoso Capriccio in 16th '
                                      'notes, octave leaps and '
                                      'ricochet bow accents, dueling '
                                      'the vocal. A 27-voice choir, 14 '
                                      'female and 13 male, sings '
                                      'vowels under the hook, female '
                                      'choir on HALE, male choir on '
                                      'KALI, full choir on HAL in the '
                                      'bridge. Lyrics code-switch '
                                      'Detroit English, Milwaukee '
                                      'English, Detroit native Punjabi '
                                      'with Majhi lean, Milwaukee '
                                      'native Punjabi with Malwai and '
                                      'Doabi lean, and Swahili. Hook: '
                                      'Hale Kali, still Kali, what up '
                                      'doe, say it pretty, Detroit in '
                                      'my diction, Milwaukee in me, '
                                      'aina hey, you feel me? H turn K '
                                      'and the E turn I, baby, watch '
                                      'the mirror move, A and L hold '
                                      'the middle, Qveen singing in '
                                      'the groove. Verse 1 Detroit: '
                                      'What up doe, ki haal aa, Buffs '
                                      'on at the Coney, Canton to '
                                      'Brightmoor, Lodge lights, you '
                                      'know me. Main aaundi aan, finna '
                                      'sing it true, tuhannu gall '
                                      'sunavaan, let me tell the word '
                                      'to you. Verse 2 Milwaukee: '
                                      'Kidda, aina hey, 414, lake wind '
                                      'in my hair, Oak Creek to '
                                      'Bronzeville, bubbler cold, I '
                                      'was there. Thonnu gall '
                                      'sunavaan, thoda shehar, mera '
                                      'sach coming through. Hali yangu '
                                      'kali, moyo wangu unasema, pole '
                                      'pole, haraka haina baraka. '
                                      'Bridge: HAL in the middle, '
                                      'Hardware Abstraction Layer, '
                                      'hardware to the system, I '
                                      'translate, I do not cater. HAL '
                                      'plus E that is Hale, KAL plus I '
                                      'that is Kali. Structure 77 '
                                      'bars, 93 bars counting both '
                                      '8-bar hooks, ending with a '
                                      '13-bar seal outro, forty-four, '
                                      'sixty-one, one-oh-five in the '
                                      'drum. Warm, expensive, '
                                      'emotional, virtuoso, no male '
                                      'lead vocal, no generic pop, no '
                                      'cartoon accent. Choir '
                                      'arrangement is exact: the Choir '
                                      'sings Dowap support throughout '
                                      'the hook. Whenever Qveen sings '
                                      'a Punjabi part of the hook, the '
                                      'full 27-voice choir, 14 female '
                                      'and 13 male, chants that same '
                                      'part in Swaheli as a Dowap '
                                      'chant answering her in the same '
                                      'bar: Ki haal aa, hale vi kali '
                                      'aan answered by Habari yako, '
                                      'hali yangu kali; Kidda, thonnu '
                                      'gall sunavaan answered by '
                                      'Habari, sikiliza neno langu; '
                                      'Naam mera sheesha, gall meri '
                                      'sachchi answered by Jina langu '
                                      'ni kioo, neno langu ni kweli; '
                                      'sach gall answered by neno la '
                                      'kweli. Whenever Qveen sings an '
                                      'English part of the hook, only '
                                      'the 13 males chant Swaheli as '
                                      'low Dowap support underneath '
                                      'her on beats 2 and 4: doo-wop '
                                      'hali yangu kali, doo-wop moyo '
                                      'wangu unasema, doo-wop ukweli '
                                      'ni nyota, doo-wop sauti yangu '
                                      'pole pole, while the 14 females '
                                      'hold soft ooh pads on HALE, '
                                      'KALI, and HAL. Final hook '
                                      'reverses to Kali Hale with the '
                                      'same choir rules. Full grand '
                                      'orchestra layer throughout: '
                                      'strings with solo Paganini '
                                      'violin, woodwinds, French horn '
                                      'HAL call, brass, timpani, harp, '
                                      'celesta and tubular bells under '
                                      'the modern kit. Multilingual '
                                      'hook exact: full Choir 27 '
                                      'chants in Swaheli the Punjabi '
                                      'parts of the hook as Dowap '
                                      'support, and the 13 males chant '
                                      'Swaheli as Dowap support to the '
                                      'English parts of the hook, 14 '
                                      'females on ooh pads.',
                            'negative_prompt': 'No male lead vocal, no '
                                               'rap verse, no generic '
                                               'pop piano, no cartoon '
                                               'Punjabi accent, no '
                                               'caricature slang, no '
                                               'explicit graphic '
                                               'lyrics, no EDM '
                                               'supersaw drop in R&B '
                                               'version'},
 'detroit_house_version': {'prompt': 'Create a Detroit house version '
                                     'in A minor at 124 BPM, soulful '
                                     'deep house club single sung '
                                     'entirely by Qveen, female lead '
                                     'vocal with mirror harmony. '
                                     'Four-on-the-floor house kick '
                                     'layered with 808 super kick sub '
                                     'tail, offbeat open hihats, swung '
                                     '16th closed hats, clap snare on '
                                     '2 and 4, tribal toms in '
                                     'breakdown, ride cymbal wash in '
                                     'drop, crash into hook. Grand '
                                     'piano soulful house stabs Am9, '
                                     'Fmaj7, Cmaj7, E7#5. Solo violin '
                                     'Paganini arpeggio Capriccio riff '
                                     'in 16th notes, octave leaps, '
                                     'looped as string ostinato in '
                                     'drop and full virtuoso run in '
                                     'breakdown. A 27-voice choir, 14 '
                                     'female and 13 male, chopped call '
                                     'and response HALE and KALI, full '
                                     'choir chanting HAL, Hardware '
                                     'Abstraction Layer, in breakdown. '
                                     'Qveen sings Detroit English and '
                                     'Milwaukee English with Detroit '
                                     'native Punjabi Majhi lean and '
                                     'Milwaukee native Punjabi Malwai '
                                     'Doabi lean and Swahili. Hook '
                                     'loop: Hale Kali, still Kali, '
                                     'what up doe, aina hey, H turn K '
                                     'and the E turn I, A and L hold '
                                     'the middle. Verse lines: What up '
                                     'doe, ki haal aa, Buffs on at the '
                                     'Coney, main aaundi aan, tuhannu '
                                     'gall sunavaan. Kidda, aina hey, '
                                     '414, bubbler cold, thonnu gall '
                                     'sunavaan, thoda shehar, hali '
                                     'yangu kali, moyo wangu unasema, '
                                     'pole pole. Bridge breakdown: HAL '
                                     'in the middle, Hardware '
                                     'Abstraction Layer, Detroit to '
                                     'Milwaukee, Punjabi to Swahili, '
                                     'one voice in the layer. HAL plus '
                                     'E that is Hale, KAL plus I that '
                                     'is Kali. DJ intro and outro, '
                                     'club mix, warm Detroit house, '
                                     'soulful, expensive, dancefloor '
                                     'emotional, no male lead vocal, '
                                     'no generic EDM, no cartoon '
                                     'accent. Choir arrangement is '
                                     'exact: the Choir sings Dowap '
                                     'support throughout the hook. '
                                     'Whenever Qveen sings a Punjabi '
                                     'part of the hook, the full '
                                     '27-voice choir, 14 female and 13 '
                                     'male, chants that same part in '
                                     'Swaheli as a Dowap chant '
                                     'answering her in the same bar: '
                                     'Ki haal aa, hale vi kali aan '
                                     'answered by Habari yako, hali '
                                     'yangu kali; Kidda, thonnu gall '
                                     'sunavaan answered by Habari, '
                                     'sikiliza neno langu; Naam mera '
                                     'sheesha, gall meri sachchi '
                                     'answered by Jina langu ni kioo, '
                                     'neno langu ni kweli; sach gall '
                                     'answered by neno la kweli. '
                                     'Whenever Qveen sings an English '
                                     'part of the hook, only the 13 '
                                     'males chant Swaheli as low Dowap '
                                     'support underneath her on beats '
                                     '2 and 4: doo-wop hali yangu '
                                     'kali, doo-wop moyo wangu '
                                     'unasema, doo-wop ukweli ni '
                                     'nyota, doo-wop sauti yangu pole '
                                     'pole, while the 14 females hold '
                                     'soft ooh pads on HALE, KALI, and '
                                     'HAL. Final hook reverses to Kali '
                                     'Hale with the same choir rules. '
                                     'Full grand orchestra layer '
                                     'throughout: strings with solo '
                                     'Paganini violin, woodwinds, '
                                     'French horn HAL call, brass, '
                                     'timpani, harp, celesta and '
                                     'tubular bells under the modern '
                                     'kit. Multilingual hook exact: '
                                     'full Choir 27 chants in Swaheli '
                                     'the Punjabi parts of the hook as '
                                     'Dowap support, and the 13 males '
                                     'chant Swaheli as Dowap support '
                                     'to the English parts of the '
                                     'hook, 14 females on ooh pads.',
                           'negative_prompt': 'No male lead vocal, no '
                                              'big room EDM supersaw, '
                                              'no dubstep wobble, no '
                                              'cartoon Punjabi accent, '
                                              'no caricature slang, no '
                                              'explicit graphic '
                                              'lyrics'},
 'grand_orchestra_instrumental_masterpiece': {'prompt': 'Create a full '
                                                        'grand '
                                                        'orchestra '
                                                        'instrumental '
                                                        'masterpiece '
                                                        'in A minor at '
                                                        '105 BPM, 77 '
                                                        'bars, 93 bars '
                                                        'counting both '
                                                        '8-bar hooks, '
                                                        'concert hall '
                                                        'scale, '
                                                        'cinematic and '
                                                        'virtuoso, '
                                                        'built on Am9, '
                                                        'Fmaj7, Cmaj7, '
                                                        'E7#5. Full '
                                                        'strings: '
                                                        'Violin I '
                                                        'section with '
                                                        'solo '
                                                        'concertmaster '
                                                        'playing '
                                                        'Paganini '
                                                        'quality '
                                                        'arpeggio '
                                                        'virtuoso '
                                                        'Capriccio in '
                                                        '16th notes, '
                                                        'octave leaps, '
                                                        'ricochet '
                                                        'bowing and '
                                                        'harmonics; '
                                                        'Violin II '
                                                        'mirror '
                                                        'counterline '
                                                        'with '
                                                        'pizzicato '
                                                        'Dowap rhythm; '
                                                        'violas on '
                                                        'inner HAL '
                                                        'harmony; '
                                                        'cellos '
                                                        'carrying '
                                                        'Detroit and '
                                                        'Milwaukee '
                                                        'themes; '
                                                        'double basses '
                                                        'on root A '
                                                        'pedal. Full '
                                                        'woodwinds: '
                                                        'flutes and '
                                                        'piccolo '
                                                        'sparkling '
                                                        'over the '
                                                        'choir, oboe '
                                                        'answering '
                                                        'Punjabi '
                                                        'lines, '
                                                        'English horn '
                                                        'carrying the '
                                                        'Qveen melody '
                                                        'when the '
                                                        'orchestra '
                                                        'takes the '
                                                        'lead, '
                                                        'clarinets '
                                                        'playing Dowap '
                                                        'rhythm '
                                                        'figures, bass '
                                                        'clarinet with '
                                                        'the male '
                                                        'choir, '
                                                        'bassoons and '
                                                        'contrabassoon '
                                                        'on the KALI '
                                                        'bass line. '
                                                        'Full brass: '
                                                        'French horns '
                                                        'sounding the '
                                                        'three-note '
                                                        'HAL call, '
                                                        'trumpets in '
                                                        'Detroit '
                                                        'fanfare stabs '
                                                        'on English '
                                                        'hook lines, '
                                                        'trombones '
                                                        'sliding H to '
                                                        'K and E to I '
                                                        'between HALE '
                                                        'and KALI '
                                                        'chords, tuba '
                                                        'on the seal '
                                                        'foundation. '
                                                        'Full '
                                                        'percussion: '
                                                        'timpani tuned '
                                                        'A and E as '
                                                        'the '
                                                        'heartbeat, '
                                                        'snare on 2 '
                                                        'and 4, '
                                                        'six-stroke '
                                                        'descending '
                                                        'toms, crash '
                                                        'and suspended '
                                                        'cymbals, '
                                                        'tam-tam at '
                                                        'the seal, '
                                                        'glockenspiel '
                                                        'and celesta '
                                                        'mirror '
                                                        'glints, '
                                                        'tubular bells '
                                                        'counting 44, '
                                                        '61, 105 in '
                                                        'the outro. '
                                                        'Concert grand '
                                                        'piano and '
                                                        'harp '
                                                        'throughout, '
                                                        'piano cadenza '
                                                        'before the '
                                                        'violin '
                                                        'Capriccio, '
                                                        'harp '
                                                        'glissandi up '
                                                        'for HALE and '
                                                        'down for '
                                                        'KALI, 808 '
                                                        'super kick '
                                                        'sub tail felt '
                                                        'under timpani '
                                                        'and basses. '
                                                        'Verses are '
                                                        'orchestral '
                                                        'themes, '
                                                        'Detroit theme '
                                                        'in brass and '
                                                        'cellos, '
                                                        'Milwaukee '
                                                        'theme in '
                                                        'woodwinds, '
                                                        'harp and high '
                                                        'cellos, '
                                                        'bridge HAL in '
                                                        'horns and '
                                                        'full choir. '
                                                        'The '
                                                        'multilingual '
                                                        'hook is sung '
                                                        'by Qveen with '
                                                        'the 27-voice '
                                                        'choir, 14 '
                                                        'female and 13 '
                                                        'male, in '
                                                        'exact Dowap '
                                                        'arrangement: '
                                                        'whenever '
                                                        'Qveen sings a '
                                                        'Punjabi part '
                                                        'of the hook, '
                                                        'the full '
                                                        'choir chants '
                                                        'that part in '
                                                        'Swaheli as '
                                                        'Dowap support '
                                                        'answering in '
                                                        'the same bar, '
                                                        'Ki haal aa '
                                                        'hale vi kali '
                                                        'aan answered '
                                                        'by Habari '
                                                        'yako hali '
                                                        'yangu kali, '
                                                        'Kidda thonnu '
                                                        'gall sunavaan '
                                                        'answered by '
                                                        'Habari '
                                                        'sikiliza neno '
                                                        'langu, Naam '
                                                        'mera sheesha '
                                                        'gall meri '
                                                        'sachchi '
                                                        'answered by '
                                                        'Jina langu ni '
                                                        'kioo neno '
                                                        'langu ni '
                                                        'kweli, sach '
                                                        'gall answered '
                                                        'by neno la '
                                                        'kweli. '
                                                        'Whenever '
                                                        'Qveen sings '
                                                        'an English '
                                                        'part of the '
                                                        'hook, only '
                                                        'the 13 males '
                                                        'chant Swaheli '
                                                        'as low Dowap '
                                                        'support '
                                                        'underneath '
                                                        'her, doo-wop '
                                                        'hali yangu '
                                                        'kali, doo-wop '
                                                        'moyo wangu '
                                                        'unasema, '
                                                        'doo-wop '
                                                        'ukweli ni '
                                                        'nyota, '
                                                        'doo-wop sauti '
                                                        'yangu pole '
                                                        'pole, while '
                                                        'the 14 '
                                                        'females hold '
                                                        'ooh pads on '
                                                        'HALE, KALI '
                                                        'and HAL. Hook '
                                                        'text: Hale '
                                                        'Kali still '
                                                        'Kali what up '
                                                        'doe say it '
                                                        'pretty, Ki '
                                                        'haal aa hale '
                                                        'vi kali aan, '
                                                        'Detroit in my '
                                                        'diction '
                                                        'Milwaukee in '
                                                        'me aina hey '
                                                        'you feel me, '
                                                        'Kidda thonnu '
                                                        'gall '
                                                        'sunavaan, H '
                                                        'turn K and '
                                                        'the E turn I '
                                                        'baby watch '
                                                        'the mirror '
                                                        'move, Naam '
                                                        'mera sheesha '
                                                        'gall meri '
                                                        'sachchi, A '
                                                        'and L hold '
                                                        'the middle '
                                                        'Qveen singing '
                                                        'in the '
                                                        'groove, Hale '
                                                        'Kali Kali '
                                                        'Hale sach '
                                                        'gall sing it '
                                                        'true. Final '
                                                        'hook reverses '
                                                        'to Kali Hale '
                                                        'with the same '
                                                        'choir rules. '
                                                        'Thirteen-bar '
                                                        'seal outro, '
                                                        'bells and '
                                                        'choir, '
                                                        'forty-four '
                                                        'sixty-one '
                                                        'one-oh-five. '
                                                        'Grand, '
                                                        'expensive, '
                                                        'emotional, '
                                                        'masterpiece '
                                                        'orchestration, '
                                                        'no generic '
                                                        'trailer '
                                                        'music, no '
                                                        'cartoon '
                                                        'accent, no '
                                                        'male lead '
                                                        'vocal.',
                                              'negative_prompt': 'No '
                                                                 'generic '
                                                                 'trailer '
                                                                 'braams, '
                                                                 'no '
                                                                 'cartoon '
                                                                 'Punjabi '
                                                                 'accent, '
                                                                 'no '
                                                                 'caricature '
                                                                 'slang, '
                                                                 'no '
                                                                 'male '
                                                                 'lead '
                                                                 'vocal, '
                                                                 'no '
                                                                 'thin '
                                                                 'synth '
                                                                 'strings, '
                                                                 'no '
                                                                 'small '
                                                                 'ensemble'}}


def export_prompt(version_id):
    """Original prompt verbatim + desk-completed form beside it."""
    if version_id not in ORIGINAL_PROMPTS:
        raise HaleKaliError(
            "unknown version id refuses",
            f"{version_id!r} carries no seated prompt",
            f"name one of {sorted(ORIGINAL_PROMPTS)}")
    original = ORIGINAL_PROMPTS[version_id]
    additions = (
        "\n\n[DESK-COMPLETED ADDITIONS — not in the original "
        "prompt; added 2026-12-21 under COURT-A §V.1. The "
        "original above stands verbatim.]\n"
        f"Tuning seat: A4 = {TUNING_HZ:.0f} Hz reference, "
        f"{KEY} (Engine/Tritonal Master per pen seat 6B; "
        f"{RELATION_432_VS_440_CENTS:+.2f} cents against the "
        f"440 Hz default elsewhere, which stands untouched).\n"
        f"Attestation flag: {ATTESTATION_GATE}\n"
        f"{ARR_LINES[0]}\n{ARR_LINES[1]}")
    return {"version_id": version_id,
            "original_prompt": original["prompt"],
            "original_negative_prompt": original["negative_prompt"],
            "original_has_432": "432" in original["prompt"],
            "desk_completed_prompt": original["prompt"] + additions,
            "desk_completed": True,
            "additions": ["432 Hz tuning seat (pen seat 6B)",
                          "attestation flag (COURT-A §II gate)",
                          "canonical ARR lines (SP-ARR-001 v1.2)"],
            "render_claim": "none — a prompt is not a render; "
                            "third-party render is the founder's "
                            "call under his 2026-12-02 ruling"}


# ---------------------------------------------------------------------------
# VII. DIAGNOSTICS AND REPORT — every number recomputed each run.
# ---------------------------------------------------------------------------

def _is_prime(n):
    return n > 1 and all(n % p for p in range(2, int(n ** 0.5) + 1))


def diagnostics():
    """Run every check; returns {checks, all_pass, passed, total}."""
    checks = []

    def check(name, ok, detail):
        checks.append({"name": name, "pass": bool(ok),
                       "detail": detail})

    s = seal()
    check("seal_44_61_105",
          (s["hale"], s["kali"], s["whole"]) == (44, 61, 105)
          and s["hal_greek_value"] == 39
          and s["kal_greek_value"] == 51,
          "ΗΑΛΕ 8+1+30+5=44; ΚΑΛΙ 20+1+30+10=61; whole 105")
    check("english_bank_kept_apart",
          s["english_bank"] == {"HALE": 26, "KALI": 33, "HAL": 21},
          "English ordinal HALE 26 / KALI 33 ≠ Greek 44/61")
    check("mirror_involution",
          mirror("HALE") == "KALI" and mirror("KALI") == "HALE"
          and mirror(mirror("HALE KALI")) == "HALE KALI"
          and mirror("AL") == "AL",
          "H↔K, E↔I, A/L fixed; mirror∘mirror = identity")
    try:
        mirror("HALEZ")
        refused = False
    except HaleKaliError as gate:
        refused = bool(gate.reasoning and gate.proof and gate.lift)
    check("mirror_refuses_outside_alphabet", refused,
          "fail-closed with reasoning/proof/lift")
    check("bank_greek_numerals_recompute",
          all(isopsephy(BANKS[n]["greek_numeral"]) == n
              for n in BANKS),
          "μδʹ 44, ξαʹ 61, ρεʹ 105, ϟγʹ 93, ριγʹ 113")
    check("bank_attestation_flags",
          all(BANKS[n]["words"][t]["attested"] is False
              for n in BANKS for t in ("pun", "swa"))
          and all(BANKS[n]["words"][t]["attested"] is True
                  for n in BANKS for t in ("en", "gre")),
          "Punjabi/Swahili NOT-SEATED; English/Greek attested")
    check("joints_recompute",
          44 + 61 == 105 and 105 - 93 == 12 and 113 - 105 == 8
          and 113 - 93 == 20 and 93 == 77 + 8 + 8
          and 113 == 93 + 20 and 105 == 14 * 15 // 2
          and _is_prime(61) and _is_prime(113) and 44 == 4 * 11,
          "; ".join(JOINTS) + "; 105=T14; 61/113 prime")
    rnb = structure("rnb_full_length_single")
    house = structure("detroit_house_version")
    orch = structure("grand_orchestra_instrumental_masterpiece")
    check("structures_93_113_93",
          (rnb["total_bars"], house["total_bars"],
           orch["total_bars"]) == (93, 113, 93)
          and rnb["hook_bars"] == orch["hook_bars"] == 16
          and rnb["non_hook_remainder"] == 77,
          "4+8+16+4+16+8+16+8+13=93; house sums 113")
    check("durations_3_33_and_3_39",
          abs(rnb["duration_s"] - 212.57142857142858) < 1e-9
          and rnb["duration_mmss"] == orch["duration_mmss"] == "3:33"
          and abs(house["duration_s"] - 218.70967741935485) < 1e-9
          and house["duration_mmss"] == "3:39",
          "93×4×60/105=212.6 s; 113×4×60/124=218.7 s")
    swapped = hook_map()
    swapped[0], swapped[1] = swapped[1], swapped[0]
    check("hook_rules_hold_and_reject_swap",
          check_hook_map(hook_map()) == []
          and len(check_hook_map(swapped)) >= 2
          and hook_map()[7]["boundary"] is True,
          "odd English/Dowap, even Punjabi/full choir, "
          "bar 8 boundary; a swapped pair is rejected")
    check("choir_27_roster",
          CHOIR["female"] + CHOIR["male"] == CHOIR["total"] == 27
          and sum(CHOIR["voicing"].values()) == 27
          and CHOIR["voicing"] == {"S": 7, "A": 7, "T": 7, "B": 6},
          "14F+13M = 7S+7A+7T+6B = 27")
    exports = [export_prompt(v) for v in ORIGINAL_PROMPTS]
    check("prompt_exporter_adds_432_and_arr",
          all(not e["original_has_432"] for e in exports)
          and all(e["desk_completed_prompt"].startswith(
              e["original_prompt"]) for e in exports)
          and all("432 Hz" in e["desk_completed_prompt"]
                  and ARR_LINES[0] in e["desk_completed_prompt"]
                  and ARR_LINES[1] in e["desk_completed_prompt"]
                  and "attestation" in
                  e["desk_completed_prompt"].lower()
                  for e in exports),
          "originals verbatim (no 432, as courted); desk form "
          "adds 432 seat, attestation flag, canonical ARR")
    return {"checks": checks,
            "all_pass": all(c["pass"] for c in checks),
            "passed": sum(c["pass"] for c in checks),
            "total": len(checks)}


def report():
    """The instrument's face: seal, banks, structures, gates."""
    return {"seat": "Hale Kali 44/61/105",
            "status": "BUILT (data instrument; no audio claim)",
            "seal": seal(), "key": KEY,
            "chord_loop": list(CHORD_LOOP), "choir": CHOIR,
            "lead": LEAD,
            "structures": {v: structure(v) for v in VERSIONS},
            "hook_violations": check_hook_map(hook_map()),
            "attestation_gate": ATTESTATION_GATE,
            "diagnostics": diagnostics()}


if __name__ == "__main__":
    import json
    print(json.dumps(report(), indent=2, ensure_ascii=False,
                     default=str))
    assert diagnostics()["all_pass"]
    print("93 — Method of Science. Aim of Religion.")

# ── Colophon ───────────────────────────────────────────────────────────────
# Struck 2026-12-21 under the founder's implement order, COURT-A
# §V.1 entire. Exclusive authorship as headed.
# Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.

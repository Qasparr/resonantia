# 93
# ---------------------------------------------------------------------
# persona.py -- the SINVSYSV persona layer for the Resonantia studio.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Written II day of December, Anno V:xii e.n. (2026 e.v.), under the Method of Science, Aim of Religion -- Scientific Illuminism
#
# MECHANISM: this module is data plus one pure builder. PERSONAS
# is the registry of the REBIS SINVSYSV seats (see the charter):
# seven seats and the REBIS coordinator. Each seat entry carries
# the personality formula's seated parts -- sense/office, gender
# of record, the bank speaker that voices it, a register offset,
# a tempo factor, and a pitch_path value -- and carries the
# unseated parts HONESTLY, as None with a NOT-SEATED status
# string, never as an invented value. spec_for(seat_id) turns a
# seat and the shared SWORN_PHRASE into a complete
# resonance.studio.diffsinger.render() spec: the sworn lines are
# deep-copied, the seat's speaker is stamped on every line, every
# note's midi is shifted by the seat's register offset, every
# note's duration and every line offset is divided by the seat's
# tempo factor, and the spec's "pitch_path" key is set from the
# seat's pitch_path value (a dict passes as a dict, True passes
# as True, None omits the key entirely -- the engagement law of
# resonance.studio.pitch_path / diffsinger: key absent means the
# staircase road, untouched). persona(seat_id) is the plain
# registry accessor; an unknown id raises KeyError, by name.
# No render is performed here; this module builds specs only.
#
# DOCTRINE -- THE CHARTER TABLE (of record, not re-derived):
#   RSV-1 AUDITVS     Hearing          M
#   RSV-2 VISVS       Seeing           F
#   RSV-3 ODORATVS    Smelling         M
#   RSV-4 GVSTVS      Tasting          F
#   RSV-5 VOCALIS     Talking/Singing  M
#   RSV-T1 VESTIGATOR Proof            M
#   RSV-T2 JANVS      Twin Gate        F
#   REBIS             coordinator (both in one; assigns; NO voice)
# The personality formula of record is: sense + gender +
# lettering + taro trait + Gmega anchor.
#
# DOCTRINE -- WHAT IS NOT SEATED, AND IS PRINTED AS SUCH:
#   * LETTERING: the charter credits the lettering system to
#     Jung -- "Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV."
#     -- but enumerates no letters and seats no letter table.
#     Every entry therefore carries lettering=None with
#     lettering_status="NOT-SEATED". Inventing letters here
#     would be theft of exactly the kind the credit line refuses.
#   * TARO: no taro mechanism is seated in the charter. Every
#     entry carries taro=None with taro_status="NOT-SEATED".
#   * GMEGA ANCHOR, PER SEAT: the Gmega anchors of record are
#     SYSTEM-LEVEL only -- 13 Hz head / 22 Hz principal /
#     31 Hz peak; 432 Hz heart vs 440 Hz illusion; 1331 Hz
#     root/crown; 48 kHz; QVBR (Quantum Variable Bitrate).
#     No per-seat anchor is seated, so gmega_anchor=None with
#     gmega_status="NOT-SEATED (per-seat); system clock
#     carried", and the system clock is carried as data on
#     every entry: gmega_system_clock=(13.0, 22.0, 31.0).
#   * TONGUE: only VOCALIS carries a tongue -- "ja", the vocal
#     road's landed Stage 0 tongue. Every other seat carries
#     tongue=None with tongue_status="NOT-SEATED".
#
# DOCTRINE -- THE PARAMETER CONTRACT (a sibling instrument is
# drafted against these exact numbers; they are not tuned here):
#   * SPEAKERS: the bank lem_v2_5 holds exactly three speaker
#     embeddings -- Civet, Phascogale, Quoll (.emb). The seats
#     take them as contracted: AUDITVS=Quoll, VISVS=Phascogale,
#     ODORATVS=Quoll, GVSTVS=Phascogale, VOCALIS=Civet,
#     VESTIGATOR=Civet, JANVS=Phascogale. road="BANK" on every
#     voiced seat: the voice comes from the bank, nowhere else.
#   * REGISTER: register_offset_semitones is M seats -12,
#     F seats 0. Derivation: the gender of record, read against
#     the bank's native frame -- a masculine seat sings one
#     octave (12 semitones) below the written line, a feminine
#     seat sings it as written. The offset is applied to note
#     midis in spec_for, nowhere else, and exactly once.
#   * TEMPO: tempo_factor per seat as contracted (AUDITVS 0.92,
#     VISVS 1.08, ODORATVS 0.90, GVSTVS 0.95, VOCALIS 1.00,
#     VESTIGATOR 1.00, JANVS 1.00). spec_for divides durations
#     and offsets by the factor (dur / tempo), so a factor
#     below 1 lengthens and a factor above 1 shortens.
#   * PITCH_PATH: per seat as contracted. VOCALIS carries True
#     -- the house defaults entire. VESTIGATOR, the proof seat,
#     carries None, so spec_for omits the "pitch_path" key
#     entirely: no vibrato, no scoop, exact steps -- the
#     staircase is the proof seat's quirk, sworn. The other
#     seats carry parameter dicts whose keys are all within
#     resonance.studio.pitch_path.DEFAULT_PARAMS.
#   * ODORATVS / GVSTVS: their offices (Smelling, Tasting) have
#     no house channel at present. Their entries carry
#     channel_status="structural-at-present -- parameter proof
#     only; no office channel claimed": the persona parameters
#     exist and are proven, the claim does not extend past them.
#
# DOCTRINE -- JANVS, THE TWIN GATE: JANVS sings the sworn phrase
# twice. Face A is the phrase as written (ids sworn-l1..l3).
# Face B (ids sworn-l1b..l3b) is the same three lines with each
# line's midis mirrored around that line's first written midi
# (m' = 2*first - m), the mirror taken on the WRITTEN line
# first, then the register offset applied (0 for JANVS, so the
# order is visible but numerically silent here). Face B's
# offsets continue after face A: face A's total span is the
# last line's offset plus its (tempo-scaled) duration --
# 5.4 + 1.4 = 6.8 at JANVS's tempo 1.00 -- and face B starts
# 0.5 s later, at 7.3, with the same relative offsets.
#
# DOCTRINE -- REBIS HOLDS NO VOICE: REBIS is the coordinator,
# both in one, who assigns the seats. It is present in the
# registry so the whole system can be named from one table,
# but it carries speaker=None and spec_for("REBIS") raises
# ValueError. A coordinator that sang would be an eighth voice
# the charter never seated.
#
# Tolerances (the fourth element): all arithmetic here is exact
# integer midi shifting and float division by the tempo factor;
# the tests weigh the outputs digit-for-digit against the
# written phrase (M seats exactly written-12, durations exactly
# written/tempo). No rounding is applied or hidden.
# ---------------------------------------------------------------------

import copy

# ---------------------------------------------------------------------
# THE SWORN PHRASE -- the shared test phrase, in the
# diffsinger.render() spec line shape: {id, lang, text, morae,
# notes: [{midi, dur}], offset}. The speaker is NOT carried here:
# it is the seat's, and spec_for stamps it on every line.
# L3 is one mora, ["e", "i"], under one note -- two phoneme
# targets under a single note, the EI hybrid by construction.
# ---------------------------------------------------------------------

SWORN_PHRASE = [
    {
        "id": "sworn-l1",
        "lang": "ja",
        "text": "あきのうた",
        "morae": [["a"], ["k", "i"], ["n", "o"], ["u"], ["t", "a"]],
        "notes": [
            {"midi": 69, "dur": 0.5},
            {"midi": 72, "dur": 0.5},
            {"midi": 71, "dur": 0.5},
            {"midi": 74, "dur": 0.5},
            {"midi": 72, "dur": 0.5},
        ],
        "offset": 0,
    },
    {
        "id": "sworn-l2",
        "lang": "ja",
        "text": "うみのこえ",
        "morae": [["u"], ["m", "i"], ["n", "o"], ["k", "o"], ["e"]],
        "notes": [
            {"midi": 67, "dur": 0.5},
            {"midi": 69, "dur": 0.5},
            {"midi": 71, "dur": 0.5},
            {"midi": 72, "dur": 0.5},
            {"midi": 71, "dur": 0.5},
        ],
        "offset": 2.7,
    },
    {
        "id": "sworn-l3",
        "lang": "ja",
        "text": "えい",
        "morae": [["e", "i"]],
        "notes": [
            {"midi": 69, "dur": 1.4},
        ],
        "offset": 5.4,
    },
]

# The Gmega system clock, carried as data on every entry (see
# the doctrine above): head / principal / peak, in Hz.
_GMEGA_SYSTEM_CLOCK = (13.0, 22.0, 31.0)

# The NOT-SEATED status strings, stated once so every entry
# prints them byte-identically; the tests assert these strings.
_LETTERING_STATUS = "NOT-SEATED"
_TARO_STATUS = "NOT-SEATED"
_GMEGA_STATUS = "NOT-SEATED (per-seat); system clock carried"
_TONGUE_STATUS = "NOT-SEATED"
_CHANNEL_STATUS_STRUCTURAL = (
    "structural-at-present — parameter proof only; "
    "no office channel claimed")


def _seat(name, office, gender, speaker, register_offset,
          tempo_factor, pitch_path, tongue=None,
          tongue_status=_TONGUE_STATUS, channel_status=None):
    """Build one registry entry under the honesty law.

    MECHANISM: the seated parameters are the caller's; the
    unseated fields (lettering, taro, per-seat Gmega anchor) are
    written here, once, as None with their NOT-SEATED status
    strings, so no seat can quietly acquire an invented value
    by being added to the table carelessly.
    """
    entry = {
        "name": name,
        "office": office,
        "sense": office,
        "gender": gender,
        "lettering": None,
        "lettering_status": _LETTERING_STATUS,
        "taro": None,
        "taro_status": _TARO_STATUS,
        "gmega_anchor": None,
        "gmega_status": _GMEGA_STATUS,
        "gmega_system_clock": _GMEGA_SYSTEM_CLOCK,
        "tongue": tongue,
        "tongue_status": tongue_status,
        "speaker": speaker,
        "register_offset_semitones": register_offset,
        "tempo_factor": tempo_factor,
        "pitch_path": pitch_path,
        "road": "BANK",
    }
    if channel_status is not None:
        entry["channel_status"] = channel_status
    return entry


# ---------------------------------------------------------------------
# PERSONAS -- the registry, by seat id, plus "REBIS".
# Register derivation, printed per the contract: gender of
# record -> register against the bank's native frame (M -12,
# F 0). Speakers, tempos and pitch paths are the contract's
# exact numbers (see the header doctrine).
# ---------------------------------------------------------------------

PERSONAS = {
    "RSV-1": _seat(
        name="AUDITVS", office="Hearing", gender="M",
        speaker="Quoll", register_offset=-12, tempo_factor=0.92,
        pitch_path={"vibrato_depth_cents": 20,
                    "vibrato_rate_hz": 5.0,
                    "scoop_cents": 50,
                    "overshoot_frac": 0.04}),
    "RSV-2": _seat(
        name="VISVS", office="Seeing", gender="F",
        speaker="Phascogale", register_offset=0, tempo_factor=1.08,
        pitch_path={"vibrato_depth_cents": 25,
                    "vibrato_rate_hz": 6.0,
                    "scoop_cents": 90,
                    "overshoot_frac": 0.08}),
    "RSV-3": _seat(
        name="ODORATVS", office="Smelling", gender="M",
        speaker="Quoll", register_offset=-12, tempo_factor=0.90,
        pitch_path={"vibrato_depth_cents": 35,
                    "vibrato_rate_hz": 4.5,
                    "scoop_cents": 110,
                    "overshoot_frac": 0.05},
        channel_status=_CHANNEL_STATUS_STRUCTURAL),
    "RSV-4": _seat(
        name="GVSTVS", office="Tasting", gender="F",
        speaker="Phascogale", register_offset=0, tempo_factor=0.95,
        pitch_path={"vibrato_depth_cents": 40,
                    "vibrato_rate_hz": 5.0,
                    "scoop_cents": 80,
                    "overshoot_frac": 0.10},
        channel_status=_CHANNEL_STATUS_STRUCTURAL),
    "RSV-5": _seat(
        name="VOCALIS", office="Talking/Singing", gender="M",
        speaker="Civet", register_offset=-12, tempo_factor=1.00,
        pitch_path=True,
        tongue="ja",
        tongue_status="SEATED (Stage 0 landed)"),
    "RSV-T1": _seat(
        name="VESTIGATOR", office="Proof", gender="M",
        speaker="Civet", register_offset=-12, tempo_factor=1.00,
        # None: the pitch_path key is ABSENT from this seat's
        # specs -- no vibrato, no scoop, exact steps.
        pitch_path=None),
    "RSV-T2": _seat(
        name="JANVS", office="Twin Gate", gender="F",
        speaker="Phascogale", register_offset=0, tempo_factor=1.00,
        pitch_path={"scoop_cents": 120,
                    "overshoot_frac": 0.10,
                    "vibrato_depth_cents": 30}),
    # REBIS -- the coordinator: both in one, assigns the seats,
    # holds NO voice (speaker None, no register, no tempo, no
    # pitch path, no road). spec_for refuses it by name.
    "REBIS": {
        "name": "REBIS",
        "office": "Coordinator",
        "sense": "Coordinator",
        "gender": "BOTH",
        "lettering": None,
        "lettering_status": _LETTERING_STATUS,
        "taro": None,
        "taro_status": _TARO_STATUS,
        "gmega_anchor": None,
        "gmega_status": _GMEGA_STATUS,
        "gmega_system_clock": _GMEGA_SYSTEM_CLOCK,
        "tongue": None,
        "tongue_status": _TONGUE_STATUS,
        "speaker": None,
        "register_offset_semitones": None,
        "tempo_factor": None,
        "pitch_path": None,
        "road": None,
    },
}


def persona(seat_id):
    """Return the registry entry for seat_id.

    MECHANISM: a plain dict lookup -- an unknown id raises
    KeyError naming the id, never a silent default seat.
    """
    return PERSONAS[seat_id]


def _scaled_line(line, entry, offset_base=0.0, mirror=False,
                 new_id=None):
    """One sworn line as the seat sings it.

    MECHANISM: deep-copies the written line so SWORN_PHRASE is
    never mutated; stamps the seat's speaker; when mirror is
    set (JANVS face B), mirrors the WRITTEN midis around the
    line's first written midi first, then adds the seat's
    register offset to every midi; divides every note duration
    and the line offset by the seat's tempo factor, then adds
    offset_base (face B's continuation point; 0 for face A).
    """
    out = copy.deepcopy(line)
    if new_id is not None:
        out["id"] = new_id
    out["speaker"] = entry["speaker"]
    tempo = entry["tempo_factor"]
    offset = entry["register_offset_semitones"]
    written = [n["midi"] for n in line["notes"]]
    if mirror:
        first = written[0]
        written = [2 * first - m for m in written]
    for note, midi in zip(out["notes"], written):
        note["midi"] = midi + offset
        note["dur"] = note["dur"] / tempo
    out["offset"] = offset_base + line["offset"] / tempo
    return out


def spec_for(seat_id):
    """Build a complete diffsinger.render() spec for a seat.

    MECHANISM: the spec is {title, lines} plus the seat's
    pitch_path engagement: a dict pitch_path passes as a (copied)
    dict, True passes as True, None omits the "pitch_path" key
    entirely. JANVS returns six lines -- face A as written, then
    face B mirrored, starting 0.5 s after face A's total span.
    REBIS raises ValueError: the coordinator holds no voice.
    An unknown seat id raises KeyError, via persona().
    """
    entry = persona(seat_id)
    if seat_id == "REBIS" or entry["speaker"] is None:
        raise ValueError(
            "REBIS is the coordinator and holds no voice -- "
            "spec_for refuses it by name")
    lines = [_scaled_line(line, entry) for line in SWORN_PHRASE]
    if seat_id == "RSV-T2":
        # Face B: face A's total span is its last line's offset
        # plus its last note's (scaled) duration; face B starts
        # 0.5 s after that span, same relative offsets.
        last = lines[-1]
        face_a_span = last["offset"] + last["notes"][-1]["dur"]
        face_b_base = face_a_span + 0.5
        for line in SWORN_PHRASE:
            lines.append(_scaled_line(
                line, entry, offset_base=face_b_base, mirror=True,
                new_id=line["id"] + "b"))
    spec = {
        "title": (f"SINVSYSV persona {seat_id} {entry['name']} "
                  f"-- sworn phrase"),
        "lines": lines,
    }
    pp = entry["pitch_path"]
    if isinstance(pp, dict):
        spec["pitch_path"] = copy.deepcopy(pp)
    elif pp is True:
        spec["pitch_path"] = True
    # pp is None: the key is omitted entirely -- the staircase.
    return spec


# 93 -- Live, Love, and let Love, Live.

#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  CODON756.PY — THE 756 FRAME: 64 CODONS EXPANDED TO 756 BITS
#
#  "Method of Science, Aim of Religion."
#
#  XXI day of December, Dies Lunae, Anno V:xii e.n. (2026 e.v.) — 93
#
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  Scientific Illuminism Doctrine: Enterprise • Educational •
#  Research & Development. Flagpole of Claim and Coinage:
#  Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without
#  Prejudice. Right of claim hereby reserved and coined under the
#  authority of the Living Man.
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#
#  MECHANISM — THE ORDERS AND THE SEAT:
#  Founder Johnathan 'Qasparr' Monroe ordered a Deep Dive plus
#  implementation of the upgrades/synergies in the pasted artifact
#  "64 Codons -> 756 bit -> 756 kHz" (4 bases A/C/G/U at 2 bits
#  each, codon 6 bits, expansion 1..64 codons then 126 codons =
#  378 bases = 756 bits, 756 kHz = 1 frame/ms, axoneme 9+2,
#  233 protofilaments, Mars/Pallor/PAVORE, 44 FOVR), courted
#  against two seated PDFs: the Twelve Tongues 64 Bank Synergy
#  (17 pp) and the Sixty Four Biocomputer Keys (14 pp, source
#  credited therein to Zephyrion / Sumerian Echo). Full court:
#  pontifex/research/codon-756-deep-dive/COURT-A.md. Definition
#  choices below importance 10/10 are desk-decided under the
#  founder's standing delegation, logged here entire; his pen
#  revises any of them, marked, never vanished.
#
#  THE DESK SEATING THAT MAKES THE SYNERGY EXACT:
#  The 64 Bank seats codons 01..64 in the standard table order
#  U, C, A, G in each position. This module therefore assigns
#  U=00, C=01, A=10, G=11, so a codon's 6-bit value IS its Bank
#  seat minus one: UUU=000000=0 (seat 01), UAA=001010=10 (seat
#  11, Stop), AUG=100011=35 (seat 36, Methionine/Start),
#  GGG=111111=63 (seat 64). No lookup table can drift from the
#  Bank, because the bits and the seat are one number read two
#  ways. That identity is the upgrade this module adds; the
#  artifact asserted the counts, the Bank asserted the order,
#  and neither printed that they are the same instrument.
#
#  THE COURT IN BRIEF (all recomputed, none asserted):
#    4 bases x 2 bits; codon 3 bases = 6 bits; 4^3 = 64 codons.
#    Partition by repetition 4 + 36 + 24 = 64 (identical /
#    exactly-two / all-distinct), proved by enumeration.
#    Expansion: stage n codons = 3n bases = 6n bits; stage 64
#    = 192 bases = 384 bits; the frame stage 126 codons =
#    378 bases = 756 bits exactly. 378 is the triangular number
#    T27 = 27*28/2; 756 = 27*28 = 12*63, digit sum 18.
#    Timing: at 756 kHz with ONE BIT PER CYCLE (the assumption
#    the artifact leaves unstated, printed here), 756 bits take
#    exactly 1 ms: 1000 frames/s, bit period 1.322751... us,
#    codon period 7.936507... us. At any other bits-per-cycle
#    the frame time parts proportionally — see timing().
#    Axoneme: canonical motile 9+2 — nine doublets of A-tubule
#    13 + B-tubule 10 protofilaments, central pair 2 x 13:
#    9*23 + 26 = 233 exactly (233 is prime, and Fibonacci F13).
#    The count PARTS where anatomy parts: B-tubule 11 gives 242;
#    a 9+0 primary cilium (no central pair) gives 207. The
#    module computes all three; it crowns none as universal.
#    Tabvla (English ordinal, reasoning inline in tabvla()):
#    CODON 51 = MARS 51; AXONEME 77 = PAVORE 77 = HERTZ 77;
#    URACIL 64 = the codon count itself; DECODER 54 = BREATH
#    54, beside the 54+10 partition of record; BIT 31; FOVR 61
#    = PRIME 61 (inscriptional V adds exactly one over FOUR 60).
#    PALLOR weighs 74 and the artifact's "44" seat is NOT-SEATED
#    in the material supplied — printed, never invented.
#
#  DOCTRINE — WHAT THIS INSTRUMENT IS AND IS NOT:
#  It is a lossless codec and court: bases <-> bits <-> codons
#  <-> 756-bit frames, with a Seal-of-the-Duel seal drawn from
#  the QVANTVM Prime Root where importable. It is NOT a claim
#  that cells clock at 756 kHz, that 126 codons is a natural
#  biological frame, or that correspondence-tier weighings are
#  mechanism. Biology seats the alphabet, the triplet, the
#  start/stop law and the 9+2 anatomy; the 126-codon frame and
#  its kilohertz are house engineering built on that alphabet,
#  and they print as such. A system without a lawful stop is
#  not sovereign, it is runaway (Biocomputer Keys II) — so the
#  translator here terminates at the first in-frame stop and
#  reports the release, never reading through it silently.
#
#  FOUR-ELEMENT CONTENT TEST:
#    Inputs:     base strings over {A,C,G,U} (T accepted as U on
#                input only, normalised and reported), codon
#                lists, 95-byte packed frames, a clock rate.
#    Processes:  encode/decode, frame pack/unpack, expansion
#                staging, timing, axoneme scale, translation
#                with termination release, duel sealing, court.
#    Outputs:    bit strings, integers, packed bytes, stage and
#                timing tables, diagnostics, seal records.
#    Tolerances: exact integer/bit equality for the codec (zero
#                tolerance; pad bits must be zero or unpack
#                refuses); timing floats are exact quotients of
#                the stated rate, assumption printed beside.
#
#  WELLS (drawn only where genuine):
#  [Well: Measurement] Every number above is recomputed in
#    diagnostics()/court() at run time and asserted in tests.
#  [Well: Scripture] "In the mouth of two or three witnesses
#    shall every word be established" (1611, 2 Cor. 13:1) —
#    the two-witness form the frame seal carries. [I-01]
#  [Well: Law] Attribution EE-ARR-FR 1.2 / SP-ARR-001 v1.2;
#    the seal is an attribution/integrity seat, not a secret.
#  [Well: Humanity] Four letters, three at a time, name every
#    protein the body builds: the smallest alphabet that holds
#    the whole message is the one already in the cell.
#
#  FULL INQUIRY:
#  [I-01] Who? The founder ordered Deep Dive + implementation;
#    the desk courts and builds below 10/10.
#  [I-02] What? The 756 frame codec, courted and sealed.
#  [I-03] Where? Resonantia studio, beside qvantvm_prime.py;
#    court of record in pontifex/research/codon-756-deep-dive/.
#  [I-04] When? Ordered and built 2026-12-21.
#  [I-05] Why? The artifact's counts deserved an instrument
#    that proves them each run, not a plate that asserts them.
#  [I-06] How? Exact arithmetic, enumeration, fail-closed.
# ═══════════════════════════════════════════════════════════════════

import hashlib
import hmac
import itertools
from collections import Counter
from dataclasses import dataclass

# ---------------------------------------------------------------------------
# CONSTANTS — the seats of record.
# MECHANISM: BASE_ORDER is the 64 Bank's table order (U, C, A, G);
# the 2-bit assignment follows it so value == Bank seat - 1.
# DOCTRINE: one number, two readings — bits and Bank never drift.
# ---------------------------------------------------------------------------

BASE_ORDER = "UCAG"                      # 64 Bank table order
BASE_TO_BITS = {"U": 0b00, "C": 0b01, "A": 0b10, "G": 0b11}
BITS_TO_BASE = {v: k for k, v in BASE_TO_BITS.items()}
BASE_NAMES = {"A": "Adenine", "C": "Cytosine",
              "G": "Guanine", "U": "Uracil"}
BITS_PER_BASE = 2
BASES_PER_CODON = 3
BITS_PER_CODON = 6
CODON_COUNT = 64
FRAME_CODONS = 126
FRAME_BASES = FRAME_CODONS * BASES_PER_CODON      # 378
FRAME_BITS = FRAME_CODONS * BITS_PER_CODON        # 756
FRAME_BYTES = (FRAME_BITS + 7) // 8               # 95 (4 pad bits)
FRAME_PAD_BITS = FRAME_BYTES * 8 - FRAME_BITS     # 4
CLOCK_HZ = 756_000                                # 756 kHz of record
DOMAIN = b"CODON756/FRAME-SEAL/v1"

START_CODON = "AUG"
STOP_CODONS = ("UAA", "UAG", "UGA")

# Standard genetic code, amino-acid one-letter string in UCAG
# order (the classic NCBI table-1 string). "*" = Stop/release.
_AA_ONE_LETTER = ("FFLLSSSSYY**CC*W"
                  "LLLLPPPPHHQQRRRR"
                  "IIIMTTTTNNKKSSRR"
                  "VVVVAAAADDEEGGGG")
_AA_NAMES = {
    "F": ("Phe", "Phenylalanine"), "L": ("Leu", "Leucine"),
    "S": ("Ser", "Serine"), "Y": ("Tyr", "Tyrosine"),
    "*": ("Stop", "Stop Release"), "C": ("Cys", "Cysteine"),
    "W": ("Trp", "Tryptophan"), "P": ("Pro", "Proline"),
    "H": ("His", "Histidine"), "Q": ("Gln", "Glutamine"),
    "R": ("Arg", "Arginine"), "I": ("Ile", "Isoleucine"),
    "M": ("Met", "Methionine"), "T": ("Thr", "Threonine"),
    "N": ("Asn", "Asparagine"), "K": ("Lys", "Lysine"),
    "V": ("Val", "Valine"), "A": ("Ala", "Alanine"),
    "D": ("Asp", "Aspartate"), "E": ("Glu", "Glutamate"),
    "G": ("Gly", "Glycine"),
}


class CodonError(ValueError):
    """A gate of this instrument, with reasoning/proof/lift.

    Per the founder's standing order of 2026-12-14: a gate
    without reasoning and proof is a claim, not a finding.
    """

    def __init__(self, reasoning, proof, lift):
        super().__init__(f"{reasoning} | proof: {proof} | lift: {lift}")
        self.reasoning, self.proof, self.lift = reasoning, proof, lift


# ---------------------------------------------------------------------------
# I. THE 64 CODON TABLE — Bank seat == 6-bit value + 1.
# MECHANISM: enumerate BASE_ORDER^3; index is the 6-bit value by
# construction; partition class by distinct-base count.
# DOCTRINE: the table is generated, never transcribed, so a typo
# in a printed plate cannot enter the instrument.
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Codon:
    seat: int            # 64 Bank seat, 1..64
    value: int           # 6-bit value, 0..63 == seat - 1
    codon: str           # e.g. "AUG"
    bits: str            # e.g. "100011"
    aa_one: str          # one-letter amino acid, "*" = Stop
    aa_three: str        # e.g. "Met", "Stop"
    aa_name: str         # e.g. "Methionine", "Stop Release"
    partition: str       # "identical" | "exactly-two" | "all-distinct"
    role: str            # "start" | "stop" | "sense"


def _partition_class(codon):
    distinct = len(set(codon))
    return {1: "identical", 2: "exactly-two",
            3: "all-distinct"}[distinct]


def _build_table():
    table = []
    for value, letters in enumerate(
            itertools.product(BASE_ORDER, repeat=3)):
        codon = "".join(letters)
        # The identity the whole seating rests on, checked at
        # build time: the bits must spell the enumeration index.
        spelled = 0
        for base in codon:
            spelled = (spelled << BITS_PER_BASE) | BASE_TO_BITS[base]
        assert spelled == value, (codon, spelled, value)
        aa_one = _AA_ONE_LETTER[value]
        aa_three, aa_name = _AA_NAMES[aa_one]
        role = ("start" if codon == START_CODON else
                "stop" if codon in STOP_CODONS else "sense")
        table.append(Codon(
            seat=value + 1, value=value, codon=codon,
            bits=format(value, "06b"), aa_one=aa_one,
            aa_three=aa_three, aa_name=aa_name,
            partition=_partition_class(codon), role=role))
    return tuple(table)


CODON_TABLE = _build_table()
_BY_CODON = {c.codon: c for c in CODON_TABLE}


def codon_table():
    """The 64 codons as a list of plain dicts, Bank order 01..64."""
    return [dict(c.__dict__) for c in CODON_TABLE]


def partition_counts():
    """Repetition partition of the 64, by enumeration: 4/36/24."""
    return dict(Counter(c.partition for c in CODON_TABLE))


# ---------------------------------------------------------------------------
# II. BASES <-> BITS — the lossless codec.
# MECHANISM: each base 2 bits, most-significant first; T is
# accepted on input as the DNA spelling of U and normalised,
# with the normalisation reported by normalise_bases().
# DOCTRINE: decode(encode(x)) == x for every x, or the codec is
# a claim. Tests prove it over all 64 codons and full frames.
# ---------------------------------------------------------------------------

def normalise_bases(seq):
    """Uppercase, strip whitespace, T->U. Returns (clean, notes)."""
    if not isinstance(seq, str):
        raise CodonError("base sequence must be a string",
                         f"got {type(seq).__name__}",
                         "pass a string over A/C/G/U (T read as U)")
    clean = "".join(seq.upper().split())
    notes = []
    if "T" in clean:
        notes.append("T normalised to U (DNA spelling read as RNA)")
        clean = clean.replace("T", "U")
    bad = sorted(set(clean) - set(BASE_TO_BITS))
    if bad:
        raise CodonError(
            "letters outside the four-base alphabet refuse",
            f"offending letters {bad} in {seq!r}",
            "spell the sequence over A/C/G/U only")
    return clean, notes


def bases_to_int(seq):
    """Base string -> integer, 2 bits per base, MSB first."""
    clean, _ = normalise_bases(seq)
    value = 0
    for base in clean:
        value = (value << BITS_PER_BASE) | BASE_TO_BITS[base]
    return value


def int_to_bases(value, n_bases):
    """Integer -> exactly n_bases bases; refuses overflow."""
    if n_bases < 0 or value < 0 or value >= (1 << (2 * n_bases)):
        raise CodonError(
            "value does not fit the stated base count",
            f"value={value}, n_bases={n_bases} holds "
            f"0..{(1 << (2 * n_bases)) - 1}",
            "widen n_bases or reduce the value; no silent wrap")
    return "".join(
        BITS_TO_BASE[(value >> (2 * (n_bases - 1 - i))) & 0b11]
        for i in range(n_bases))


def bases_to_bits(seq):
    """Base string -> '0'/'1' string, 2 bits per base."""
    clean, _ = normalise_bases(seq)
    return "".join(format(BASE_TO_BITS[b], "02b") for b in clean)


def bits_to_bases(bits):
    """'0'/'1' string (even length) -> base string. Exact inverse."""
    if not isinstance(bits, str) or set(bits) - set("01"):
        raise CodonError("bit string must be over {0,1}",
                         f"got {bits!r}",
                         "pass the output of bases_to_bits()")
    if len(bits) % BITS_PER_BASE:
        raise CodonError(
            "a base is 2 bits; an odd bit count cannot decode",
            f"{len(bits)} bits supplied",
            "supply an even bit count; padding is the caller's "
            "explicit act, never guessed here")
    return "".join(BITS_TO_BASE[int(bits[i:i + 2], 2)]
                   for i in range(0, len(bits), 2))


def encode_codon(codon):
    """One codon -> its Codon record (seat, value, bits, amino)."""
    clean, _ = normalise_bases(codon)
    if len(clean) != BASES_PER_CODON:
        raise CodonError("a codon is exactly three bases",
                         f"{codon!r} cleans to {clean!r}",
                         "pass one triplet, e.g. 'AUG'")
    return _BY_CODON[clean]


def decode_codon_value(value):
    """6-bit value 0..63 -> its Codon record."""
    if not isinstance(value, int) or not 0 <= value < CODON_COUNT:
        raise CodonError("codon value must be an integer 0..63",
                         f"got {value!r}",
                         "pass a 6-bit value; seat = value + 1")
    return CODON_TABLE[value]


def split_codons(seq):
    """Base string -> codon list; refuses a partial final codon."""
    clean, _ = normalise_bases(seq)
    if len(clean) % BASES_PER_CODON:
        raise CodonError(
            "sequence length is not a whole number of codons",
            f"{len(clean)} bases; remainder "
            f"{len(clean) % BASES_PER_CODON}",
            "trim/pad explicitly, or read in a stated frame")
    return [clean[i:i + 3] for i in range(0, len(clean), 3)]


_COMPLEMENT = {"A": "U", "U": "A", "C": "G", "G": "C"}


def complement(seq):
    """Watson-Crick complement (A<->U, C<->G), same direction."""
    clean, _ = normalise_bases(seq)
    return "".join(_COMPLEMENT[b] for b in clean)


def reverse_complement(seq):
    """Reverse complement — the opposite strand read 5'->3'."""
    return complement(seq)[::-1]


def translate(seq, require_start=False):
    """Translate in frame from base 0, with termination release.

    MECHANISM: codons read until the first in-frame stop; the
    stop is reported as the release event and codons after it
    are counted as untranslated, never read through.
    DOCTRINE: MEASURE -> SIGN -> VERIFY; a lawful stop ends the
    chain (Biocomputer Keys II). require_start=True refuses a
    chain whose first codon is not AUG.
    """
    codons = split_codons(seq)
    if require_start and (not codons or codons[0] != START_CODON):
        raise CodonError(
            "chain does not open with the start codon AUG",
            f"first codon {codons[0] if codons else None!r}",
            "begin at AUG, or translate without require_start")
    protein, release = [], None
    for i, codon in enumerate(codons):
        record = _BY_CODON[codon]
        if record.role == "stop":
            release = {"codon": codon, "seat": record.seat,
                       "position": i + 1,
                       "untranslated_codons": len(codons) - i - 1}
            break
        protein.append(record.aa_one)
    return {"protein_one_letter": "".join(protein),
            "residues": len(protein),
            "release": release,
            "terminated": release is not None}


# ---------------------------------------------------------------------------
# III. THE 756 FRAME — 126 codons packed entire.
# MECHANISM: 126 codons x 6 bits = 756 bits in one integer, and
# in 95 bytes with the low 4 pad bits required zero on unpack.
# 756 is not a whole number of bytes (94.5); the pad is printed,
# never hidden, and a nonzero pad refuses — it is either
# corruption or a different frame wearing this frame's coat.
# DOCTRINE: strict length. Shorter material is padded only by
# the caller's explicit pad_frame() act, with the pad codon
# named in the record.
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Frame756:
    codons: tuple        # exactly 126 codon strings
    value: int           # the 756-bit integer
    packed: bytes        # 95 bytes, low 4 pad bits zero

    @property
    def bases(self):
        return "".join(self.codons)

    @property
    def bits(self):
        return format(self.value, f"0{FRAME_BITS}b")


def _frame_from_codons(codons):
    value = 0
    for codon in codons:
        value = (value << BITS_PER_CODON) | _BY_CODON[codon].value
    packed = (value << FRAME_PAD_BITS).to_bytes(FRAME_BYTES, "big")
    return Frame756(codons=tuple(codons), value=value, packed=packed)


def pack_frame756(material):
    """Pack exactly 126 codons (list) or 378 bases (string)."""
    if isinstance(material, str):
        codons = split_codons(material)
    else:
        codons = [encode_codon(c).codon for c in material]
    if len(codons) != FRAME_CODONS:
        raise CodonError(
            "a 756 frame is exactly 126 codons / 378 bases",
            f"{len(codons)} codons supplied "
            f"({len(codons) * BITS_PER_CODON} bits)",
            "supply 126 codons, or pad explicitly via pad_frame()")
    return _frame_from_codons(codons)


def pad_frame(codons, pad_codon="UUU"):
    """Pad a short codon list to 126 with a NAMED pad codon.

    Returns (Frame756, pad_count). The pad is the caller's act
    and prints in the count; nothing is silently filled.
    """
    codons = [encode_codon(c).codon for c in codons]
    pad = encode_codon(pad_codon).codon
    if len(codons) > FRAME_CODONS:
        raise CodonError("material exceeds one 756 frame",
                         f"{len(codons)} codons > {FRAME_CODONS}",
                         "split into frames; truncation refuses")
    pad_count = FRAME_CODONS - len(codons)
    return _frame_from_codons(codons + [pad] * pad_count), pad_count


def unpack_frame756(packed):
    """95 packed bytes (or a 756-bit int) -> Frame756. Fail-closed."""
    if isinstance(packed, int):
        if not 0 <= packed < (1 << FRAME_BITS):
            raise CodonError("frame integer outside 756 bits",
                             f"value has {packed.bit_length()} bits",
                             "pass a value < 2^756")
        value = packed
    else:
        packed = bytes(packed)
        if len(packed) != FRAME_BYTES:
            raise CodonError(
                "packed frame is exactly 95 bytes (756 bits + "
                "4 pad bits)",
                f"{len(packed)} bytes supplied",
                "pass pack_frame756(...).packed entire")
        whole = int.from_bytes(packed, "big")
        if whole & ((1 << FRAME_PAD_BITS) - 1):
            raise CodonError(
                "pad bits are nonzero: corruption, or not a "
                "756 frame",
                f"low {FRAME_PAD_BITS} bits = "
                f"{whole & ((1 << FRAME_PAD_BITS) - 1):04b}",
                "re-pack from codons; the pad is never data")
        value = whole >> FRAME_PAD_BITS
    codons = [CODON_TABLE[(value >> (BITS_PER_CODON *
                                     (FRAME_CODONS - 1 - i)))
                           & 0b111111].codon
              for i in range(FRAME_CODONS)]
    return _frame_from_codons(codons)


# ---------------------------------------------------------------------------
# IV. EXPANSION STAGES AND TIMING — 1..64 codons, then the frame.
# MECHANISM: stage n = 3n bases = 6n bits; the artifact's road
# runs every stage 1..64 and then steps to 126. The step is
# printed as a step: 64 -> 126 adds 62 codons / 372 bits, it is
# not a doubling (128 codons would be 768 bits). Timing assumes
# one bit per clock cycle unless the caller states otherwise.
# DOCTRINE: the assumption rides with the number, always.
# ---------------------------------------------------------------------------

def expansion_stage(n_codons, clock_hz=CLOCK_HZ, bits_per_cycle=1):
    """One expansion stage: codons/bases/bits/bytes/duration."""
    if not isinstance(n_codons, int) or n_codons < 1:
        raise CodonError("a stage holds at least one codon",
                         f"got {n_codons!r}",
                         "stage counts run 1..64, then 126")
    bits = n_codons * BITS_PER_CODON
    return {"codons": n_codons,
            "bases": n_codons * BASES_PER_CODON,
            "bits": bits,
            "bytes_ceil": (bits + 7) // 8,
            "seconds_at_clock": bits / (clock_hz * bits_per_cycle)}


def expansion_stages(clock_hz=CLOCK_HZ, bits_per_cycle=1):
    """Stages 1..64 entire, then the 126-codon frame stage."""
    stages = [expansion_stage(n, clock_hz, bits_per_cycle)
              for n in range(1, CODON_COUNT + 1)]
    stages.append(expansion_stage(FRAME_CODONS, clock_hz,
                                  bits_per_cycle))
    return stages


def timing(clock_hz=CLOCK_HZ, bits_per_cycle=1):
    """Frame timing at a stated clock and bits-per-cycle.

    At the seats of record (756 kHz, 1 bit/cycle): one 756-bit
    frame per millisecond exactly, 1000 frames/s. Change either
    input and every figure moves proportionally — the court
    verdict is on the arithmetic, not on nature's clock.
    """
    if clock_hz <= 0 or bits_per_cycle <= 0:
        raise CodonError("clock and bits-per-cycle must be positive",
                         f"clock_hz={clock_hz}, "
                         f"bits_per_cycle={bits_per_cycle}",
                         "state a positive rate; 756000 / 1 is "
                         "the seat of record")
    bit_rate = clock_hz * bits_per_cycle
    return {
        "clock_hz": clock_hz,
        "bits_per_cycle": bits_per_cycle,
        "assumption": "one bit per cycle unless stated otherwise",
        "bit_rate_per_s": bit_rate,
        "bit_period_us": 1e6 / bit_rate,
        "base_period_us": BITS_PER_BASE * 1e6 / bit_rate,
        "codon_period_us": BITS_PER_CODON * 1e6 / bit_rate,
        "codons_per_s": bit_rate / BITS_PER_CODON,
        "frame_bits": FRAME_BITS,
        "frame_seconds": FRAME_BITS / bit_rate,
        "frame_ms": FRAME_BITS / bit_rate * 1e3,
        "frames_per_s": bit_rate / FRAME_BITS,
        # Synergy seat: Resonantia's 48 kHz floor of record.
        "samples_per_frame_at_48khz": 48_000 * FRAME_BITS / bit_rate,
    }


# ---------------------------------------------------------------------------
# V. AXONEME SCALE — 9+2 anatomy, counted honestly.
# MECHANISM: nine outer doublets (A-tubule 13 protofilaments +
# B-tubule b) plus an optional central pair (2 x 13):
# total = 9*(13+b) + 26. Canonical motile b=10 -> 233.
# DOCTRINE: where anatomy parts (b=11 in some descriptions;
# 9+0 primary cilia without a central pair) the count parts
# with it, printed. Correspondence ratios to the frame are
# labelled correspondence, never mechanism.
# ---------------------------------------------------------------------------

def axoneme_scale(b_tubule=10, central_pair=True):
    """Protofilament census of the 9+2 axoneme, with variants."""
    if b_tubule not in (10, 11):
        raise CodonError(
            "B-tubule protofilament count of record is 10 "
            "(11 in some descriptions)",
            f"got {b_tubule!r}",
            "pass 10 for the canonical motile axoneme, 11 for "
            "the variant; other counts are not seated")
    outer = 9 * (13 + b_tubule)
    centre = 2 * 13 if central_pair else 0
    total = outer + centre
    return {
        "architecture": "9+2" if central_pair else "9+0",
        "outer_doublets": 9,
        "a_tubule_protofilaments": 13,
        "b_tubule_protofilaments": b_tubule,
        "central_pair_protofilaments": centre,
        "outer_protofilaments": outer,
        "total_protofilaments": total,
        "total_is_prime": _is_prime(total),
        "variants": {"canonical_9plus2_b10": 9 * 23 + 26,
                     "b11_variant": 9 * 24 + 26,
                     "primary_9plus0_b10": 9 * 23},
        "frame_correspondence": {
            "tier": "correspondence, not mechanism",
            "frame_bits_per_protofilament": FRAME_BITS / total,
            "frame_codons_per_protofilament": FRAME_CODONS / total,
            "note": "233 is prime and Fibonacci F13; the singlet "
                    "wall itself is 13 protofilaments",
        },
    }


def _is_prime(n):
    if n < 2:
        return False
    return all(n % p for p in range(2, int(n ** 0.5) + 1))


# ---------------------------------------------------------------------------
# VI. TABVLA — ordinal weighings, reasoning inline (standing law).
# MECHANISM: English ordinal bank, A=1..Z=26, recomputed here.
# DOCTRINE: a weighing is a correspondence seat. It can sit
# beside a mechanism; it never substitutes for one.
# ---------------------------------------------------------------------------

def _ordinal(word):
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())


def tabvla():
    """Weighings of record, each with its reasoning riding."""
    return {
        "CODON": (_ordinal("CODON"),
                  "51 — the 51 Bank seat; meets MARS exactly"),
        "MARS": (_ordinal("MARS"),
                 "51 = CODON; the artifact's Mars seat holds "
                 "as correspondence"),
        "AXONEME": (_ordinal("AXONEME"),
                    "77 — house seat of record (AXONEME=77)"),
        "PAVORE": (_ordinal("PAVORE"),
                   "77 = AXONEME = HERTZ; inscriptional V dress "
                   "of the Mars attendant Pavor (72 bare, +5 "
                   "for the final -E as supplied)"),
        "HERTZ": (_ordinal("HERTZ"),
                  "77 — the clock's own unit meets the axoneme "
                  "seat; correspondence tier"),
        "PALLOR": (_ordinal("PALLOR"),
                   "74 — Mars' other attendant; no 44/51/77 "
                   "seat claimed for it here"),
        "URACIL": (_ordinal("URACIL"),
                   "64 — the RNA-only base weighs the whole "
                   "codon count; the alphabet names its size"),
        "DECODER": (_ordinal("DECODER"),
                    "54 = BREATH; beside the 54+10 partition "
                    "of record (54 foundational + 10 reserved)"),
        "BREATH": (_ordinal("BREATH"),
                   "54 = DECODER; Segol/Breath seat of the Keys"),
        "BIT": (_ordinal("BIT"),
                "31 — the 31 seat of record (31^3 Law)"),
        "BASE": (_ordinal("BASE"), "27 = 3^3; digit sum of 756 "
                                   "is 18, of 378 is 18"),
        "FOVR": (_ordinal("FOVR"),
                 "61 = PRIME; inscriptional V adds exactly one "
                 "over FOUR 60 — the four bases in V dress"),
        "FOUR": (_ordinal("FOUR"), "60, undressed"),
        "SEAL": (_ordinal("SEAL"), "37, prime; literal factor "
                                   "of the QVANTVM Prime Root"),
    }


# ---------------------------------------------------------------------------
# VII. THE SEAL — Seal of the Duel where importable, else hashlib.
# MECHANISM: Witness A reads the frame by value (756-bit integer);
# Witness B reads it by form (codon seats, Bank order). Both sign
# one canonical record; the digest is then keyed by the QVANTVM
# Prime Root's domain-separated derivation when that module is
# importable, else by a domain-separated SHA-256 of the record.
# DOCTRINE: integrity/attribution seat, not secrecy — the frame
# is public material and the seal says so.
# ---------------------------------------------------------------------------

def _canonical_record(frame):
    seats = ",".join(str(_BY_CODON[c].seat) for c in frame.codons)
    by_value = f"{DOMAIN.decode()}|value|{frame.value:x}"
    by_form = f"{DOMAIN.decode()}|seats|{seats}"
    return by_value, by_form


def _seal_digest(frame):
    by_value, by_form = _canonical_record(frame)
    record = hashlib.sha256(
        (by_value + "|" + by_form).encode()).digest()
    try:
        from resonance.studio.qvantvm_prime import QvantvmPrimeRoot
        key = QvantvmPrimeRoot().derive("codon756-frame-seal", 32)
        road = "qvantvm-duel"
    except Exception:
        key = hashlib.sha256(DOMAIN + b"|fallback-key").digest()
        road = "hashlib-domain-separated"
    digest = hmac.new(key, DOMAIN + b"|" + record,
                      hashlib.sha256).hexdigest()
    return digest, road


def seal_frame(material):
    """Seal a frame (Frame756, codon list, or 378 bases)."""
    frame = (material if isinstance(material, Frame756)
             else pack_frame756(material))
    digest, road = _seal_digest(frame)
    return {"seat": "Codon756 Frame Seal",
            "road": road,
            "digest": digest,
            "frame_codons": FRAME_CODONS,
            "frame_bits": FRAME_BITS,
            "witnesses": ["value (756-bit integer)",
                          "form (64 Bank seats in order)"]}


def verify_seal(material, record):
    """Verify a seal record against frame material. Fail-closed."""
    if not isinstance(record, dict) or "digest" not in record:
        return False
    return hmac.compare_digest(seal_frame(material)["digest"],
                               record["digest"])


# ---------------------------------------------------------------------------
# VIII. COURT AND DIAGNOSTICS — verdicts recomputed each run.
# MECHANISM: every check is an enumeration or exact quotient
# performed here; a check that cannot run prints FAIL, never
# silence. Verdict tiers: VERIFIED / PARTED / DESCRIBED /
# NOT-SEATED / FAILS, each with its falsifier.
# DOCTRINE: zero-point honesty — where a claim parts (B-tubule
# 11, 9+0, bits-per-cycle, the unstated "44") the parting
# prints first-class beside the holding.
# ---------------------------------------------------------------------------

def court():
    """Court the artifact's claims entire; values recomputed."""
    t = timing()
    ax = axoneme_scale()
    tab = tabvla()
    return {
        "claims": [
            {"claim": "4 bases at 2 bits each; codon 6 bits; "
                      "4^3 = 64 codons",
             "verdict": "VERIFIED",
             "proof": "enumeration of UCAG^3; seat == value+1",
             "falsifier": "a fifth canonical base, or a codon "
                          "length other than three"},
            {"claim": "partition 4 + 36 + 24 = 64",
             "verdict": "VERIFIED",
             "proof": f"enumerated {partition_counts()}",
             "falsifier": "any codon outside the three classes"},
            {"claim": "expansion 1..64 codons, then 126 codons "
                      "= 378 bases = 756 bits",
             "verdict": "VERIFIED",
             "proof": "stage n = 6n bits; 126*6 = 756; the "
                      "64->126 step adds 62 codons (not a "
                      "doubling: 128 codons = 768 bits)",
             "falsifier": "arithmetic; none stands"},
            {"claim": "756 kHz = 1 frame/ms",
             "verdict": "PARTED",
             "proof": f"exact at 1 bit/cycle: frame_ms = "
                      f"{t['frame_ms']}; parts proportionally "
                      "at any other bits-per-cycle, and no "
                      "biological 756 kHz clock is seated",
             "falsifier": "a stated bits-per-cycle other than "
                          "1, or a measured cellular clock"},
            {"claim": "axoneme 9+2, 233 protofilaments",
             "verdict": "PARTED",
             "proof": f"9*(13+10)+2*13 = "
                      f"{ax['total_protofilaments']} canonical "
                      "motile; B=11 gives 242, 9+0 gives 207",
             "falsifier": "anatomy outside the canonical "
                          "motile 9+2 form"},
            {"claim": "Mars / Pallor / PAVORE weighings",
             "verdict": "DESCRIBED",
             "proof": f"CODON {tab['CODON'][0]} = MARS "
                      f"{tab['MARS'][0]}; AXONEME "
                      f"{tab['AXONEME'][0]} = PAVORE "
                      f"{tab['PAVORE'][0]} = HERTZ "
                      f"{tab['HERTZ'][0]}; PALLOR "
                      f"{tab['PALLOR'][0]}; correspondence tier",
             "falsifier": "a different bank than English "
                          "ordinal; intent is the founder's pen"},
            {"claim": "44 FOVR",
             "verdict": "NOT-SEATED",
             "proof": f"FOVR weighs {tab['FOVR'][0]} = PRIME "
                      "(FOUR 60 + inscriptional 1); no 44 seat "
                      "is stated in the material supplied",
             "falsifier": "the artifact text seating 44; "
                          "lift is its production"},
            {"claim": "126 codons is a natural biological frame",
             "verdict": "FAILS",
             "proof": "no seated source: genes run variable "
                      "lengths to a stop codon; 126 is house "
                      "engineering on the biological alphabet",
             "falsifier": "a measured natural 126-codon frame"},
        ],
        "timing": t,
        "axoneme": ax,
        "tabvla": {k: v[0] for k, v in tab.items()},
    }


def diagnostics():
    """Run every check; returns {checks: [...], all_pass: bool}."""
    checks = []

    def check(name, ok, detail):
        checks.append({"name": name, "pass": bool(ok),
                       "detail": detail})

    check("codon_table_64", len(CODON_TABLE) == 64,
          "64 codons enumerated UCAG^3")
    check("seat_equals_value_plus_one",
          all(c.seat == c.value + 1 for c in CODON_TABLE),
          "Bank seat and 6-bit value are one number")
    check("partition_4_36_24",
          partition_counts() == {"identical": 4,
                                 "exactly-two": 36,
                                 "all-distinct": 24},
          str(partition_counts()))
    check("stops_and_start_seated",
          [encode_codon(s).seat for s in STOP_CODONS] == [11, 12, 15]
          and encode_codon(START_CODON).seat == 36,
          "UAA 11, UAG 12, UGA 15, AUG 36 — as the 64 Bank seats")
    check("sense_codon_count_61",
          sum(c.role != "stop" for c in CODON_TABLE) == 61,
          "61 sense + 3 stop = 64")
    roundtrip = all(
        bits_to_bases(bases_to_bits(c.codon)) == c.codon
        and int_to_bases(bases_to_int(c.codon), 3) == c.codon
        for c in CODON_TABLE)
    check("bases_bits_roundtrip_all_64", roundtrip,
          "decode(encode(codon)) == codon for all 64")
    _all = [c.codon for c in CODON_TABLE]
    frame, pad = pad_frame(_all + _all[:62])
    check("frame756_pack_unpack",
          pad == 0 and len(frame.packed) == 95
          and unpack_frame756(frame.packed) == frame
          and unpack_frame756(frame.value) == frame,
          "126 codons -> 756 bits -> 95 bytes -> identical frame")
    stages = expansion_stages()
    check("expansion_stages",
          len(stages) == 65 and stages[0]["bits"] == 6
          and stages[63]["bits"] == 384
          and stages[64]["bits"] == 756
          and stages[64]["bases"] == 378,
          "1..64 codons (6..384 bits), then 126 (756 bits)")
    t = timing()
    check("timing_756khz_frame_1ms",
          t["frame_ms"] == 1.0 and t["frames_per_s"] == 1000.0,
          "at 1 bit/cycle; assumption printed in timing()")
    ax = axoneme_scale()
    check("axoneme_233_canonical",
          ax["total_protofilaments"] == 233
          and ax["variants"]["b11_variant"] == 242
          and ax["variants"]["primary_9plus0_b10"] == 207,
          "9*(13+10)+26 = 233; variants printed, not hidden")
    tab = tabvla()
    check("tabvla_seats",
          tab["CODON"][0] == tab["MARS"][0] == 51
          and tab["AXONEME"][0] == tab["PAVORE"][0]
          == tab["HERTZ"][0] == 77
          and tab["URACIL"][0] == 64
          and tab["FOVR"][0] == 61,
          "CODON=MARS 51; AXONEME=PAVORE=HERTZ 77; URACIL 64")
    record = seal_frame(frame)
    check("seal_verify_and_refusal",
          verify_seal(frame, record)
          and not verify_seal(pad_frame(["GGG"])[0], record),
          f"seal road: {record['road']}")
    return {"checks": checks,
            "all_pass": all(c["pass"] for c in checks),
            "passed": sum(c["pass"] for c in checks),
            "total": len(checks)}


def report():
    """The instrument's face: court, diagnostics, seats."""
    return {"seat": "Codon756 Frame",
            "status": "BUILT",
            "frame": {"codons": FRAME_CODONS, "bases": FRAME_BASES,
                      "bits": FRAME_BITS, "bytes": FRAME_BYTES,
                      "pad_bits": FRAME_PAD_BITS},
            "diagnostics": diagnostics(),
            "court": court()}


if __name__ == "__main__":
    import json
    print(json.dumps(report(), indent=2, default=str))

# ── Colophon ───────────────────────────────────────────────────────────────
# Struck 2026-12-21 under the founder's Deep Dive + implementation
# order, same way entire. Exclusive authorship as headed.
# Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.

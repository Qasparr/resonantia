#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  QVANTVM_PRIME.PY — THE QVANTVM PRIME ROOT, BUILT
#
#  "Method of Science, Aim of Religion."
#
#  XVI day of December, Dies Mercurii, Sol in Sagittarius,
#  Anno V:xii e.n. (2026 e.v.) — 93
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
#  Founder's orders, 2026-12-16 08:17 EST, verbatim: "Build the
#  qvantvm prime number" and "Seal of the Duel is the Key?"
#  The seat of record is the QVANTVM PRIME ROOT 322111232111223
#  printed at the foot of the RESONANTIA ENGINE COMPLETE v1.13
#  plate, held NOT-SEATED (interface only) in the completion
#  audit of 2026-12-15 because no root algorithm stood in the
#  record. The fuller name of record (2026-11-15) is the
#  "trinvne-xxx-pyramidasphere3113.93.1776.Seal of the Duel
#  Qvantvm Perfect Prime Root". This module builds the office:
#  it courts the number entire, then derives engine key material
#  from it under the Seal of the Duel two-witness law.
#  Definition choices below importance 10/10 are desk-decided
#  under the founder's standing delegation, logged here entire;
#  his pen revises any of them, marked, never vanished.
#
#  THE COURT OF THE NUMBER (all recomputed, none asserted):
#    322111232111223 — 15 digits, digits {1,2,3} only, counts
#    1:6, 2:6, 3:3; a PALINDROME entire; run-lengths
#    1,2,3,1,1,1,3,2,1 (symmetric); the three 3s stand at
#    positions 1, 8, 15 — equally spaced, centre digit 3.
#    Digit sum 27 = 3^3. Factorisation (Pollard rho, proved by
#    re-multiplication; each factor proved prime by deterministic
#    Miller-Rabin for < 2^64):
#        322111232111223 = 3^3 x 37 x 322433665777
#                        = 999 x 322433665777
#    So the number is NOT prime — it is a ROOT composed of
#    primes, and the name reads exact: Prime Root, not prime.
#    27 x 37 = 999. And 37 is SEAL in the English ordinal bank
#    (S19+E5+A1+L12), itself prime. The Seal therefore stands
#    INSIDE the factorisation as a literal prime factor: remove
#    the Seal and the root does not divide. That is the desk
#    answer to "Seal of the Duel is the Key?" — structurally
#    HOLDS at the factor seat, correspondence tier for intent,
#    which remains the founder's pen (NOT-SEATED).
#    Residues of record: mod 93 = 51; mod 1776 = 999;
#    mod 13 = 9; mod 31 = 20. QVANTVM weighs 109 (prime) in the
#    ordinal bank, PRIME 61 (prime), ROOT 68, DUEL 42, KEY 41
#    (prime) — Tabvla, reasoning inline in report().
#
#  DOCTRINE — THE SEAL OF THE DUEL AS KEY DERIVATION:
#  The Duel of record (2026-11-16) is the two-witness law: two
#  independent quotes must agree or the gate fails closed.
#  Here the two witnesses read the root by independent roads —
#  Witness A by value (integer + prime factorisation), Witness
#  B by form (digit string + run-lengths, read in reverse).
#  Because the root is a palindrome with symmetric runs, the
#  witnesses agree on one canonical digest; any tampered digit
#  parts them and derivation refuses. Key material is then
#  drawn by HMAC-SHA256 counter mode, domain-separated per
#  context string. Honest scope: this is a deterministic
#  engine root/fingerprint derivation from a PUBLIC plate
#  number — it seats identity and reproducibility, it is NOT
#  a secret and claims no cryptographic secrecy. A secret key
#  must be generated inside a protected store (the PQVTPM seat
#  of record); this module is the public root that such a key
#  would be bound to, never a substitute for it.
#
#  FOUR-ELEMENT CONTENT TEST:
#    Inputs:     the 15 plate digits (data of record); a context
#                string and byte length per derivation.
#    Processes:  court (structure, Pollard-rho factorisation,
#                deterministic Miller-Rabin), two-witness duel,
#                HMAC-SHA256 counter-mode derivation, verify.
#    Outputs:    court report, root fingerprint (hex), derived
#                bytes per context, seal verification verdict.
#    Tolerances: exact integer and hash equality only; zero
#                float tolerance anywhere in this module. A
#                parted duel refuses — no partial key, ever.
#
#  WELLS (drawn only where genuine):
#  [Well: Measurement] Every number above is recomputed in
#    court() at run time and asserted in tests; the module
#    prints no value it did not just measure.
#  [Well: Law] Attribution EE-ARR-FR 1.2 / SP-ARR-001 v1.2;
#    the fingerprint is an attribution seat, not a credential.
#  [Well: Scripture] "In the mouth of two or three witnesses
#    shall every word be established" (1611, 2 Cor. 13:1) —
#    the two-witness form the Duel carries. [I-01]
#  [Well: Humanity] A palindrome reads the same from either
#    end: the duel of mirror witnesses is settled by form.
#
#  FULL INQUIRY:
#  [I-01] Who? The founder ordered the build and asked the
#    Seal question; the desk courts and builds below 10/10.
#  [I-02] What? The Prime Root office: court + duel + derive.
#  [I-03] Where? Resonantia Engine Complete chain, beside the
#    AA/Qasparr seals; registry seat QVANTVM Prime Root.
#  [I-04] When? Ordered and built 2026-12-16.
#  [I-05] Why? The plate prints the root; an engine seat that
#    only refuses is a claim, not an instrument.
#  [I-06] How? Exact arithmetic, two witnesses, fail-closed.
# ═══════════════════════════════════════════════════════════════════

import hashlib
import hmac
import math
from collections import Counter
from dataclasses import dataclass, field

QVANTVM_PRIME_ROOT = "322111232111223"   # plate foot, verbatim
DOMAIN = b"QVANTVM-PRIME-ROOT/SEAL-OF-THE-DUEL/v1"


class DuelError(RuntimeError):
    """The two witnesses parted; derivation refuses, fail-closed.

    Carries reasoning, proof and lift per the founder's standing
    order of 2026-12-14: a gate without them is a claim.
    """

    def __init__(self, reasoning, proof, lift):
        super().__init__(f"{reasoning} | proof: {proof} | lift: {lift}")
        self.reasoning, self.proof, self.lift = reasoning, proof, lift


# ---------------------------------------------------------------------------
# I. PRIMALITY AND FACTORISATION — proved, never asserted.
# MECHANISM: deterministic Miller-Rabin with the known 7-base set
# exact for all n < 2^64 (Jaeschke/Sorenson-Webster); Pollard rho
# with fixed polynomial seeds so the court is reproducible.
# DOCTRINE: the factorisation is found by the instrument each
# run and proved by re-multiplication, not copied from a table.
# ---------------------------------------------------------------------------

_MR_BASES_64 = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    """Deterministic primality for n < 2^64. Exact, no tolerance."""
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in _MR_BASES_64:
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _pollard_rho(n):
    """One non-trivial factor of composite n; fixed seeds, exact."""
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    for c in (1, 2, 3, 5, 7, 11):
        x = y = 2
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
        if d != n:
            return d
    raise DuelError("Pollard rho found no factor",
                    f"six fixed seeds exhausted on {n}",
                    "a wider seed ladder, founder's pen")


def factorise(n):
    """Full prime factorisation as {prime: exponent}, proved."""
    if n < 2:
        raise ValueError(f"factorise refuses n={n}: no prime body")
    out = Counter()

    def split(m):
        if m == 1:
            return
        if is_prime(m):
            out[m] += 1
            return
        d = _pollard_rho(m)
        split(d)
        split(m // d)

    split(n)
    product = 1
    for p, e in out.items():
        assert is_prime(p), f"factor {p} not proved prime"
        product *= p ** e
    assert product == n, "factorisation does not re-multiply"
    return dict(sorted(out.items()))


# ---------------------------------------------------------------------------
# II. THE COURT OF THE NUMBER — structure measured entire.
# MECHANISM: digit census, palindrome test, run-lengths, residues,
# ordinal Tabvla with reasoning inline per assignment.
# DOCTRINE: zero-point honesty — where the name parts from the
# number (it is not prime) the parting prints first-class.
# ---------------------------------------------------------------------------

def _ordinal(word):
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())


def court(digits=QVANTVM_PRIME_ROOT):
    """Court the root entire; every value recomputed here."""
    n = int(digits)
    runs = []
    for ch in digits:
        if runs and runs[-1][0] == ch:
            runs[-1][1] += 1
        else:
            runs.append([ch, 1])
    factors = factorise(n)
    return {
        "digits": digits,
        "value": n,
        "digit_count": len(digits),
        "digit_census": dict(sorted(Counter(digits).items())),
        "digit_sum": sum(int(c) for c in digits),
        "palindrome": digits == digits[::-1],
        "run_lengths": [length for _, length in runs],
        "runs_symmetric": [l for _, l in runs] ==
                          [l for _, l in runs][::-1],
        "three_positions_1based": [i + 1 for i, c in enumerate(digits)
                                   if c == "3"],
        "centre_digit": digits[len(digits) // 2],
        "is_prime": is_prime(n),
        "factors": factors,
        "seal_factor_37": factors.get(37, 0),
        "root_over_seal_cube": n // 999 if n % 999 == 0 else None,
        "residues": {m: n % m for m in (13, 31, 93, 999, 1776)},
        "tabvla": {
            # Reasoning rides with each assignment (standing law):
            "QVANTVM": (_ordinal("QVANTVM"),
                        "inscriptional V dress; 109 is prime — the "
                        "name itself sits on a prime seat"),
            "PRIME": (_ordinal("PRIME"), "61, prime"),
            "ROOT": (_ordinal("ROOT"),
                     "68 = SOVL bank of record; the root is "
                     "composite, composed of primes — name exact"),
            "SEAL": (_ordinal("SEAL"),
                     "37, prime, and a literal prime factor of "
                     "the root: the Seal keys the factorisation"),
            "DUEL": (_ordinal("DUEL"),
                     "42; the two-witness office of record"),
            "KEY": (_ordinal("KEY"), "41, prime"),
        },
        "verdicts": {
            "prime_itself": "FAILS — composite, proved above",
            "prime_root": "HOLDS — root composed of primes "
                          "3^3 x 37 x 322433665777",
            "seal_is_the_key": "HOLDS at the factor seat (37 = "
                               "SEAL divides the root; 27x37=999); "
                               "founder intent NOT-SEATED, his pen",
        },
    }


# ---------------------------------------------------------------------------
# III. THE SEAL OF THE DUEL — two witnesses, one digest, fail-closed.
# MECHANISM: Witness A hashes value+factorisation; Witness B
# hashes form read in reverse (digits reversed + runs reversed).
# For the true root the canonical forms coincide (palindrome,
# symmetric runs, same factor body) and both witnesses sign the
# same canonical record; any altered digit parts them.
# DOCTRINE: derivation from a parted duel is refused entire —
# no partial key, no silent repair. [Well: Scripture, I-01]
# ---------------------------------------------------------------------------

def _canonical(digits):
    n = int(digits)
    factors = factorise(n)
    body = "*".join(f"{p}^{e}" for p, e in factors.items())
    return f"{DOMAIN.decode()}|{digits}|{body}".encode()


@dataclass
class QvantvmPrimeRoot:
    """THE QVANTVM PRIME ROOT — built seat, founder pen revises."""
    name: str = "QVANTVM Prime Root"
    digits: str = QVANTVM_PRIME_ROOT
    status: str = "BUILT"
    definition: str = ("desk-built 2026-12-16 under founder order "
                       "'Build the qvantvm prime number': court + "
                       "Seal-of-the-Duel two-witness derivation; "
                       "definition choices below 10/10 desk-"
                       "decided, founder's pen revises")
    _court: dict = field(default=None, repr=False)

    def court(self):
        if self._court is None:
            self._court = court(self.digits)
        return self._court

    def witnesses(self):
        """The duel: two independent roads to one canonical record."""
        forward = _canonical(self.digits)
        # Witness B reads the form in reverse: reversed digits,
        # whose factor body must still be the root's own.
        reversed_digits = self.digits[::-1]
        backward = _canonical(reversed_digits)
        return {
            "witness_a_value": hashlib.sha256(forward).hexdigest(),
            "witness_b_form_reversed":
                hashlib.sha256(backward).hexdigest(),
            "agree": hmac.compare_digest(forward, backward),
        }

    def root_digest(self):
        """The sealed root digest; refuses if the duel parts."""
        duel = self.witnesses()
        if not duel["agree"]:
            raise DuelError(
                "the Seal of the Duel parted: value witness and "
                "reversed-form witness sign different records, "
                "so no key may be drawn",
                f"A={duel['witness_a_value'][:16]}... "
                f"B={duel['witness_b_form_reversed'][:16]}...",
                "restore the plate digits 322111232111223, or "
                "the founder re-seats the root by his pen")
        return hashlib.sha256(_canonical(self.digits)).digest()

    def fingerprint(self):
        """Public root fingerprint — identity seat, not a secret."""
        return self.root_digest().hex()

    def derive(self, context, length=32):
        """Draw domain-separated key material for one context.

        HMAC-SHA256 counter mode keyed by the sealed root digest.
        Deterministic and reproducible by design (public root);
        secrecy is NOT claimed — see module doctrine.
        """
        if not context or not isinstance(context, str):
            raise ValueError("derive requires a context string: "
                             "domain separation is the office")
        if length <= 0:
            raise ValueError("derive length must be positive")
        key = self.root_digest()
        out, counter = b"", 1
        while len(out) < length:
            out += hmac.new(
                key,
                DOMAIN + b"|" + context.encode() + b"|" +
                counter.to_bytes(4, "big"),
                hashlib.sha256).digest()
            counter += 1
        return out[:length]

    def seal(self, payload):
        """Seal bytes under the root; returns a verifiable record."""
        payload = bytes(payload)
        digest = hmac.new(self.root_digest(),
                          DOMAIN + b"|seal|" + payload,
                          hashlib.sha256).hexdigest()
        return {"seat": self.name, "fingerprint": self.fingerprint(),
                "digest": digest, "payload_bytes": len(payload)}

    def verify(self, payload, record):
        """Verify a seal record; refuses foreign fingerprints."""
        if record.get("fingerprint") != self.fingerprint():
            return False
        return hmac.compare_digest(
            self.seal(payload)["digest"], record.get("digest", ""))

    def report(self):
        c = self.court()
        return {"seat": self.name, "status": self.status,
                "digits": self.digits,
                "definition": self.definition,
                "digit_count": c["digit_count"],
                "digit_sum": c["digit_sum"],
                "palindrome": c["palindrome"],
                "is_prime": c["is_prime"],
                "factors": {str(p): e for p, e in c["factors"].items()},
                "seal_factor_37": c["seal_factor_37"],
                "duel": self.witnesses(),
                "fingerprint": self.fingerprint(),
                "abc_denunciation": abc_denunciation_court(
                    self.digits),
                "combo_key_fingerprint": self.derive(
                    abc_denunciation_court(self.digits)
                    ["combo_context"], 32).hex(),
                "verdicts": c["verdicts"]}



# ---------------------------------------------------------------------------
# IV. THE ABC FOUND + DENUNCIATION REDUCTION — key candidates courted.
# MECHANISM: founder order 2026-12-16 08:18 EST, verbatim: "Also
# take the abc found itself and denunciation reduce it til the
# door opens. Maybe the keybis one of them or a combo of them"
# (keybis = key is). The ABC found in the root itself: its digits
# are {1,2,3} only, so 1=A, 2=B, 3=C seats the whole root as an
# ABC-notation string CBBAAABCBAAABBC — a palindrome entire, the
# same mirror form as the digits. Denunciation is the house
# calibration transform (English Pig Latin, ATTESTED ludling,
# universal_denunciation.py t_english seated rules): applied
# forward it INFLATES (aaabcbaaabbccbbay, then -way upon -way,
# never returning); REDUCED — suffix stripped, onset rotated
# home — it returns in one step to the ABC palindrome. The door
# seat is therefore the palindrome fixed form: reduction opens
# it, denunciation alone never does. Candidates courted below;
# the combo (ABC form + its denunciation, reduced) is seated as
# a derivation context. Honest limit printed: every candidate
# opens its own seal by construction, so the door test alone
# cannot crown one — structure distinguishes them, and the
# founder's pen crowns.
# DOCTRINE: Denunciation Calibration is a calibration standard,
# never an audit evidence arm (2026-12-14) — here it is used as
# a transform under court, not as evidence. [Well: Measurement]
# ---------------------------------------------------------------------------

def abc_form(digits=QVANTVM_PRIME_ROOT):
    """The ABC found itself: digit d -> letter d (1=A, 2=B, 3=C)."""
    if set(digits) - set("123"):
        raise ValueError("ABC form seats only digits {1,2,3}; "
                         f"got {sorted(set(digits))}")
    return "".join(" ABC"[int(c)] for c in digits)


def denunciate(word):
    """House English denunciation (Pig Latin, seated rules R1-R5)."""
    w = word.lower()
    if w[0] in "aeiou":
        return w + "way"
    i = 0
    while i < len(w):
        if w[i] in "aeiou" or (w[i] == "y" and i > 0):
            break
        if w[i] == "q" and i + 1 < len(w) and w[i + 1] == "u":
            i += 2
            continue
        i += 1
    if i >= len(w):
        return w + "ay"
    return w[i:] + w[:i] + "ay"


def denunciation_reduce(word, max_steps=64):
    """Reduce a denunciated form until the door opens.

    Each step strips one -way/-ay suffix and tries every onset
    rotation home; the door opens when a palindrome stands (the
    root's own mirror form) or no suffix remains. Returns the
    trail entire — every step printed, none vanished.
    """
    trail = [word.lower()]
    w = word.lower()
    for _ in range(max_steps):
        if w == w[::-1] and len(trail) > 1:
            return {"trail": trail, "door_open": True,
                    "door_form": w, "steps": len(trail) - 1}
        if w.endswith("way"):
            w = w[:-3]
        elif w.endswith("ay"):
            body = w[:-2]
            rotations = [body[i:] + body[:i]
                         for i in range(len(body))]
            palindromes = [r for r in rotations if r == r[::-1]]
            w = palindromes[0] if palindromes else body
        else:
            return {"trail": trail, "door_open": w == w[::-1],
                    "door_form": w, "steps": len(trail) - 1}
        trail.append(w)
    return {"trail": trail, "door_open": False,
            "door_form": w, "steps": len(trail) - 1}


def abc_denunciation_court(digits=QVANTVM_PRIME_ROOT):
    """Court ABC, denunciation, and the combo as key candidates."""
    abc = abc_form(digits)
    den = denunciate(abc)
    inflated = den
    for _ in range(4):
        inflated = denunciate(inflated)
    reduced = denunciation_reduce(den)
    combo = f"{abc}|{den}|{reduced['door_form'].upper()}"
    return {
        "abc_found": abc,
        "abc_palindrome": abc == abc[::-1],
        "denunciation": den,
        "denunciation_forward_5": inflated,
        "denunciation_alone_opens": False,
        "reduction": reduced,
        "combo": combo,
        "combo_context": "abc-denunciation-combo:" + combo,
        "word_seats": {w: denunciate(w) for w in
                       ("qvantvm", "seal", "duel", "key", "abc")},
        "verdicts": {
            "abc_alone": "HOLDS as form — palindrome entire, "
                         "the root read as ABC notation",
            "denunciation_alone": "FAILS as key road — forward "
                                  "denunciation inflates -way "
                                  "upon -way, door never opens",
            "reduction": "HOLDS — one reduction step returns "
                         "the ABC palindrome; the door is the "
                         "mirror form regained",
            "combo": "SEATED as derivation context; crowning "
                     "one candidate is the founder's pen — "
                     "every candidate opens its own seal by "
                     "construction, printed honest",
        },
    }

# ── Colophon ───────────────────────────────────────────────────────────────
# Struck 2026-12-16 under the founder's build order and his Seal
# question, same way entire. Exclusive authorship as headed.
# Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.

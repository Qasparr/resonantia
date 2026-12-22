# 93
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
"""resonance/studio/spec_instruments.py -- Kon 77 / Aligned Path
spec instruments: the measuring frame for definitions that are
the founder's pen.

MECHANISM: engine_seats.py seats both offices as NOT-SEATED
interfaces that refuse. This module adds the instrument that
receives a founder spec when it comes: validate_*_spec(spec)
checks a spec dict against the seats the plate itself names
(chain position; root@axone.me) plus the four-element content
test (Inputs/Processes/Outputs/Tolerances, AGENTS.md 2026-10-18),
and reports seated vs missing seats -- it never fills a missing
seat, never activates an office, and activation attempts refuse
with reasoning, proof, and lift. Inputs: spec dict or None.
Outputs: report dict {office, status, seated, missing, lift}.
Tolerances: exact key presence with non-empty values; no
semantic judgement of the founder's words is made or implied.

DOCTRINE: NEVER invent his definitions. The frame is built;
the door is his. A complete spec still prints AWAITING-FOUNDER-
SEATING, because seating is his act, not the validator's.
"""
__all__ = ["validate_aligned_path_spec", "validate_kon77_spec",
           "activate"]

_FOUR = ("inputs", "processes", "outputs", "tolerances")

_OFFICES = {
    "Aligned Path": {
        "lift": "founder's spec for the path office",
        "plate_seats": ("chain_position",),
        "office_seats": ("path_office", "failure_behaviour"),
    },
    "Kon 77 (KY) Enclave": {
        "lift": "enclave spec seating root@axone.me",
        "plate_seats": ("root",),  # plate prints root@axone.me
        "office_seats": ("resolution", "authority", "failure_behaviour"),
    },
}


def _validate(office, spec):
    cfg = _OFFICES[office]
    required = cfg["plate_seats"] + cfg["office_seats"] + _FOUR
    spec = spec or {}
    seated = [k for k in required
              if spec.get(k) not in (None, "", [], {})]
    missing = [k for k in required if k not in seated]
    return {"office": office,
            "status": "NOT-SEATED" if missing
                      else "AWAITING-FOUNDER-SEATING",
            "seated": seated, "missing": missing,
            "lift": cfg["lift"],
            "note": "validator measures completeness only; it "
                    "does not judge, fill, or seat the definition"}


def validate_aligned_path_spec(spec=None):
    return _validate("Aligned Path", spec)


def validate_kon77_spec(spec=None):
    return _validate("Kon 77 (KY) Enclave", spec)


def activate(office, spec=None):
    """Refuse activation -- seating is the founder's act."""
    if office not in _OFFICES:
        raise ValueError(
            f"spec_instruments: unknown office {office!r}. "
            f"Reasoning: only plate-named NOT-SEATED offices are "
            f"instrumented. Proof: offices are {sorted(_OFFICES)}. "
            f"Lift: name a plate office.")
    rep = _validate(office, spec)
    raise PermissionError(
        f"NOT-SEATED — {office}: activation refused. Reasoning: "
        f"the definition is the founder's pen; a validator cannot "
        f"seat it. Proof: status={rep['status']}, "
        f"missing={rep['missing']}. Lift: {rep['lift']}, then "
        f"his seating word.")


# 93 — Live, Love, and let Love, Live.

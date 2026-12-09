#!/usr/bin/env python3
"""
93

    "Detroit ninety-one — Liberty ninety-one — same lady."

A DETROIT PIRATE [BOOTY TWERK MIX] — THE VOCAL STRIKE
(2026-12-08): every unique bar rendered ONCE through the
house bench (DiffSinger, Lem bank) from the locked sheet —
score-first, the sheet governs pitch and timing. Hook bars
render once and are placed three times at mix (the Rachets
house law: pass B is the same performance, honestly).
Resumable: a bar whose line.wav already stands is skipped.

    Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
    (Greek, -ARR, All Rights Reserved, Without Prejudice)
    VIII day of December, Dies Martis, Sol in Sagittarius,
    Anno V:xii e.n. (2026 e.v.)

    Classification: Enterprise • Educational • Research & Development
    Method of Science, Aim of Religion.

    Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
    All Rights Reserved, Without Prejudice. Right of claim hereby
    reserved and coined under the authority of the Living Man.
    Built under the TST Constitution, wearing -ARRMOOR.

SEATS — QASPARR: Civet chant, base 45 (the imagined synthetic
voice of record, 2Pac register; never a recording or clone).
QVEEN BEE: Quoll, base 57 — the ALTO placement, the -5 lesson
of the pilot ear verdict (15:35 EST today) applied at the
writing, not corrected after. SAGE ARCHER: Phascogale, base
55. WHISPER CHOIR (the women — Qveen Bee / Lady Lilith /
Banshee seats): Quoll at the quiet path (the Noir precedent),
the bench's whisper approximation, printed as one.
FRENCH and LATIN spans ride the bank's 'en' phoneme road —
an approximation seat; no French/Latin bank is seated and
none is claimed.

93 — Live, Love, and let Love, Live.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from resonance.studio import diffsinger as ds  # noqa: E402

import lyrics  # noqa: E402

HERE = Path(__file__).resolve().parent


def unique_bars():
    seen, out = {}, []
    for bar in lyrics.BARS:
        key = lyrics.bar_text(bar) + "|" + bar[2]
        if key not in seen:
            seen[key] = bar[0]
            out.append(bar)
    return out, seen


def main():
    """Grouped strike: one bridge crossing per voice group (the
    models load once per group, not once per bar), per-line
    files harvested into lines/barNN/line.wav. A group that
    raises falls back to per-line strikes for its bars. Bars
    already rendered are skipped — the run is resumable."""
    import shutil
    todo, _seen = unique_bars()
    only = [int(x) for x in sys.argv[1:]] or None
    missing = []
    for bar in todo:
        if only and bar[0] not in only:
            continue
        if (HERE / "lines" / f"bar{bar[0]:02d}" / "line.wav").exists():
            print(f"bar {bar[0]:2d} already standing", flush=True)
        else:
            missing.append(bar)
    groups = {}
    for bar in missing:
        groups.setdefault(bar[2], []).append(bar)
    walls = []
    for voice, bars in groups.items():
        gdir = HERE / "lines" / f"_group_{voice.lower()}"
        spec = {"title": f"DETROIT PIRATE — {voice} group — Bleats TTS",
                "lines": [lyrics.bar_spec(b) for b in bars],
                "pitch_path": lyrics.PITCH_PATHS[voice],
                "assembly_file": "group.wav"}
        try:
            man = ds.render(spec, gdir, log=lambda *a: None)
            for w in man.get("walls", []):
                walls.append({"voice": voice, "wall": str(w)})
            for b in bars:
                src = gdir / "lines" / f"bar{b[0]:02d}.wav"
                dst = HERE / "lines" / f"bar{b[0]:02d}"
                dst.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(src, dst / "line.wav")
                print(f"bar {b[0]:2d} rendered ({voice})", flush=True)
        except Exception as e:
            walls.append({"voice": voice,
                          "wall": f"group: {type(e).__name__}: {e}"})
            print(f"group {voice} WALL: {e} — per-line fallback",
                  flush=True)
            for b in bars:
                out_dir = HERE / "lines" / f"bar{b[0]:02d}"
                if (out_dir / "line.wav").exists():
                    continue
                one = {"title": f"DETROIT PIRATE bar {b[0]} — Bleats TTS",
                       "lines": [lyrics.bar_spec(b)],
                       "pitch_path": lyrics.PITCH_PATHS[voice],
                       "assembly_file": "line.wav"}
                try:
                    ds.render(one, out_dir, log=lambda *a: None)
                    print(f"bar {b[0]:2d} rendered (fallback)", flush=True)
                except Exception as e2:
                    walls.append({"bar": b[0],
                                  "wall": f"{type(e2).__name__}: {e2}"})
                    print(f"bar {b[0]:2d} WALL: {e2}", flush=True)
    (HERE / "render_walls.json").write_text(json.dumps(
        {"walls": walls}, indent=1))
    print(f"groups done; walls={len(walls)}")


if __name__ == "__main__":
    main()

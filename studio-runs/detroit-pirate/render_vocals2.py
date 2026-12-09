#!/usr/bin/env python3
"""
93

    "Detroit ninety-one — Liberty ninety-one — same lady."

A DETROIT PIRATE [BOOTY TWERK MIX] — VERSION 2 VOCAL STRIKE
(2026-12-08): LEADS SWAPPED TO OPPOSITE, per the founder's
addendum of 18:07 EST. The same sheet, the same text; the
seats move (lyrics.v2_voice): QVEEN BEE leads the verses at
her alto seat (IV-03 carrying the lead), ARCHER carries the
hook's chant bars (the second lead/feature weight, IV-04),
QASPARR takes the feature seat (the spans Qveen Bee sang in
Version 1, IV-02 in the feature chair). Grouped bridge
crossings per voice, resumable, per-line files harvested to
lines2/barNN/line.wav.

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

93 — Live, Love, and let Love, Live.
"""

import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from resonance.studio import diffsinger as ds  # noqa: E402

import lyrics  # noqa: E402

HERE = Path(__file__).resolve().parent


def unique_bars2():
    seen, out = {}, []
    for bar in lyrics.BARS:
        v = lyrics.v2_voice(bar)
        key = lyrics.bar_text(bar) + "|" + v
        if key not in seen:
            seen[key] = bar[0]
            out.append((bar, v))
    return out, seen


def main():
    todo, _seen = unique_bars2()
    groups = {}
    walls = []
    for bar, v in todo:
        if 77 <= bar[0] <= 88:
            continue  # the last verse is the shared trade (LV)
        dst = HERE / "lines2" / f"bar{bar[0]:02d}" / "line.wav"
        if dst.exists():
            print(f"v2 bar {bar[0]:2d} already standing", flush=True)
            continue
        groups.setdefault(v, []).append(bar)
    for voice, bars in groups.items():
        gdir = HERE / "lines2" / f"_group_{voice.lower()}"
        spec = {"title": f"DETROIT PIRATE V2 — {voice} group — Bleats TTS",
                "lines": [lyrics.bar_spec_v(b, voice) for b in bars],
                "pitch_path": lyrics.PITCH_PATHS[voice],
                "assembly_file": "group.wav"}
        try:
            man = ds.render(spec, gdir, log=lambda *a: None)
            for w in man.get("walls", []):
                walls.append({"voice": voice, "wall": str(w)})
            for b in bars:
                src = gdir / "lines" / f"bar{b[0]:02d}.wav"
                dst = HERE / "lines2" / f"bar{b[0]:02d}"
                dst.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(src, dst / "line.wav")
                print(f"v2 bar {b[0]:2d} rendered ({voice})", flush=True)
        except Exception as e:
            walls.append({"voice": voice,
                          "wall": f"group: {type(e).__name__}: {e}"})
            print(f"v2 group {voice} WALL: {e}", flush=True)
    (HERE / "render2_walls.json").write_text(json.dumps(
        {"walls": walls}, indent=1))
    print(f"v2 groups done; walls={len(walls)}")


if __name__ == "__main__":
    main()

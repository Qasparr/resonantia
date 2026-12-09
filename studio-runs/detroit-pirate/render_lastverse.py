#!/usr/bin/env python3
"""
93

    "Loot, Twerk, and Booty — Noun, Adverb, verb — seal as 77."

A DETROIT PIRATE — THE LAST VERSE RENDER (Addendum 2): bars
77-88 struck phrase-by-phrase (24 phrases, Qasparr and Qveen
Bee trading half-bars through the Trinity's four tongues) +
Sage Archer's answer-seat ad-libs (bar 77 head, bar 88 tail).
Output: lines_lv/bar{NNA|B}/line.wav, lines_lv/adlib77,
lines_lv/adlib88. One bridge crossing per voice group (the
render_vocals road), per-phrase fallback if a group walls.

    Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
    (Greek, -ARR, All Rights Reserved, Without Prejudice)
    VIII day of December, Dies Martis, Sol in Sagittarius,
    Anno V:xii e.n. (2026 e.v.)

    Classification: Enterprise • Educational • Research & Development
    Method of Science, Aim of Religion.

    Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
    All Rights Reserved, Without Prejudice. Right of claim hereby
    reserved and coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.
"""

import json
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from resonance.studio import diffsinger as ds  # noqa: E402

import lyrics  # noqa: E402

OUT = HERE / "lines_lv"


def strike(specs, voice, gname, dests):
    """One group crossing; dests maps spec id -> output folder
    name under lines_lv/. Per-phrase fallback on a group wall."""
    gdir = OUT / gname
    gdir.mkdir(parents=True, exist_ok=True)
    spec = {"title": f"DETROIT PIRATE — LV {voice} — Bleats TTS",
            "lines": specs,
            "pitch_path": lyrics.PITCH_PATHS[voice],
            "assembly_file": "group.wav"}
    try:
        ds.render(spec, gdir, log=lambda *a: None)
        for sp in specs:
            src = gdir / "lines" / f"{sp['id']}.wav"
            dst = OUT / dests[sp["id"]]
            dst.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dst / "line.wav")
            print(f"{dests[sp['id']]} rendered ({voice})", flush=True)
    except Exception as e:
        print(f"LV group {voice} WALL: {e} — per-phrase fallback",
              flush=True)
        for sp in specs:
            dst = OUT / dests[sp["id"]]
            if (dst / "line.wav").exists():
                continue
            one = {"title": f"DETROIT PIRATE {sp['id']} — Bleats TTS",
                   "lines": [sp],
                   "pitch_path": lyrics.PITCH_PATHS[voice],
                   "assembly_file": "line.wav"}
            try:
                ds.render(one, dst, log=lambda *a: None)
                print(f"{dests[sp['id']]} rendered (fallback)",
                      flush=True)
            except Exception as e2:
                print(f"{dests[sp['id']]} WALL: {e2}", flush=True)


def main():
    OUT.mkdir(exist_ok=True)
    by_voice = {}
    dests = {}
    total = 0
    for bar_no, _cyc, phrases in lyrics.LV_BARS:
        for idx, (voice, segs) in enumerate(phrases):
            total += 1
            name = f"bar{bar_no:02d}{'AB'[idx]}"
            if (OUT / name / "line.wav").exists():
                continue
            sp = lyrics.lv_phrase_spec(bar_no, idx, voice, segs)
            by_voice.setdefault(voice, []).append(sp)
            dests[sp["id"]] = name
    for voice, specs in by_voice.items():
        strike(specs, voice, f"_group_{voice.lower()}", dests)
    # Archer ad-libs: "what up doe ayy", chant cells at base 55
    for name in ("adlib77", "adlib88"):
        if (OUT / name / "line.wav").exists():
            continue
        sp = {"id": name, "lang": "en", "speaker": "Phascogale",
              "text": "what up doe ayy",
              "morae": [["w", "ah", "t"], ["ah", "p"], ["d", "ow"],
                        ["ey"]],
              "notes": [{"midi": m,
                         "dur": round(lyrics.BEAT * 0.25, 4)}
                        for m in (57, 55, 55, 53)],
              "offset": 0.0}
        strike([sp], "ARCHER", f"_group_{name}", {name: name})
    have = sum(1 for bar_no, _c, _p in lyrics.LV_BARS
               for idx in (0, 1)
               if (OUT / f"bar{bar_no:02d}{'AB'[idx]}"
                   / "line.wav").exists())
    print(json.dumps({"lv_phrases_rendered": have, "of": total,
                      "adlib77": (OUT / "adlib77/line.wav").exists(),
                      "adlib88": (OUT / "adlib88/line.wav").exists()}))


if __name__ == "__main__":
    main()

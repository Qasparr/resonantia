# 93
# ---------------------------------------------------------------------
# resume_run.py -- the resume driver for POLYGLOT CALIBRATION
# RUN 1. The first build process (build_run.py, started
# 2026-12-08 ~15:0x EST) was killed by a service restart while
# its second strike (Ari Sparkz) was mid-bridge: Sol Rey's
# strike stood complete on disk; Ari's directory held bridge
# intermediates and no manifest.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Written VIII day of December, Anno V:xii e.n. (2026 e.v.), under
# the Method of Science, Aim of Religion -- Scientific Illuminism
#
# MECHANISM: for every seat of build_run.py's tables, in order:
# if the seat's directory holds a manifest.json, the strike
# STANDS as struck and is measured from disk (no re-render);
# otherwise the seat is struck fresh through the same road and
# measured. Ari Sparkz's partial directory -- an incomplete
# strike, never measured, never entered anywhere -- is cleared
# before its re-strike, and the clearing is printed here and in
# the run report: a partial is not a render of record. The
# judgement is build_run.py's own (the sealed criteria), and
# measurements.json is written in build_run.py's shape.
# ---------------------------------------------------------------------

import json
import shutil
import sys
from pathlib import Path

RUN = Path(__file__).resolve().parent
sys.path.insert(0, str(RUN))

import build_run as br  # noqa: E402
from resonance.studio import diffsinger as ds  # noqa: E402


def strike(key, spec, out_dir, results, log):
    if (out_dir / "manifest.json").exists():
        results["renders"][key] = br.measure_render(out_dir, spec)
        log.append(f"{key}: standing strike measured from disk")
        return
    if out_dir.exists():
        shutil.rmtree(out_dir)
        log.append(f"{key}: partial directory cleared (killed "
                   f"strike, never measured) — re-struck")
    try:
        ds.render(spec, out_dir, log=lambda *a: None)
        results["renders"][key] = br.measure_render(out_dir, spec)
        r = results["renders"][key]
        log.append(f"{key}: notes {r['aligned']}/{r['notes']} "
                   f"aligned, median |c| {r['median_abs_cents']}, "
                   f"register {r['median_signed_cents']} — "
                   f"{r['judgement']}")
    except Exception as exc:
        results["walls"].append({"seat": key, "error": str(exc)})
        log.append(f"{key}: WALL — {exc}")


def main():
    results = {"engraving": {"note": "see build_run.py Step 0; "
                                     "sheets stand on disk"},
               "renders": {}, "walls": [],
               "resume": "first build killed by a service restart "
                         "mid-Ari-Sparkz; Sol Rey's strike stood "
                         "and was measured from disk"}
    log = []
    for member in br.MEMBERS:
        slug, name, crew, speaker, base, lang, pp = member
        strike(f"{slug}-{lang}", br.member_spec(member),
               RUN / "members" / f"{slug}-{lang}", results, log)
    strike("qveen-bee-filed-en", br.h1_spec(br.H1_MIDIS,
           "QVEEN BEE — filed hook line, as written — Road 1 source"),
           RUN / "qveen-derived" / "filed", results, log)
    strike("qveen-bee-alto", br.h1_spec([m - 5 for m in br.H1_MIDIS],
           "QVEEN BEE — DERIVED SEAT alto (-5) — Road 1 re-render"),
           RUN / "qveen-derived" / "alto", results, log)
    strike("qveen-bee-tenor", br.h1_spec([m - 12 for m in br.H1_MIDIS],
           "QVEEN BEE — DERIVED SEAT tenor (-12) — Road 1 re-render"),
           RUN / "qveen-derived" / "tenor", results, log)
    strike("qveen-bee-pilot-switch", br.pilot_spec(), RUN / "pilot",
           results, log)
    if "qveen-bee-pilot-switch" in results["renders"]:
        results["renders"]["qveen-bee-pilot-switch"]["seams"] = \
            br.seam_report(results["renders"]
                           ["qveen-bee-pilot-switch"])
    (RUN / "measurements.json").write_text(
        json.dumps(results, indent=1, ensure_ascii=False),
        encoding="utf-8")
    for line in log:
        print(line)
    print("measurements.json written")


if __name__ == "__main__":
    main()

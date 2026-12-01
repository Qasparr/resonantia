# 93
# ---------------------------------------------------------------------
# build_demo.py -- The strike of the Prime Collapse scene: the
# prime field inside the Pyramidasphere's sphere, collapsing to
# the Venus rose at its heart.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe, ARR,
# All Rights Reserved, Without Prejudice.
# Written I day of December, Anno V:xii e.n. (2026 e.v.), under the
# Method of Science, Aim of Religion -- Scientific Illuminism.
#
# THE STRIKE: primecollapse.render() at the house precedent --
# 1280 x 720, 30 fps, 30.0 s (2 s card, 24 s collapse, 4 s the
# rose held) -- writing the MP4 and the three still plates
# (floor / mid-collapse / rose) beside this driver, then the
# verification in this same driver: the MP4 re-probed (streams,
# duration), and two distant collapse frames compared pixel by
# pixel (the visualizer's own standard). Everything lands in
# RUN-SUMMARY.json beside the MP4. The render stands UNSTAMPED
# (no proof kind covers it; the ledger is untouched).
# ---------------------------------------------------------------------

import json
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
from PIL import Image

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))

from resonance.studio import primecollapse as pc

HERE = Path(__file__).resolve().parent
OUT_MP4 = HERE / "prime-collapse-pyramidasphere.mp4"


def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_streams", "-show_format",
         "-of", "json", str(path)], capture_output=True, text=True,
        check=True)
    return json.loads(out.stdout)


def extract_frame(path, at_s, out_png):
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-ss", f"{at_s:.3f}",
         "-i", str(path), "-frames:v", "1", str(out_png)],
        check=True)


def frame_delta(a_path, b_path):
    a = np.asarray(Image.open(a_path), dtype=np.int32)
    b = np.asarray(Image.open(b_path), dtype=np.int32)
    diff = np.abs(a - b)
    return {
        "mean_abs_diff_per_channel": round(float(diff.mean()), 4),
        "pct_pixels_materially_changed": round(
            float((diff.max(axis=2) > 24).mean() * 100), 3),
    }


def main():
    started = time.time()
    summary = pc.render(OUT_MP4, stills_dir=HERE)
    p = probe(OUT_MP4)
    summary["output_probe"] = {
        "streams": [{"codec_name": s["codec_name"],
                     "width": s.get("width"),
                     "height": s.get("height")}
                    for s in p.get("streams", [])],
        "format": {"duration": p["format"]["duration"],
                   "size": p["format"]["size"]},
    }
    summary["output_duration_delta_vs_nominal_s"] = round(
        abs(float(p["format"]["duration"]) - summary["duration_s"]), 4)
    fa = HERE / "_frame-6s.png"
    fb = HERE / "_frame-26s.png"
    extract_frame(OUT_MP4, 6.0, fa)
    extract_frame(OUT_MP4, 26.0, fb)
    summary["frame_variance_6s_vs_26s"] = frame_delta(fa, fb)
    fa.unlink()
    fb.unlink()
    summary["driver_wall_time_s"] = round(time.time() - started, 2)
    (HERE / "RUN-SUMMARY.json").write_text(
        json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())

# 93 -- Live, Love, and let Love, Live.

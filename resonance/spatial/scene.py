# 93
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
"""resonance/spatial/scene.py -- the unified spatial scene renderer.

MECHANISM: hrtf.pan (duplex ITD/ILD), distance.apply (1/r gain +
air absorption), ambisonic and orbit stood as separate seats with
no scene door. render_scene(sources, sr) takes mono sources each
seated at (azimuth, elevation, distance, gain), renders distance
then binaural pan per source, sums to stereo (2,N), and reports
every seat. Inputs: list of dicts {audio, azimuth_deg,
elevation_deg=0, distance_m=1, gain=1, name}. Outputs: (stereo
float64 (2,N), report). Tolerances: a centred source at the
reference distance is the hrtf seat's own bit-identical-channels
law; unequal lengths pad with confessed zeros; the sum is NOT
normalised unless peak>0.999, and then confessed in the report.

DOCTRINE: parametric duplex model, not measured HRTF -- the
report prints that limit every render. No therapeutic claim.
"""
import numpy as np

from resonance.spatial import distance as _distance
from resonance.spatial import hrtf as _hrtf

__all__ = ["render_scene"]


def render_scene(sources, sample_rate=44100):
    if not sources:
        raise ValueError(
            "spatial.scene: no sources. Reasoning: an empty scene "
            "renders silence dressed as a result. Proof: sources "
            "list is empty. Lift: seat at least one mono source.")
    if sample_rate <= 0:
        raise ValueError(f"spatial.scene: sr must be > 0, got {sample_rate}")
    n = max(len(np.asarray(s["audio"])) for s in sources)
    mix = np.zeros((2, n), dtype=np.float64)
    seats = []
    for i, s in enumerate(sources):
        audio = np.asarray(s["audio"], dtype=np.float32)
        if audio.ndim != 1:
            raise ValueError(
                f"spatial.scene: source {i} not mono, shape "
                f"{audio.shape}. Reasoning: pan() seats mono only. "
                f"Proof: hrtf.pan raises on non-mono. Lift: pass "
                f"one channel per source.")
        az = float(s.get("azimuth_deg", 0.0))
        el = float(s.get("elevation_deg", 0.0))
        dist = float(s.get("distance_m", 1.0))
        gain = float(s.get("gain", 1.0))
        # MECHANISM: distance first (gain+absorption on mono),
        # then duplex pan -- order printed, revisable by his pen.
        placed = _distance.apply(audio * np.float32(gain), dist,
                                 sample_rate=sample_rate)
        stereo = _hrtf.pan(placed, az, el, sample_rate=sample_rate)
        mix[:, :stereo.shape[1]] += stereo
        seats.append({"name": s.get("name", f"source-{i}"),
                      "azimuth_deg": az, "elevation_deg": el,
                      "distance_m": dist, "gain": gain,
                      "padded_samples": n - len(audio)})
    peak = float(np.max(np.abs(mix))) if mix.size else 0.0
    report = {"sources": seats, "sample_rate": sample_rate,
              "peak_before_cap": peak,
              "model": "parametric duplex ITD/ILD (hrtf.py) + "
                       "1/r distance (distance.py); NOT measured HRTF"}
    if peak > 0.999:
        mix *= 0.999 / peak
        report["capped_to"] = 0.999
    return mix, report


# 93 — Live, Love, and let Love, Live.

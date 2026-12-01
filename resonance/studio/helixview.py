# 93
# ---------------------------------------------------------------------
# helixview.py -- The Helix View study scene: Euler's formula as
# the helix r(t) = (cos t, sin t, t), and the PROJECTION collapse
# -- the camera descends to the helix's own axis until the spiral
# figure resolves into the unit circle it always shadowed.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe, ARR — All Rights Reserved, Without Prejudice.
# Written I day of December, Anno V:xii e.n. (2026 e.v.); Doctrine
# date of the sitting, computed from DE421 for this sitting:
# Sol in 9° 45' Sagittarius (249° 45' ecliptical), Luna in 18° 19' Virgo (168° 19' ecliptical), dies Martis, Moon 10 / Day 5 of 28, Anno V:xii e.n.
# -- under the Method of Science, Aim of Religion:
# Scientific Illuminism.
#
# STANDING -- PRINTED FIRST, AS ORDERED: this is a STUDY SCENE:
# a bench visual, NOT a sealed rung, NOT a player feature. It
# claims no ledger kind, touches no ledger, and seals nothing.
# Its sibling is primecollapse.py (the MORPH collapse: primes to
# the Venus rose); this scene is the PROJECTION collapse: nothing
# in the figure changes -- only the camera moves, and the circle
# was inside the helix the whole time.
#
# THE SOURCE: a Facebook reel by the page "Before the formula"
# showing Euler's formula as a helix r(t) = (cos t, sin t, t):
# looking straight down the axis the helix projects to the unit
# circle; the side projections are the cosine and sine traces.
# The reel is the exhibit; the geometry here is recomputed from
# the definition, and the battery swears it.
#
# SCIENTIFIC ILLUMINISM -- THE FOUR MOVEMENTS:
#   Hypothesis: an orthographic camera descending to the helix's
#              axis (elevation -> 90 degrees) carries every
#              projected helix point onto the unit circle, because
#              the down-axis projection of (cos t, sin t, t) is
#              (cos t, sin t), whose radius is 1 for every t.
#   Method:    a pure projection core (rotation about the axis,
#              then tilt -- rows orthonormal by construction),
#              a view law easing azimuth and elevation by the
#              house smoothstep, and a battery that weighs the
#              endpoints, the orthonormality, and the shadow
#              against the definition, with no drawing in the
#              room.
#   Observation: the battery measures the projected radius
#              deviation at s = 1, the down-axis and side
#              projections against cos / sin samples point for
#              point, and the shadow's equality with the
#              down-axis projection at every s.
#   Result:    the projection rows are orthonormal, so radius at
#              elevation 90 degrees is exactly the (x, y) radius
#              -- 1 on the helix -- to float precision; the
#              measured deviation is recorded in the run summary
#              of the render, not asserted here.
#
# THE PROJECTION CONVENTION (stated exactly; the battery swears
# it): points are (x, y, z) with z the helix's axis. Angles are
# in DEGREES. First rotate about the z axis by the azimuth A:
#   x' = x cos A - y sin A ;  y' = x sin A + y cos A ;  z' = z.
# Then tilt by phi = 90 degrees - elevation E, about the x' axis:
#   u = x'
#   v = y' cos phi + z' sin phi
#   depth = -y' sin phi + z' cos phi   (away from the camera)
# Consequences, by construction: at E = 90 degrees (phi = 0) the
# screen point is (x', y') -- and at A = 0 exactly (x, y), the
# down-axis view. At E = 0 degrees (phi = 90) the screen point is
# (x', z), the side view, the axis standing vertical on screen.
# Screen v is mathematical up; the drawing inverts it onto the
# pixel grid. The two screen rows and the depth row are an
# orthonormal triple for every (A, E).
#
# THE VIEW LAW (stated exactly): for s in [0, 1], with the house
# smoothstep w = s^2 (3 - 2s):
#   azimuth   = 216 degrees * w        (0.6 of a full turn)
#   elevation = 35 degrees + 55 degrees * w   (35 -> exactly 90)
# At s = 1 the camera looks straight down the axis, turned 216
# degrees about it -- a rotation of the circle, not a change of
# it: every projected point stands on the unit circle.
#
# THE SHADOW: the down-axis projection (x, y) is drawn faint
# beneath the helix for the whole scene, in the same seat and
# scale -- the circle is visibly the shadow the descending view
# falls into. It does not move with the camera; the battery
# holds shadow_points() equal to camera_project(points, 0, 90)
# identically, and the s = 1 view equal to it as a point SET on
# the one circle (the 216-degree turn re-seats the parameter,
# never the radius).
#
# THE SIDE PANELS: two traces at the frame's right, cos t above
# and sin t below, drawn progressively as t advances during the
# opening hold -- the reel's side projections, kept in view while
# the main panel makes the descent they explain.
#
# THE ENCODE: the house MP4 law's video tail, from mp4profile
# (H.264, yuv420p, CRF 18, +faststart), exactly as primecollapse
# encodes. There is NO audio: a computed study scene has no
# source master, and no rung of the audio ladder is claimed.
#
# INPUTS / PROCESSES / OUTPUTS / TOLERANCES (the four elements):
#   Inputs:    no media file -- the helix is computed from its
#              definition; the Familia's faces for the furniture.
#   Processes: sample r(t) -> project (the convention above) ->
#              view law (smoothstep descent) -> draw (PIL) ->
#              encode (ffmpeg/x264 under mp4profile's law).
#   Outputs:   one MP4 of the sworn duration (12.0 s at 30 fps:
#              2 s oblique hold, 8 s descent, 2 s circle hold),
#              still plates when the caller names a stills
#              directory, and a JSON run summary on stdout.
#   Tolerances: frame timing is exact by construction (360
#              frames); the s = 1 radius deviation is held by
#              the battery to < 1e-9; the projection rows are
#              orthonormal to float precision.
# ---------------------------------------------------------------------

import argparse
import json
import math
import subprocess
import sys
import time
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from . import mp4profile
from . import pyramidasphere as pyr
from . import visualize as viz

# ---------------------------------------------------------------------
# Constants -- the sworn figures of the scene.
# ---------------------------------------------------------------------

# The helix's parameter span and sampling: t in [0, 3*pi] -- one
# and a half turns, enough spiral to read as a helix at the side
# and dense enough on the circle at the descent's end. 361
# samples: a point every ~1.5 degrees of parameter.
T_MAX = 3.0 * math.pi
N_SAMPLES = 361

# The view law's seated numbers (printed in the header): the
# oblique opening elevation, the exact down-axis end, and the
# azimuth sweep in turns.
ELEVATION_START_DEG = 35.0
ELEVATION_END_DEG = 90.0
AZIMUTH_TURNS = 0.6
AZIMUTH_END_DEG = 360.0 * AZIMUTH_TURNS     # 216.0 degrees

# The timeline: 12.0 s at 30 fps = 360 frames -- the oblique
# hold (the side traces sweep in), the descent, the circle hold.
FPS = 30
HOLD_SECONDS = 2.0
DESCENT_SECONDS = 8.0
HOLD_FRAMES = int(round(HOLD_SECONDS * FPS))          # 60
DESCENT_FRAMES = int(round(DESCENT_SECONDS * FPS))    # 240
TOTAL_FRAMES = HOLD_FRAMES + DESCENT_FRAMES + HOLD_FRAMES  # 360
DURATION_S = TOTAL_FRAMES / FPS                            # 12.0

# The doctrine colours -- the visualizer's field and the
# Pyramidasphere family's green, taken, never re-mixed here.
COLOUR_FIELD = viz.COLOUR_FIELD
COLOUR_PANEL = viz.COLOUR_PANEL
COLOUR_GOLD = viz.COLOUR_GOLD
COLOUR_PALE = viz.COLOUR_PALE
COLOUR_FAINT = viz.COLOUR_FAINT
COLOUR_DIM = viz.COLOUR_DIM
COLOUR_GREEN = pyr.COLOUR_GREEN
COLOUR_GREEN_DEEP = pyr.COLOUR_GREEN_DEEP

CARD_TITLE = "THE HELIX -- PROJECTION COLLAPSE"
STANDING = "STUDY SCENE -- UNSEALED, NO LEDGER KIND CLAIMED"

# The Familia's seats, as in primecollapse: the notation face
# for titles, the master for the serif role, Liberation Sans
# for small print. Substitutions are recorded, never silent.
FAMILIA = (Path.home() / "workspace" / "pontifex" / "fonts"
           / "lex-stellarrvm-family-66")
ABC_FACE = FAMILIA / "LexStellarrvm-ABC.ttf"
MASTER_FACE = FAMILIA / "LexStellarrvm.ttf"


# ---------------------------------------------------------------------
# The geometry core -- pure functions, no drawing.
# ---------------------------------------------------------------------

def helix_points(ts):
    """The helix r(t) = (cos t, sin t, t), sampled. Pure.

    MECHANISM: ts is an iterable of parameter values; each t
    yields the point (cos t, sin t, t) on the unit helix about
    the z axis -- radius exactly 1 in (x, y), rising one unit
    of z per radian. The definition itself, nothing fitted.
    """
    return [(math.cos(t), math.sin(t), float(t)) for t in ts]


def helix_samples(n=N_SAMPLES, t_max=T_MAX):
    """The scene's own sampling of the helix. Pure.

    MECHANISM: n points uniform in t over [0, t_max], endpoints
    included -- the polyline the scene draws and the battery
    weighs.
    """
    if n == 1:
        return helix_points([0.0])
    return helix_points(t_max * i / (n - 1) for i in range(n))


def smoothstep(t):
    """The house easing: t^2 (3 - 2t), [0, 1] -> [0, 1]. Pure."""
    t = min(1.0, max(0.0, t))
    return t * t * (3.0 - 2.0 * t)


def projection_matrix(azimuth_deg, elevation_deg):
    """The projection's three orthonormal rows. Pure.

    MECHANISM: the convention stated in the header, as rows
    over (x, y, z): the screen-u row (the azimuth-rotated x'),
    the screen-v row (x' tilted by phi = 90 - elevation), and
    the depth row completing the rotation. A rotation matrix's
    rows are orthonormal by construction; the battery verifies
    it numerically at several seats, so the claim is weighed,
    not merely argued.
    Returns (row_u, row_v, row_depth), each a 3-tuple.
    """
    a = math.radians(azimuth_deg)
    phi = math.radians(90.0 - elevation_deg)
    ca, sa = math.cos(a), math.sin(a)
    cp, sp = math.cos(phi), math.sin(phi)
    row_u = (ca, -sa, 0.0)
    row_v = (sa * cp, ca * cp, sp)
    row_depth = (-sa * sp, -ca * sp, cp)
    return row_u, row_v, row_depth


def camera_project(points, azimuth_deg, elevation_deg):
    """Orthographic projection of (x, y, z) points. Pure.

    MECHANISM: each point is dotted with the projection's u
    and v rows (see projection_matrix and the header for the
    exact convention). At (azimuth 0, elevation 90) the result
    is exactly (x, y) per point; at elevation 0 it is the side
    view (x', z). Returns [(u, v)] in the points' order.
    """
    row_u, row_v, _row_d = projection_matrix(azimuth_deg,
                                             elevation_deg)
    out = []
    for x, y, z in points:
        out.append((row_u[0] * x + row_u[1] * y + row_u[2] * z,
                    row_v[0] * x + row_v[1] * y + row_v[2] * z))
    return out


def view_state(s):
    """The camera's seat at scene parameter s in [0, 1]. Pure.

    MECHANISM: the view law of the header -- the house
    smoothstep w = s^2 (3 - 2s) carries the azimuth from 0 to
    216 degrees (0.6 turns) and the elevation from 35 degrees
    to exactly 90. Returns (azimuth_deg, elevation_deg).
    """
    w = smoothstep(s)
    azimuth = AZIMUTH_END_DEG * w
    elevation = (ELEVATION_START_DEG
                 + (ELEVATION_END_DEG - ELEVATION_START_DEG) * w)
    return azimuth, elevation


def shadow_points(points):
    """The down-axis shadow of the points: their (x, y). Pure.

    MECHANISM: the projection the descending view falls into --
    camera_project at (0, 90) by another name, stated as its
    own function because the scene draws it at every s,
    unmoving, beneath the figure.
    """
    return camera_project(points, 0.0, 90.0)


def projected_radius_deviation(s, points=None):
    """The worst screen-radius miss from the unit circle. Pure.

    MECHANISM: project the helix samples under view_state(s)
    and take max |hypot(u, v) - 1|. At s = 1 the tilt is gone
    (phi = 0), the azimuth rotation preserves (x, y) radius,
    and the deviation is float dust -- the battery holds it
    under 1e-9. At oblique s the z term leans into v and the
    deviation is honestly large; that lean IS the spiral.
    """
    if points is None:
        points = helix_samples()
    azimuth, elevation = view_state(s)
    worst = 0.0
    for u, v in camera_project(points, azimuth, elevation):
        worst = max(worst, abs(math.hypot(u, v) - 1.0))
    return worst


def timeline(frame_index):
    """A frame's (s, reveal) on the sworn timeline. Pure.

    MECHANISM: frames [0, 60) are the oblique hold -- s = 0
    while the side traces sweep in, reveal rising (i + 1) / 60;
    frames [60, 300) are the descent -- s runs 0 -> 1 across
    the 240 frames, endpoints included, reveal complete; the
    last 60 frames hold the circle at s = 1. Out-of-range
    indices clamp to the ends.
    """
    i = min(max(int(frame_index), 0), TOTAL_FRAMES - 1)
    if i < HOLD_FRAMES:
        return 0.0, (i + 1) / HOLD_FRAMES
    if i < HOLD_FRAMES + DESCENT_FRAMES:
        j = i - HOLD_FRAMES
        return j / (DESCENT_FRAMES - 1), 1.0
    return 1.0, 1.0


# ---------------------------------------------------------------------
# The impure rim -- faces, draw, encode. Kept thin, at the edges.
# ---------------------------------------------------------------------

class Faces:
    """The scene's typefaces, loaded once, substitutions named.

    MECHANISM: primecollapse's Faces, mirrored -- the Familia's
    notation face for titles, its master for the serif role,
    Liberation Sans for small print. `abc_used` / `master_used`
    record which seats held, for the run summary.
    """

    def __init__(self):
        self.abc_used = ABC_FACE.exists()
        self.master_used = MASTER_FACE.exists()
        self._cache = {}

    def font(self, role, size):
        key = (role, size)
        if key not in self._cache:
            if role == "abc" and self.abc_used:
                path = ABC_FACE
            elif role == "serif" and self.master_used:
                path = MASTER_FACE
            elif role == "sans-bold":
                path = viz.SANS_FONT_BOLD
            else:
                path = viz.SANS_FONT
            self._cache[key] = ImageFont.truetype(str(path), size)
        return self._cache[key]


def _lerp(a, b, t):
    """A colour between two colours at t in [0, 1]."""
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def _text(draw, xy, s, font, fill, anchor="la"):
    draw.text(xy, s, font=font, fill=fill, anchor=anchor)


def main_seat(width, height):
    """The main panel's seat: (cx, cy, scale_px_per_unit). Pure.

    MECHANISM: the panel centre stands left of the side traces;
    the scale fits the helix's z span (T_MAX units tall at the
    side view) into 70% of the frame height -- one scale for
    every view, so the descent is the camera's motion alone,
    never a zoom.
    """
    return width * 0.344, height * 0.54, (height * 0.70) / T_MAX


def _to_px(u, v, seat):
    """A projected (u, v) to a pixel, v inverted. Pure."""
    cx, cy, scale = seat
    return cx + u * scale, cy - v * scale


class ScenePainter:
    """The scene's per-render drawing state. Rim (PIL).

    MECHANISM: the helix is sampled once and centred on its
    mid-height for drawing (z - T_MAX/2; the (x, y) shadow is
    untouched by the shift, since the shadow never reads z).
    A frame is the view law evaluated at its s, drawn over the
    standing shadow.
    """

    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.faces = Faces()
        self.points = [(x, y, z - T_MAX / 2.0)
                       for x, y, z in helix_samples()]
        self.shadow = shadow_points(self.points)
        self.seat = main_seat(width, height)


def _draw_trace(d, painter, box, reveal, fn, colour, label):
    """One side trace (cos or sin) in its panel. Rim.

    MECHANISM: the panel carries t across its width over
    [0, T_MAX] and the function's value down its height over
    [-1, 1], the zero line dim at mid-height; the trace is
    drawn for the revealed fraction of t only, its tip struck
    as a gold point -- the reel's side projections, progressing.
    """
    x0, y0, x1, y1 = box
    faces = painter.faces
    d.rectangle(box, outline=COLOUR_DIM, width=1)
    mid = (y0 + y1) / 2.0
    d.line([(x0, mid), (x1, mid)], fill=COLOUR_DIM, width=1)
    _text(d, (x0 + 10, y0 + 8), label, faces.font("abc", 18), colour)
    n = max(2, int(round(reveal * N_SAMPLES)))
    pts = []
    for i in range(n):
        t = T_MAX * i / (N_SAMPLES - 1)
        px = x0 + (x1 - x0) * (t / T_MAX)
        py = mid - fn(t) * (y1 - y0) * 0.36
        pts.append((px, py))
    if len(pts) > 1:
        d.line(pts, fill=colour, width=2)
    tx, ty = pts[-1]
    d.ellipse([tx - 3, ty - 3, tx + 3, ty + 3], fill=COLOUR_GOLD)


def draw_frame(width, height, painter, s, reveal, elapsed, duration):
    """One frame of the Helix View study scene.

    MECHANISM: the draw order is the doctrine of the scene --
    the field, the header, then in the main panel the SHADOW
    first (the faint down-axis circle and its points, unmoving,
    beneath everything), the axis line, then the helix polyline
    under the moving camera, gold at the oblique opening
    deepening to green as the view falls onto the shadow; at
    s = 1 the polyline lies on the shadow's circle and the two
    are one figure. The side panels trace cos t and sin t at
    the reveal the timeline swears. The footer names the phase
    and the scene's standing, every frame, so no frame of the
    study can be mistaken for a sealed thing.
    """
    faces = painter.faces
    img = Image.new("RGB", (width, height), COLOUR_FIELD)
    d = ImageDraw.Draw(img)
    margin = 72
    seat = painter.seat
    cx, cy, scale = seat
    azimuth, elevation = view_state(s)

    _text(d, (margin, 30), CARD_TITLE, faces.font("abc", 26),
          COLOUR_GOLD)
    _text(d, (width - margin, 36), STANDING,
          faces.font("sans", 14), COLOUR_FAINT, "ra")
    _text(d, (margin, 64),
          "r(t) = (cos t, sin t, t) -- the camera descends to "
          "the axis; the spiral resolves into its shadow",
          faces.font("sans", 13), COLOUR_FAINT)

    # The shadow, beneath: the down-axis circle, faint and
    # unmoving, with its sampled points -- the figure the view
    # is falling into, present from the first frame.
    d.ellipse([cx - scale, cy - scale, cx + scale, cy + scale],
              outline=COLOUR_DIM, width=1)
    for u, v in painter.shadow:
        px, py = _to_px(u, v, seat)
        d.ellipse([px - 1.2, py - 1.2, px + 1.2, py + 1.2],
                  fill=COLOUR_DIM)

    # The axis of the helix, faint, through the panel's heart.
    axis_pts = camera_project([(0.0, 0.0, -T_MAX / 2.0),
                               (0.0, 0.0, T_MAX / 2.0)],
                              azimuth, elevation)
    d.line([_to_px(u, v, seat) for u, v in axis_pts],
           fill=COLOUR_FAINT, width=1)

    # The helix under the moving camera.
    projected = camera_project(painter.points, azimuth, elevation)
    line_colour = _lerp(COLOUR_GOLD, COLOUR_GREEN, smoothstep(s))
    px_pts = [_to_px(u, v, seat) for u, v in projected]
    d.line(px_pts, fill=line_colour, width=2)
    for px, py in px_pts[::12]:
        d.ellipse([px - 1.8, py - 1.8, px + 1.8, py + 1.8],
                  fill=line_colour)
    tip_x, tip_y = px_pts[-1]
    d.ellipse([tip_x - 3.4, tip_y - 3.4, tip_x + 3.4, tip_y + 3.4],
              fill=COLOUR_GOLD)

    # The camera's seat, printed as numbers, not implied.
    _text(d, (margin, height - 58),
          f"azimuth {azimuth:0.1f} deg -- elevation "
          f"{elevation:0.1f} deg",
          faces.font("sans", 14), COLOUR_FAINT)

    # The side panels: the reel's side projections.
    panel_x0 = width * 0.735
    panel_x1 = width - margin
    _draw_trace(d, painter,
                (panel_x0, height * 0.19, panel_x1, height * 0.47),
                reveal, math.cos, COLOUR_GOLD, "COS T")
    _draw_trace(d, painter,
                (panel_x0, height * 0.53, panel_x1, height * 0.81),
                reveal, math.sin, COLOUR_GREEN, "SIN T")

    phase = ("THE OBLIQUE HELIX" if s == 0.0 else
             "THE CIRCLE -- THE SHADOW ITSELF" if s == 1.0
             else "THE DESCENT")
    _text(d, (margin, height - 26),
          f"{elapsed:0.1f} s / {duration:0.1f} s",
          faces.font("sans", 14), COLOUR_FAINT)
    _text(d, (width // 2, height - 26),
          f"{phase} -- s = {s:0.3f}",
          faces.font("sans", 13), COLOUR_FAINT, "ma")
    _text(d, (width - margin, height - 26), "RESONANTIA STUDIO",
          faces.font("sans", 14), COLOUR_FAINT, "ra")
    return img


def encode_video(frames, out_path, fps, width, height):
    """Pipe drawn frames into ffmpeg under mp4profile's law.

    MECHANISM: primecollapse's encode, mirrored exactly -- the
    video tail is mp4profile's (codec, pixel format, preset,
    CRF, faststart); there is no audio rung, and the caller
    reports that in words. A refusal is a failure, reported,
    not worked around.
    """
    cmd = ["ffmpeg", "-v", "error", "-y",
           "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{width}x{height}", "-r", str(fps), "-i", "-",
           "-c:v", mp4profile.VIDEO_CODEC, "-pix_fmt",
           mp4profile.PIX_FMT, "-preset", mp4profile.PRESET,
           "-crf", str(mp4profile.CRF),
           "-movflags", mp4profile.MOVFLAGS, str(out_path)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE,
                            stdout=subprocess.DEVNULL,
                            stderr=subprocess.PIPE)
    try:
        for frame in frames:
            proc.stdin.write(frame.tobytes())
        proc.stdin.close()
    except BrokenPipeError:
        pass
    err = proc.stderr.read().decode("utf-8", "replace")
    proc.wait()
    if proc.returncode != 0:
        raise RuntimeError(f"ffmpeg encode failed: {err}")


def render(out_path, width=1280, height=720, fps=FPS,
           stills_dir=None):
    """The whole road: helix sampled, MP4 and stills struck.

    MECHANISM: sample once -> draw the 360 sworn frames (the
    timeline's (s, reveal) per frame) -> encode under the house
    MP4 law. Stills, when a directory is named, are the frames
    at s = 0, mid-descent (s = 0.5), and s = 1, drawn by the
    same draw_frame. The returned summary is the run's measured
    manifest, its standing printed in it.
    """
    out_path = Path(out_path)
    started = time.time()
    painter = ScenePainter(width, height)
    duration = TOTAL_FRAMES / fps

    def frame_stream():
        for i in range(TOTAL_FRAMES):
            s, reveal = timeline(i)
            yield draw_frame(width, height, painter, s, reveal,
                             i / fps, duration)

    encode_video(frame_stream(), out_path, fps, width, height)

    stills = {}
    if stills_dir is not None:
        stills_dir = Path(stills_dir)
        stills_dir.mkdir(parents=True, exist_ok=True)
        for name, s, reveal in (("still-s0", 0.0, 1.0),
                                ("still-mid-descent", 0.5, 1.0),
                                ("still-s1", 1.0, 1.0)):
            img = draw_frame(width, height, painter, s, reveal,
                             s * duration, duration)
            path = stills_dir / f"{name}.png"
            img.save(path)
            stills[name] = str(path)

    return {
        "scene": "helixview-study",
        "title": CARD_TITLE,
        "standing": STANDING,
        "source": "the 'Before the formula' reel's exhibit -- "
                  "Euler's formula as the helix r(t) = (cos t, "
                  "sin t, t); geometry recomputed in-house",
        "projection_convention": "rotate about z by azimuth, "
                                 "then tilt by 90 - elevation; "
                                 "elevation 90 = down-axis "
                                 "(x, y), elevation 0 = side "
                                 "(x', z); angles in degrees",
        "view_law": f"azimuth 0 -> {AZIMUTH_END_DEG} deg "
                    f"({AZIMUTH_TURNS} turns), elevation "
                    f"{ELEVATION_START_DEG} -> "
                    f"{ELEVATION_END_DEG} deg, both by smoothstep",
        "t_max": T_MAX,
        "samples": N_SAMPLES,
        "radius_deviation_at_s1": projected_radius_deviation(1.0),
        "frames": TOTAL_FRAMES,
        "hold_frames": HOLD_FRAMES,
        "descent_frames": DESCENT_FRAMES,
        "fps": fps,
        "size": [width, height],
        "duration_s": duration,
        "abc_face_used": painter.faces.abc_used,
        "master_face_used": painter.faces.master_used,
        "audio": "none -- a computed study scene; no source "
                 "master exists and no rung is claimed",
        "mp4_profile": "resonance/studio/mp4profile.py video tail "
                       "(libx264, yuv420p, CRF 18, +faststart)",
        "stills": stills,
        "proof": "UNSTAMPED -- STUDY SCENE, unsealed; no ledger "
                 "kind covers a bench visual and none is claimed",
        "wall_time_s": round(time.time() - started, 2),
    }


def main(argv=None):
    """The CLI door: `python3 -m resonance.studio.helixview`.

    MECHANISM: argparse in the studio's idiom; the run summary
    is printed as JSON on stdout, the studio's habit for
    machine-readable receipts.
    """
    p = argparse.ArgumentParser(
        prog="helixview",
        description="Render the Helix View study scene: the "
                    "camera descends to the helix's axis and "
                    "the spiral resolves into the unit circle.")
    p.add_argument("output", help="destination MP4")
    p.add_argument("--width", type=int, default=1280)
    p.add_argument("--height", type=int, default=720)
    p.add_argument("--fps", type=int, default=FPS)
    p.add_argument("--stills", default=None,
                   help="directory for the three still plates")
    args = p.parse_args(argv)
    summary = render(args.output, width=args.width,
                     height=args.height, fps=args.fps,
                     stills_dir=args.stills)
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())

# 93 -- Live, Love, and let Love, Live.

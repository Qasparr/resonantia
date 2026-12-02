# 93
# ---------------------------------------------------------------------
# borromeanscene.py -- The Borromean Link scene of the
# Pyramidasphere family: the three-rectangles Borromean figure of
# the sworn bench instrument (studio/borromean.py) seated at the
# sphere's seat inside the 31-node pyramid frame, turning one full
# turn about the (1, 1, 1) body diagonal -- three components,
# pairwise free, triple bound, drawn.
#
# Epigraph: "no two loops are directly linked, but all three
# are linked together as a group"
# -- the caption of the exhibit named below.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe,
# ARR -- All Rights Reserved, Without Prejudice.
# Written II day of December, Anno V:xii e.n. (2026 e.v.); Doctrine
# date of the sitting, computed FRESH at the strike moment from
# DE421 (Skyfield, de421.bsp at the repo root), apparent ecliptic
# longitudes: Sol in 10° 19' Sagittarius (250° 19' ecliptical),
# Luna in 25° 42' Virgo (175° 42' ecliptical), dies Mercurii,
# Moon 10 / Day 6 of 28, Anno V:xii e.n. -- under the Method of
# Science, Aim of Religion: Scientific Illuminism.
#
# SCIENTIFIC ILLUMINISM -- hypothesis -> method -> observation
# -> result:
#   Hypothesis: that the Borromean figure the bench swore to
#     (pairwise linking zero, every removal separable, the same
#     motion obstructed with all three present) can be SEEN --
#     turned rigidly through every orientation about the body
#     diagonal -- without the picture ever claiming more than
#     the bench measured.
#   Method: the configuration is IMPORTED from
#     studio/borromean.py (borromean_components, never
#     re-derived); the frame, the sphere's seat, the faces and
#     the colours are the family's own (pyramidasphere,
#     primecollapse, twinrails' projection), imported, never
#     forked; the figure is carried by ONE rigid rotation about
#     the unit diagonal (1, 1, 1) / sqrt(3) (Rodrigues' formula),
#     projected orthographically under the family's view
#     elevation, depth-cued per segment; the encode tail is
#     mp4profile's law, referenced by its constants.
#   Observation: the render's own summary (RUN-SUMMARY.json of
#     the run folder) -- the bench's measured numbers imported
#     from borromean.run_summary in the same call, the MP4's
#     bytes and SHA-256 measured after the encode, the faces
#     that held recorded.
#   Result: this module and its run at
#     studio-runs/borromean-study/.
#
# OCCASION: the Borromean Surface post of Omar M. Eamiguel
# (Facebook, 2026-11-30), seated as an exhibit in pontifex --
# the OCCASION constant below carries the credit entire, and
# the card prints it.
#
# THE HONESTY LINE OF THE SCENE (printed on the card and in
# every frame's footer): the configuration is rigid; the
# rotation is a rigid motion -- no component ever passes
# through another, because a rigid motion preserves every
# distance: the inter-component minimum stays at the bench's
# measured 1.0 at every phase (the battery holds it at sampled
# phases), and the figure at phase 2*pi IS the figure at 0.
#
# THE COLOUR SEATS -- A DESK DECISION UNDER THE PEN THRESHOLD,
# PRINTED AS REVISABLE BY THE FOUNDER'S PEN: component A
# (the z = 0 plane) PURPLE -- twinrails' rail purple;
# component B (the x = 0 plane) GOLD -- the family's gold;
# component C (the y = 0 plane) GREEN -- pyramidasphere's
# green. Depth cueing shades each segment between a dimmed
# seat of its colour (far) and the colour itself (near).
#
# THE COMPOSITION: the Pyramidasphere family seat -- the dark
# field; the 31-node pyramid frame drawn dim at the family's
# full-canvas seat, as primecollapse draws it; the Borromean
# figure centred at the sphere's seat (primecollapse's
# sphere_seat, imported) IN PLACE OF the sphere; the frame's
# 31 nodes struck LAST, faint, over figure and field alike, on
# the family's precedent.
#
# THE ENCODE: the house MP4 law's video tail, from mp4profile
# by its constants exactly. There is NO audio: a computed
# scene with no source master, and no rung claimed.
#
# DOCTRINE -- LABEL LAW: the card names the render for what it
# is -- a Borromean Link visualization, house kit, its bench
# and its exhibit named. Nothing here is Dolby, Atmos, or THX.
#
# THE UNSTAMPED SEAM: a visualizer render stands UNSTAMPED in
# the Render-as-Proof ledger -- no kind among score | lyrics |
# vocal | instrumental | orchestra | choir | master covers a
# picture, and this module does not force one and does not
# touch the ledger, as in primecollapse.py and twinrails.py.
#
# INPUTS / PROCESSES / OUTPUTS / TOLERANCES (the four elements):
#   Inputs:    no media file -- the scene is computed entire
#              (the bench's configuration imported at N = 360
#              samples per component, the family's frame and
#              seats); the Familia's faces for its card.
#   Processes: bench components -> rigid rotation about the
#              (1, 1, 1) diagonal (Rodrigues) -> orthographic
#              projection at the family's view elevation ->
#              draw (PIL, depth-sorted depth-cued segments,
#              nodes last) -> encode (ffmpeg under mp4profile's
#              law, by its constants).
#   Outputs:   one MP4 of the sworn duration (28.0 s at 30 fps:
#              2 s card, 24 s the one full turn, 2 s held), the
#              still plates (the card, and phases 0 / 120 / 240
#              degrees), plus the measured run summary saved as
#              RUN-SUMMARY.json by the caller / CLI record.
#   Tolerances: the rotation is rigid to float precision (the
#              battery holds the inter-component minimum at the
#              bench's 1.0 and the closure phase 0 == phase 2*pi
#              to 1e-9); the frame's count is counted from
#              pyramidasphere's own function, never asserted.
# ---------------------------------------------------------------------

import argparse
import hashlib
import json
import math
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from . import borromean
from . import mp4profile
from . import primecollapse as pc
from . import pyramidasphere as pyr
from . import twinrails as tr
from . import visualize as viz

# ---------------------------------------------------------------------
# Constants -- the sworn figures of the scene.
# ---------------------------------------------------------------------

# MECHANISM: the drawing sampling. The bench's coarse sampling
# (borromean.COARSE_N) is plenty for the eye and is the bench's
# own number, imported by reference, not re-chosen here.
SAMPLE_N = borromean.COARSE_N

# The rotation's axis: the body diagonal, unit length. A rigid
# rotation about it cycles the three coordinate planes -- and
# with them the three components' roles -- which is why the
# stills at 0 / 120 / 240 degrees show each component in turn
# in the corresponding role (the configuration's cyclic
# symmetry, the bench header's own construction).
DIAGONAL = tuple(1.0 / math.sqrt(3.0) for _ in range(3))

# The view's yaw: the family's projection (twinrails.project)
# looks down a coordinate plane, under which the component
# lying in the x = 0 plane projects edge-on -- a line, at
# every cyclic phase. The scene therefore yaws the figure by
# this fixed angle about the vertical BEFORE the family's
# elevation and projection are applied, so no component is
# ever edge-on and the eye can track the interlace. A builder's
# seating, printed here; the elevation and the projection
# themselves are the family's, unaltered.
VIEW_YAW_DEG = 24.0

# The figure's seat inside the sphere's disc: its farthest
# sampled point (a rectangle corner, at sqrt(p^2 + q^2) from
# the centre by the bench's half-extents) stands at this
# fraction of the sphere's radius.
FIGURE_R_FRAC = 0.80

# The house colour seats (header: a desk decision, revisable
# by the founder's pen). A is twinrails' rail purple BY
# REFERENCE; B is the family's gold; C is pyramidasphere's
# green.
COLOUR_A = tr.COLOUR_RAIL_PURPLE            # (158, 92, 240)
COLOUR_B = viz.COLOUR_GOLD
COLOUR_C = pyr.COLOUR_GREEN
COMPONENT_COLOURS = {"A": COLOUR_A, "B": COLOUR_B, "C": COLOUR_C}
COMPONENT_PLANES = {"A": "z = 0", "B": "x = 0", "C": "y = 0"}

COLOUR_FIELD = viz.COLOUR_FIELD
COLOUR_GOLD = viz.COLOUR_GOLD
COLOUR_PALE = viz.COLOUR_PALE
COLOUR_FAINT = viz.COLOUR_FAINT
COLOUR_DIM = viz.COLOUR_DIM

OCCASION = ("Occasion: the Borromean Surface post of Omar M. "
            "Eamiguel (Facebook, 2026-11-30), seated as an "
            "exhibit in pontifex")

HONESTY_LINE = ("The configuration is rigid; the rotation is a "
                "rigid motion -- no component ever passes "
                "through another")

CARD_TITLE_LINES = ("LEX STELLARRVM", "THE BORROMEAN LINK")

# The Familia's seats for this scene's card, on primecollapse's
# precedent: the notation face for the titles, the master for
# the serif role, Liberation Sans for small print.
FAMILIA = pc.FAMILIA
ABC_FACE = pc.ABC_FACE
MASTER_FACE = pc.MASTER_FACE


# ---------------------------------------------------------------------
# The geometry -- pure. The configuration is the bench's own;
# only the rigid rotation and the family's projection are here.
# ---------------------------------------------------------------------

def scene_components(n=SAMPLE_N):
    """The three components, the bench's own, imported. Pure.

    MECHANISM: borromean.borromean_components(n) itself -- this
    scene never re-derives the configuration; the battery holds
    the returned points EQUAL to the bench's at the same n.
    """
    return borromean.borromean_components(n)


def rotate_points(points, phase):
    """Rotate points rigidly about the (1, 1, 1) diagonal. Pure.

    MECHANISM: Rodrigues' formula about the unit diagonal k:
    p' = p cos(a) + (k x p) sin(a) + k (k . p) (1 - cos(a)).
    A rotation is a rigid motion: every pairwise distance is
    preserved, so the bench's inter-component minimum (1.0)
    holds at every phase, and phase 2*pi returns the input to
    float precision (the battery swears both).
    """
    pts = np.asarray(points, dtype=float)
    k = np.asarray(DIAGONAL, dtype=float)
    c, s = math.cos(phase), math.sin(phase)
    return (pts * c + np.cross(k, pts) * s
            + np.outer(pts @ k, k) * (1.0 - c))


def rotated_components(phase, n=SAMPLE_N):
    """The bench's components carried by the rotation. Pure."""
    return {name: rotate_points(pts, phase)
            for name, pts in scene_components(n).items()}


def inter_min_distance(components):
    """The least inter-component distance, the bench's measure.

    MECHANISM: borromean.min_distance over the three pairs --
    the bench's own instrument, imported, so the scene's
    rigidity claim is weighed by the same scale that swore the
    configuration.
    """
    return min(
        borromean.min_distance(components["A"], components["B"]),
        borromean.min_distance(components["B"], components["C"]),
        borromean.min_distance(components["A"], components["C"]))


def sphere_seat(width, height):
    """The sphere's seat: primecollapse's own, imported. Pure."""
    return pc.sphere_seat(width, height)


def frame_nodes(width, height):
    """The frame's nodes: pyramidasphere's own layout. Pure.

    MECHANISM: pyr.pyramid_nodes(width, height) itself -- its
    length IS the count the summary swears by (31), counted
    from the family's function, never asserted here.
    """
    return pyr.pyramid_nodes(width, height)


def figure_scale(width, height):
    """Screen pixels per bench unit for the figure. Pure.

    MECHANISM: the figure's farthest point stands at
    sqrt(p^2 + q^2) bench units (a rectangle corner, by the
    bench's imported half-extents); the scale seats that point
    at FIGURE_R_FRAC of the sphere's radius.
    """
    _cx, _cy, r = sphere_seat(width, height)
    corner = math.hypot(borromean.P_HALF, borromean.Q_HALF)
    return r * FIGURE_R_FRAC / corner


def project(p, cx, cy):
    """Project a 3D point to the screen: the family's own.

    MECHANISM: the figure is yawed by VIEW_YAW_DEG about the
    vertical (twinrails' own _rot_y) and then carried by
    twinrails.project entire -- the view rotation about the
    horizontal by the family's view elevation, then
    orthographic projection; returns (sx, sy, depth), depth
    the post-view z the depth cueing reads.
    """
    return tr.project(tr._rot_y(p, VIEW_YAW_DEG), cx, cy)


# ---------------------------------------------------------------------
# The impure rim -- faces, draw, encode. Kept thin, at the edges.
# ---------------------------------------------------------------------

class Faces:
    """The scene's typefaces, on primecollapse's precedent.

    MECHANISM: the Familia's notation face for the titles, the
    master for the serif role, Liberation Sans for small print;
    `abc_used` / `master_used` record which seats held, for the
    run summary -- a substitution is a fact, never silent.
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
    return tuple(int(round(a[i] + (b[i] - a[i]) * t))
                 for i in range(3))


def _text(draw, xy, s, font, fill, anchor="la"):
    draw.text(xy, s, font=font, fill=fill, anchor=anchor)


class ScenePainter:
    """The scene's per-render drawing state. Rim (PIL).

    MECHANISM: the faces are loaded once; the bench's
    components are sampled once at SAMPLE_N; the bench's run
    summary is measured once (by render()) and held here, so
    the card prints the bench's numbers from the same call
    that seats them in the run summary.
    """

    def __init__(self, width, height, summary=None):
        self.width = width
        self.height = height
        self.faces = Faces()
        self.components = scene_components()
        self.summary = summary


def _bench_lines(summary):
    """The card's data lines, from the bench's measured summary.

    MECHANISM: every figure printed here is read out of
    borromean.run_summary()'s dict -- the pairwise headline is
    the largest |linking| over the three pairs at the fine
    sampling; the removal floor is the least removal path
    minimum; the obstruction is its measured path minimum and
    the station attaining it; the control headline is the Hopf
    control's |linking|. Nothing is re-measured for the card.
    """
    fine = summary["pairwise_linking"]["n720"]
    pairwise_max = max(abs(v) for v in fine.values())
    removal_floor = min(r["path_min_distance"]
                        for r in summary["removals"].values())
    ob = summary["obstruction"]
    hopf = summary["controls"]["hopf"]["abs_linking"]
    return [
        "Three components, one in each coordinate plane -- "
        "pairwise linking 0, the triple bound",
        f"Bench (borromean.py, N = 720): pairwise |Lk| at most "
        f"{pairwise_max:.1e} -- every pair unlinked",
        f"Delete any one: the pair separates, path floor "
        f"{removal_floor:.1f} -- with all three, the same road "
        f"is blocked: path minimum {ob['path_min_distance']:.1f} "
        f"at s = {ob['path_min_at_s']:.1f}",
        f"Milnor's triple linking |mu-bar(123)| = "
        f"{summary['milnor']['mu_bar_123_abs']} (named, "
        f"witnessed by removal + obstruction); Hopf control "
        f"|Lk| = {hopf:.4f}",
    ]


def draw_card(width, height, faces, summary=None):
    """The opening card: the title, the data, the Flagpole.

    MECHANISM: a still held for the card seconds -- the title
    in the Familia's notation face, the scene named for what it
    is, its bench's measured numbers, the occasion credited,
    the honesty line, and the Flagpole, on the family's
    precedent. With no summary handed in, the bench's summary
    is measured here (render() hands its own in, so a render
    measures the bench once).
    """
    if summary is None:
        summary = borromean.run_summary()
    img = Image.new("RGB", (width, height), COLOUR_FIELD)
    d = ImageDraw.Draw(img)
    cx = width // 2
    _text(d, (cx, height * 0.16), CARD_TITLE_LINES[0],
          faces.font("abc", 42), COLOUR_GOLD, "ma")
    _text(d, (cx, height * 0.16 + 58), CARD_TITLE_LINES[1],
          faces.font("abc", 34), COLOUR_GOLD, "ma")
    y = height * 0.38
    for i, line in enumerate(_bench_lines(summary)):
        _text(d, (cx, y + 30 * i), line,
              faces.font("sans", 16), COLOUR_PALE, "ma")
    _text(d, (cx, y + 140), OCCASION,
          faces.font("sans", 15), COLOUR_FAINT, "ma")
    _text(d, (cx, y + 166), HONESTY_LINE,
          faces.font("sans", 15), COLOUR_FAINT, "ma")
    _text(d, (cx, height - 92),
          "Authorship attributed exclusively to Johnathan "
          "'Qasparr' Monroe,",
          faces.font("sans", 17), COLOUR_FAINT, "ma")
    _text(d, (cx, height - 66),
          "ARR, All Rights Reserved, Without Prejudice.",
          faces.font("sans", 17), COLOUR_FAINT, "ma")
    _text(d, (cx, height - 34), "93 -- Live, Love, and let Love, Live.",
          faces.font("sans", 17), COLOUR_DIM, "ma")
    return img


def draw_frame(width, height, painter, phase, elapsed, duration):
    """One frame of the Borromean Link scene.

    MECHANISM: the draw order is the doctrine of the scene --
    the 31-node frame's members first, dim, at the family's
    full-canvas seat (as primecollapse draws them); then the
    Borromean figure at the sphere's seat in place of the
    sphere: every segment of every component, carried by the
    rigid rotation at `phase`, projected by the family's
    projection, shaded by its camera depth (far dimmed toward
    the field, near at the seat's full colour), and drawn
    far-to-near so the interlace reads; the frame's 31 nodes
    struck LAST, faint, over figure and field alike, on the
    family's precedent.
    """
    faces = painter.faces
    img = Image.new("RGB", (width, height), COLOUR_FIELD)
    d = ImageDraw.Draw(img)
    margin = 72
    cx, cy, _r = sphere_seat(width, height)
    scale = figure_scale(width, height)
    rows = pyr.pyramid_rows(width, height)

    _text(d, (margin, 30), "LEX STELLARRVM",
          faces.font("abc", 26), COLOUR_GOLD)
    _text(d, (width - margin, 36), "THE BORROMEAN LINK",
          faces.font("sans", 15), COLOUR_FAINT, "ra")
    _text(d, (margin, 64),
          "Three components -- pairwise free, triple bound -- "
          "turning about the (1, 1, 1) diagonal",
          faces.font("sans", 13), COLOUR_FAINT)

    # The frame's members, dim, at the family's seat.
    for a, b in pyr.node_edges(rows):
        d.line([a, b], fill=pyr.COLOUR_FRAME, width=1)

    # The figure: segments collected, depth-sorted far to near.
    reach = scale * math.hypot(borromean.P_HALF, borromean.Q_HALF)
    segments = []
    for name, pts in painter.components.items():
        carried = rotate_points(pts, phase) * scale
        proj = [project(tuple(p), cx, cy) for p in carried]
        colour = COMPONENT_COLOURS[name]
        for k in range(len(proj) - 1):
            x1, y1, z1 = proj[k]
            x2, y2, z2 = proj[k + 1]
            depth = (z1 + z2) / 2.0
            t = 0.5 + 0.5 * (depth / reach if reach else 0.0)
            t = min(1.0, max(0.0, t))
            segments.append((depth, (x1, y1), (x2, y2),
                             _lerp(_lerp(colour, COLOUR_FIELD, 0.62),
                                   colour, t)))
    segments.sort(key=lambda seg: seg[0])
    for _depth, a, b, colour in segments:
        d.line([a, b], fill=colour, width=3)

    # The 31 nodes struck last, faint, on the family's precedent.
    for i, (x, y) in enumerate(frame_nodes(width, height)):
        rr = 3.0 if i == 0 else 2.2
        d.ellipse([x - rr, y - rr, x + rr, y + rr],
                  fill=COLOUR_GOLD if i == 0 else COLOUR_DIM)

    deg = math.degrees(phase) % 360.0
    _text(d, (margin, height - 26),
          f"{elapsed:0.1f} s / {duration:0.1f} s",
          faces.font("sans", 14), COLOUR_FAINT)
    _text(d, (width // 2, height - 26),
          f"ROTATION {deg:0.0f} deg ABOUT (1, 1, 1) -- RIGID "
          f"MOTION, MIN DISTANCE 1.0 HELD",
          faces.font("sans", 13), COLOUR_FAINT, "ma")
    _text(d, (width - margin, height - 26), "RESONANTIA VISUALIZER",
          faces.font("sans", 14), COLOUR_FAINT, "ra")
    return img


def encode_video(frames, out_path, fps, width, height):
    """Pipe drawn frames into ffmpeg under mp4profile's law.

    MECHANISM: the video tail is mp4profile's (codec, pixel
    format, preset, CRF, faststart) exactly, referenced by its
    constants -- no literal of the law stands in this module;
    there is no audio rung -- the scene has no source master --
    and the caller reports that in words. A refusal is a
    failure, reported, not worked around.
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


def render(out_path, width=1280, height=720, fps=30,
           card_seconds=2.0, rotation_seconds=24.0,
           hold_seconds=2.0, stills_dir=None):
    """The whole road: the bench measured, MP4 and stills struck.

    MECHANISM: the bench's run summary is measured ONCE ->
    draw (card frames; rotation frames at phase = 2*pi*i /
    frames -- one full turn, the last instant before 2*pi, the
    hold standing at phase 0, which IS phase 2*pi by the
    closure) -> encode under the house MP4 law -> the MP4's
    bytes and SHA-256 measured from the finished file. The
    returned summary is the run's measured manifest: the
    bench's sworn numbers imported entire in their seats, the
    faces that held, and the proof seam's standing note.
    """
    out_path = Path(out_path)
    started = time.time()
    bench = borromean.run_summary()
    painter = ScenePainter(width, height, summary=bench)
    nodes = frame_nodes(width, height)
    card_frames = int(round(card_seconds * fps))
    rotation_frames = int(round(rotation_seconds * fps))
    hold_frames = int(round(hold_seconds * fps))
    n_frames = card_frames + rotation_frames + hold_frames
    duration = n_frames / fps

    def frame_stream():
        card = draw_card(width, height, painter.faces, bench)
        for _ in range(card_frames):
            yield card
        for i in range(rotation_frames):
            phase = 2.0 * math.pi * i / rotation_frames
            elapsed = (card_frames + i) / fps
            yield draw_frame(width, height, painter, phase,
                             elapsed, duration)
        for j in range(hold_frames):
            elapsed = (card_frames + rotation_frames + j) / fps
            yield draw_frame(width, height, painter, 0.0,
                             elapsed, duration)

    encode_video(frame_stream(), out_path, fps, width, height)

    stills = {}
    if stills_dir is not None:
        stills_dir = Path(stills_dir)
        stills_dir.mkdir(parents=True, exist_ok=True)
        card_path = stills_dir / "still-card.png"
        draw_card(width, height, painter.faces, bench).save(card_path)
        stills["still-card"] = str(card_path)
        for deg in (0, 120, 240):
            phase = math.radians(deg)
            img = draw_frame(width, height, painter, phase,
                             card_seconds + phase / (2.0 * math.pi)
                             * rotation_seconds, duration)
            path = stills_dir / f"still-phase-{deg:03d}.png"
            img.save(path)
            stills[f"still-phase-{deg:03d}"] = str(path)

    data = out_path.read_bytes()
    cx, cy, r = sphere_seat(width, height)
    fine = bench["pairwise_linking"]["n720"]
    controls = bench["controls"]
    return {
        "scene": "pyramidasphere-borromean-link",
        "title": " ".join(CARD_TITLE_LINES),
        "occasion": OCCASION,
        "honesty": HONESTY_LINE,
        "configuration": {
            "source": "resonance/studio/borromean.py -- "
                      "borromean_components imported, never "
                      "re-derived",
            "model": bench["configuration"]["model"],
            "p_half": bench["configuration"]["p_half"],
            "q_half": bench["configuration"]["q_half"],
            "samples_per_component_drawn": SAMPLE_N,
            "min_distance_overall":
                bench["configuration"]["min_distance_overall"],
            "min_distance_measured":
                bench["configuration"]["min_distance_measured"],
        },
        "pairwise_linking": bench["pairwise_linking"],
        "pairwise_headline": {
            "max_abs_n720": max(abs(v) for v in fine.values()),
            "reading": "0 -- every pair unlinked",
        },
        "removals": bench["removals"],
        "obstruction": bench["obstruction"],
        "milnor": bench["milnor"],
        "controls_headline": {
            "hopf_abs_linking": controls["hopf"]["abs_linking"],
            "hopf_expected_abs": controls["hopf"]["expected_abs"],
            "trivial_unlink_max_abs_linking": max(
                abs(v) for v in
                controls["trivial_unlink"]["linking"].values()),
            "twin_rails_max_abs_linking": max(
                abs(v) for v in
                controls["twin_rails"]["linking"].values()),
        },
        "rotation": {
            "axis": "the (1, 1, 1) body diagonal, unit",
            "turn": "one full 360 deg turn across the rotation "
                    "segment; rigid motion (Rodrigues)",
            "still_phases_deg": [0, 120, 240],
        },
        "colours": {
            "A": {"plane": COMPONENT_PLANES["A"],
                  "rgb": list(COLOUR_A), "seat": "purple -- "
                  "twinrails' rail purple"},
            "B": {"plane": COMPONENT_PLANES["B"],
                  "rgb": list(COLOUR_B), "seat": "gold -- the "
                  "family's gold"},
            "C": {"plane": COMPONENT_PLANES["C"],
                  "rgb": list(COLOUR_C), "seat": "green -- "
                  "pyramidasphere's green"},
            "note": "desk decision under the pen threshold, "
                    "revisable by the founder's pen",
        },
        "geometry": {
            "sphere_seat": {"cx": cx, "cy": cy, "r": r},
            "figure_scale_px_per_unit": figure_scale(width, height),
            "view": {"yaw_deg": VIEW_YAW_DEG,
                     "elev_deg": tr.VIEW_ELEV_DEG},
            "frame_nodes_drawn": len(nodes),
        },
        "frames": n_frames,
        "card_frames": card_frames,
        "rotation_frames": rotation_frames,
        "hold_frames": hold_frames,
        "fps": fps,
        "size": [width, height],
        "duration_s": duration,
        "mp4_bytes": len(data),
        "mp4_sha256": hashlib.sha256(data).hexdigest(),
        "abc_face_used": painter.faces.abc_used,
        "master_face_used": painter.faces.master_used,
        "audio": "none -- a computed scene; no source master "
                 "exists to copy and no rung is claimed",
        "mp4_profile": "resonance/studio/mp4profile.py video tail "
                       f"({mp4profile.VIDEO_CODEC}, "
                       f"{mp4profile.PIX_FMT}, CRF "
                       f"{mp4profile.CRF}, {mp4profile.MOVFLAGS})",
        "stills": stills,
        "proof": "UNSTAMPED -- no ledger kind covers a visualizer "
                 "render; the ledger is untouched. The "
                 "production's seal is the founder's-word seal "
                 "instrument (resonance/docs).",
        "wall_time_s": round(time.time() - started, 2),
    }


def main(argv=None):
    """The CLI door: `python3 -m resonance.studio.borromeanscene`.

    MECHANISM: parse -> render -> print the run summary as JSON
    on stdout. A failure anywhere on the road raises, and the
    traceback is the report -- nothing is caught and smoothed.
    """
    ap = argparse.ArgumentParser(
        description="The Borromean Link scene: the bench's "
                    "three-rectangles figure turning about the "
                    "(1, 1, 1) diagonal inside the pyramid frame.")
    ap.add_argument("out", help="output MP4 path")
    ap.add_argument("--width", type=int, default=1280)
    ap.add_argument("--height", type=int, default=720)
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--stills-dir", default=None)
    args = ap.parse_args(argv)
    summary = render(args.out, width=args.width, height=args.height,
                     fps=args.fps, stills_dir=args.stills_dir)
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
# 93 -- Live, Love, and let Love, Live.

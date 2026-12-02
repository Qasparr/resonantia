# 93
# ---------------------------------------------------------------------
# twinrails.py -- The Twin Rails scene of the Pyramidasphere
# family: the full Pyramidasphere wearing its guard-rails -- two
# tilted rails (gold, purple) ringed around the whole lattice
# sphere, the green equatorial rail at its equator, the 31-node
# pyramid frame standing inside the sphere, the gems turning on
# the rails at the filed rates, and the center key sliding rail
# to rail between them.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe, ARR,
# All Rights Reserved, Without Prejudice.
# Written I day of December, Anno V:xii e.n. (2026 e.v.); Doctrine
# date of the sitting, computed from DE421 for 01:57 UTC: Sol in
# 9° 54' Sagittarius (249° 54' ecliptical), Luna in 20° 05' Virgo
# (170° 05' ecliptical), dies Martis, Moon 10 / Day 5 of 28,
# Anno V:xii e.n. -- under the Method of Science, Aim of Religion:
# Scientific Illuminism.
#
# THE COMMISSION: the founder ordered (I Dec 2026, 20:30 EST):
# "Also update the Railroad guard-rails to reflect the full
# pyramidasphere" -- executed first as the documentary update
# (THE-TWIN-RAILS-GVARD-RAILS-OF-THE-PYRAMIDASPHERE, seated with
# the Pyramidasphere papers), whose reconciliation is this
# scene's PROOF layer. He then ordered (20:41 EST), verbatim:
# "Proof it, Develop it, Test it, Push it if it PASS then seal
# it and deal it." This module is the DEVELOP step: a bench
# scene, sibling to primecollapse.py -- the frame is
# pyramidasphere's own (pyramid_rows / pyramid_nodes /
# node_edges, imported, never forked), the sphere's body is
# pyramidasphere's own tile, the sphere's seat is
# primecollapse's own seat, the colours are the visualizer's
# field, and the encode tail is mp4profile's law. The sealed
# Stage C player is NOT touched by this scene and does not
# carry it; player integration is a Stage D coordinate, the
# founder's word.
#
# THE LAW THE SCENE RUNS ON (the reconciled record; the proof
# layer's section IV): the Twin Rails Diagram (struck MMXXIV)
# labels OUTER RAIL 10 over 6, INNER RAIL 7 over 4, CENTER KEY
# 13 over 8, the key sliding between them. The closures are the
# numbers' own: 10/6 = 5 turns in 3 units, 7/4 = 7 in 4, 13/8 =
# 13 in 8; LCM(3, 4, 8) = 24 -- the grand cycle -- and over one
# grand cycle the turn counts are forced, not chosen: outer 40,
# inner 42, key 39. The numerators are the gem counts (outer
# rail 10 gems, inner 7), as the ChronoXXXSphere build of
# 2026-11-15 wore them and its audit counted the circuits exact
# (6 . 6 . 7 . 40 . 42 . 39). The key makes 39 circuits per
# grand cycle and slides rail to rail 3 times -- one full slide
# per 13 of its circuits, the numerator returning as the slide's
# period; its radii in the Chrono render ran 356.00 to 404.00,
# whose ratio (404/356) this scene adopts for its own two rails.
# One grand cycle is this scene's loop: at t = 1 every moving
# seat stands exactly where it stood at t = 0.
#
# THE PARTINGS, PRINTED IN THE HEADER AS ORDERED (where the
# record parts, the build follows the figure the commission
# names and prints the other register beside it):
#   R1 (planes): the ChronoXXXSphere build turns the two rails
#     concentric in ONE tilted plane of their own. The sphere
#     exhibit the founder sent with this order shows them in
#     TWO differing tilt planes, gyroscope-fashion, and the
#     commission names that picture ("as the GIF shows"). This
#     scene follows the exhibit: gold tilted +52 degrees about
#     the vertical, purple tilted -52 degrees and a further 24
#     about the fore-aft axis's perpendicular -- the tilts are
#     the builder's seating of "differing planes," printed as
#     constants and sworn by the battery. The Chrono register
#     stands in the proof layer, unmerged.
#   R2 (the equator's furniture): the Chrono girdle carries 13
#     stations and moon discs; the exhibit's green equatorial
#     rail is a smooth band. This scene seats the band smooth,
#     as the exhibit shows, and does not invent stations for it.
#   R3 (the frame's seat): primecollapse.py seats the 31-node
#     frame AROUND its sphere; the exhibit seats the pyramid
#     INSIDE the sphere. This scene follows the exhibit: the
#     frame is pyramidasphere's own layout, struck on a virtual
#     canvas sized so the whole frame stands within the sphere's
#     disc (the battery holds every node inside the radius).
#   The slide law's translation: in the Chrono build the key
#     slides in the rails' own plane. Here the rails stand in
#     differing planes, so the slide is carried in RADIUS, in
#     the equatorial plane (the green rail's plane -- the road
#     between the rails): the key's radius runs from the inner
#     rail's radius to the outer rail's radius and back, its
#     endpoints exact at the two radii, three arrivals at the
#     inner rail per grand cycle. Printed as the build's
#     seating of the filed law, not as the record's letter.
#
# WHAT GUARDS WHAT (the proof layer's section V, the desk's
# reading, tier CONSTRUCTED there and here): the rails ring the
# whole sphere -- the figure's exterior bound; the lattice
# stands within them; the frame stands within the lattice; the
# key is the apparatus's one traveller, on the road between the
# rails. What the key carries is the record's open freight --
# this scene does not fill it.
#
# THE ENCODE: the house MP4 law's video tail, from mp4profile
# (H.264, yuv420p, CRF 18, +faststart). There is NO audio: a
# computed scene with no source master, and no rung claimed.
#
# DOCTRINE -- LABEL LAW: the card names the render for what it
# is -- a Pyramidasphere Twin Rails visualization, house kit,
# its sources named. Nothing here is Dolby, Atmos, or THX.
#
# THE UNSTAMPED SEAM: a visualizer render stands UNSTAMPED in
# the Render-as-Proof ledger -- no kind among score | lyrics |
# vocal | instrumental | orchestra | choir | master covers a
# picture, and this module does not force one and does not
# touch the ledger. The production's seal is the founder's-word
# seal instrument in resonance/docs, on the Stage C pattern;
# the seam stands named here, as it stands in primecollapse.py.
#
# INPUTS / PROCESSES / OUTPUTS / TOLERANCES (the four elements):
#   Inputs:    no media file -- the scene is computed entire
#              (the filed fractions, the reconciled turn law,
#              the frame size); the Familia's faces for its card.
#   Processes: fractions -> closures -> LCM grand cycle ->
#              ring/gem/key geometry (pure) -> draw (PIL, back
#              arcs, sphere, front arcs) -> encode (ffmpeg/x264
#              under mp4profile's law).
#   Outputs:   one MP4 of the sworn duration (28.0 s at 30 fps:
#              2 s card, 24 s the grand cycle, 2 s held), plus a
#              JSON run summary on stdout, plus still plates
#              when the caller names a stills directory.
#   Tolerances: the cycle's closure is exact by construction
#              (integer turn counts; the battery holds t = 0
#              against t = 1 to 1e-9); the key's slide endpoints
#              are exact at the rails' radii; the frame's count
#              is counted from the layout drawn, never asserted.
# ---------------------------------------------------------------------

import argparse
import json
import math
import subprocess
import sys
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from . import mp4profile
from . import primecollapse as pc
from . import pyramidasphere as pyr
from . import visualize as viz

# ---------------------------------------------------------------------
# Constants -- the sworn figures of the scene.
# ---------------------------------------------------------------------

# The filed fractions, from the Twin Rails Diagram's labels,
# carried AS PRINTED (numerator over denominator): the gem
# counts are the numerators as filed -- 10 over 6 seats ten
# gems, though the fraction reduces to 5/3 for the closure
# arithmetic. The battery caught the reduction once; the filed
# pair is the record, the reduced fraction is the mechanism.
FILED_OUTER = (10, 6)
FILED_INNER = (7, 4)
FILED_KEY = (13, 8)
FRACTION_OUTER = Fraction(*FILED_OUTER)
FRACTION_INNER = Fraction(*FILED_INNER)
FRACTION_KEY = Fraction(*FILED_KEY)


# MECHANISM of the closures: a fraction a/b in lowest terms
# completes its numerator of turns in its denominator of
# units; the grand cycle is the LCM of the three denominators,
# and the turns over it are the fraction times the cycle --
# forced, not chosen (the proof layer's R5, recomputed here).
_CLOSURE_DENOMS = [FRACTION_OUTER.denominator,
                   FRACTION_INNER.denominator,
                   FRACTION_KEY.denominator]
GRAND_CYCLE_UNITS = math.lcm(*_CLOSURE_DENOMS)          # 24
TURNS_OUTER = int(FRACTION_OUTER * GRAND_CYCLE_UNITS)   # 40
TURNS_INNER = int(FRACTION_INNER * GRAND_CYCLE_UNITS)   # 42
TURNS_KEY = int(FRACTION_KEY * GRAND_CYCLE_UNITS)       # 39
GEMS_OUTER = FILED_OUTER[0]                             # 10
GEMS_INNER = FILED_INNER[0]                             # 7
SLIDES_PER_CYCLE = 3        # the Chrono build's count, audited
KEY_CIRCUITS_PER_SLIDE = TURNS_KEY // SLIDES_PER_CYCLE  # 13

# The rails' radii, as ratios of the sphere's radius. The inner
# rail clears the lattice by the builder's seating; the outer
# rail's ratio to the inner is the Chrono render's own
# (404.00 / 356.00), adopted entire; the equatorial rail hugs
# the sphere inside the inner rail, as the exhibit shows it.
R_EQ_RATIO = 1.08
R_IN_RATIO = 1.16
R_OUT_RATIO = R_IN_RATIO * (404.0 / 356.0)

# The tilts -- the builder's seating of the exhibit's differing
# planes (parting R1, printed in the header): the gold (outer)
# rail tipped about the vertical; the purple (inner) rail
# tipped the other way about the vertical and again about the
# horizontal. Degrees, exact constants, sworn by the battery.
TILT_OUTER_Y_DEG = 52.0
TILT_OUTER_X_DEG = 0.0
TILT_INNER_Y_DEG = -52.0
TILT_INNER_X_DEG = 24.0
# The view: the whole figure tipped about the horizontal by
# this elevation before projection, so the equatorial plane
# reads as the exhibit's level band rather than a line.
VIEW_ELEV_DEG = 24.0

# The doctrine colours -- the visualizer's field and the
# family's seats, never re-mixed here. The purple rail takes
# the lattice's violet deepened for a band (the builder's call,
# printed): the exhibit's purple is the lattice colour at band
# weight.
COLOUR_FIELD = viz.COLOUR_FIELD
COLOUR_GOLD = viz.COLOUR_GOLD
COLOUR_PALE = viz.COLOUR_PALE
COLOUR_FAINT = viz.COLOUR_FAINT
COLOUR_DIM = viz.COLOUR_DIM
COLOUR_GREEN = pyr.COLOUR_GREEN
COLOUR_RAIL_PURPLE = (158, 92, 240)
COLOUR_RAIL_PURPLE_DIM = (104, 58, 168)
COLOUR_GOLD_DIM = (168, 138, 20)

CARD_TITLE_LINES = ("LEX STELLARRVM PYRAMIDASPERE",
                    "TWIN RAILS -- THE GVARD-RAILS")

# The Familia's seats for this scene's card, on primecollapse's
# precedent: the notation face for the titles, the master for
# the serif role, Liberation Sans for small print.
FAMILIA = pc.FAMILIA
ABC_FACE = pc.ABC_FACE
MASTER_FACE = pc.MASTER_FACE


# ---------------------------------------------------------------------
# The geometry -- pure. Vectors are (x, y, z): x right, y up,
# z toward the viewer, before the view rotation.
# ---------------------------------------------------------------------

def _rot_x(p, deg):
    """Rotate a point about the x axis by deg degrees. Pure."""
    a = math.radians(deg)
    x, y, z = p
    return (x, y * math.cos(a) - z * math.sin(a),
            y * math.sin(a) + z * math.cos(a))


def _rot_y(p, deg):
    """Rotate a point about the y axis by deg degrees. Pure."""
    a = math.radians(deg)
    x, y, z = p
    return (x * math.cos(a) + z * math.sin(a), y,
            -x * math.sin(a) + z * math.cos(a))


def ring_basis(tilt_y_deg, tilt_x_deg):
    """A ring plane's basis (u, v, normal). Pure.

    MECHANISM: the equatorial plane is the XZ plane -- u =
    (1, 0, 0), v = (0, 0, 1), normal = (0, 1, 0). A ring's
    plane is the equatorial plane tipped first about the
    vertical (y) by tilt_y_deg, then about the horizontal (x)
    by tilt_x_deg; the same rotations carry the basis. The
    normal the rotations return IS the tilt, stated exactly --
    the battery compares it against the constants' own
    composition, so the drawn ring cannot drift from the
    specified tilt.
    """
    def carry(p):
        return _rot_x(_rot_y(p, tilt_y_deg), tilt_x_deg)
    return carry((1.0, 0.0, 0.0)), carry((0.0, 0.0, 1.0)), \
        carry((0.0, 1.0, 0.0))


def ring_point(radius, tilt_y_deg, tilt_x_deg, a):
    """A point at angle a on a tilted ring, 3D. Pure.

    MECHANISM: P = radius * (cos a * u + sin a * v) on the
    ring's basis -- a circle of the stated radius in the stated
    plane, centred on the sphere's centre. a = 0 and a = 2*pi
    return the same point (the battery holds it to 1e-9): the
    ring is closed by construction.
    """
    u, v, _n = ring_basis(tilt_y_deg, tilt_x_deg)
    ca, sa = math.cos(a), math.sin(a)
    return tuple(radius * (ca * u[i] + sa * v[i]) for i in range(3))


def project(p, cx, cy):
    """Project a 3D point to the screen. Pure.

    MECHANISM: the view rotation (about the horizontal by
    VIEW_ELEV_DEG) is applied, then orthographic projection:
    screen x = cx + x, screen y = cy - y (y up). Returns
    (sx, sy, depth) with depth the post-view z -- the sign the
    draw order is decided by: depth < 0 is the far side.
    """
    x, y, z = _rot_x(p, VIEW_ELEV_DEG)
    return (cx + x, cy - y, z)


def sphere_seat(width, height):
    """The sphere's seat: primecollapse's own, imported. Pure.

    MECHANISM: (cx, cy, r) exactly as the Prime Collapse scene
    seats its sphere -- the seat is the family's, not forked.
    """
    return pc.sphere_seat(width, height)


def rail_radii(width, height):
    """The three rails' radii for a canvas. Pure.

    MECHANISM: from the sphere's radius by the sworn ratios:
    equatorial 1.08, inner 1.16, outer = inner * 404/356 (the
    Chrono render's ratio). Returns (r_eq, r_in, r_out), an
    increasing triple by construction.
    """
    _cx, _cy, r = sphere_seat(width, height)
    r_in = r * R_IN_RATIO
    return (r * R_EQ_RATIO, r_in, r_in * (404.0 / 356.0))


def frame_inside(width, height):
    """The 31-node frame seated inside the sphere. Pure.

    MECHANISM: pyramidasphere's own layout (pyramid_rows),
    struck on a virtual square canvas of 2.6 sphere radii and
    translated so the layout's centre stands on the sphere's
    centre. The layout is imported, never forked; only its
    placement is this scene's (parting R3, printed in the
    header). Returns (rows, nodes, edges) in screen coords.
    """
    cx, cy, r = sphere_seat(width, height)
    box = 2.6 * r
    rows0 = pyr.pyramid_rows(box, box)
    # The layout's own centre: mid-x of the canvas, mid-y of
    # the crown-to-base span the rows actually occupy.
    ys = [y for row in rows0 for _x, y in row]
    mid_y = (min(ys) + max(ys)) / 2.0
    ox, oy = cx - box / 2.0, cy - mid_y

    def move(p):
        return (p[0] + ox, p[1] + oy)
    rows = [[move(p) for p in row] for row in rows0]
    nodes = [p for row in rows for p in row]
    edges = [(move(a), move(b)) for a, b in pyr.node_edges(rows0)]
    return rows, nodes, edges


def gem_positions(t, width, height, which):
    """The gems of one rail at cycle phase t, 3D. Pure.

    MECHANISM: the gems ride their ring at the rail's filed
    rate -- gem k of the outer rail stands at angle
    2*pi*(TURNS_OUTER * t + k / GEMS_OUTER) on the outer ring,
    and likewise the inner. At t = 1 every gem stands where it
    stood at t = 0 (integer turns), which the battery swears.
    `which` is "outer" or "inner".
    """
    _cx, _cy, _r = sphere_seat(width, height)
    _eq, r_in, r_out = rail_radii(width, height)
    if which == "outer":
        radius, turns, gems = r_out, TURNS_OUTER, GEMS_OUTER
        ty, tx = TILT_OUTER_Y_DEG, TILT_OUTER_X_DEG
    else:
        radius, turns, gems = r_in, TURNS_INNER, GEMS_INNER
        ty, tx = TILT_INNER_Y_DEG, TILT_INNER_X_DEG
    return [ring_point(radius, ty, tx,
                       2.0 * math.pi * (turns * t + k / gems))
            for k in range(gems)]


def key_radius(t, r_in, r_out):
    """The key's radius at cycle phase t. Pure.

    MECHANISM: the slide law carried in radius (header): with
    mid and amp the rails' mean and half-difference,
    rho(t) = mid + amp * cos(2*pi*SLIDES_PER_CYCLE * t) -- at
    t = 0 the key stands AT the outer rail (rho = r_out,
    exact), at t = 1/6 at the inner rail (rho = r_in, exact),
    and it arrives at the inner rail exactly SLIDES_PER_CYCLE
    times per grand cycle.
    """
    mid = (r_in + r_out) / 2.0
    amp = (r_out - r_in) / 2.0
    return mid + amp * math.cos(2.0 * math.pi * SLIDES_PER_CYCLE * t)


def key_point(t, width, height):
    """The key's 3D position at cycle phase t. Pure.

    MECHANISM: the key circuits the equatorial plane at
    TURNS_KEY turns per grand cycle, at the slide law's radius:
    P = rho * (cos b, 0, sin b) with b = 2*pi*TURNS_KEY*t.
    """
    _cx, _cy, _r = sphere_seat(width, height)
    _eq, r_in, r_out = rail_radii(width, height)
    rho = key_radius(t, r_in, r_out)
    b = 2.0 * math.pi * TURNS_KEY * t
    return (rho * math.cos(b), 0.0, rho * math.sin(b))


def ring_samples(which, width, height, n=720):
    """Sampled 3D points around one rail. Pure.

    MECHANISM: n samples at a = 2*pi*k/n around the named
    rail ("outer" | "inner" | "equatorial"); the equatorial
    rail is the untilted plane at its own radius. The draw
    splits these by projected depth; the battery swears their
    distances and closure.
    """
    _cx, _cy, _r = sphere_seat(width, height)
    r_eq, r_in, r_out = rail_radii(width, height)
    if which == "outer":
        radius, ty, tx = r_out, TILT_OUTER_Y_DEG, TILT_OUTER_X_DEG
    elif which == "inner":
        radius, ty, tx = r_in, TILT_INNER_Y_DEG, TILT_INNER_X_DEG
    else:
        radius, ty, tx = r_eq, 0.0, 0.0
    return [ring_point(radius, ty, tx, 2.0 * math.pi * k / n)
            for k in range(n)]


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
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def _text(draw, xy, s, font, fill, anchor="la"):
    draw.text(xy, s, font=font, fill=fill, anchor=anchor)


class ScenePainter:
    """The scene's per-render drawing state. Rim (PIL).

    MECHANISM: the sphere tile is pyramidasphere's own
    (ScenePainter.tile, imported with the module), struck once
    and pasted unchanged at every frame -- the lattice stands;
    only the rails' gems and the key travel.
    """

    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.faces = Faces()
        self._pyr_painter = pyr.ScenePainter()
        _cx, _cy, r = sphere_seat(width, height)
        self._tile = self._pyr_painter.tile(r, 0.55)
        self._mask = self._pyr_painter.mask(r)


def _draw_ring(img, cx, cy, samples, colour, colour_dim, width,
               front):
    """Draw one side (back or front) of a sampled ring. Rim.

    MECHANISM: consecutive projected samples whose depths are
    both on the requested side are joined; a segment crossing
    the sphere's plane is cut at the crossing, so the far arc
    passes behind the sphere and the near arc in front of it --
    the gyroscope register of the exhibit.
    """
    d = ImageDraw.Draw(img)
    pts = [project(p, cx, cy) for p in samples]
    n = len(pts)
    for k in range(n):
        x1, y1, z1 = pts[k]
        x2, y2, z2 = pts[(k + 1) % n]
        if front and (z1 < 0 or z2 < 0):
            continue
        if not front and (z1 >= 0 or z2 >= 0):
            continue
        d.line([(x1, y1), (x2, y2)],
               fill=colour if front else colour_dim, width=width)


def _bead(d, sx, sy, r, fill):
    d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=fill)


def draw_card(width, height, faces):
    """The opening card: the title, the law, the Flagpole.

    MECHANISM: a still held for the card seconds -- the title
    in the Familia's notation face, the scene named for what it
    is, its law stated in one breath, and the Flagpole, on the
    family's precedent.
    """
    img = Image.new("RGB", (width, height), COLOUR_FIELD)
    d = ImageDraw.Draw(img)
    cx = width // 2
    _text(d, (cx, height * 0.20), CARD_TITLE_LINES[0],
          faces.font("abc", 42), COLOUR_GOLD, "ma")
    _text(d, (cx, height * 0.20 + 58), CARD_TITLE_LINES[1],
          faces.font("abc", 34), COLOUR_GOLD, "ma")
    _text(d, (cx, height * 0.44),
          "The full Pyramidasphere wearing its guard-rails:",
          faces.font("sans", 19), COLOUR_PALE, "ma")
    _text(d, (cx, height * 0.44 + 30),
          "outer rail 10 gems, 40 turns -- inner rail 7 gems, "
          "42 turns -- the key 39, sliding rail to rail",
          faces.font("sans", 19), COLOUR_PALE, "ma")
    _text(d, (cx, height * 0.44 + 78),
          "The law: the Twin Rails Diagram's fractions 10/6, "
          "7/4, 13/8 over their LCM grand cycle of 24",
          faces.font("sans", 15), COLOUR_FAINT, "ma")
    _text(d, (cx, height * 0.44 + 104),
          "Proof layer: THE-TWIN-RAILS-GVARD-RAILS-OF-THE-"
          "PYRAMIDASPHERE (the Pyramidasphere papers)",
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


def draw_frame(width, height, painter, t, elapsed, duration):
    """One frame of the Twin Rails scene.

    MECHANISM: the draw order is the doctrine of the scene --
    the rails' FAR arcs first, then the lattice sphere pasted
    UNCHANGED at primecollapse's seat (the container stands),
    then the 31-node frame inside the sphere (the exhibit's
    register: the frame within, struck in dim gold over the
    lattice), then the rails' NEAR arcs, their gems (far gems
    behind the sphere, near gems in front), and the key on its
    equatorial road, drawn on whichever side of the sphere its
    depth puts it. At t = 1 the figure stands exactly as at
    t = 0: the grand cycle closes.
    """
    faces = painter.faces
    img = Image.new("RGB", (width, height), COLOUR_FIELD)
    d = ImageDraw.Draw(img)
    margin = 72
    cx, cy, r = sphere_seat(width, height)

    _text(d, (margin, 30), "LEX STELLARRVM PYRAMIDASPERE",
          faces.font("abc", 26), COLOUR_GOLD)
    _text(d, (width - margin, 36), "TWIN RAILS",
          faces.font("sans", 15), COLOUR_FAINT, "ra")
    _text(d, (margin, 64),
          "The guard-rails ring the whole sphere -- the lattice "
          "stands; the gems and the key travel",
          faces.font("sans", 13), COLOUR_FAINT)

    rings = {
        "outer": (ring_samples("outer", width, height),
                  COLOUR_GOLD, COLOUR_GOLD_DIM, 3),
        "inner": (ring_samples("inner", width, height),
                  COLOUR_RAIL_PURPLE, COLOUR_RAIL_PURPLE_DIM, 3),
        "equatorial": (ring_samples("equatorial", width, height),
                       COLOUR_GREEN, _lerp(COLOUR_GREEN,
                                           COLOUR_FIELD, 0.45), 2),
    }
    gems = {"outer": gem_positions(t, width, height, "outer"),
            "inner": gem_positions(t, width, height, "inner")}
    gem_colours = {"outer": COLOUR_GOLD, "inner": COLOUR_RAIL_PURPLE}
    key = project(key_point(t, width, height), cx, cy)

    # Far side: ring arcs and gems behind the sphere.
    for samples, colour, dim, w in rings.values():
        _draw_ring(img, cx, cy, samples, colour, dim, w, front=False)
    d = ImageDraw.Draw(img)
    for which, positions in gems.items():
        for p in positions:
            sx, sy, z = project(p, cx, cy)
            if z < 0:
                _bead(d, sx, sy, 4.2, _lerp(gem_colours[which],
                                            COLOUR_FIELD, 0.35))
    if key[2] < 0:
        _bead(d, key[0], key[1], 5.5, COLOUR_PALE)

    # The sphere: the family's own tile, pasted unchanged.
    ri = int(round(r))
    img.paste(painter._tile, (int(cx) - ri, int(cy) - ri),
              painter._mask)
    d = ImageDraw.Draw(img)

    # The frame inside the sphere: members dim, nodes gold-dim,
    # the crown struck gold, on the exhibit's register.
    _rows, nodes, edges = frame_inside(width, height)
    for a, b in edges:
        d.line([a, b], fill=pyr.COLOUR_FRAME, width=1)
    for i, (x, y) in enumerate(nodes):
        crown = (i == 0)
        rr = 3.4 if crown else 2.4
        _bead(d, x, y, rr, COLOUR_GOLD if crown else COLOUR_DIM)

    # Near side: ring arcs, gems, and the key in front.
    for samples, colour, dim, w in rings.values():
        _draw_ring(img, cx, cy, samples, colour, dim, w, front=True)
    d = ImageDraw.Draw(img)
    for which, positions in gems.items():
        for p in positions:
            sx, sy, z = project(p, cx, cy)
            if z >= 0:
                _bead(d, sx, sy, 5.0, gem_colours[which])
    if key[2] >= 0:
        _bead(d, key[0], key[1], 6.5, COLOUR_PALE)
        d.ellipse([key[0] - 9.5, key[1] - 9.5, key[0] + 9.5,
                   key[1] + 9.5], outline=COLOUR_GOLD, width=2)

    _eq, r_in, r_out = rail_radii(width, height)
    rho = key_radius(t, r_in, r_out)
    seat = ("AT THE OUTER RAIL" if abs(rho - r_out) < 1e-9 else
            "AT THE INNER RAIL" if abs(rho - r_in) < 1e-9 else
            "ON THE ROAD BETWEEN THE RAILS")
    _text(d, (margin, height - 26),
          f"{elapsed:0.1f} s / {duration:0.1f} s",
          faces.font("sans", 14), COLOUR_FAINT)
    _text(d, (width // 2, height - 26),
          f"THE KEY {seat} -- cycle t = {t:0.3f}",
          faces.font("sans", 13), COLOUR_FAINT, "ma")
    _text(d, (width - margin, height - 26), "RESONANTIA VISUALIZER",
          faces.font("sans", 14), COLOUR_FAINT, "ra")
    return img


def encode_video(frames, out_path, fps, width, height):
    """Pipe drawn frames into ffmpeg under mp4profile's law.

    MECHANISM: the video tail is mp4profile's (codec, pixel
    format, preset, CRF, faststart) exactly; there is no audio
    rung -- the scene has no source master -- and the caller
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


def render(out_path, width=1280, height=720, fps=30,
           card_seconds=2.0, cycle_seconds=24.0,
           hold_seconds=2.0, stills_dir=None):
    """The whole road: geometry seated, MP4 and stills struck.

    MECHANISM: the painter is struck once -> draw (card frames,
    cycle frames at t = i / frames -- the cycle's last instant
    IS t = 1, identical to t = 0, so the render's cycle frames
    run t = i / frames for i in [0, frames) and the hold stands
    at t = 0) -> encode under the house MP4 law. The returned
    summary is the run's measured manifest: the sworn counts
    counted from the geometry itself, the faces that held, and
    the proof seam's standing note.
    """
    out_path = Path(out_path)
    started = time.time()
    painter = ScenePainter(width, height)
    _rows, nodes, _edges = frame_inside(width, height)
    card_frames = int(round(card_seconds * fps))
    cycle_frames = int(round(cycle_seconds * fps))
    hold_frames = int(round(hold_seconds * fps))
    n_frames = card_frames + cycle_frames + hold_frames
    duration = n_frames / fps

    def frame_stream():
        card = draw_card(width, height, painter.faces)
        for _ in range(card_frames):
            yield card
        for i in range(cycle_frames):
            t = i / cycle_frames
            elapsed = (card_frames + i) / fps
            yield draw_frame(width, height, painter, t,
                             elapsed, duration)
        for j in range(hold_frames):
            elapsed = (card_frames + cycle_frames + j) / fps
            yield draw_frame(width, height, painter, 0.0,
                             elapsed, duration)

    encode_video(frame_stream(), out_path, fps, width, height)

    stills = {}
    if stills_dir is not None:
        stills_dir = Path(stills_dir)
        stills_dir.mkdir(parents=True, exist_ok=True)
        for name, t in (("still-key-at-outer-rail", 0.0),
                        ("still-key-at-inner-rail", 1.0 / 6.0),
                        ("still-cycle-half", 0.5)):
            img = draw_frame(width, height, painter, t,
                             card_seconds + t * cycle_seconds,
                             duration)
            path = stills_dir / f"{name}.png"
            img.save(path)
            stills[name] = str(path)

    cx, cy, r = sphere_seat(width, height)
    r_eq, r_in, r_out = rail_radii(width, height)
    return {
        "scene": "pyramidasphere-twin-rails",
        "title": " ".join(CARD_TITLE_LINES),
        "law": {
            "fractions": {"outer": f"{FILED_OUTER[0]}/{FILED_OUTER[1]}",
                          "inner": f"{FILED_INNER[0]}/{FILED_INNER[1]}",
                          "key": f"{FILED_KEY[0]}/{FILED_KEY[1]}"},
            "grand_cycle_units": GRAND_CYCLE_UNITS,
            "turns": {"outer": TURNS_OUTER, "inner": TURNS_INNER,
                      "key": TURNS_KEY},
            "gems": {"outer": GEMS_OUTER, "inner": GEMS_INNER},
            "slides_per_cycle": SLIDES_PER_CYCLE,
            "key_circuits_per_slide": KEY_CIRCUITS_PER_SLIDE,
        },
        "geometry": {
            "sphere": {"cx": cx, "cy": cy, "r": r},
            "radii": {"equatorial": r_eq, "inner": r_in,
                      "outer": r_out},
            "tilts_deg": {"outer": [TILT_OUTER_Y_DEG,
                                    TILT_OUTER_X_DEG],
                          "inner": [TILT_INNER_Y_DEG,
                                    TILT_INNER_X_DEG],
                          "view_elev": VIEW_ELEV_DEG},
            "frame_nodes_inside": len(nodes),
        },
        "frames": n_frames,
        "card_frames": card_frames,
        "cycle_frames": cycle_frames,
        "hold_frames": hold_frames,
        "fps": fps,
        "size": [width, height],
        "duration_s": duration,
        "abc_face_used": painter.faces.abc_used,
        "master_face_used": painter.faces.master_used,
        "audio": "none -- a computed scene; no source master "
                 "exists to copy and no rung is claimed",
        "mp4_profile": "resonance/studio/mp4profile.py video tail "
                       "(libx264, yuv420p, CRF 18, +faststart)",
        "stills": stills,
        "proof": "UNSTAMPED -- no ledger kind covers a visualizer "
                 "render; the ledger is untouched. The "
                 "production's seal is the founder's-word seal "
                 "instrument (resonance/docs).",
        "wall_time_s": round(time.time() - started, 2),
    }


def main(argv=None):
    """The CLI door: `python3 -m resonance.studio.twinrails`.

    MECHANISM: parse -> render -> print the run summary as JSON
    on stdout. A failure anywhere on the road raises, and the
    traceback is the report -- nothing is caught and smoothed.
    """
    ap = argparse.ArgumentParser(
        description="The Twin Rails scene: the full "
                    "Pyramidasphere wearing its guard-rails.")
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

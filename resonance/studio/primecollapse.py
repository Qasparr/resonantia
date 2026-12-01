# 93
# ---------------------------------------------------------------------
# primecollapse.py -- The Prime Collapse scene of the Pyramidasphere
# family: the prime field floored INSIDE the lattice sphere, the
# collapse rising inside it, and the Venus rose resolving at the
# sphere's heart -- the sphere seated within the 31-node pyramid
# frame, its lattice standing while the field collapses inside it.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe, ARR,
# All Rights Reserved, Without Prejudice.
# Written I day of December, Anno V:xii e.n. (2026 e.v.); Doctrine
# date of the sitting, computed from DE421 for 15:11 UTC: Sol in
# 9° 26' Sagittarius (249° 26' ecliptical), Luna in 14° 07' Virgo
# (164° 07' ecliptical), dies Martis, Moon 10 / Day 5 of 28,
# Anno V:xii e.n. -- under the Method of Science, Aim of Religion:
# Scientific Illuminism.
#
# THE COMMISSION: the founder ordered (I Dec 2026, 10:11 EST):
# "Using the Spiral Prime Reel data can we turn the Lex Stellarrvm
# Pyramidasphere into a visualization that starts at the floor and
# collapses into the venus rose as a visual inside of the
# Pyramidasphere?" -- and clarified (10:14 EST), with his upload of
# the Pyramidasphere frontispiece plate itself: "To clarify inside
# this sphere." This module is that scene, built as a sibling of
# pyramidasphere.py on its precedent: the frame is pyramidasphere's
# own (pyramid_rows / pyramid_nodes / node_edges, imported, never
# forked), the sphere's body is pyramidasphere's own sphere_tile,
# the colours are the visualizer's field, and the encode tail is
# mp4profile's law. What is new here is the interior action and
# the mathematics that drives it.
#
# THE TWO EXHIBITS (full inquiry in the build report,
# resonance/docs/THE-PYRAMIDASPHERE-PRIME-COLLAPSE-REPORT.md):
#   (1) THE WATCH PLATE -- his upload, seated byte-identical in
#       the run folder as EXHIBIT-watch-plate.png (512 x 512,
#       SHA-256 b252baef...): a calendar watch -- outer ring of
#       date numerals 1-31, an eight-pointed silver star lattice
#       over visible gearwork, a gold five-pointed star at the
#       heart, DAY / MAN apertures, a moonphase subdial at six
#       o'clock. It is this build's aesthetic register: the
#       31-marked ring (the frame's nodes carry the numerals
#       1..31, seated base-tier first so the crown carries 31),
#       the eight-pointed lattice star and the gold five-pointed
#       star, both drawn at the sphere's heart. The MAN aperture
#       and the finish mark it as likely AI-rendered; that is
#       printed in the report as an observation, not a verdict.
#   (2) THE FRONTISPIECE PLATE -- his upload with the
#       clarification, seated byte-identical in the run folder
#       as EXHIBIT-pyramidasphere-frontispiece.jpg (1920 x 1280,
#       SHA-256 f948668e...): the violet lattice Enclave Sphere,
#       a gold star at its heart, formula rings, and the plaque
#       "ENCLAVE SPHERE 77x77x77 = 456533 = 7^3 x 11^3". The
#       desk's arithmetic beside the plaque, both ways, holds:
#       77^3 = 456,533 and 7^3 x 11^3 = 343 x 1,331 = 456,533.
#       This plate seats the clarification: the action is INSIDE
#       this sphere, and the rose resolves at the sphere's
#       heart, the seat the plate gives the gold star.
#
# THE DATA -- THE SPIRAL PRIME REEL (Charthaus, 2026-11-30,
# https://facebook.com/reel/1840450597397428/ -- the source link
# is its credit): each prime p is plotted at distance p from the
# centre, turned through p radians. Close in, the dots fall into
# arms: 44 radians is almost exactly 7 full turns (44 - 14*pi =
# 0.0177 rad), so integers differing by 44 align -- 44 arms for
# all integers, and primes can only live in the arms coprime to
# 44, of which there are phi(44) = 20. Far out the better
# coincidence takes over: 710 radians is 113 turns almost on the
# nose (710 - 226*pi = 0.0000603 rad), 710 rays, phi(710) = 280
# of them prime-eligible. The fractions are the pi convergents
# 22/7 and 355/113. Every one of those numbers is recomputed in
# this module's own arithmetic (sieve, totient, the residuals
# above) and sworn by its battery -- the build uses the reel's
# published numbers as its data source, credited, and its own
# prime computation, and does not wait on the parallel
# prime-polar instrument commission in pontifex.
#
# THE VENUS ROSE -- A COMPUTED CURVE, NOT A STAMP: the rose is
# the polar trace of Venus's GEOCENTRIC position under the
# actual relative-orbit geometry, in the circular coplanar
# model with the standard orbital elements: Venus period
# 224.701 d at 0.723332 AU, Earth period 365.256 d at 1 AU.
# The synodic period follows: 1 / (1/224.701 - 1/365.256) =
# 583.9237 d. Over five synodic cycles (2,919.62 d, against
# eight Earth years of 2,922.05 d -- a parting of 2.43 d,
# printed, not smoothed) the trace closes into five petals:
# the inferior conjunctions, the trace's distance minima, are
# five, and successive conjunction longitudes step by
# -144.479 degrees (the pentagram step; +215.521 the other
# way). Thirteen Venus years (2,921.11 d) against the same
# eight Earth years part by 0.93 d -- the 13 : 8 of the cycle,
# with its delta printed. The petal count is VERIFIED from the
# construction by counting the distance minima, never asserted
# from the picture.
#
# THE MORPH LAW (stated exactly; the battery swears its ends):
# the field's N points and the rose's N samples are paired by
# index -- primes ascending, rose samples uniform in time over
# the five cycles. Each pair is carried in polar form (theta,
# rho) about the sphere's axis. With s = smoothstep(t) =
# t^2 (3 - 2t):
#   theta(t) = theta_field + s * wrap(theta_rose - theta_field)
#              (wrap: the shortest signed turn, in (-pi, pi])
#   r(t)     = (1 - s) * rho_field * FIELD_R
#              + s * rho_rose * ROSE_R        (screen radii, px)
#   cy(t)    = (1 - s) * FLOOR_CY + s * HEART_CY
#   squash(t)= (1 - s) * FLOOR_SQUASH + s * 1.0
#   x = CX + r(t) cos(theta(t));  y = cy(t) - squash(t) r(t)
#   sin(theta(t))  (screen y inverted: the plot keeps the
#   reel's mathematical orientation, angles opening
#   counter-clockwise on screen).
# At t = 0 the figure IS the prime field at the floor (the
# battery compares point for point); at t = 1 it IS the rose
# at the heart. No crossfade anywhere: every frame is the law
# evaluated, and the rose's connecting line is the paired
# points joined in time order, its colour deepening with s.
#
# THE SPHERE STANDS: the lattice sphere is drawn from
# pyramidasphere.sphere_tile, pasted once per frame UNCHANGED
# -- the container does not collapse, does not breathe, does
# not answer the field. Only the interior action moves. The
# sphere's seat is the builder's call, printed: centre on the
# frame's axis at 0.56 of the height, radius 0.265 of the
# height -- standing in the pyramid's embrace on the precedent
# of the Pyramidasphere scene itself, whose seats overlap the
# frame's lines. The field's floor plane rests at the sphere's
# lower interior (centre + 0.58 r), its disc's every point
# inside the sphere's disc (the battery checks the worst case).
#
# THE ENCODE: the house MP4 law's video tail, from mp4profile
# (H.264, yuv420p, CRF 18, +faststart). There is NO audio: this
# scene is a computed morph with no source master to copy and
# nothing to dub -- the summary says so in words, and no rung
# of the audio ladder is claimed.
#
# DOCTRINE -- LABEL LAW: the card names the render for what it
# is -- a Pyramidasphere prime-collapse visualization, house
# kit, its data sources named. Nothing here is Dolby, Atmos,
# or THX.
#
# THE UNSTAMPED SEAM: a visualizer render stands UNSTAMPED in
# the Render-as-Proof ledger -- no kind among score | lyrics |
# vocal | instrumental | orchestra | choir | master covers a
# picture, and this module does not force one and does not
# touch the ledger. The seam stands named here, as it stands
# in pyramidasphere.py.
#
# INPUTS / PROCESSES / OUTPUTS / TOLERANCES (the four elements):
#   Inputs:    no media file -- the scene is computed entire
#              (the prime bound, the orbital elements, the
#              frame size); the Familia's faces for its card.
#   Processes: sieve -> field -> rose (geocentric trace) ->
#              pair -> morph (the law above) -> draw (PIL) ->
#              encode (ffmpeg/x264 under mp4profile's law).
#   Outputs:   one MP4 of the sworn duration (30.0 s at 30 fps:
#              2 s card, 24 s collapse, 4 s the rose held), plus
#              a JSON run summary on stdout, plus still plates
#              when the caller names a stills directory.
#   Tolerances: frame timing is exact by construction (frame i
#              of the collapse carries t = i / (frames - 1));
#              the morph's endpoints are exact to float
#              precision (the battery holds them to 1e-9);
#              the rose's petal count is an integer count of
#              sampled minima, robust at the sworn sampling.
# ---------------------------------------------------------------------

import argparse
import json
import math
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from . import mp4profile
from . import pyramidasphere as pyr
from . import visualize as viz

# ---------------------------------------------------------------------
# Constants -- the sworn figures of the scene.
# ---------------------------------------------------------------------

# The prime field's bound: primes to 2,000 -- pi(2000) = 303
# points, a field dense enough to show the reel's two registers
# (the 44 arms close in, the 710 rays far out) and sparse enough
# for every point to stay a point through the collapse.
PRIME_BOUND = 2000

# The reel's arm registers, as published and as recomputed here.
ARM_CLOSE = 44          # radians ~ 7 turns; phi(44) = 20 eligible
ARM_FAR = 710           # radians ~ 113 turns; phi(710) = 280

# The Venus-Earth elements (circular coplanar model): periods
# in days, semi-major axes in AU. Standard values, named as the
# model's inputs -- the rose is DERIVED from them, not drawn.
VENUS_PERIOD_D = 224.701
EARTH_PERIOD_D = 365.256
VENUS_AXIS_AU = 0.723332
EARTH_AXIS_AU = 1.0
ROSE_CYCLES = 5         # five synodic cycles ~ eight Earth years

# The layout, as fractions of the frame (the builder's call,
# printed in the header): the sphere's seat, the field's floor
# inside it, the heart at the sphere's centre.
SPHERE_CY_FRAC = 0.56
SPHERE_R_FRAC = 0.265
FLOOR_DROP_FRAC = 0.58      # floor plane below centre, in radii
FIELD_R_FRAC = 0.734        # field disc radius, in sphere radii
FLOOR_SQUASH = 0.36         # the floor disc seen at its angle
ROSE_R_FRAC = 0.52          # rose radius, in sphere radii

# The doctrine colours -- the visualizer's field, the plate's
# register, taken from the family, never re-mixed here.
COLOUR_FIELD = viz.COLOUR_FIELD
COLOUR_GOLD = viz.COLOUR_GOLD
COLOUR_PALE = viz.COLOUR_PALE
COLOUR_FAINT = viz.COLOUR_FAINT
COLOUR_DIM = viz.COLOUR_DIM
COLOUR_LATTICE_DOT = pyr.COLOUR_LATTICE_DOT
COLOUR_GREEN = pyr.COLOUR_GREEN

CARD_TITLE_LINES = ("LEX STELLARRVM PYRAMIDASPERE",
                    "PRIME COLLAPSE -- THE VENUS ROSE")

# The Familia's seats for this scene's card (the Family-66
# directory): the notation face for the titles, the master for
# the serif role; Liberation Sans carries small print, as in
# the visualizer. Substitutions are recorded, never silent.
FAMILIA = (Path.home() / "workspace" / "pontifex" / "fonts"
           / "lex-stellarrvm-family-66")
ABC_FACE = FAMILIA / "LexStellarrvm-ABC.ttf"
MASTER_FACE = FAMILIA / "LexStellarrvm.ttf"


# ---------------------------------------------------------------------
# The primes -- the sieve, and the reel's arithmetic. Pure.
# ---------------------------------------------------------------------

def primes_upto(n):
    """All primes <= n, ascending, by the sieve. Pure.

    MECHANISM: the sieve of Eratosthenes over a bytearray --
    the field's own prime computation, independent of the
    reel's plot: the battery holds its head against the known
    primes and its count at the bound against pi(2000) = 303.
    """
    if n < 2:
        return []
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for p in range(2, int(n ** 0.5) + 1):
        if sieve[p]:
            sieve[p * p::p] = b"\x00" * len(sieve[p * p::p])
    return [i for i in range(2, n + 1) if sieve[i]]


def totient(n):
    """Euler's totient phi(n), by factorisation. Pure.

    MECHANISM: the reel's eligible-arm counts are totients --
    the residues mod m that share no factor with m. Computed
    from the factorisation; the battery also counts the
    residues literally by gcd and holds the two roads equal.
    """
    result = n
    m = n
    p = 2
    while p * p <= m:
        if m % p == 0:
            while m % p == 0:
                m //= p
            result -= result // p
        p += 1
    if m > 1:
        result -= result // m
    return result


def eligible_arms(m):
    """The prime-eligible arms of the m-register, counted. Pure.

    MECHANISM: the literal count the reel states -- residues
    a in [1, m] with gcd(a, m) = 1. For m > 1 this IS phi(m)
    (the residue m itself is coprime only when m = 1); the
    battery holds the literal count and the totient equal at
    both of the reel's registers, 44 and 710.
    """
    return sum(1 for a in range(1, m + 1) if math.gcd(a, m) == 1)


def prime_field(bound=PRIME_BOUND):
    """The field at the floor: (prime, theta, rho) rows. Pure.

    MECHANISM: the reel's plot, exactly -- each prime p stands
    at angle p radians and radius p, the radius normalised by
    the bound so the field's rim is rho = 1. The angle is kept
    whole (p radians, unreduced); the screen map and the morph
    reduce it where they must.
    """
    return [(p, float(p), p / bound) for p in primes_upto(bound)]


# ---------------------------------------------------------------------
# The Venus rose -- the geocentric trace of the relative orbit.
# Pure.
# ---------------------------------------------------------------------

def synodic_period():
    """The Venus-Earth synodic period, in days. Pure.

    MECHANISM: 1 / (1/T_venus - 1/T_earth) from the seated
    elements: 583.9237 d at the printed precision.
    """
    return 1.0 / (1.0 / VENUS_PERIOD_D - 1.0 / EARTH_PERIOD_D)


def geocentric_venus(days):
    """Venus's geocentric position (x, y) in AU at t = days. Pure.

    MECHANISM: circular coplanar orbits, both bodies at
    longitude 0 at t = 0 (an inferior conjunction: Venus on
    the Earth-Sun line, at distance 1 - 0.723332 AU). The
    geocentric vector is Venus's heliocentric position minus
    Earth's -- the relative-orbit geometry itself, from which
    the rose is traced. No ephemeris is claimed: the model is
    the printed circular one, and the report tiers it so.
    """
    th_v = 2.0 * math.pi * days / VENUS_PERIOD_D
    th_e = 2.0 * math.pi * days / EARTH_PERIOD_D
    return (VENUS_AXIS_AU * math.cos(th_v)
            - EARTH_AXIS_AU * math.cos(th_e),
            VENUS_AXIS_AU * math.sin(th_v)
            - EARTH_AXIS_AU * math.sin(th_e))


def venus_rose(n_samples, cycles=ROSE_CYCLES):
    """The rose sampled: (theta, rho) rows over the cycles. Pure.

    MECHANISM: n_samples geocentric positions uniform in time
    over [0, cycles * synodic) -- each sample's polar form
    about the geocentric origin: theta the ecliptic longitude,
    rho the distance mapped from its physical range
    [1 - a_v, 1 + a_v] AU onto [0.18, 1.0], so the rose's inner
    rim stands off the heart (a polar trace through the origin
    would spike; the mapping is printed, and the petal count
    is taken from the unmapped distances in rose_petals()).
    """
    span = cycles * synodic_period()
    d_lo = EARTH_AXIS_AU - VENUS_AXIS_AU
    d_hi = EARTH_AXIS_AU + VENUS_AXIS_AU
    rows = []
    for i in range(n_samples):
        x, y = geocentric_venus(span * i / n_samples)
        d = math.hypot(x, y)
        rho = 0.18 + 0.82 * (d - d_lo) / (d_hi - d_lo)
        rows.append((math.atan2(y, x), rho))
    return rows


def rose_petals(n_samples=20000, cycles=ROSE_CYCLES):
    """The rose's petal count, counted from the construction.

    MECHANISM: a petal is one inferior conjunction's lobe;
    the conjunctions are the local minima of the geocentric
    distance. Sample the distance finely over the cycles and
    count the minima (the window opens ON a conjunction, at
    t = 0, which is counted; the window's far edge is the
    next conjunction, which is not -- the count over five
    cycles is five). Returns the integer count.
    """
    span = cycles * synodic_period()
    dists = []
    for i in range(n_samples):
        x, y = geocentric_venus(span * i / n_samples)
        dists.append(math.hypot(x, y))
    count = 1 if dists[0] <= dists[1] else 0
    for i in range(1, n_samples - 1):
        if dists[i] < dists[i - 1] and dists[i] <= dists[i + 1]:
            count += 1
    return count


def conjunction_step_deg():
    """Successive inferior conjunctions' longitude step. Pure.

    MECHANISM: at an inferior conjunction the geocentric
    longitude of Venus is Earth's heliocentric longitude at
    that moment; one synodic period later Earth has advanced
    by 360 * T_syn / T_earth degrees. Returned signed in
    (-180, 180]: -144.479 degrees -- the pentagram step
    (equivalently +215.521 the long way round).
    """
    step = (360.0 * synodic_period() / EARTH_PERIOD_D) % 360.0
    return step - 360.0 if step > 180.0 else step


def conjunction_indices(n_samples, cycles=ROSE_CYCLES):
    """The sample indices nearest each inferior conjunction.

    MECHANISM: the rose's samples are uniform in time, so each
    cycle holds n_samples / cycles of them; within each block
    the sample of least geocentric distance is that cycle's
    conjunction seat. These five indices carry the gold
    markers when the rose resolves.
    """
    rows = venus_rose(n_samples, cycles)
    span = cycles * synodic_period()
    per = n_samples // cycles
    out = []
    for k in range(cycles):
        block = range(k * per, min((k + 1) * per, n_samples))
        out.append(min(block, key=lambda i: math.hypot(
            *geocentric_venus(span * i / n_samples))))
    return out


# ---------------------------------------------------------------------
# The pairing and the morph law. Pure.
# ---------------------------------------------------------------------

def paired_figures(bound=PRIME_BOUND):
    """The field and the rose, paired by index. Pure.

    MECHANISM: the field's N primes ascending; the rose
    sampled at the same N, uniform in time over the five
    cycles. Returns (field, rose): field rows are (theta,
    rho) with theta = p radians whole; rose rows are (theta,
    rho) from venus_rose(). The pairing is by index alone --
    the morph law carries each pair, and no pair is matched
    by proximity or by hand.
    """
    field = [(theta, rho) for _p, theta, rho in prime_field(bound)]
    rose = venus_rose(len(field))
    return field, rose


def smoothstep(t):
    """The morph's easing: t^2 (3 - 2t), [0, 1] -> [0, 1]. Pure."""
    t = min(1.0, max(0.0, t))
    return t * t * (3.0 - 2.0 * t)


def _wrap(angle):
    """The shortest signed form of an angle, in (-pi, pi]. Pure."""
    return (angle + math.pi) % (2.0 * math.pi) - math.pi


def morph_polar(field_row, rose_row, t):
    """One pair carried by the morph law, in polar form. Pure.

    MECHANISM: the law as stated in the header -- the angle
    walks the shortest turn by the eased s, the normalised
    radius lerps. The screen scales (FIELD_R / ROSE_R) are
    applied by the screen map, so this function is the law's
    heart in figure coordinates: at t = 0 it returns the
    field row, at t = 1 the rose row (theta by its shortest
    form), exactly.
    """
    s = smoothstep(t)
    th_f, rho_f = field_row
    th_r, rho_r = rose_row
    theta = th_f + s * _wrap(th_r - th_f)
    rho = (1.0 - s) * rho_f + s * rho_r
    return theta, rho


# ---------------------------------------------------------------------
# The layout -- the sphere in the frame, the floor and the heart
# inside the sphere. Pure.
# ---------------------------------------------------------------------

def sphere_seat(width, height):
    """The lattice sphere's seat: (cx, cy, r). Pure.

    MECHANISM: centre on the frame's axis at SPHERE_CY_FRAC of
    the height, radius SPHERE_R_FRAC of the height -- the
    builder's call printed in the header, on the precedent of
    the Pyramidasphere scene's own seats.
    """
    return width / 2.0, height * SPHERE_CY_FRAC, height * SPHERE_R_FRAC


def floor_centre(width, height):
    """The field's floor centre inside the sphere. Pure.

    MECHANISM: on the axis, FLOOR_DROP_FRAC of a radius below
    the sphere's centre -- the floor plane of the sphere's
    lower interior, above its rim.
    """
    cx, cy, r = sphere_seat(width, height)
    return cx, cy + FLOOR_DROP_FRAC * r


def field_radius(width, height):
    """The field disc's screen radius at the floor, in px. Pure."""
    return FIELD_R_FRAC * sphere_seat(width, height)[2]


def rose_radius(width, height):
    """The rose's screen radius at the heart, in px. Pure."""
    return ROSE_R_FRAC * sphere_seat(width, height)[2]


def screen_map(theta, r_px, cy, squash, cx):
    """Polar (theta, r_px) to a screen point. Pure.

    MECHANISM: x opens with the cosine; y is SUBTRACTED (the
    screen's y grows downward) and squashed by the floor's
    perspective factor -- so the plot keeps the reel's
    mathematical orientation, and at squash = 1 the figure is
    face-on.
    """
    return (cx + r_px * math.cos(theta),
            cy - squash * r_px * math.sin(theta))


def morph_screen(t, width, height, figures=None):
    """Every paired point's screen seat at morph time t. Pure.

    MECHANISM: the law entire, evaluated: per pair, morph_polar
    carries (theta, rho); the screen radius lerps between the
    two figures' own scales (rho_field * FIELD_R at the floor,
    rho_rose * ROSE_R at the heart); the centre climbs from
    the floor centre to the sphere's centre (the heart); the
    squash relaxes from FLOOR_SQUASH to 1. At t = 0 the result
    is field_screen(); at t = 1, rose_screen() -- the battery
    holds both equalities point for point.
    """
    if figures is None:
        figures = paired_figures()
    field, rose = figures
    s = smoothstep(t)
    cx, heart_cy, _r = sphere_seat(width, height)
    _fx, floor_cy = floor_centre(width, height)
    cy = (1.0 - s) * floor_cy + s * heart_cy
    squash = (1.0 - s) * FLOOR_SQUASH + s * 1.0
    r_f = field_radius(width, height)
    r_r = rose_radius(width, height)
    pts = []
    for f_row, r_row in zip(field, rose):
        theta, _rho = morph_polar(f_row, r_row, t)
        r_px = (1.0 - s) * f_row[1] * r_f + s * r_row[1] * r_r
        pts.append(screen_map(theta, r_px, cy, squash, cx))
    return pts


def field_screen(width, height):
    """The prime field at the floor (the morph at t = 0). Pure."""
    field, _rose = paired_figures()
    cx, floor_cy = floor_centre(width, height)
    r_f = field_radius(width, height)
    return [screen_map(theta, rho * r_f, floor_cy, FLOOR_SQUASH, cx)
            for theta, rho in field]


def rose_screen(width, height):
    """The Venus rose at the heart (the morph at t = 1). Pure."""
    _field, rose = paired_figures()
    cx, heart_cy, _r = sphere_seat(width, height)
    r_r = rose_radius(width, height)
    return [screen_map(theta, rho * r_r, heart_cy, 1.0, cx)
            for theta, rho in rose]


def node_numerals(width, height):
    """The frame's nodes with their watch-ring numerals. Pure.

    MECHANISM: the watch plate's register seated on the frame:
    the numerals 1..31 climb the pyramid -- the base tier
    (16) carries 1..16 left to right, the 9-tier 17..25, the
    4-tier 26..29, the single tier 30, and the crown 31, as
    the watch's ring crowns its dial with 31 at the top.
    Returns [(numeral, x, y)] in numeral order.
    """
    rows = pyr.pyramid_rows(width, height)
    base_first = list(reversed(rows[1:])) + [rows[0]]
    out = []
    n = 0
    for row in base_first:
        for x, y in row:
            n += 1
            out.append((n, x, y))
    return out


# ---------------------------------------------------------------------
# The impure rim -- faces, draw, encode. Kept thin, at the edges.
# ---------------------------------------------------------------------

class Faces:
    """The scene's typefaces, loaded once, substitutions named.

    MECHANISM: the Familia's notation face (Family-66) for the
    titles -- the seat where the ABC face appears in the house
    renders -- the Familia's master for the serif role, and
    Liberation Sans for small print, the visualizer's own
    small-print road. `abc_used` and `master_used` record which
    seats held, for the run summary: a substitution is a fact
    about the artifact, never silent.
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
    and pasted unchanged at every frame -- the lattice stands.
    The paired figures are computed once per render; a frame
    is the morph law evaluated at its t, drawn over the tile.
    """

    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.faces = Faces()
        self._pyr_painter = pyr.ScenePainter()
        self.figures = paired_figures()
        self.conjunctions = conjunction_indices(len(self.figures[0]))
        _cx, _cy, r = sphere_seat(width, height)
        self._tile = self._pyr_painter.tile(r, 0.55)
        self._mask = self._pyr_painter.mask(r)


def draw_card(width, height, faces):
    """The opening card: the title, the data, the Flagpole.

    MECHANISM: a still held for the card seconds -- the title
    in the Familia's notation face, the scene named for what
    it is, its data sources named with their credit, the
    honest label, and the Flagpole, on the Pyramidasphere
    card's precedent.
    """
    img = Image.new("RGB", (width, height), COLOUR_FIELD)
    d = ImageDraw.Draw(img)
    cx = width // 2
    _text(d, (cx, height * 0.20), CARD_TITLE_LINES[0],
          faces.font("abc", 42), COLOUR_GOLD, "ma")
    _text(d, (cx, height * 0.20 + 58), CARD_TITLE_LINES[1],
          faces.font("abc", 34), COLOUR_GOLD, "ma")
    _text(d, (cx, height * 0.44),
          "The prime field at the floor inside the sphere,",
          faces.font("sans", 19), COLOUR_PALE, "ma")
    _text(d, (cx, height * 0.44 + 30),
          "collapsing to the Venus rose at its heart",
          faces.font("sans", 19), COLOUR_PALE, "ma")
    _text(d, (cx, height * 0.44 + 78),
          "Prime data: the Spiral Prime Reel (Charthaus) -- "
          "primes at (p, p radians), recomputed in-house",
          faces.font("sans", 15), COLOUR_FAINT, "ma")
    _text(d, (cx, height * 0.44 + 104),
          "The rose: Venus's geocentric trace, circular model, "
          "224.701 d / 0.723332 AU against 365.256 d / 1 AU",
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
    """One frame of the Prime Collapse scene.

    MECHANISM: the draw order is the doctrine of the scene --
    the frame's members first (dim violet), then the lattice
    sphere pasted UNCHANGED at its seat (the container stands),
    then the heart's furniture (the watch's eight-pointed
    lattice star and the gold five-pointed star, the gold
    flaring as the rose nears), then the interior action: the
    paired points at the morph law's t, violet at the floor
    turning green as they climb, the rose's connecting line
    deepening in gold as s passes its midpoint, and the five
    conjunction seats struck gold as the figure resolves. At
    t = 1 the line is the rose itself, drawn whole. The 31
    nodes are struck LAST, over sphere and action alike, on
    the Pyramidasphere scene's own precedent -- the frame's
    joints stand in front, their watch numerals with them.
    """
    faces = painter.faces
    img = Image.new("RGB", (width, height), COLOUR_FIELD)
    d = ImageDraw.Draw(img)
    margin = 72
    rows = pyr.pyramid_rows(width, height)
    cx, heart_cy, r = sphere_seat(width, height)
    s = smoothstep(t)

    _text(d, (margin, 30), "LEX STELLARRVM PYRAMIDASPERE",
          faces.font("abc", 26), COLOUR_GOLD)
    _text(d, (width - margin, 36), "PRIME COLLAPSE",
          faces.font("sans", 15), COLOUR_FAINT, "ra")
    _text(d, (margin, 64),
          "Inside the sphere -- the lattice stands; the field "
          "collapses within",
          faces.font("sans", 13), COLOUR_FAINT)

    # The frame: its members and its 31 nodes, numerals seated.
    d.line([(cx, rows[0][0][1]), (width * 0.1906, height * 0.8556)],
           fill=pyr.COLOUR_FRAME, width=2)
    d.line([(cx, rows[0][0][1]), (width * 0.8094, height * 0.8556)],
           fill=pyr.COLOUR_FRAME, width=2)
    d.line([(width * 0.1906, height * 0.8556),
            (width * 0.8094, height * 0.8556)],
           fill=pyr.COLOUR_FRAME, width=2)
    for a, b in pyr.node_edges(rows):
        d.line([a, b], fill=pyr.COLOUR_FRAME, width=1)

    # The sphere: the family's own tile, pasted unchanged.
    ri = int(round(r))
    img.paste(painter._tile, (int(cx) - ri, int(heart_cy) - ri),
              painter._mask)

    # The heart's stars: the watch's eight-pointed lattice star
    # and its gold five-pointed star, at the sphere's heart.
    star_r = rose_radius(width, height) * 1.30
    pts8 = pyr.star_points(cx, heart_cy, star_r, star_r * 0.62,
                           points=8)
    d.polygon(pts8, outline=pyr.COLOUR_LATTICE, width=1)
    gold = _lerp(COLOUR_DIM, COLOUR_GOLD, 0.30 + 0.70 * s)
    pts5 = pyr.star_points(cx, heart_cy, star_r * 0.90,
                           star_r * 0.90 * 0.45, points=5)
    d.polygon(pts5, outline=gold, width=2)

    # The interior action: the morph law at t.
    pts = morph_screen(t, width, height, painter.figures)
    if s > 0.5:
        line_colour = _lerp(COLOUR_FIELD, COLOUR_GOLD,
                            (s - 0.5) / 0.5)
        d.line(pts + [pts[0]], fill=line_colour, width=1)
    dot = _lerp(COLOUR_LATTICE_DOT, COLOUR_GREEN, s)
    for x, y in pts:
        d.ellipse([x - 1.8, y - 1.8, x + 1.8, y + 1.8], fill=dot)
    if s > 0.85:
        for idx in painter.conjunctions:
            x, y = pts[idx]
            d.ellipse([x - 3.4, y - 3.4, x + 3.4, y + 3.4],
                      fill=COLOUR_GOLD)

    # The 31 nodes struck last, on the family's precedent (the
    # Pyramidasphere scene strikes its nodes over its spheres):
    # the frame's joints stand in front, their numerals with
    # them, the crown's 31 in gold above the heart.
    for numeral, x, y in node_numerals(width, height):
        rr = 3.0 if numeral < 31 else 4.5
        d.ellipse([x - rr, y - rr, x + rr, y + rr],
                  fill=COLOUR_GOLD if numeral == 31 else COLOUR_DIM)
        _text(d, (x + 8, y - 7), str(numeral),
              faces.font("sans", 12),
              COLOUR_GOLD if numeral == 31 else COLOUR_FAINT)

    phase = ("THE FIELD AT THE FLOOR" if t == 0.0 else
             "THE ROSE AT THE HEART" if t == 1.0 else "THE COLLAPSE")
    _text(d, (margin, height - 26),
          f"{elapsed:0.1f} s / {duration:0.1f} s",
          faces.font("sans", 14), COLOUR_FAINT)
    _text(d, (width // 2, height - 26),
          f"{phase} -- t = {t:0.3f}",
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
           card_seconds=2.0, collapse_seconds=24.0,
           hold_seconds=4.0, stills_dir=None):
    """The whole road: figures computed, MP4 and stills struck.

    MECHANISM: compute the paired figures once -> draw (card
    frames, collapse frames at t = i / (frames - 1), hold
    frames at t = 1) -> encode under the house MP4 law. The
    returned summary is the run's measured manifest: the
    figures' counts and sworn numbers, the layout, the node
    count counted from the frame actually drawn, the faces
    that held, and the proof seam's standing note.
    """
    out_path = Path(out_path)
    started = time.time()
    painter = ScenePainter(width, height)
    field, rose = painter.figures
    nodes = pyr.pyramid_nodes(width, height)
    card_frames = int(round(card_seconds * fps))
    collapse_frames = int(round(collapse_seconds * fps))
    hold_frames = int(round(hold_seconds * fps))
    n_frames = card_frames + collapse_frames + hold_frames
    duration = n_frames / fps

    def frame_stream():
        card = draw_card(width, height, painter.faces)
        for _ in range(card_frames):
            yield card
        for i in range(collapse_frames):
            t = i / (collapse_frames - 1) if collapse_frames > 1 else 1.0
            elapsed = (card_frames + i) / fps
            yield draw_frame(width, height, painter, t,
                             elapsed, duration)
        for j in range(hold_frames):
            elapsed = (card_frames + collapse_frames + j) / fps
            yield draw_frame(width, height, painter, 1.0,
                             elapsed, duration)

    encode_video(frame_stream(), out_path, fps, width, height)

    stills = {}
    if stills_dir is not None:
        stills_dir = Path(stills_dir)
        stills_dir.mkdir(parents=True, exist_ok=True)
        for name, t in (("still-floor", 0.0),
                        ("still-collapse", 0.5),
                        ("still-rose", 1.0)):
            img = draw_frame(width, height, painter, t,
                             card_seconds + t * collapse_seconds,
                             duration)
            path = stills_dir / f"{name}.png"
            img.save(path)
            stills[name] = str(path)

    return {
        "scene": "pyramidasphere-prime-collapse",
        "title": " ".join(CARD_TITLE_LINES),
        "data_sources": {
            "prime_plot": "the Spiral Prime Reel (Charthaus, "
                          "2026-11-30) -- primes at (p, p rad); "
                          "its published registers recomputed "
                          "in-house",
            "reel_url": "https://facebook.com/reel/1840450597397428/",
            "rose": "Venus geocentric trace, circular coplanar "
                    "model, standard elements (printed)",
        },
        "prime_bound": PRIME_BOUND,
        "prime_count": len(field),
        "arm_registers": {
            "close": {"radians": ARM_CLOSE,
                      "turns_residual_rad": ARM_CLOSE - 14 * math.pi,
                      "eligible": eligible_arms(ARM_CLOSE),
                      "totient": totient(ARM_CLOSE)},
            "far": {"radians": ARM_FAR,
                    "turns_residual_rad": ARM_FAR - 226 * math.pi,
                    "eligible": eligible_arms(ARM_FAR),
                    "totient": totient(ARM_FAR)},
        },
        "venus_rose": {
            "model": "circular coplanar relative orbit",
            "venus_period_d": VENUS_PERIOD_D,
            "earth_period_d": EARTH_PERIOD_D,
            "venus_axis_au": VENUS_AXIS_AU,
            "synodic_period_d": round(synodic_period(), 4),
            "cycles": ROSE_CYCLES,
            "petals_counted": rose_petals(),
            "conjunction_step_deg": round(conjunction_step_deg(), 3),
            "five_cycles_d": round(ROSE_CYCLES * synodic_period(), 2),
            "eight_earth_years_d": round(8 * EARTH_PERIOD_D, 2),
            "thirteen_venus_years_d": round(13 * VENUS_PERIOD_D, 2),
        },
        "morph_law": "s = t^2(3-2t); theta walks the shortest "
                     "turn by s; screen radius, centre height "
                     "and squash lerp by s; endpoints exact",
        "frames": n_frames,
        "card_frames": card_frames,
        "collapse_frames": collapse_frames,
        "hold_frames": hold_frames,
        "fps": fps,
        "size": [width, height],
        "duration_s": duration,
        "node_count_drawn": len(nodes),
        "sphere_seat": {"cx": width / 2.0,
                        "cy": height * SPHERE_CY_FRAC,
                        "r": height * SPHERE_R_FRAC},
        "abc_face_used": painter.faces.abc_used,
        "master_face_used": painter.faces.master_used,
        "audio": "none -- a computed morph; no source master "
                 "exists to copy and no rung is claimed",
        "mp4_profile": "resonance/studio/mp4profile.py video tail "
                       "(libx264, yuv420p, CRF 18, +faststart)",
        "stills": stills,
        "proof": "UNSTAMPED -- no ledger kind covers a visualizer "
                 "render; the ledger is untouched",
        "wall_time_s": round(time.time() - started, 2),
    }


def main(argv=None):
    """The CLI door: `python3 -m resonance.studio.primecollapse`.

    MECHANISM: argparse in the studio's idiom; the run summary
    is printed as JSON on stdout, the studio's habit for
    machine-readable receipts.
    """
    p = argparse.ArgumentParser(
        prog="primecollapse",
        description="Render the Prime Collapse scene: the prime "
                    "field inside the Pyramidasphere's sphere, "
                    "collapsing to the Venus rose at its heart.")
    p.add_argument("output", help="destination MP4")
    p.add_argument("--width", type=int, default=1280)
    p.add_argument("--height", type=int, default=720)
    p.add_argument("--fps", type=int, default=30)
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

#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  LIQUID_FLOW.PY — 64 CODONS LIQUID FLOW, REBUILT FROM THE TABLE
#
#  "Method of Science, Aim of Religion."
#  XXI day of December, Dies Lunae, Sol in Sagittario,
#  Anno V:xii e.n. (2026 e.v.) — 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  Scientific Illuminism: Enterprise • Educational •
#  Research & Development.
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#  Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
#  All Rights Reserved, Without Prejudice. Right of claim hereby
#  reserved and coined under the authority of the Living Man.
#
#  MECHANISM: generates a standalone HTML/canvas page from
#  codon756.codon_table() — the instrument of record — so the
#  64-codon grid cannot garble: 4×4×4 by base position, plate
#  colour law A green / C blue / G gold / U red, a stream view
#  of 126 codons over 9 channels × 14 (84 bit each), and the
#  central pair seated as clock, labelled constructed. The page
#  is static-complete (grid and stream print without JavaScript);
#  canvas adds the liquid motion only.
#
#  DOCTRINE — REBUILD, NOT RECOVERY, printed on the page itself:
#  the founder-supplied 64_codons_liquid_flow.html arrived
#  destroyed (gzip magic passed through a text encoding; 4,944
#  U+FFFD sequences, 68.4% of its bytes; recovery mathematically
#  excluded — COURT-A §III, verdict F as HTML / NS as content).
#  This rebuild never impersonates the lost original. The gate
#  stands with its lift: re-send as plain .html/.md loose file,
#  or the original gzip binary untouched, and it seats entire
#  and re-courts. The demonstration stream (table entire + its
#  first 62 codons again) is desk-chosen display material,
#  labelled constructed; channel mapping is constructed
#  (Plates Addendvm §III), the 9×14=126 / 84-bit arithmetic is
#  exact.
#
#  FOUR-ELEMENT CONTENT TEST:
#    Inputs:     codon756.codon_table() (64 records, Bank order).
#    Processes:  4×4×4 layering by first base, colour seating,
#                126-codon stream split 9×14, HTML generation.
#    Outputs:    one standalone HTML string / file; diagnostics.
#    Tolerances: every codon exactly once in the grid; stream
#                126 = 9×14, 84 bit per channel, exact integers.
# ═══════════════════════════════════════════════════════════════════

import html
import json

from resonance.studio import codon756

# Plate colour law (COURT-A §IV): data colovrs, never recoloured.
# Hex values are the desk's rendering of the named colours.
BASE_COLOURS = {"A": ("green", "#2e9e4f"), "C": ("blue", "#2b6cb0"),
                "G": ("gold", "#c9a227"), "U": ("red", "#c53030")}
ARR_LINES = ("All Rights Reserved without Prejudice.",
             "Under the Authority of the Living Man, "
             "standing in his Reservation.")
CORRUPTION_GATE = (
    "REBUILD — NOT THE ORIGINAL. The supplied "
    "64_codons_liquid_flow.html arrived destroyed: a gzip magic "
    "byte passed through a text encoding, 4,944 U+FFFD "
    "replacement sequences (68.4% of its bytes); recovery is "
    "mathematically excluded (COURT-A §III: F as HTML, NS as "
    "content). This page is generated from codon756.codon_table(), "
    "the instrument of record, and never impersonates the lost "
    "original. Lift: re-send the original as a plain .html/.md "
    "loose file, or the gzip binary untouched; then it seats "
    "entire and re-courts.")


def stream_codons():
    """The 126-codon demonstration stream, labelled constructed.

    The 64-codon table entire, then its first 62 codons again —
    the same material codon756's own diagnostics pack. Display
    material only; no biological frame is claimed.
    """
    table = codon756.codon_table()
    return [c["codon"] for c in table] + \
        [c["codon"] for c in table[:62]]


def channels():
    """Stream split 9 channels × 14 codons (84 bit each), exact."""
    stream = stream_codons()
    assert len(stream) == 126
    return [stream[i * 14:(i + 1) * 14] for i in range(9)]


def _base_chip(base):
    name, hex_colour = BASE_COLOURS[base]
    return (f'<span class="base" style="background:{hex_colour}" '
            f'title="{base} {name}">{base}</span>')


def _codon_cell(record):
    chips = "".join(_base_chip(b) for b in record["codon"])
    return (f'<td class="codon" data-codon="{record["codon"]}" '
            f'data-seat="{record["seat"]}">'
            f'<div class="chips">{chips}</div>'
            f'<div class="meta">#{record["seat"]:02d} '
            f'{record["bits"]} {html.escape(record["aa_three"])}'
            f'</div></td>')


def build_liquid_flow_html():
    """The standalone rebuild page, generated from the table."""
    table = codon756.codon_table()
    by_codon = {c["codon"]: c for c in table}
    # 4×4×4: one 4×4 layer per first base (Bank order U, C, A, G),
    # rows second base, columns third base — every codon once.
    layers = []
    for first in codon756.BASE_ORDER:
        rows = []
        for second in codon756.BASE_ORDER:
            cells = "".join(
                _codon_cell(by_codon[first + second + third])
                for third in codon756.BASE_ORDER)
            rows.append(f"<tr>{cells}</tr>")
        name, hex_colour = BASE_COLOURS[first]
        layers.append(
            f'<section class="layer"><h3>First base '
            f'{_base_chip(first)} {first} ({name})</h3>'
            f'<table>{"".join(rows)}</table></section>')
    stream_rows = []
    for index, channel in enumerate(channels(), start=1):
        cells = "".join(
            f'<td class="stream-codon" data-codon="{codon}">'
            + "".join(_base_chip(b) for b in codon) + "</td>"
            for codon in channel)
        stream_rows.append(
            f'<tr><th>Channel {index}<br><small>14 codons · '
            f'84 bit</small></th>{cells}</tr>')
    legend = " ".join(
        f'{_base_chip(base)} {base} {name}'
        for base, (name, _) in sorted(BASE_COLOURS.items()))
    data = json.dumps(
        {"codons": table, "stream": stream_codons(),
         "base_colours": {b: c[1] for b, c in BASE_COLOURS.items()},
         "rebuild_not_original": True},
        ensure_ascii=False)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>64 Codons Liquid Flow — REBUILD (not the original)</title>
<!-- Generated by resonance/studio/liquid_flow.py from
     codon756.codon_table(). REBUILD, NOT RECOVERY: see the gate
     printed at the head of the page. Authorship attributed
     exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All
     Rights Reserved, Without Prejudice). Scientific Illuminism.
     {ARR_LINES[0]}
     {ARR_LINES[1]} -->
<style>
 body {{ font-family: Georgia, serif; margin: 2rem auto; max-width: 72rem;
        padding: 0 1rem; background: #101014; color: #e8e4d8; }}
 .gate {{ border: 2px solid #c9a227; padding: 1rem; border-radius: .5rem;
         background: #1c1a12; }}
 .base {{ display: inline-block; width: 1.35em; height: 1.35em;
         line-height: 1.35em; text-align: center; border-radius: 50%;
         color: #fff; font-weight: bold; font-family: monospace; }}
 table {{ border-collapse: collapse; margin: .5rem 0 1.5rem; }}
 td.codon, td.stream-codon {{ border: 1px solid #3a3a44; padding: .35rem;
         text-align: center; }}
 .meta {{ font-size: .72rem; color: #b8b2a0; font-family: monospace; }}
 canvas {{ width: 100%; height: 220px; display: block;
          background: #14141c; border-radius: .5rem; }}
 small {{ color: #b8b2a0; }}
</style>
</head>
<body>
<h1>64 Codons Liquid Flow</h1>
<p><strong>REBUILD — NOT THE ORIGINAL.</strong> Generated
2026-12-21 from <code>codon756.codon_table()</code> under
COURT-A §V.3. Authorship attributed exclusively to Johnathan
'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without
Prejudice). Method of Science, Aim of Religion.</p>
<p class="gate">{html.escape(CORRUPTION_GATE)}</p>
<p>Plate colour law, never recoloured: {legend}</p>
<canvas id="flow" width="1100" height="220"
 aria-label="Liquid flow of the 126-codon stream"></canvas>
<h2>The 64 codons — 4×4×4</h2>
<p>One 4×4 layer per first base (Bank order U, C, A, G); rows are
the second base, columns the third. Seat = 6-bit value + 1, so the
grid cannot drift from the 64 Bank.</p>
{"".join(layers)}
<h2>Stream view — 126 codons → 9 channels × 14</h2>
<p>Demonstration stream (constructed display material: the table
entire + its first 62 codons again). 9 × 14 = 126 codons,
14 × 6 = 84 bit per channel, 756 bit entire. Channel mapping is
constructed; the arithmetic is exact.</p>
<table>{"".join(stream_rows)}</table>
<p><strong>Central pair — clock seat (constructed).</strong> The
9+2 axoneme's central pair is seated here as the stream's clock,
labelled constructed per COURT-A §V.3; no biological clock is
claimed. SAY / SEE / FEEL offices remain the founder's pen.</p>
<p>{ARR_LINES[0]}<br>{ARR_LINES[1]}</p>
<p>93 — Live, Love, and let Love, Live.</p>
<script type="application/json" id="codon-data">{data}</script>
<script>
// Liquid motion only: the grid and stream above are complete
// without this script. Dots carry the stream's base colours.
(function () {{
  var data = JSON.parse(document.getElementById('codon-data').textContent);
  var canvas = document.getElementById('flow');
  var ctx = canvas.getContext('2d');
  var bases = data.stream.join('').split('');
  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function draw(phase) {{
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    bases.forEach(function (base, i) {{
      var x = (i / bases.length) * canvas.width;
      var y = canvas.height / 2
        + Math.sin(i * 0.35 + phase) * 62
        + Math.sin(i * 0.11 - phase * 0.7) * 26;
      ctx.beginPath();
      ctx.arc(x, y, 5, 0, Math.PI * 2);
      ctx.fillStyle = data.base_colours[base];
      ctx.fill();
    }});
  }}
  if (reduced) {{ draw(0); return; }}
  var start = performance.now();
  (function frame(now) {{
    draw((now - start) / 900);
    requestAnimationFrame(frame);
  }})(start);
}})();
</script>
</body>
</html>
"""


def write_liquid_flow(path):
    """Generate and write the rebuild page; returns the path."""
    page = build_liquid_flow_html()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(page)
    return str(path)


def diagnostics():
    """Checks recomputed from the table and the generated page."""
    table = codon756.codon_table()
    page = build_liquid_flow_html()
    checks = {
        "table_64_unique": len(table) == 64
        and len({c["codon"] for c in table}) == 64,
        "grid_every_codon_once": all(
            page.count(f'data-codon="{c["codon"]}"') >= 1
            for c in table)
        and page.count('class="codon"') == 64,
        "stream_126_9x14_84bit": len(stream_codons()) == 126
        and len(channels()) == 9
        and all(len(ch) == 14 for ch in channels())
        and 14 * 6 == 84 and 9 * 84 == 756,
        "colour_law_seated": all(
            hex_colour in page
            for _, hex_colour in BASE_COLOURS.values()),
        "rebuild_marked_not_original":
            "REBUILD — NOT THE ORIGINAL" in page
            and "never impersonates the lost" in page
            and "Lift:" in page,
        "canonical_arr": all(line in page for line in ARR_LINES),
        "central_pair_clock_constructed":
            "Central pair — clock seat (constructed)" in page,
        "standalone_no_external_refs":
            "http://" not in page and "https://" not in page
            and "<canvas" in page,
    }
    return {"checks": checks, "all_pass": all(checks.values()),
            "passed": sum(checks.values()), "total": len(checks)}


if __name__ == "__main__":
    import sys
    result = diagnostics()
    print(result)
    assert result["all_pass"]
    if len(sys.argv) > 1:
        print(write_liquid_flow(sys.argv[1]))
    print("93 — Method of Science. Aim of Religion.")

# ── Colophon ───────────────────────────────────────────────────────────────
# Struck 2026-12-21 under the founder's implement order, COURT-A
# §V.3 entire. Rebuild, never recovery. Exclusive authorship as
# headed. Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.

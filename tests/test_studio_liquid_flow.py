#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  TEST_STUDIO_LIQUID_FLOW.PY — Vestigator for the rebuild page.
#  "Method of Science, Aim of Religion." XXI day of December,
#  Dies Lunae, Sol in Sagittario, Anno V:xii e.n. (2026 e.v.) — 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#  MECHANISM: the page is generated from codon756.codon_table();
#  tests assert the grid carries every codon exactly once, the
#  stream splits 126 = 9×14 at 84 bit per channel, the colour
#  law seats, and the REBUILD-NOT-ORIGINAL gate with its lift
#  prints on the page. A page that impersonated the destroyed
#  original would fail here first.
# ═══════════════════════════════════════════════════════════════════

import json
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from resonance.studio import codon756, liquid_flow as lf  # noqa: E402


def t_grid_every_codon_exactly_once():
    page = lf.build_liquid_flow_html()
    assert page.count('class="codon"') == 64
    for record in codon756.codon_table():
        assert page.count(
            f'class="codon" data-codon="{record["codon"]}"') == 1
        assert f'#{record["seat"]:02d} {record["bits"]}' in page
    print("  ok: t_grid_every_codon_exactly_once")


def t_stream_126_over_9_channels_84bit():
    stream = lf.stream_codons()
    channels = lf.channels()
    assert len(stream) == 126 and len(channels) == 9
    assert all(len(ch) == 14 for ch in channels)
    assert [c for ch in channels for c in ch] == stream
    assert 14 * codon756.BITS_PER_CODON == 84
    assert 9 * 84 == codon756.FRAME_BITS == 756
    page = lf.build_liquid_flow_html()
    assert page.count('class="stream-codon"') == 126
    assert page.count("14 codons · 84 bit") == 9
    print("  ok: t_stream_126_over_9_channels_84bit")


def t_colour_law_seated():
    assert lf.BASE_COLOURS["A"][0] == "green"
    assert lf.BASE_COLOURS["C"][0] == "blue"
    assert lf.BASE_COLOURS["G"][0] == "gold"
    assert lf.BASE_COLOURS["U"][0] == "red"
    page = lf.build_liquid_flow_html()
    for base, (name, hex_colour) in lf.BASE_COLOURS.items():
        assert hex_colour in page and f"{base} {name}" in page
    print("  ok: t_colour_law_seated")


def t_rebuild_gate_and_lift_printed():
    page = lf.build_liquid_flow_html()
    assert "REBUILD — NOT THE ORIGINAL" in page
    assert "never impersonates the lost" in page
    assert "4,944" in page and "68.4%" in page
    assert "Lift:" in page and "gzip binary untouched" in page
    assert "Central pair — clock seat (constructed)" in page
    for line in lf.ARR_LINES:
        assert line in page
    print("  ok: t_rebuild_gate_and_lift_printed")


def t_standalone_and_data_embedded():
    page = lf.build_liquid_flow_html()
    assert "http://" not in page and "https://" not in page
    assert "<canvas" in page
    match = re.search(
        r'<script type="application/json" id="codon-data">'
        r"(.*?)</script>", page, re.S)
    assert match
    data = json.loads(match.group(1))
    assert data["rebuild_not_original"] is True
    assert len(data["codons"]) == 64 and len(data["stream"]) == 126
    assert [c["codon"] for c in data["codons"]] == \
        [c["codon"] for c in codon756.codon_table()]
    print("  ok: t_standalone_and_data_embedded")


def t_write_and_diagnostics():
    with tempfile.TemporaryDirectory() as tmp:
        path = str(Path(tmp) / "liquid-flow-REBUILD.html")
        assert lf.write_liquid_flow(path) == path
        written = Path(path).read_text(encoding="utf-8")
        assert written == lf.build_liquid_flow_html()
    d = lf.diagnostics()
    assert d["all_pass"] is True and d["passed"] == d["total"] == 8
    print("  ok: t_write_and_diagnostics")


if __name__ == "__main__":
    count = 0
    for name, fn in sorted(dict(globals()).items()):
        if name.startswith("t_") and callable(fn):
            fn()
            count += 1
    print(f"liquid_flow: {count}/{count} tests green — 93")

# ── Colophon ───────────────────────────────────────────────────────────────
# Struck 2026-12-21, COURT-A §V.3. Rebuild, never recovery.
# Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.

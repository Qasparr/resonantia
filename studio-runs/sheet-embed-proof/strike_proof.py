# 93
# ---------------------------------------------------------------------
# strike_proof.py -- The QVBR sheet embed's proof strike.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe,
# ARR, All Rights Reserved, Without Prejudice. Written I day of
# December, Anno V:xii e.n. (2026 e.v.) -- Method of Science,
# Aim of Religion: Scientific Illuminism.
#
# MECHANISM: render the plate (the DETROIT MUGETSU hook's filed
# ABC composition sheet, set entire in LexStellarrvm-ABC per the
# Sheets Rule of 2026-12-01 18:49 EST -- font audit first: every
# codepoint the ABC spends is held by the face), then embed the
# sheet (ABC + plate) into COPIES of two real house carriers:
# the Step 0 sworn pass's preview MP3, and the player-visualizer
# demo MP4 (whose audio stream is the Step 0 master's own). The
# sworn originals are never written; their hashes are weighed
# before and after and printed in the summary.
# DOCTRINE: the Kagami final strike did not land (bed blocker,
# FINAL-STRIKE-RECORD-2026-12-01), so no new Kagami master exists
# to carry a sheet; the proof rides the Step 0 fallback the
# commission named. The hook's finished engraved sheet does not
# exist -- the ABC embedded is the hook's filed composition
# sheet, carried byte-identical with its own draft labelling
# intact; the ASR lyric-timing draft was NOT used (it declares
# itself not a sheet).
# ---------------------------------------------------------------------

import hashlib
import json
import shutil
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from resonance.studio import mp3tags, sheetembed

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
ABC_PATH = (ROOT / "studio-runs" / "gemini-mugetsu-japanese"
            / "DETROIT-MUGETSU.abc")
PREVIEW = ROOT / "studio-runs" / "step0-sworn-pass" / "preview.mp3"
DEMO = (ROOT / "studio-runs" / "player-visualizer-demo"
        / "player-visualizer-demo.mp4")
FACE = (Path.home() / "workspace" / "pontifex" / "fonts"
        / "lex-stellarrvm-family-66" / "LexStellarrvm-ABC.ttf")

PURPLE = (43, 16, 84)
GOLD = (150, 112, 20)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def render_plate(abc_text, out_path):
    """The plate: the ABC source set in the ABC face, house dress."""
    lines = abc_text.splitlines()
    font = ImageFont.truetype(str(FACE), 25)
    title_font = ImageFont.truetype(str(FACE), 34)
    probe = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    width = max(probe.textlength(line, font=font) for line in lines)
    width = max(width, probe.textlength(
        "DETROIT MUGETSU — THE SHEET, EMBEDDED", font=title_font))
    W = int(width) + 96
    H = 150 + len(lines) * 34 + 60
    img = Image.new("RGB", (W, H), (252, 250, 244))
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, W - 1, H - 1], outline=PURPLE, width=6)
    draw.rectangle([14, 14, W - 15, H - 15], outline=GOLD, width=2)
    draw.text((48, 44), "DETROIT MUGETSU — THE SHEET, EMBEDDED",
              font=title_font, fill=PURPLE)
    draw.text((48, 92),
              "ABC source set in LexStellarrvm-ABC — the QVBR "
              "sheet embed proof plate",
              font=font, fill=GOLD)
    y = 150
    for line in lines:
        draw.text((48, y), line, font=font, fill=(26, 22, 30))
        y += 34
    img.save(out_path)
    return out_path


def main():
    abc_bytes = ABC_PATH.read_bytes()
    plate_path = render_plate(abc_bytes.decode("utf-8"),
                              HERE / "sheet-plate.png")
    plate_bytes = plate_path.read_bytes()

    summary = {
        "abc_source": str(ABC_PATH.relative_to(ROOT)),
        "abc_sha256": sha(abc_bytes),
        "abc_bytes": len(abc_bytes),
        "plate": "sheet-plate.png",
        "plate_sha256": sha(plate_bytes),
        "plate_bytes": len(plate_bytes),
        "carriers": {},
    }

    # MP3 carrier: a copy of the Step 0 preview carries the sheet.
    preview_before = sha(PREVIEW.read_bytes())
    work = HERE / "step0-preview-copy.mp3"
    shutil.copyfile(PREVIEW, work)
    out = sheetembed.embed_sheet(work, abc_bytes, plate_bytes,
                                 out=HERE / "step0-preview.sheet.mp3")
    got = sheetembed.extract_sheet(out["carrier"])
    summary["carriers"]["mp3"] = {
        "source": "studio-runs/step0-sworn-pass/preview.mp3",
        "source_sha256_before": preview_before,
        "source_sha256_after": sha(PREVIEW.read_bytes()),
        "carrier": out["carrier"].name,
        "carrier_sha256": sha(out["carrier"].read_bytes()),
        "provenance": out["provenance"],
        "abc_roundtrip": got["abc"] == abc_bytes,
        "plate_roundtrip": got["plate"] == plate_bytes,
        "audio_untouched": got["audio_untouched"],
        "audio_sha256": got["audio_sha256"],
        "audio_matches_source": mp3tags.audio_bytes(work)
        == mp3tags.audio_bytes(out["carrier"]),
    }

    # MP4 carrier: a copy of the visualizer demo (its audio is the
    # Step 0 master's own stream) carries the same sheet.
    demo_before = sha(DEMO.read_bytes())
    demo_work = HERE / "player-visualizer-demo-copy.mp4"
    shutil.copyfile(DEMO, demo_work)
    out4 = sheetembed.embed_sheet(
        demo_work, abc_bytes, plate_bytes,
        out=HERE / "player-visualizer-demo.sheet.mp4")
    got4 = sheetembed.extract_sheet(out4["carrier"])
    summary["carriers"]["mp4"] = {
        "source": "studio-runs/player-visualizer-demo/"
                  "player-visualizer-demo.mp4",
        "source_sha256_before": demo_before,
        "source_sha256_after": sha(DEMO.read_bytes()),
        "carrier": out4["carrier"].name,
        "carrier_sha256": sha(out4["carrier"].read_bytes()),
        "provenance": out4["provenance"],
        "abc_roundtrip": got4["abc"] == abc_bytes,
        "plate_roundtrip": got4["plate"] == plate_bytes,
        "streams_untouched": got4["streams_untouched"],
        "stream_sha256": got4["stream_sha256"],
    }

    (HERE / "RUN-SUMMARY.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False))
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

# 93 — Live, Love, and let Love, Live.

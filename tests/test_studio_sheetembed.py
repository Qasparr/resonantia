#!/usr/bin/env python3
# =============================================================================
# RESONANTIA — tests/test_studio_sheetembed.py — the QVBR sheet
# embed judged by its round-trip law: the ABC and the plate come
# back byte-identical, the audio never moves, and a file with no
# sheet answers with a named refusal, not a crash.
#
# 93.
# Date: Sol in 9° 48' Sagittarius (249° 48'), Luna in 18° 59'
#   Virgo (168° 59'), dies Martis, Moon 10 / Day 5 of 28,
#   Anno V:xii e.n.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe,
# ARR — All Rights Reserved, Without Prejudice.
# Method of Science, Aim of Religion — Scientific Illuminism.
#
# SCIENTIFIC ILLUMINISM: every assertion here is an equality of
# bytes or hashes, measured on files the battery itself strikes
# (ffmpeg encodes the fixtures; PIL draws the plate) plus one
# real house master — the Step 0 sworn pass's preview, embedded
# only as a copy in a temp dir, its attested body never touched.
# The MP4 atom map asserted (covr + lyrics + comment) is the map
# measured at the desk on this host's ffmpeg: unrecognized keys
# are dropped by the mov muxer, so the battery swears the atoms
# that round-trip, not the ones that merely sound right.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# "Live, Love, and let Love, Live."
# =============================================================================

"""Tests for resonance/studio/sheetembed.py."""

import hashlib
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from resonance.studio import mp3tags, sheetembed
from resonance.studio.mp3tags import TagError

ABC_TEXT = (
    "X:1\n"
    "T:Sheet Embed Battery Tune\n"
    "C:Resonantia battery — café seat (UTF-8 rides the frame)\n"
    "M:4/4\nL:1/8\nQ:1/4=144\nK:C\n"
    "C D E F | G A B c |]\n"
)

STEP0_PREVIEW = (Path(__file__).resolve().parent.parent
                 / "studio-runs" / "step0-sworn-pass" / "preview.mp3")

needs_ffmpeg = unittest.skipUnless(
    shutil.which("ffmpeg") and shutil.which("ffprobe"),
    "ffmpeg/ffprobe not on this host")


def _sha(data):
    return hashlib.sha256(data).hexdigest()


def _make_plate(path):
    from PIL import Image, ImageDraw
    img = Image.new("RGB", (640, 200), "white")
    draw = ImageDraw.Draw(img)
    draw.text((24, 24), "SHEET EMBED BATTERY PLATE", fill="black")
    draw.text((24, 64), "C D E F | G A B c |]", fill="black")
    img.save(path)
    return path.read_bytes()


def _make_mp3(path):
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i",
         "sine=frequency=432:duration=2", "-c:a", "libmp3lame",
         "-b:a", "128k", str(path)], check=True)


def _make_mp4(path):
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i",
         "testsrc=duration=2:size=320x240:rate=10", "-f", "lavfi",
         "-i", "sine=frequency=432:duration=2", "-c:v", "libx264",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest",
         str(path)], check=True)


class _Fixtures(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp(prefix="sheetembed-"))
        self.addCleanup(shutil.rmtree, self.dir, True)
        self.plate = _make_plate(self.dir / "plate.png")
        self.abc = ABC_TEXT


@needs_ffmpeg
class TestMp3RoundTrip(_Fixtures):
    def setUp(self):
        super().setUp()
        self.src = self.dir / "fixture.mp3"
        _make_mp3(self.src)

    def test_round_trip_byte_identical(self):
        out = sheetembed.embed_sheet(self.src, self.abc, self.plate)
        carrier = out["carrier"]
        self.assertTrue(carrier.exists())
        got = sheetembed.extract_sheet(carrier)
        self.assertIsNone(got["refusal"])
        self.assertEqual(got["abc"], self.abc.encode("utf-8"))
        self.assertEqual(got["plate"], self.plate)
        self.assertTrue(got["abc_intact"])
        self.assertTrue(got["plate_intact"])

    def test_audio_body_bit_identical(self):
        carrier = sheetembed.embed_sheet(
            self.src, self.abc, self.plate)["carrier"]
        self.assertEqual(mp3tags.audio_bytes(self.src),
                         mp3tags.audio_bytes(carrier))
        got = sheetembed.extract_sheet(carrier)
        self.assertTrue(got["audio_untouched"])

    def test_source_never_written(self):
        before = _sha(self.src.read_bytes())
        sheetembed.embed_sheet(self.src, self.abc, self.plate)
        self.assertEqual(_sha(self.src.read_bytes()), before)

    def test_default_carrier_name(self):
        out = sheetembed.embed_sheet(self.src, self.abc, self.plate)
        self.assertEqual(out["carrier"].name, "fixture.sheet.mp3")

    def test_no_sheet_extracts_to_named_refusal(self):
        got = sheetembed.extract_sheet(self.src)
        self.assertTrue(got["refusal"].startswith(
            "NO EMBEDDED SHEET"))

    def test_embed_into_source_refused(self):
        with self.assertRaises(TagError):
            sheetembed.embed_sheet(self.src, self.abc, self.plate,
                                   out=self.src)

    def test_proof_stamp_survives_embedding(self):
        mp3tags.stamp_master_tags(self.src, proof_id="pow-test",
                                  status="SEALED", title="Fixture")
        carrier = sheetembed.embed_sheet(
            self.src, self.abc, self.plate)["carrier"]
        stamp = mp3tags.read_stamp(carrier)
        self.assertEqual(stamp.get("proof"), "pow-test")
        got = sheetembed.extract_sheet(carrier)
        self.assertIsNone(got["refusal"])
        self.assertEqual(got["abc"], self.abc.encode("utf-8"))

    def test_reembed_replaces_never_stacks(self):
        first = sheetembed.embed_sheet(
            self.src, self.abc, self.plate)["carrier"]
        second = sheetembed.embed_sheet(
            first, self.abc, self.plate,
            out=self.dir / "second.mp3")["carrier"]
        parsed = mp3tags.parse_tag(second.read_bytes())
        descs = [mp3tags._split_txxx(p)[0]
                 for fid, _f, p in parsed["frames"] if fid == "TXXX"]
        self.assertEqual(descs.count(sheetembed.DESC_SHEET_ABC), 1)
        self.assertEqual(descs.count(sheetembed.DESC_SHEET_PROOF), 1)
        apics = [p for fid, _f, p in parsed["frames"]
                 if fid == "APIC"]
        self.assertEqual(len(apics), 1)


@needs_ffmpeg
class TestMp4RoundTrip(_Fixtures):
    def setUp(self):
        super().setUp()
        self.src = self.dir / "fixture.mp4"
        _make_mp4(self.src)

    def test_round_trip_byte_identical(self):
        carrier = sheetembed.embed_sheet(
            self.src, self.abc, self.plate)["carrier"]
        got = sheetembed.extract_sheet(carrier)
        self.assertIsNone(got["refusal"])
        self.assertEqual(got["abc"], self.abc.encode("utf-8"))
        self.assertEqual(got["plate"], self.plate)
        self.assertTrue(got["abc_intact"])
        self.assertTrue(got["plate_intact"])

    def test_streams_bit_identical(self):
        before = sheetembed._stream_hashes(self.src)
        carrier = sheetembed.embed_sheet(
            self.src, self.abc, self.plate)["carrier"]
        got = sheetembed.extract_sheet(carrier)
        self.assertTrue(got["streams_untouched"])
        self.assertEqual(got["stream_sha256"], before)

    def test_no_sheet_extracts_to_named_refusal(self):
        got = sheetembed.extract_sheet(self.src)
        self.assertTrue(got["refusal"].startswith(
            "NO EMBEDDED SHEET"))


class TestRefusals(_Fixtures):
    def test_unsupported_container_refused(self):
        wav = self.dir / "x.wav"
        wav.write_bytes(b"RIFFxxxx")
        with self.assertRaises(TagError):
            sheetembed.embed_sheet(wav, self.abc, self.plate)

    def test_non_image_plate_refused(self):
        mp3 = self.dir / "x.mp3"
        mp3.write_bytes(b"\xff\xfb" + b"\x00" * 64)
        with self.assertRaises(TagError):
            sheetembed.embed_sheet(mp3, self.abc, b"not an image")

    def test_missing_media_refused(self):
        with self.assertRaises(TagError):
            sheetembed.embed_sheet(self.dir / "ghost.mp3",
                                   self.abc, self.plate)


@needs_ffmpeg
@unittest.skipUnless(STEP0_PREVIEW.exists(),
                     "the Step 0 preview is not on this host")
class TestRealMaster(_Fixtures):
    """The proof law on a real house master: a copy carries the
    sheet; the sworn preview itself is never the writing desk."""

    def test_step0_preview_copy_round_trip(self):
        work = self.dir / "preview.mp3"
        shutil.copyfile(STEP0_PREVIEW, work)
        src_hash = _sha(work.read_bytes())
        carrier = sheetembed.embed_sheet(
            work, self.abc, self.plate)["carrier"]
        self.assertEqual(_sha(work.read_bytes()), src_hash)
        self.assertEqual(mp3tags.audio_bytes(work),
                         mp3tags.audio_bytes(carrier))
        got = sheetembed.extract_sheet(carrier)
        self.assertIsNone(got["refusal"])
        self.assertEqual(got["abc"], self.abc.encode("utf-8"))
        self.assertEqual(got["plate"], self.plate)
        self.assertTrue(got["audio_untouched"])


if __name__ == "__main__":
    unittest.main()

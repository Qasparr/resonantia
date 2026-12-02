# 93
# ---------------------------------------------------------------------
# sheetembed.py -- The QVBR sheet embed: a master carries its sheet.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe, ARR,
# All Rights Reserved, Without Prejudice.
# Written I day of December, Anno V:xii e.n. (2026 e.v.); Doctrine
# date of the sitting, computed from DE421 for this sitting:
# Sol in 9° 48' Sagittarius (249° 48' ecliptical), Luna in 18° 59'
# Virgo (168° 59' ecliptical), dies Martis, Moon 10 / Day 5 of 28,
# Anno V:xii e.n. -- under the Method of Science, Aim of Religion:
# Scientific Illuminism.
#
# THE ORDER (the founder, 2026-12-01 18:52 EST): "Then we can use
# the QVBR upgrade we developed earlier to embed Sheets into the
# MP4 or MP3 itself with a similar upgrade to ID3v4."
#
# QVBR is named WITH its charter expansion: "QVBR — Quantum
# Variable Bitrate" (REBIS SINVSYSV Charter, §IV) — the house's
# variable-bitrate line, whose developed substance in the record
# is the house's MP3 master law (320k-class VBR with the measured
# average printed honestly). Beyond that expansion the charter
# seats no office, mechanism, or measurement for QVBR, and this
# module invents none. CORRECTION, marked not vanished: the
# desk's checkpoint summary carried QVBR as unexpanded; the
# charter governs, and this header first struck it so in error
# before the REBIS study's correction arrived (2026-12-01).
# His "ID3v4" is read as ID3v2.4, per his own corrected record
# (2026-10-01: the RESONANCE roadmap seats ID3v2.4 tags, correcting
# the initial "ID3v4" wording) -- the same correction the house's
# resonance/tags/id3.py header already prints. That reading is
# printed here once, in the open, and nowhere hidden.
#
# MECHANISM -- MP3 (pure stdlib, on the sworn mp3tags machinery):
# the sheet rides three ID3v2.4 frames ahead of the untouched
# audio body, written by the same parse/serialize road the proof
# stamp uses (resonance/studio/mp3tags.py), so foreign frames --
# including the proof stamp itself -- are carried payload-for-
# payload and the audio body is never re-encoded, never trimmed,
# never touched:
#   * APIC (picture type 0x08, Leaflet page; description
#     "RESONANTIA SHEET") -- the engraved plate image. This is
#     the HUMAN seat: any ordinary player that shows cover art
#     (AIMP on the founder's A16 first among them) shows the
#     sheet, with no house software in the room.
#   * TXXX/SHEET-ABC -- the ABC source text, byte for byte. This
#     is the MACHINE seat: notation a house tool can read back,
#     re-engrave, and weigh. Stock players do not render TXXX
#     frames as sheets, and this module does not pretend they do.
#   * TXXX/SHEET-PROOF -- the provenance line: the Flagpole, the
#     source file's SHA-256, the audio body's SHA-256, and the
#     SHA-256 of the ABC and of the plate as embedded. The file
#     carries its own proof: extraction re-weighs the audio body
#     against the embedded hash, so a carrier whose audio was
#     altered after embedding reports the fact on its face.
#
# MECHANISM -- MP4 (ffmpeg stream-copy remux; the choice measured,
# not assumed): this host's mov muxer DROPS unrecognized metadata
# keys outright (measured at this desk, 2026-12-01: SHEET-ABC /
# SHEET-PROOF keys written by ffmpeg do not survive the mux), so
# the sheet rides the standard atoms that DO round-trip here:
#   * the plate as cover art (the covr atom, an attached_pic
#     stream) -- extraction by stream copy returns it byte-
#     identical (measured: hash-equal at this desk);
#   * the ABC in the lyrics atom (c)lyr -- the standard text atom
#     for the work's own text, and the sheet IS the work's text
#     in notation;
#   * the provenance line in the comment atom (c)cmt, opening
#     with the marker RESONANTIA SHEET-PROOF, which is what
#     extraction keys on -- an MP4 whose comment is some other
#     text carries no sheet and extracts to the named refusal.
# The remux is -c copy end to end: every source stream's bytes
# pass through unaltered, proven per-stream by SHA-256 (ffmpeg's
# hash muxer) before and after. No stream is re-encoded.
#
# ROUND-TRIP LAW (the battery swears it): extraction returns the
# ABC byte-identical and the plate byte-identical (hash-checked
# both); the audio (MP3 body / MP4 source streams) is bit-
# identical before and after embedding; a file with no embedded
# sheet extracts to a NAMED REFUSAL -- a value, not a crash.
#
# WRITE LAW: embedding never writes into its source. The carrier
# is a new file (default: "<stem>.sheet<ext>" beside the source);
# an output path that resolves to the source is refused by name.
# Sworn masters are embedded only as copies, ever -- the same
# attested-twin doctrine mp3tags.py prints for the proof stamp.
# Re-embedding a carrier replaces its sheet frames wholesale
# (idempotent, never stacked), exactly as a re-stamp behaves.
#
# FAILURE LAW: exotic tag furniture is refused by the mp3tags
# parser's own named errors; an unsupported container, a plate
# that is neither PNG nor JPEG, and an ffmpeg failure each refuse
# by name with their cause. Nothing is silently mangled.
# ---------------------------------------------------------------------

import hashlib
import json
import subprocess
import tempfile
from pathlib import Path

from resonance.studio import mp3tags
from resonance.studio.mp3tags import TagError
from resonance.studio.proofs import FLAGPOLE

# The sheet's frame seats. A frame is the sheet's if it is the
# APIC whose description is APIC_DESC_SHEET, or a TXXX whose
# description is one of the two SHEET-* descriptions.
DESC_SHEET_ABC = "SHEET-ABC"
DESC_SHEET_PROOF = "SHEET-PROOF"
APIC_DESC_SHEET = "RESONANTIA SHEET"
APIC_TYPE_LEAFLET = 0x08  # ID3 APIC picture type: Leaflet page.

# The MP4 provenance marker: extraction keys on this prefix in
# the comment atom, so a stranger's comment is never misread
# as a sheet's proof.
PROOF_MARKER = "RESONANTIA SHEET-PROOF"

_TEXT_ENCODING_UTF8 = 3  # ID3 text encoding byte: UTF-8 (v2.4).


def _sha256(data):
    """One hash door for the whole module (hex digest)."""
    return hashlib.sha256(data).hexdigest()


def _as_bytes(value, what):
    """ABC and plate arrive as str/bytes/Path; bytes come out.

    A str is encoded UTF-8 (ABC source is text); a Path is read;
    bytes pass through. Anything else is refused by name.
    """
    if isinstance(value, bytes):
        return value
    if isinstance(value, str):
        return value.encode("utf-8")
    if isinstance(value, Path):
        return value.read_bytes()
    raise TagError(f"{what} must be str, bytes, or a Path -- "
                   f"got {type(value).__name__}")


def _plate_mime(plate):
    """Sniff the plate's image type from its magic bytes.

    PNG and JPEG are the APIC/covr citizens; anything else is
    refused by name rather than mislabelled in the frame.
    """
    if plate[:8] == b"\x89PNG\r\n\x1a\n":
        return "image/png"
    if plate[:2] == b"\xff\xd8":
        return "image/jpeg"
    raise TagError("plate is neither PNG nor JPEG -- the sheet "
                   "plate must be an image a player can show")


def _provenance(media_kind, source_sha, media_sha_field, abc_sha,
                plate_sha):
    """The provenance line, one spelling for both containers.

    media_sha_field is the pre-formatted media hash seat:
    "AUDIO SHA-256 <h>" for MP3, "STREAMS SHA-256 0=<h> ..." for
    MP4. The line opens with the marker extraction keys on.
    """
    return (f"{PROOF_MARKER} | {FLAGPOLE} | QVBR SHEET EMBED "
            f"({media_kind}) | SOURCE FILE SHA-256 {source_sha} "
            f"| {media_sha_field} | ABC SHA-256 {abc_sha} "
            f"| PLATE SHA-256 {plate_sha}")


def _parse_provenance(line):
    """Split a provenance line into its named hash fields."""
    fields = {}
    if not line:
        return fields
    for part in line.split(" | "):
        for key in ("SOURCE FILE SHA-256", "AUDIO SHA-256",
                    "ABC SHA-256", "PLATE SHA-256",
                    "STREAMS SHA-256"):
            if part.startswith(key + " "):
                fields[key] = part[len(key) + 1:]
    return fields


# ---------------------------------------------------------------------
# MP3: the sheet in ID3v2.4 frames, on the mp3tags road.
# ---------------------------------------------------------------------

def _apic_payload(plate, mime):
    """An APIC payload: encoding, MIME, NUL, type, desc, NUL, data."""
    return bytes([_TEXT_ENCODING_UTF8]) + mime.encode("ascii") \
        + b"\x00" + bytes([APIC_TYPE_LEAFLET]) \
        + APIC_DESC_SHEET.encode("utf-8") + b"\x00" + plate


def _parse_apic(payload):
    """Split an APIC payload into (mime, type, desc, data).

    The house writes UTF-8 (single-NUL terminators); Latin-1
    descriptions parse by the same road. A payload too short to
    hold its framing returns desc "" and empty data -- it is
    foreign furniture, carried or ignored, never misread.
    """
    if len(payload) < 4:
        return "", 0, "", b""
    enc = payload[0]
    rest = payload[1:]
    mime_end = rest.find(b"\x00")
    if mime_end < 0:
        return "", 0, "", b""
    mime = rest[:mime_end].decode("ascii", "replace")
    rest = rest[mime_end + 1:]
    if not rest:
        return mime, 0, "", b""
    pic_type = rest[0]
    rest = rest[1:]
    codec = "utf-8" if enc == 3 else "latin-1"
    desc_end = rest.find(b"\x00")
    if desc_end < 0:
        return mime, pic_type, "", b""
    desc = rest[:desc_end].decode(codec, "replace")
    return mime, pic_type, desc, rest[desc_end + 1:]


def _is_sheet_frame(frame_id, payload):
    """True when a frame belongs to the sheet embed."""
    if frame_id == "APIC":
        return _parse_apic(payload)[2] == APIC_DESC_SHEET
    if frame_id == "TXXX":
        return mp3tags._split_txxx(payload)[0] in (
            DESC_SHEET_ABC, DESC_SHEET_PROOF)
    return False


def _embed_mp3(src, dst, abc, plate):
    """Write dst as src's audio under a v2.4 tag carrying the sheet."""
    data = src.read_bytes()
    parsed = mp3tags.parse_tag(data)
    kept = []
    for frame_id, flags, payload in parsed["frames"]:
        if _is_sheet_frame(frame_id, payload):
            continue  # a re-embed replaces the sheet wholesale
        mp3tags._check_carriable(frame_id, flags)
        kept.append((frame_id, payload))
    mime = _plate_mime(plate)
    prov = _provenance(
        "MP3 ID3v2.4", _sha256(data),
        f"AUDIO SHA-256 {_sha256(parsed['audio'])}",
        _sha256(abc), _sha256(plate))
    frames = list(kept)
    frames.append(("APIC", _apic_payload(plate, mime)))
    frames.append(("TXXX", mp3tags._txxx_payload(
        DESC_SHEET_ABC, abc.decode("utf-8"))))
    frames.append(("TXXX", mp3tags._txxx_payload(
        DESC_SHEET_PROOF, prov)))
    body = b"".join(mp3tags._serialize_frame(fid, payload)
                    for fid, payload in frames)
    tag = b"ID3" + bytes([4, 0, 0]) \
        + mp3tags._int_to_syncsafe(len(body)) + body
    dst.write_bytes(tag + parsed["audio"])
    return prov


def _extract_mp3(path):
    """Read the sheet back out of an MP3 carrier (or refuse)."""
    parsed = mp3tags.parse_tag(Path(path).read_bytes())
    abc = plate = prov = None
    for frame_id, _flags, payload in parsed["frames"]:
        if frame_id == "APIC" \
                and _parse_apic(payload)[2] == APIC_DESC_SHEET:
            plate = _parse_apic(payload)[3]
        elif frame_id == "TXXX":
            desc, value = mp3tags._split_txxx(payload)
            if desc == DESC_SHEET_ABC:
                abc = value.encode("utf-8")
            elif desc == DESC_SHEET_PROOF:
                prov = value
    if abc is None and plate is None and prov is None:
        return {"refusal": f"NO EMBEDDED SHEET: {path} carries "
                           f"no sheet frames -- embed one with "
                           f"embed_sheet()"}
    fields = _parse_provenance(prov)
    return {
        "refusal": None,
        "abc": abc,
        "plate": plate,
        "provenance": prov,
        "audio_sha256": _sha256(parsed["audio"]),
        "audio_untouched": fields.get("AUDIO SHA-256")
        == _sha256(parsed["audio"]),
        "abc_intact": abc is not None
        and fields.get("ABC SHA-256") == _sha256(abc),
        "plate_intact": plate is not None
        and fields.get("PLATE SHA-256") == _sha256(plate),
    }


# ---------------------------------------------------------------------
# MP4: the sheet in covr + (c)lyr + (c)cmt, by ffmpeg stream copy.
# ---------------------------------------------------------------------

def _run(cmd, what):
    """Run one ffmpeg/ffprobe command; a failure refuses by name."""
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        tail = (proc.stderr or "").strip().splitlines()
        raise TagError(f"{what} failed: "
                       f"{tail[-1] if tail else proc.returncode}")
    return proc.stdout


def _probe_streams(path):
    """ffprobe's stream table.

    [(index, codec_type, is_attached_pic, codec_name)] -- the
    codec name rides along because plate extraction must name
    its temp file for the picture's own format.
    """
    out = _run(["ffprobe", "-v", "error", "-show_entries",
                "stream=index,codec_type,codec_name"
                ":stream_disposition",
                "-of", "json", str(path)], f"ffprobe of {path}")
    streams = []
    for stream in json.loads(out).get("streams", []):
        disp = stream.get("disposition") or {}
        streams.append((stream["index"], stream.get("codec_type"),
                        bool(disp.get("attached_pic")),
                        stream.get("codec_name")))
    return streams


def _stream_hashes(path, streams=None):
    """Per-stream SHA-256 of the streams' own bytes (hash muxer).

    Attached-picture streams are skipped: in a carrier, the
    picture stream IS the plate, weighed separately. Returns
    {index: hex digest} in stream order.
    """
    if streams is None:
        streams = _probe_streams(path)
    hashes = {}
    for index, _ctype, is_pic, _codec in streams:
        if is_pic:
            continue
        out = _run(["ffmpeg", "-v", "error", "-i", str(path),
                    "-map", f"0:{index}", "-c", "copy", "-f",
                    "hash", "-hash", "sha256", "-"],
                   f"stream hash of {path} stream {index}")
        hashes[index] = out.strip().split("=")[-1]
    return hashes


def _streams_field(hashes):
    """The provenance hash seat for MP4: "0=<h> 1=<h> ..."."""
    return " ".join(f"{i}={h}" for i, h in sorted(hashes.items()))


def _embed_mp4(src, dst, abc, plate):
    """Remux src to dst by stream copy, the sheet riding the atoms."""
    _plate_mime(plate)  # refused by name if not PNG/JPEG
    streams = _probe_streams(src)
    src_hashes = _stream_hashes(src, streams)
    prov = _provenance(
        "MP4 covr/lyrics/comment", _sha256(src.read_bytes()),
        f"STREAMS SHA-256 {_streams_field(src_hashes)}",
        _sha256(abc), _sha256(plate))
    video_count = sum(1 for _i, ctype, _p, _c in streams
                      if ctype == "video")
    with tempfile.NamedTemporaryFile(
            suffix=".png" if plate[:8] == b"\x89PNG\r\n\x1a\n"
            else ".jpg", delete=False) as tmp:
        tmp.write(plate)
        plate_path = tmp.name
    try:
        _run(["ffmpeg", "-v", "error", "-y", "-i", str(src),
              "-i", plate_path, "-map", "0", "-map", "1:v",
              "-c", "copy", "-disposition:v:"
              f"{video_count}", "attached_pic",
              "-metadata", f"lyrics={abc.decode('utf-8')}",
              "-metadata", f"comment={prov}", str(dst)],
             f"ffmpeg sheet embed of {src}")
    finally:
        Path(plate_path).unlink(missing_ok=True)
    return prov


def _extract_mp4(path):
    """Read the sheet back out of an MP4 carrier (or refuse)."""
    out = _run(["ffprobe", "-v", "error", "-show_entries",
                "format_tags", "-of", "json", str(path)],
               f"ffprobe of {path}")
    tags = (json.loads(out).get("format") or {}).get("tags") or {}
    tags = {k.lower(): v for k, v in tags.items()}
    prov = tags.get("comment")
    if not prov or not prov.startswith(PROOF_MARKER):
        return {"refusal": f"NO EMBEDDED SHEET: {path} carries "
                           f"no {PROOF_MARKER} comment -- embed "
                           f"one with embed_sheet()"}
    abc_text = tags.get("lyrics")
    abc = abc_text.encode("utf-8") if abc_text is not None \
        else None
    streams = _probe_streams(path)
    plate = None
    for index, _ctype, is_pic, codec in streams:
        if not is_pic:
            continue
        suffix = ".png" if codec == "png" else ".jpg"
        with tempfile.NamedTemporaryFile(
                suffix=suffix, delete=False) as tmp:
            pic_path = tmp.name
        try:
            _run(["ffmpeg", "-v", "error", "-y", "-i", str(path),
                  "-map", f"0:{index}", "-c", "copy",
                  "-frames:v", "1", pic_path],
                 f"plate extraction from {path}")
            plate = Path(pic_path).read_bytes()
        finally:
            Path(pic_path).unlink(missing_ok=True)
    fields = _parse_provenance(prov)
    carrier_hashes = _stream_hashes(path, streams)
    expected = {}
    for pair in fields.get("STREAMS SHA-256", "").split():
        if "=" in pair:
            idx, digest = pair.split("=", 1)
            expected[int(idx)] = digest
    return {
        "refusal": None,
        "abc": abc,
        "plate": plate,
        "provenance": prov,
        "stream_sha256": carrier_hashes,
        "streams_untouched": carrier_hashes == expected,
        "abc_intact": abc is not None
        and fields.get("ABC SHA-256") == _sha256(abc),
        "plate_intact": plate is not None
        and fields.get("PLATE SHA-256") == _sha256(plate),
    }


# ---------------------------------------------------------------------
# The public doors.
# ---------------------------------------------------------------------

def embed_sheet(media, abc, plate, out=None):
    """Embed a sheet (ABC source + plate image) into a media copy.

    media: a mastered MP3 or MP4 path. abc: the ABC source
    (str, bytes, or a Path to the .abc). plate: the plate image
    (bytes or a Path; PNG or JPEG). out: the carrier's path --
    default "<stem>.sheet<ext>" beside the source. The source
    is NEVER written; an out that resolves to the source is
    refused by name. Returns {"carrier": Path, "provenance":
    the line embedded}. Container furniture this seat does not
    carry refuses by name (see the header's failure law).
    """
    media = Path(media)
    if not media.exists():
        raise TagError(f"no such media file: {media}")
    abc_bytes = _as_bytes(abc, "abc")
    plate_bytes = _as_bytes(plate, "plate")
    try:
        abc_bytes.decode("utf-8")
    except UnicodeDecodeError:
        raise TagError("ABC source is not UTF-8 text -- the "
                       "sheet's machine seat is text or it is "
                       "not a sheet") from None
    if out is None:
        out = media.with_name(media.stem + ".sheet" + media.suffix)
    out = Path(out)
    if out.resolve() == media.resolve():
        raise TagError(f"refusing to embed into the source "
                       f"itself: {media} -- embedding writes a "
                       f"carrier copy, never the attested body")
    suffix = media.suffix.lower()
    if suffix == ".mp3":
        prov = _embed_mp3(media, out, abc_bytes, plate_bytes)
    elif suffix in (".mp4", ".m4a"):
        prov = _embed_mp4(media, out, abc_bytes, plate_bytes)
    else:
        raise TagError(f"unsupported container {suffix!r} -- the "
                       f"sheet embed carries MP3 (ID3v2.4) and "
                       f"MP4 (covr/lyrics/comment)")
    return {"carrier": out, "provenance": prov}


def extract_sheet(media):
    """Extract the sheet embedded in a carrier (or refuse by name).

    Returns a dict: on success {"refusal": None, "abc": bytes,
    "plate": bytes, "provenance": str, plus the verification
    seats -- audio_untouched / streams_untouched, abc_intact,
    plate_intact, each True only when the re-weighed bytes meet
    the provenance's embedded hashes}. On a file carrying no
    sheet: {"refusal": "NO EMBEDDED SHEET: ..."} -- a named
    refusal, a value the caller reads, not an exception.
    """
    media = Path(media)
    if not media.exists():
        raise TagError(f"no such media file: {media}")
    suffix = media.suffix.lower()
    if suffix == ".mp3":
        return _extract_mp3(media)
    if suffix in (".mp4", ".m4a"):
        return _extract_mp4(media)
    raise TagError(f"unsupported container {suffix!r} -- the "
                   f"sheet embed carries MP3 (ID3v2.4) and "
                   f"MP4 (covr/lyrics/comment)")


# 93 — Live, Love, and let Love, Live.

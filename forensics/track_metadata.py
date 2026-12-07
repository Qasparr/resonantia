#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "The method of science, the aim of religion." — before
# the bench argues about a voice, it asks the file what the file
# itself declares. A tag is testimony the artifact gives about
# itself; silence in the tags is also testimony.
#
# track_metadata.py — the metadata reader of the 2026-12-07
# forensic pass on two Gemini strikes ("Matches and Gold",
# Album I Track 1; "The Weight of the Water", Album II Track 1).
#
# THE QUESTION THIS TOOL ANSWERS: what do the landed files
# themselves declare — title, artist, comment, encoder, any
# credit beyond the byline — and are the copies on the bench
# (raw strike, house master, shop single) the same performance
# under three names? If a voice credit were hiding in a tag,
# this reader is where it would surface.
#
# Date: VII day of December, Dies Lunae, Sol in Sagittarius,
#       Anno V:xii e.n. (2026 e.v.)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# Method of Science, Aim of Religion — Scientific Illuminism.
#
# MECHANISM (what the machine does, step by step):
#   1. For every path handed in, read the container's format
#      tags whole (ffprobe -show_format -show_streams, JSON) —
#      no field is filtered out at read time; the printing is
#      where the desk chooses what to show, and it shows all
#      tags it finds.
#   2. Hash the file (SHA-256) and weigh it (bytes, duration,
#      bit rate) so each copy stands identified beside the
#      intake manifests, whose hashes are of record.
#   3. Print a per-file block and one combined JSON object on
#      stdout, so the run can be filed verbatim as evidence.
# Runtime: python3 + ffprobe (ffmpeg) on PATH. No audio is
# decoded; this reader never listens, it only reads labels.
# =====================================================================

import hashlib
import json
import subprocess
import sys


def read_one(path):
    """MECHANISM: probe one file; return its declared identity.

    DOCTRINE: the probe is run with ffprobe's JSON output so no
    tag can hide in a human-format fold; a file that will not
    probe is reported as such, never passed over in silence.
    """
    entry = {"path": path}
    try:
        with open(path, "rb") as fh:
            digest = hashlib.sha256()
            for chunk in iter(lambda: fh.read(1 << 20), b""):
                digest.update(chunk)
        entry["sha256"] = digest.hexdigest()
    except OSError as exc:
        entry["error"] = f"unreadable: {exc}"
        return entry
    proc = subprocess.run(
        ["ffprobe", "-v", "quiet", "-print_format", "json",
         "-show_format", "-show_streams", path],
        capture_output=True, text=True)
    if proc.returncode != 0:
        entry["error"] = f"ffprobe failed: {proc.stderr.strip()[:200]}"
        return entry
    probe = json.loads(proc.stdout)
    fmt = probe.get("format", {})
    entry["format_name"] = fmt.get("format_name")
    entry["duration_s"] = (round(float(fmt["duration"]), 3)
                           if fmt.get("duration") else None)
    entry["size_bytes"] = int(fmt["size"]) if fmt.get("size") else None
    entry["bit_rate"] = int(fmt["bit_rate"]) if fmt.get("bit_rate") else None
    # DOCTRINE: every tag is evidence; print them all, in the
    # order the container carries them.
    entry["tags"] = fmt.get("tags", {})
    entry["stream_tags"] = [s.get("tags", {}) for s in probe.get("streams", [])]
    return entry


def main(argv):
    if len(argv) < 2:
        print("usage: track_metadata.py FILE [FILE ...]", file=sys.stderr)
        return 2
    report = [read_one(p) for p in argv[1:]]
    for entry in report:
        print(f"--- {entry['path']}")
        if "error" in entry:
            print(f"    ERROR: {entry['error']}")
            continue
        print(f"    sha256 {entry['sha256']}")
        print(f"    {entry['format_name']} · {entry['duration_s']} s · "
              f"{entry['size_bytes']} bytes · {entry['bit_rate']} bps")
        for key, val in entry["tags"].items():
            print(f"    TAG {key} = {val}")
        for i, stags in enumerate(entry["stream_tags"]):
            for key, val in stags.items():
                print(f"    STREAM{i} TAG {key} = {val}")
    print("=== JSON ===")
    print(json.dumps(report, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

# 93 — Live, Love, and let Love, Live.

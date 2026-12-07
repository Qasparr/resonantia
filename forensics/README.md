<!--
93
The toolkit index of the house forensic bench, seated under
the founder's addendum of 2026-12-07 10:13 EST: "Add these
forensic tools to the repo forensics/ too please."
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice).
Scientific Illuminism: Method of Science, Aim of Religion.
-->

# FORENSICS/ — THE HOUSE FORENSIC BENCH

Seated 2026-12-07 (VII day of December, Dies Lunae, Sol in
Sagittarius, Anno V:xii e.n.). Every tool the forensic pass
built or assembled stands here, annotated in the house
format, so the road is reproducible: a later pass on a later
strike runs the same bench and its numbers stand comparable.

## The tools

- **`track_metadata.py`** — the metadata reader. *Question:
  what do the files themselves declare?* Reads every format
  and stream tag whole (ffprobe JSON) and hashes each copy,
  so a hidden credit would surface and every copy stands
  identified against the intake manifests.
- **`paper_trail_search.py`** — the paper-trail digger.
  *Question: at which seats of the record is a voice
  assigned, and where do two seats part?* Searches the cycle
  docs, prompt packs, intake papers, shop page, and registry
  in the house's order, printing every assigning line with
  its seat and line number — and printing NO HIT where a
  seat is silent.
- **`speaker_map_scan.py`** — the speaker-map scanner.
  *Question: does any run record name these strikes' voices
  the way the house runs named theirs?* Walks studio-runs/,
  proves its own eyes on the map-carrying runs (the positive
  control), then reports the strike records — or their
  absence.
- **`voice_register_map.py`** — the register bench.
  *Questions: how many male voices carry a strike, and
  which bars does each carry (Q1)? Is a hook sung or
  half-whispered (Q2)? Are the verses carried in the
  described register (Q3)? Does a second sustained pitch
  line ride under a hook (Q4)?* Per-frame F0, salience,
  centroid, and breath share, aggregated onto the intake's
  bench grid; thresholds are stated in its header, before
  the bench runs, and its verdicts print at bench depth —
  the map reads a dense mix's programme as readily as its
  voices, and the pass report grades which is which.

## The records

- **`FORENSIC-PASS-2026-12-07.md`** — the first pass run on
  this bench: the two open voice coordinates of the
  crew-render register ("Matches and Gold"; "The Weight of
  the Water"), both settled, the evidence quoted at its
  coordinates.
- **`output/`** — the pass's machine outputs, filed
  verbatim: the register maps (both strikes + the Dearborn
  comparison), the dual-line run, the paper-trail digests,
  the speaker-map scan, the metadata read.

## Running the bench

```sh
cd ~/workspace/resonance
PYTHONPATH="$HOME/.local/lib/python3.12/site-packages:$PYTHONPATH" \
  python3 forensics/voice_register_map.py <strike.mp3> <bar-seconds> out.json
python3 forensics/paper_trail_search.py matches|water
python3 forensics/speaker_map_scan.py
python3 forensics/track_metadata.py <file.mp3> [more files...]
```

93 — Live, Love, and let Love, Live.

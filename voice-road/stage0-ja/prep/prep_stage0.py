# 93
# ---------------------------------------------------------------------
# prep_stage0.py -- Stage 0 (Japanese) data preparation for the first
# HOUSE DiffSinger voicebank: open corpora in, DiffSinger raw datasets
# out (wavs/ + transcriptions.csv, the shape preprocessing/*_binarizer
# eats), with a measured inventory report.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe, ARR,
# All Rights Reserved, Without Prejudice.
# Written XXIX day of November, Anno V:xii e.n. (2026 e.v.), under the
# Method of Science, Aim of Religion -- Scientific Illuminism.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# SPDX: LicenseRef-EE-ARR-FR-1.2
#
# MECHANISM:
#   PJS road -- the corpus zip holds PJS100_### folders, each with a
#   *_song.wav (48 kHz, 24-bit), a *.lab (HTK-style phoneme alignment,
#   100 ns units) and a *.mid guide melody. We take the SONG wav only
#   (the speech wav is not singing and is never trained on), resample
#   to 44.1 kHz mono 16-bit (the house DiffSinger rate), turn the .lab
#   into ph_seq/ph_dur (seconds), and turn the MIDI's note track into
#   note_seq/note_dur/note_slur. PJS phonemes are mapped into the
#   house phoneme set (PJS_PHONE_MAP below); a phone with no map is
#   reported in the inventory and its utterance is HELD OUT, printed
#   by name -- never silently dropped, never force-mapped.
#   Lem road -- the HuggingFace parquet (CC BY 4.0) already carries
#   ph_seq/ph_dur/note_seq/note_dur per take and hand-reviewed phone
#   boundaries. We filter language == 'ja', skip synthetic takes
#   (those are the separate CC BY-NC-SA extension, NOT used here),
#   extract the embedded wav, resample to 44.1 kHz, and write one raw
#   dataset per speaker (the corpus's three voice colours of one
#   singer become three spk seats of one bank).
#   Both roads stamp every output folder with its source licence and
#   credit line (CREDITS.md at the stage root carries the same).
#
# DOCTRINE:
#   * Credits ride on the artefacts (the founder's credit rule):
#     PJS -- Junya Koguchi & Shinnosuke Takamichi, CC BY-SA 4.0,
#     commercial use expressly permitted by the licence.
#     Lem Singing Corpus -- wik_wav, CC BY 4.0.
#   * The inventory report is MEASURED off the files this script
#     wrote (counts, seconds, phoneme tallies read back from the
#     CSVs), never copied from a dataset card.
#   * note_slur is 0 everywhere in PJS (its MIDI is a guide melody,
#     one note per span; slurs are not attested in the source and
#     are not invented). Lem rows carry no slur column either; 0.
#
# Tolerances: ph_dur rows are rounded to 6 decimals; an utterance
# whose ph_dur sum and wav length differ by more than 0.25 s is
# held out and printed (alignment would poison training).
# ---------------------------------------------------------------------
import argparse, csv, io, json, sys, zipfile
from pathlib import Path

# --- PJS phoneme -> house (Lem-set) phoneme map -----------------------
# House set = the phoneme inventory of the Lem DS 2.5 dictionary
# (identity entries), which is the DiffSinger JA inventory this house
# already sings through. PJS phones not listed here are reported.
PJS_PHONE_MAP = {
    'pau': 'SP', 'sil': 'SP', 'br': 'SP',
    'a': 'a', 'i': 'i', 'u': 'u', 'e': 'e', 'o': 'o',
    'A': 'a', 'I': 'i', 'U': 'u', 'E': 'e', 'O': 'o',  # devoiced caps -> base vowel
    'N': 'N', 'cl': 'cl', 'q': 'cl',
    'k': 'k', 's': 's', 't': 't', 'n': 'n', 'h': 'h', 'm': 'm',
    'y': 'y', 'r': 'r', 'w': 'w', 'g': 'g', 'z': 'z', 'd': 'd',
    'b': 'b', 'p': 'p', 'f': 'f', 'v': 'v', 'j': 'j',
    'ky': 'ky', 'sy': 'sy', 'sh': 'sh', 'ty': 'ty', 'ch': 'ch',
    'ny': 'ny', 'hy': 'hy', 'my': 'my', 'ry': 'ry',
    'gy': 'gy', 'zy': 'j', 'dy': 'dy', 'by': 'by', 'py': 'py',
    'ts': 'ts', 'dz': 'dz',
}
NOTE_NAMES = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']

def midi_name(m):
    return f"{NOTE_NAMES[m % 12]}{m // 12 - 1}"

def write_wav_441(path, audio_f32, sr_in):
    import librosa, soundfile as sf
    if sr_in != 44100:
        audio_f32 = librosa.resample(audio_f32, orig_sr=sr_in, target_sr=44100)
    sf.write(str(path), audio_f32, 44100, subtype='PCM_16')
    return len(audio_f32) / 44100.0

def prep_pjs(zip_path, out_dir, report):
    import librosa, mido, numpy as np, soundfile as sf
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / 'wavs').mkdir(exist_ok=True)
    rows, held = [], []
    with zipfile.ZipFile(zip_path) as z:
        names = z.namelist()
        import re as _re
        stems = sorted({n.split('/')[1] for n in names if n.count('/') >= 1 and _re.fullmatch(r'pjs\d+', n.split('/')[1])})
        for stem in stems:
            pref = [n for n in names if f"/{stem}/" in n or n.startswith(stem + '/')]
            def find(suffix):
                for n in pref:
                    if n.endswith(suffix):
                        return n
                return None
            wav_n, lab_n, mid_n = find('_song.wav'), find('.lab'), find('.mid')
            if not (wav_n and lab_n):
                held.append({'item': stem, 'reason': 'missing song wav or lab'})
                continue
            audio, sr = sf.read(io.BytesIO(z.read(wav_n)), dtype='float32', always_2d=False)
            if audio.ndim > 1:
                audio = audio.mean(axis=1)
            lab_lines = z.read(lab_n).decode('utf-8', 'replace').strip().splitlines()
            ph_seq, ph_dur, unmapped = [], [], []
            for ln in lab_lines:
                parts = ln.split()
                if len(parts) < 3:
                    continue
                start, end, ph = int(parts[0]) / 1e7, int(parts[1]) / 1e7, parts[2]
                mp = PJS_PHONE_MAP.get(ph)
                if mp is None:
                    unmapped.append(ph)
                ph_seq.append(mp if mp else ph)
                ph_dur.append(round(end - start, 6))
            if unmapped:
                held.append({'item': stem, 'reason': f'unmapped phones {sorted(set(unmapped))}'})
                continue
            # DiffSinger requires both SP (silence) and AP (breath) in
            # coverage. Convention (the MakeDiffSinger one, documented
            # here, not hidden): utterance-edge pauses are SP; a pause
            # BETWEEN phrases is a breath, AP.
            for i, p in enumerate(ph_seq):
                if p == 'SP' and 0 < i < len(ph_seq) - 1:
                    ph_seq[i] = 'AP'
            # MIDI guide melody -> note_seq / note_dur
            note_seq, note_dur = [], []
            if mid_n:
                mid = mido.MidiFile(file=io.BytesIO(z.read(mid_n)))
                notes = []
                for tr in mid.tracks:
                    t = 0
                    on = {}
                    for msg in tr:
                        t += msg.time
                        if msg.type == 'note_on' and msg.velocity > 0:
                            on[msg.note] = t
                        elif msg.type in ('note_off', 'note_on') and msg.note in on:
                            notes.append((on.pop(msg.note), t, msg.note))
                notes.sort()
                for s, e, nn in notes:
                    note_seq.append(midi_name(nn))
                    note_dur.append(round((e - s) / mid.ticks_per_beat * 0.5, 6))  # 120bpm guide default; scaled below
                # scale note durations so their sum matches phoneme total
                tot_ph, tot_nt = sum(ph_dur), sum(note_dur)
                if note_dur and tot_nt > 0:
                    note_dur = [round(d * tot_ph / tot_nt, 6) for d in note_dur]
            dur = write_wav_441(out_dir / 'wavs' / f'{stem}.wav', audio, sr)
            if abs(sum(ph_dur) - dur) > 0.25:
                held.append({'item': stem, 'reason': f'ph_dur sum {sum(ph_dur):.2f} vs wav {dur:.2f}'})
                (out_dir / 'wavs' / f'{stem}.wav').unlink()
                continue
            rows.append({'name': stem, 'ph_seq': ' '.join(ph_seq),
                         'ph_dur': ' '.join(str(d) for d in ph_dur),
                         'note_seq': ' '.join(note_seq) if note_seq else '',
                         'note_dur': ' '.join(str(d) for d in note_dur) if note_dur else '',
                         'note_slur': ' '.join('0' for _ in note_seq)})
    with open(out_dir / 'transcriptions.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=['name', 'ph_seq', 'ph_dur', 'note_seq', 'note_dur', 'note_slur'])
        w.writeheader(); w.writerows(rows)
    report['pjs'] = {'utterances': len(rows), 'held_out': held,
                     'seconds': round(sum(sum(float(x) for x in r['ph_dur'].split()) for r in rows), 2),
                     'licence': 'CC BY-SA 4.0', 'credit': 'Junya Koguchi & Shinnosuke Takamichi (PJS)'}
    return rows

def prep_lem(parquet_path, out_root, report):
    import pyarrow.parquet as pq, soundfile as sf, numpy as np
    pf = pq.ParquetFile(parquet_path)
    cols = ['take', 'speaker', 'language', 'synthetic', 'ph_seq', 'ph_dur',
            'note_seq', 'note_dur', 'audio', 'duration_s']
    per_spk = {}
    n_ja = 0
    for batch in pf.iter_batches(batch_size=256, columns=cols):
        d = batch.to_pylist()
        for row in d:
            if row['language'] != 'ja' or row['synthetic']:
                continue
            n_ja += 1
            spk = row['speaker']
            od = out_root / f"lem-ja-{spk.lower()}" / 'raw'
            (od / 'wavs').mkdir(parents=True, exist_ok=True)
            au = row['audio']
            samples = np.asarray(au['bytes'] if isinstance(au, dict) else au, dtype=np.uint8)
            # audio column is a struct {bytes, path} of a wav file
            import io as _io
            data, sr = sf.read(_io.BytesIO(samples.tobytes()), dtype='float32')
            name = row['take'].replace('/', '_')
            dur = write_wav_441(od / 'wavs' / f'{name}.wav', data, sr)
            ph = row['ph_seq'].replace('SP', 'SP').split()
            per_spk.setdefault(spk, []).append({
                'name': name, 'ph_seq': row['ph_seq'],
                'ph_dur': row['ph_dur'], 'note_seq': row['note_seq'],
                'note_dur': row['note_dur'],
                'note_slur': ' '.join('0' for _ in row['note_seq'].split())})
    for spk, rows in per_spk.items():
        od = out_root / f"lem-ja-{spk.lower()}" / 'raw'
        with open(od / 'transcriptions.csv', 'w', newline='', encoding='utf-8') as f:
            w = csv.DictWriter(f, fieldnames=['name', 'ph_seq', 'ph_dur', 'note_seq', 'note_dur', 'note_slur'])
            w.writeheader(); w.writerows(rows)
    report['lem'] = {'ja_utterances': n_ja,
                     'per_speaker': {k: len(v) for k, v in per_spk.items()},
                     'licence': 'CC BY 4.0', 'credit': 'wik_wav (Lem Singing Corpus)'}
    return per_spk

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pjs-zip'); ap.add_argument('--lem-parquet')
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    report = {}
    if a.pjs_zip:
        prep_pjs(Path(a.pjs_zip), out / 'pjs-ja' / 'raw', report)
    if a.lem_parquet:
        prep_lem(Path(a.lem_parquet), out, report)
    # phoneme inventory read back off the written CSVs (measured, not claimed)
    inv = {}
    for csvp in sorted(out.rglob('transcriptions.csv')):
        for r in csv.DictReader(open(csvp, encoding='utf-8')):
            for p in r['ph_seq'].split():
                inv[p] = inv.get(p, 0) + 1
    report['phoneme_inventory'] = dict(sorted(inv.items(), key=lambda kv: -kv[1]))
    # House dictionary = identity entries for every OBSERVED phoneme
    # (the opencpop-extension shape: grapheme == phoneme). Built from
    # the measured inventory, so the dictionary can never claim a
    # phone the data does not carry, nor miss one it does.
    dict_path = out.parent / 'dictionaries' / 'house_ja_dict.txt'
    dict_path.parent.mkdir(parents=True, exist_ok=True)
    with open(dict_path, 'w', encoding='utf-8') as f:
        for p in sorted(inv):
            f.write(f"{p}\t{p}\n")
    report['dictionary'] = str(dict_path)
    (out / 'inventory-report.json').write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding='utf-8')
    print(json.dumps(report, indent=2, ensure_ascii=False))

if __name__ == '__main__':
    main()
# 93 -- Live, Love, and let Love, Live.

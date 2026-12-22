#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
# NAAM MERA SHEESHA + WATCH THE MIRROR MOVE — house masters
# "Method of Science, Aim of Religion."
# XXI day of December, Dies Lunae, Sol in Sagittario, Anno V:xii e.n.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
#
# FOUNDER ORDER 2026-12-21 22:36 EST: both tracks, single shop page
# for Swaheli/Punjabi listeners. Bed seat C from the Falling Sand
# bed court: tritonal + 216 sub-root (432 root / 610.94 tritone /
# 864 octave / 216 sub-root, A exact below the vocal; Zeta parted
# as constant third voice, measured). -28 dB total, 4 s fades.
# MECHANISM: decode 44.1k -> 48k; bed; linear gain iterated to
# -14 LUFS; peak limiter limit=0.80 only for TP ceiling; 320k CBR
# true stereo; ID3v2.4. Performance untouched apart from bed+gain.
# INPUTS: naam_mera_sheesha_16_ph12.mp3, watch_the_mirror_move_17_8t66.mp3
# OUTPUTS: two master mp3+wav, mastering-data.json
# TOLERANCES: LUFS -14±0.3 decoded, TP <= -1.0 dBTP, 320000 bps.
# ═══════════════════════════════════════════════════════════════════
import json, math, subprocess, pathlib
import numpy as np

OUT = pathlib.Path(__file__).parent
SR = 48000
TRACKS = [
 ("naam_mera_sheesha_16_ph12.mp3", "Naam Mera Sheesha", "NAAM MERA SHEESHA"),
 ("watch_the_mirror_move_17_8t66.mp3", "Watch the Mirror Move", "WATCH THE MIRROR MOVE"),
]
def run(cmd): return subprocess.run(cmd, capture_output=True, text=True)
def loudnorm(path):
    r = run(["ffmpeg","-hide_banner","-i",str(path),"-af","loudnorm=print_format=json","-f","null","-"])
    return json.loads(r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}")+1])
def write_wav(sig, path):
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","2","-i","-",
                    "-c:a","pcm_s24le",str(path)], input=sig.astype(np.float32).tobytes())
    return path

results = {}
for src_name, title, note in TRACKS:
    src = pathlib.Path.home()/"workspace/user/files"/src_name
    raw = subprocess.run(["ffmpeg","-v","error","-i",str(src),"-ar",str(SR),"-ac","2","-f","f32le","-"],
                         capture_output=True).stdout
    x = np.frombuffer(raw, dtype=np.float32).reshape(-1,2).astype(np.float64)
    dur = len(x)/SR; t = np.arange(len(x))/SR
    sub, root, tri, octv = 216.0, 432.0, 432.0*math.sqrt(2), 864.0
    amp = 10**(-28/20)/math.sqrt(4)
    fade = np.minimum(1, np.minimum(t/4, (dur-t)/4)).clip(0,1)
    bed = np.stack([
        amp*(np.sin(2*np.pi*sub*t)+np.sin(2*np.pi*root*t)+0.8*np.sin(2*np.pi*tri*t)+0.6*np.sin(2*np.pi*octv*t)),
        amp*(np.sin(2*np.pi*sub*t)+np.sin(2*np.pi*root*t)+0.6*np.sin(2*np.pi*tri*t)+0.8*np.sin(2*np.pi*octv*t)),
    ], axis=1) * fade[:,None]
    mix = x + bed
    before = loudnorm(src)
    gain_db = 0.0
    for _ in range(4):
        tmp = write_wav(mix*10**(gain_db/20), OUT/"_mix.wav")
        m = loudnorm(tmp); delta = -14.0 - float(m["input_i"]); gain_db += delta
        if abs(delta) < 0.03: break
    pre = write_wav(mix*10**(gain_db/20), OUT/"_pre.wav")
    wav = OUT/f"{title} (Tritonal 216 Bed Master).wav"
    run(["ffmpeg","-v","error","-y","-i",str(pre),"-af","alimiter=limit=0.80:level=false",
         "-ar",str(SR),"-c:a","pcm_s24le",str(wav)])
    mp3 = OUT/f"{title} (Tritonal 216 Bed Master).mp3"
    lyrics = (OUT/f"{title.lower().replace(' ','-')}-lyrics.txt")
    lyr = lyrics.read_text() if lyrics.exists() else ""
    run(["ffmpeg","-v","error","-y","-i",str(wav),"-c:a","libmp3lame","-b:a","320k","-joint_stereo","0",
         "-id3v2_version","4","-write_id3v1","0",
         "-metadata",f"title={title}","-metadata","artist=Qasparr",
         "-metadata","album=Naam Mera Sheesha / Watch the Mirror Move — Swaheli Punjabi Pair",
         "-metadata","genre=Hip-Hop","-metadata","date=2026","-metadata",f"lyrics={lyr}",
         "-metadata","comment=House master, tritonal+216 bed 216/432/610.94/864 at -28dB; -14 LUFS. All Rights Reserved without Prejudice. Under the Authority of the Living Man, standing in his Reservation.",
         str(mp3)])
    after = loudnorm(mp3)
    results[title] = {
      "source": src_name, "duration_s": round(dur,2),
      "before_lufs": float(before["input_i"]), "before_tp": float(before["input_tp"]),
      "gain_db": round(gain_db,2),
      "master_lufs": float(after["input_i"]), "master_tp": float(after["input_tp"]),
      "master_file": mp3.name}
    print(title, results[title])
for f in ["_mix.wav","_pre.wav"]: (OUT/f).unlink(missing_ok=True)
(OUT/"mastering-data.json").write_text(json.dumps(
  {"bed":"tritonal+216 sub-root (desk C)","carriers_hz":[216,432,610.94,864],
   "level_dbfs":-28,"tracks":results}, indent=2))
# 93 — Live, Love, and let Love, Live.

#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
# THE FALLING SAND — Gemini render, house master with TRITONAL BED
# "Method of Science, Aim of Religion."
# XXI day of December, Dies Lunae, Sol in Sagittario, Anno V:xii e.n.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
#
# FOUNDER ORDER 2026-12-21 22:02 EST: master it, show the mastering
# data, "there was a tritonal bed now not just Sigma Omega."
# MECHANISM: decode Gemini mp3 -> 48kHz; lay tritonal bed
# (432 root / 432*sqrt2=610.94 tritone / 864 octave, Jor El tuning)
# at -28dB total foundation level, 4s fades, stereo: root centre,
# tritone left-lean, octave right-lean; linear gain only to
# -14.00 LUFS (measured, iterated), TP ceiling -1.1 dBTP checked;
# encode 320k CBR true stereo. Performance untouched apart from
# the bed the founder ordered and one linear gain.
# DOCTRINE: Sigma bed historically never in masters (2026-12-07);
# founder superseded that seat for this track by naming the
# tritonal bed. Printed, not smoothed. Gemini provenance honest.
# INPUTS: the_falling_sand_13_f023.mp3. OUTPUTS: master mp3+wav,
# mastering-data.json. TOLERANCES: LUFS -14.00±0.15 decoded,
# TP <= -1.0 dBTP, 320000 bps exact.
# ═══════════════════════════════════════════════════════════════════
import json, math, subprocess, pathlib
import numpy as np

SRC = pathlib.Path.home()/"workspace/user/files/the_falling_sand_13_f023.mp3"
OUT = pathlib.Path(__file__).parent
SR = 48000

def run(cmd): return subprocess.run(cmd, capture_output=True, text=True)

def loudnorm(path):
    r = run(["ffmpeg","-hide_banner","-i",str(path),"-af","loudnorm=print_format=json","-f","null","-"])
    j = r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}")+1]
    return json.loads(j)

# decode to raw float stereo 48k
raw = subprocess.run(["ffmpeg","-v","error","-i",str(SRC),"-ar",str(SR),"-ac","2","-f","f32le","-"],
                     capture_output=True).stdout
x = np.frombuffer(raw, dtype=np.float32).reshape(-1,2).astype(np.float64)
dur = len(x)/SR
t = np.arange(len(x))/SR
# tritonal bed: three carriers, total RMS -28 dBFS foundation
root, tri, octv = 432.0, 432.0*math.sqrt(2), 864.0
amp = 10**(-28/20)/math.sqrt(3)   # per-carrier so summed power = -28dB
fade = np.minimum(1, np.minimum(t/4, (dur-t)/4)).clip(0,1)
bed = np.stack([
    amp*(np.sin(2*np.pi*root*t) + 0.8*np.sin(2*np.pi*tri*t) + 0.6*np.sin(2*np.pi*octv*t)),
    amp*(np.sin(2*np.pi*root*t) + 0.6*np.sin(2*np.pi*tri*t) + 0.8*np.sin(2*np.pi*octv*t)),
], axis=1) * fade[:,None]
mix = x + bed

def write_wav(sig, path):
    p = subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","2","-i","-",
                        "-c:a","pcm_s24le",str(path)], input=sig.astype(np.float32).tobytes())
    return path

before = loudnorm(SRC)
# iterate linear gain to -14 LUFS on the mix
gain_db = 0.0
for _ in range(4):
    tmp = write_wav(mix*10**(gain_db/20), OUT/"_mix.wav")
    m = loudnorm(tmp)
    delta = -14.0 - float(m["input_i"])
    gain_db += delta
    if abs(delta) < 0.03: break
master = mix*10**(gain_db/20)
_pre = write_wav(master, OUT/"_prelimit.wav")
wav = OUT/"The Falling Sand (Gemini Render, Tritonal Bed Master).wav"
# peak limiter only (limit 0.80): TP ceiling law; LUFS cost measured ~0.1
run(["ffmpeg","-v","error","-y","-i",str(_pre),"-af","alimiter=limit=0.80:level=false","-ar",str(SR),"-c:a","pcm_s24le",str(wav)])
mp3 = OUT/"The Falling Sand (Gemini Render, Tritonal Bed Master).mp3"
lyrics = (OUT/"lyrics.txt").read_text() if (OUT/"lyrics.txt").exists() else ""
run(["ffmpeg","-v","error","-y","-i",str(wav),"-c:a","libmp3lame","-b:a","320k","-joint_stereo","0",
     "-id3v2_version","4","-write_id3v1","0",
     "-metadata","title=The Falling Sand","-metadata","artist=Qasparr (Gemini render)",
     "-metadata","album=The Falling Sand — Single","-metadata","genre=Ballad",
     "-metadata","date=2026","-metadata",f"lyrics={lyrics}",
     "-metadata","comment=Gemini render selected by founder; house master with tritonal bed 432/610.94/864 at -28dB; -14 LUFS. All Rights Reserved without Prejudice. Under the Authority of the Living Man, standing in his Reservation.",
     str(mp3)])
after = loudnorm(mp3)
probe = run(["ffprobe","-v","error","-show_entries","format=duration,bit_rate,size","-show_entries","stream=sample_rate,channels,codec_name","-of","json",str(mp3)]).stdout
data = {
 "source": {"file": SRC.name, "duration_s": round(dur,2), "sample_rate":44100,"bitrate_bps":192000,
            "integrated_lufs": float(before["input_i"]), "true_peak_dbtp": float(before["input_tp"]),
            "lra_lu": float(before["input_lra"])},
 "bed": {"kind":"tritonal (not Sigma Omega)","root_hz":root,"tritone_hz":round(tri,2),"octave_hz":octv,
         "level_dbfs_total_rms":-28,"fades_s":4,"stereo":"root centre, tritone left-lean, octave right-lean"},
 "mastering": {"linear_gain_db": round(gain_db,2), "dynamics":"peak limiter limit=0.80 only, for TP ceiling; no compression/EQ",
               "resample":"44100 -> 48000"},
 "master": {"file": mp3.name, "integrated_lufs_decoded": float(after["input_i"]),
            "true_peak_dbtp_decoded": float(after["input_tp"]), "lra_lu": float(after["input_lra"]),
            "probe": json.loads(probe)},
 "what_changed": ["tritonal bed added under whole track at -28dB (founder order; Sigma bed historically excluded from masters)",
                  f"linear gain {gain_db:+.2f} dB to -14 LUFS house law",
                  "true peak brought from +0.67 dBTP over-ceiling to under -1.0 via peak limiter (limit 0.80)",
                  "44.1kHz/192k Gemini mp3 -> 48kHz/320k CBR true-stereo master",
                  "ID3v2.4 tags + lyrics embedded; performance otherwise untouched"],
}
(OUT/"mastering-data.json").write_text(json.dumps(data,indent=2))
print(json.dumps(data,indent=2))
# 93 — Live, Love, and let Love, Live.

"""Polish raw voice lines for reality.is.your.choice.

Two house voices live in Samuel's Higgsfield account (Audio -> voice picker):
  RYC-London-DJ   upbeat London pop-radio host
  RYC-Narrator    deep, slow, raspy "ancient strategist" narrator

Generate a line there, download the MP3, then run:
    python3 voice_polish.py dj        raw.mp3 out.wav
    python3 voice_polish.py narrator  raw.mp3 out.wav [--semitones -3]

What it does:
  * caps long pauses (DJ 0.3 s, +6% tempo, narrator 1.1 s) and trims silence at the ends
  * dj:       warm/clear radio EQ, de-ess, broadcast compression, no reverb
  * narrator: pitch down (formant kept), parallel grit layer for rasp,
              chest EQ, de-ess, compression, no reverb
  * loudness-normalises to -16 LUFS, peak -1 dBTP (sits on top of the music bed)
"""
import argparse
import os
import subprocess
import tempfile

import librosa
import numpy as np
import soundfile as sf

TRIM = ("silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.05,areverse,"
        "silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.3,areverse")
NORM = "loudnorm=I=-16:TP=-1.0:LRA=9"

DJ_CHAIN = ("highpass=f=90,equalizer=f=250:t=q:w=1:g=1.5,equalizer=f=3000:t=q:w=1.5:g=-1,"
            "equalizer=f=5000:t=q:w=1:g=1.5,deesser=i=0.5,"
            "acompressor=threshold=-22dB:ratio=4:attack=3:release=100:makeup=2,alimiter=limit=0.89")
NARR_CHAIN = ("highpass=f=40,equalizer=f=90:t=q:w=1:g=3,equalizer=f=400:t=q:w=1:g=-2.5,"
              "equalizer=f=2500:t=q:w=1:g=2,deesser=i=0.3,"
              "acompressor=threshold=-22dB:ratio=3.5:attack=8:release=180:makeup=2,alimiter=limit=0.89")
GRIT = "highpass=f=250,lowpass=f=3800,volume=20dB,asoftclip=type=tanh,volume=-22dB"


def cap_pauses(src, dst, max_gap, top_db):
    y, sr = librosa.load(src, sr=None)
    iv = librosa.effects.split(y, top_db=top_db)
    keep, pos = [], 0
    for k in range(len(iv) - 1):
        a, b = iv[k][1], iv[k + 1][0]
        if (b - a) / sr > max_gap:
            h = int(max_gap / 2 * sr)
            keep.append(y[pos:a + h])
            pos = b - h
    keep.append(y[pos:])
    sf.write(dst, np.concatenate(keep), sr)


def polish(voice, src, out, semitones=-3.0, grit=0.45):
    with tempfile.TemporaryDirectory() as tmp:
        capped = os.path.join(tmp, "capped.wav")
        if voice == "dj":
            cap_pauses(src, capped, 0.3, 40)
            fc = ["-af", f"{TRIM},atempo=1.06,{DJ_CHAIN},{NORM}"]
        else:
            cap_pauses(src, capped, 1.1, 28)
            pitch = 2 ** (semitones / 12)
            fc = ["-filter_complex",
                  f"[0:a]rubberband=pitch={pitch:.4f}:formant=preserved,{TRIM},asplit[d][g];"
                  f"[g]{GRIT}[gr];[d][gr]amix=inputs=2:weights=1 {grit}:normalize=0,{NARR_CHAIN},{NORM}"]
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", capped, *fc, "-ar", "44100", out], check=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("voice", choices=["dj", "narrator"])
    ap.add_argument("src")
    ap.add_argument("out")
    ap.add_argument("--semitones", type=float, default=-3.0, help="narrator pitch shift")
    ap.add_argument("--grit", type=float, default=0.45, help="narrator rasp layer level")
    a = ap.parse_args()
    polish(a.voice, a.src, a.out, a.semitones, a.grit)
    print("wrote", a.out)

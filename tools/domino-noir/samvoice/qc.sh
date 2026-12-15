#!/bin/bash
# qc.sh VIDEO -> contact sheet + transcript + loudness
F=$1; K=$(basename $F .mp4); D=/home/user/vc/qc/$K; mkdir -p $D
for t in 0.5 2.5 4.5 6 9 14 20 $(python3 -c "d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $F); print(round(d-3,1), round(d-0.2,1))"); do ffmpeg -v error -y -ss $t -i $F -frames:v 1 -vf scale=216:384 $D/s_$t.png; done
python3 -c "
from PIL import Image; import glob
fs=sorted(glob.glob('$D/s_*.png'),key=lambda f:float(f.split('s_')[-1][:-4])); im=Image.new('RGB',(216*len(fs),384))
[im.paste(Image.open(f),(i*216,0)) for i,f in enumerate(fs)]; im.save('$D/sheet.png')"
ffmpeg -v error -y -i $F -ac 1 -ar 16000 $D/a.wav
/home/user/vc/cbenv/bin/python -c "
from faster_whisper import WhisperModel
m=WhisperModel('small.en',device='cpu',compute_type='int8')
for s in m.transcribe('$D/a.wav')[0]: print(f'{s.start:5.1f}-{s.end:5.1f} {s.text}')" 2>/dev/null
ffmpeg -nostats -i $F -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):" | tail -2 | tr -s ' ' | tr '\n' ' '; echo

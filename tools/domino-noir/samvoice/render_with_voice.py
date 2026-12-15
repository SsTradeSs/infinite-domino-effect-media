"""Render a specs_mix video with pre-made narration lines (e.g. Sam's cloned voice).
usage: python3 render_with_voice.py <key> <dir with vo0.wav..> <out.mp4>"""
import sys, os, shutil, warnings; warnings.filterwarnings('ignore')
DN = '/home/user/sstradess/infinite-domino-effect-media/tools/domino-noir'
sys.path.insert(0, DN); os.chdir(DN)
from kokoro_onnx import Kokoro
import specs_mix as specs
key, src, out = sys.argv[1], sys.argv[2], sys.argv[3]
K = Kokoro('models/kokoro-v1.0.onnx', 'models/voices-v1.0.bin')
date, scenes = specs.V[key]
if scenes[-1]['type'] == 'k_end3': scenes = scenes[:-1]   # cold-open format has its own end card
wd = f'build/{key}_samvoice'
v = specs.VIDEO(key, date, scenes, wd, channel=specs.CHANNEL)
os.makedirs(wd, exist_ok=True)
for i, s in enumerate(v.scenes):
    shutil.copy(f'{src}/vo{i}.wav', f'{wd}/vo{i}.wav')
    open(f'{wd}/vo{i}.wav.txt', 'w').write(f"{v.VOICE}|{v.SPEED}|tight{v.MAXGAP}|{s['say']}")
v.voice(K)
print('starts', [round(x, 2) for x in v.starts], 'total', round(v.total, 2), flush=True)
v.render(out); print('done', out)

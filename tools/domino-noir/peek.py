"""Render a contact sheet of frames at chosen times (no audio, no mp4) to check motion beats.
usage: python3 peek.py <specs module> <key> <t1,t2,...|every:S> [out.png]
  e.g. python3 peek.py specs_test t1_emergency_1000 0,0.3,0.6,1.0,1.5
       python3 peek.py specs_test t1_emergency_1000 every:2"""
import sys, os, importlib, warnings; warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.chdir(HERE)
import skia
from PIL import Image
from noir import NoirVideo
from bp import W, H, FPS
from kokoro_onnx import Kokoro
MODELS = os.environ.get('DN_MODELS', os.path.join(HERE, 'models'))
specs = importlib.import_module(sys.argv[1].replace('.py', ''))
key = sys.argv[2]
date, scenes = specs.V[key]
v = getattr(specs, 'VIDEO', NoirVideo)(key, date, scenes, f'build/{key}', channel=getattr(specs, 'CHANNEL', 'book'))
v.voice(Kokoro(os.path.join(MODELS, 'kokoro-v1.0.onnx'), os.path.join(MODELS, 'voices-v1.0.bin')))
arg = sys.argv[3]
ts = [i * float(arg[6:]) for i in range(int(v.total / float(arg[6:])) + 1)] if arg.startswith('every:') else [float(x) for x in arg.split(',')]
out = sys.argv[4] if len(sys.argv) > 4 else f'build/{key}/peek.png'
surf = skia.Surface(W, H); ims = []
for t in ts:
    v.frame(surf.getCanvas(), int(t * FPS))
    ims.append(Image.fromarray(surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[:, :, :3]).resize((360, 640)))
per = 6
rows = (len(ims) + per - 1) // per
sheet = Image.new('RGB', (360 * min(per, len(ims)), 640 * rows))
for i, im in enumerate(ims): sheet.paste(im, ((i % per) * 360, (i // per) * 640))
sheet.save(out)
print(key, 'total', round(v.total, 2), 's ·', [f'{s:.2f}' for s in v.starts], '->', out)

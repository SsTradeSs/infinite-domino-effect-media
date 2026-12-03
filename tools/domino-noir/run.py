"""Domino Noir renderer.
usage: python3 run.py <specs module> stills|render <key[,key]|all>
  e.g. python3 run.py specs_reality stills all
       python3 run.py specs_reality render ryc_001_the_box
Stills write build/<key>/sheet_N.png contact sheets; render writes out/<key>.mp4 (1080x1920, 30fps, H.264 + AAC)."""
import sys, os, importlib, warnings; warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.chdir(HERE)
from noir import NoirVideo
from kokoro_onnx import Kokoro
MODELS = os.environ.get('DN_MODELS', os.path.join(HERE, 'models'))
K = Kokoro(os.path.join(MODELS, 'kokoro-v1.0.onnx'), os.path.join(MODELS, 'voices-v1.0.bin'))
specs = importlib.import_module(sys.argv[1].replace('.py', ''))
V, CH = specs.V, getattr(specs, 'CHANNEL', 'book')
VideoCls = getattr(specs, 'VIDEO', NoirVideo)   # specs may choose another renderer (e.g. wow.TableVideo)
mode = sys.argv[2]
keys = sys.argv[3].split(',') if len(sys.argv) > 3 and sys.argv[3] != 'all' else list(V)
os.makedirs('out', exist_ok=True)
for key in keys:
    date, scenes = V[key]
    v = VideoCls(key, date, scenes, f'build/{key}', channel=CH); v.voice(K)
    if mode == 'stills':
        ts = []
        for i in range(len(scenes)): ts += [v.starts[i] + v.durs[i] * 0.35, v.starts[i] + v.durs[i] * 0.85]
        v.render(None, stills=ts)
        from PIL import Image
        ims = [Image.open(f'build/{key}/still_{t:.1f}.png').convert('RGB').resize((360, 640)) for t in ts]
        per = 6
        for p in range(0, len(ims), per):
            sh = Image.new('RGB', (360 * per, 640))
            for i, im in enumerate(ims[p:p + per]): sh.paste(im, (i * 360, 0))
            sh.save(f'build/{key}/sheet_{p // per}.png')
        print(key, round(v.total, 1), 's ·', len(scenes), 'scenes ·', (len(ims) + per - 1) // per, 'sheets')
    else:
        v.render(f'out/{key}.mp4'); print('done', key, round(v.total, 1), flush=True)

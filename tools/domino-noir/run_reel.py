"""Render Reel-cut videos (layer 3).
usage: python3 run_reel.py [specs_reel] stills|render|check <key[,key]|all>
  check   — confirms each video's beats join to the same words as its take transcript source text
  stills  — build/<key>/sheet_N.png contact sheets (two frames a beat)
  render  — out/reel/<key>.mp4 (1080x1920, 30 fps, H.264 + AAC)"""
import sys, os, importlib, re, warnings; warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.chdir(HERE)
from reel import ReelVideo

args = sys.argv[1:]
mod = args.pop(0) if args and args[0].startswith('specs') else 'specs_reel'
specs = importlib.import_module(mod.replace('.py', ''))
mode = args[0]; keys = args[1].split(',') if len(args) > 1 and args[1] != 'all' else list(specs.V)
os.makedirs('out/reel', exist_ok=True)

def words(s): return [re.sub(r"[^a-z0-9']", '', w.lower()) for w in re.split(r"[\s\-—]+", s) if re.sub(r"[^a-z0-9']", '', w.lower())]

for key in keys:
    date, beats = specs.V[key]
    if mode == 'check':
        src = f'/home/claude/hf_raw/script_{key}.txt'
        if os.path.exists(src):
            a, b = words(' '.join(x['say'] for x in beats)), words(open(src).read())
            print(key, 'OK' if a == b else f'MISMATCH ({len(a)} vs {len(b)} words)', len(beats), 'beats')
        continue
    v = ReelVideo(key, date, beats, f'build/reel_{key}', channel=specs.CHANNEL); v.voice()
    if mode == 'stills':
        ts = []
        for i in range(len(beats)): ts += [v.starts[i] + v.durs[i] * 0.3, v.starts[i] + v.durs[i] * 0.85]
        v.render(None, stills=ts)
        from PIL import Image
        ims = [Image.open(f'{v.wd}/still_{t:.1f}.png').convert('RGB').resize((270, 480)) for t in ts]
        per = 8
        for p in range(0, len(ims), per):
            sh = Image.new('RGB', (270 * per, 480))
            for i, im in enumerate(ims[p:p + per]): sh.paste(im, (i * 270, 0))
            sh.save(f'{v.wd}/sheet_{p // per}.png')
        print(key, round(v.total, 1), 's ·', len(beats), 'beats ·', (len(ims) + per - 1) // per, 'sheets', flush=True)
    else:
        v.render(f'out/reel/{key}.mp4'); print('done', key, round(v.total, 1), flush=True)

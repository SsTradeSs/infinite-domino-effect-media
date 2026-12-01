import sys, os, warnings; warnings.filterwarnings('ignore')
sys.path.insert(0, '/home/claude/work/blueprint')
from bp import Video
from specs import V
from kokoro_onnx import Kokoro
K = Kokoro('/home/claude/work/kokoro-v1.0.onnx', '/home/claude/work/voices-v1.0.bin')
keys = sys.argv[2].split(',') if len(sys.argv) > 2 and sys.argv[2] != 'all' else list(V)
mode = sys.argv[1]   # stills | render
os.makedirs('out', exist_ok=True)
for key in keys:
    date, scenes = V[key]
    v = Video(key, date, scenes, f'build/{key}'); v.voice(K)
    if mode == 'stills':
        ts = [v.starts[i] + v.durs[i] * 0.8 for i in range(len(scenes))]
        v.render(None, stills=ts)
        from PIL import Image
        ims = [Image.open(f'build/{key}/still_{t:.1f}.png').convert('RGB').resize((270, 480)) for t in ts]
        sh = Image.new('RGB', (270 * len(ims), 480))
        for i, im in enumerate(ims): sh.paste(im, (i * 270, 0))
        sh.save(f'build/{key}/sheet.png')
        print(key, round(v.total, 1), 'scenes', len(scenes))
    else:
        v.render(f'out/{key}.mp4'); print('done', key, round(v.total, 1), flush=True)

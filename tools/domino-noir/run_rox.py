"""Rox test reel: ReelVideo + big burned-in captions timed to her words (sound-off viewers).
Swears are masked on screen and drawn red; captions are skipped on 'word' beats (their big text already says it).
usage: python3 run_rox.py stills|render <key>"""
import sys, os, re, warnings; warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.chdir(HERE)
import skia
from reel import ReelVideo
from bp import WHITE, RED, FPS, font, paint, ramp, eout
import specs_rox as specs

MASK = {'fucking': 'F*CKING', 'fuck': 'F*CK', 'fucked': 'F*CKED', 'shit': 'SH*T'}
SPIKE = {'fucking', 'fuck', 'fucked', 'shit', 'wanker', 'twat', 'pathetic', 'bollocks'}

class RoxVideo(ReelVideo):
    CAP_Y = 1450; SKIP = {'word'}
    def voice(self, K=None):
        super().voice(K)
        self.caps = []
        for w in self.words:
            t = self.HEAD + w['start']
            bi = max(k for k in range(len(self.starts)) if self.starts[k] <= t + self.EARLY)
            if self.scenes[bi]['type'] in self.SKIP: continue
            raw = re.sub(r"[^a-z']", '', w['w'].lower()); shown = w['w'].upper()
            for k, v in MASK.items():
                if raw == k: shown = re.sub(k.upper(), v, shown)
            self.caps.append((t, (bi, w.get('chunk', 0)), shown, RED if raw in SPIKE else WHITE))
    def frame(self, c, fi):
        super().frame(c, fi); self.draw_caption(c, fi / FPS)
    def draw_caption(self, c, T):
        shown = [x for x in self.caps if x[0] <= T]
        if not shown: return
        cid = shown[-1][1]; si = cid[0]
        if T > self.starts[si] + self.durs[si] - 0.05 or T > shown[-1][0] + 2.2: return
        allw = [x for x in self.caps if x[1] == cid]; words = [x for x in shown if x[1] == cid]
        size = 70
        while True:
            f = font('Black', size); sp = f.measureText(' ')
            total = sum(f.measureText(w) for _, _, w, _ in allw) + sp * (len(allw) - 1)
            if total < 960 or size < 40: break
            size -= 2
        x = 540 - total / 2
        for (ts, _, w, cl) in words:
            a = ramp(T, ts, ts + 0.06); s = 1 + 0.1 * (1 - eout(ramp(T, ts, ts + 0.12)))
            ww = f.measureText(w)
            c.save(); c.translate(x + ww / 2, self.CAP_Y); c.scale(s, s); c.translate(-(x + ww / 2), -self.CAP_Y)
            ol = skia.Paint(AntiAlias=True, Color=skia.Color(0, 0, 0, int(255 * a)), Style=skia.Paint.kStroke_Style, StrokeWidth=10, StrokeJoin=skia.Paint.kRound_Join)
            c.drawString(w, x, self.CAP_Y, f, ol)
            c.drawString(w, x, self.CAP_Y, f, paint(cl, a, fill=True))
            c.restore(); x += ww + sp

mode, key = sys.argv[1], sys.argv[2]
date, beats = specs.V[key]
os.makedirs('out/reel', exist_ok=True)
v = RoxVideo(key, date, beats, f'build/reel_{key}', channel=specs.CHANNEL); v.voice()
if mode == 'stills':
    ts = []
    for i in range(len(beats)): ts += [v.starts[i] + v.durs[i] * 0.35, v.starts[i] + v.durs[i] * 0.8]
    v.render(None, stills=ts)
    from PIL import Image
    ims = [Image.open(f'{v.wd}/still_{t:.1f}.png').convert('RGB').resize((270, 480)) for t in ts]
    per = 9
    for p in range(0, len(ims), per):
        sh = Image.new('RGB', (270 * per, 480))
        for i, im in enumerate(ims[p:p + per]): sh.paste(im, (i * 270, 0))
        sh.save(f'{v.wd}/sheet_{p // per}.png')
    print(key, round(v.total, 1), 's')
else:
    v.render(f'out/reel/{key}.mp4'); print('done', key, round(v.total, 1))

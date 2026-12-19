"""Pilot 1 compose: retime the rendered 3D frames to Sam's approved one-take narration,
add word captions, domino taps, end card. Audio is never retimed; only the picture is.

usage: python compose.py OUT.mp4
"""
import json, os, re, subprocess, sys
import numpy as np
from scipy.interpolate import PchipInterpolator
from PIL import Image, ImageDraw, ImageFont

FPS = 30
A = 0.40                       # narration starts here in the video
NARR = '/home/user/vc/nat/p1turbo/narration_full.wav'
WORDS = json.load(open('/home/user/vc/nat/p1turbo/words_med.json'))
SRC = '/home/user/p1c/src30'   # 30 fps smoothed source frames, s00001.jpg = old t 0
FONT = '/home/user/infinite-domino-effect-media/tools/domino-noir/assets/fonts/'
SCRIPT = ("Every week I get a letter marked Open Immediately. Car payment. Insurance. I know I owe it. "
          "But nobody prints what it really costs. Every payment knocks into something else: groceries, "
          "a night out, savings, a first home. I call it the Infinite Domino Effect, when paying for today "
          "uses up tomorrow. I'm a finance student at Aurora University, and I wrote the book on it. "
          "The Infinite Domino Effect. Link in bio.")
END = 28.6                     # video length

# (old scene time the frames were rendered for, new time on the narration) - every story beat on its word
ANCH = [(0.0, 0.0), (1.2, 1.2),                      # envelope slides in at 1x
        (4.20, 3.36), (4.25, 3.41), (4.55, 3.71),    # cut to row; CAR PAYMENT set down on "Car"
        (5.82, 4.34), (6.12, 4.64),                  # INSURANCE on "Insurance"
        (6.60, 5.26), (6.95, 5.61),                  # amber warning on "I know I owe it"
        (8.06, 6.52), (9.12, 7.58),                  # hidden costs print on "But nobody prints"
        (9.60, 8.60),                                # cut to follow, in the pause before "Every payment"
        (10.45, 9.84), (11.97, 11.56), (12.73, 12.28), (13.49, 13.24), (14.25, 13.98),  # each domino on its word
        (15.01, 14.62),                              # book falls
        (15.40, 14.98),                              # cut to wide on "I call it"
        (18.30, 17.00), (18.58, 17.26), (19.58, 18.26),  # house shot; home slides away on "when paying"
        (20.90, 19.80),                              # cut to the book on "I'm a finance student"
        (21.32, 20.20), (21.82, 20.70),              # notebook slides in
        (23.50, 22.45), (24.10, 23.05),              # book glow on "and I wrote the book"
        (25.30, 24.04),                              # cover title on "The Infinite Domino Effect"
        (27.50, 25.98),                              # end card on "Link in bio"
        (31.0 - 1 / 30, END)]
old_of_new = PchipInterpolator([n for o, n in ANCH], [o for o, n in ANCH])
new_grid = np.linspace(0, END, 4000); old_grid = old_of_new(new_grid)
new_of_old = lambda o: float(np.interp(o, old_grid, new_grid))

def speeds():
    sp = np.gradient(old_grid, new_grid)
    return float(sp.min()), float(sp.max())

# ---------------------------------------------------------------- captions
toks = SCRIPT.split(); assert len(toks) == len(WORDS)
words = [(w[0] + A, w[1] + A, t) for w, t in zip(WORDS, toks)]
chunks, cur = [], []
for w in words:
    cur.append(w)
    if re.search(r'[.,:]$', w[2]) or len(cur) == 3:
        chunks.append(cur); cur = []
if cur: chunks.append(cur)
F_CAP = ImageFont.truetype(FONT + 'Inter-ExtraBold.otf', 74)
CAP_Y = 1320                   # inside the safe zone (y 270-1370)

def caption(img, t):
    if t >= 25.98 - 0.05: return
    live = None
    for i, c in enumerate(chunks):
        start = c[0][0] - 0.05
        stop = chunks[i + 1][0][0] - 0.05 if i + 1 < len(chunks) else c[-1][1] + 0.3
        stop = min(stop, c[-1][1] + 0.6)
        if start <= t < stop: live = c
    if not live: return
    d = ImageDraw.Draw(img)
    parts = [w[2] for w in live]
    space = d.textlength(' ', font=F_CAP)
    widths = [d.textlength(p, font=F_CAP) for p in parts]
    x = (1080 - (sum(widths) + space * (len(parts) - 1))) / 2
    for w, p, wd in zip(live, parts, widths):
        on = w[0] - 0.05 <= t
        d.text((x, CAP_Y), p, font=F_CAP, fill=(255, 255, 255) if on else (190, 186, 180),
               stroke_width=7, stroke_fill=(15, 12, 10), anchor='lm')
        x += wd + space

# ---------------------------------------------------------------- end card (over the cover close-up)
F_BIG = ImageFont.truetype(FONT + 'Inter-Black.otf', 92)
F_MID = ImageFont.truetype(FONT + 'Inter-Bold.otf', 46)
F_SM = ImageFont.truetype(FONT + 'Inter-Medium.otf', 40)
def endcard(img, t):
    t0 = 25.98
    if t < t0: return
    a = min(1.0, (t - t0) / 0.25)
    ov = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.rounded_rectangle((90, 270, 990, 535), 36, fill=(20, 16, 14, int(215 * a)))
    d.text((540, 320), 'OUT NOW', font=F_MID, fill=(232, 160, 90, int(255 * a)), anchor='mm')
    d.text((540, 408), 'Link in bio', font=F_BIG, fill=(255, 255, 255, int(255 * a)), anchor='mm')
    d.text((540, 492), 'Paperback · Hardcover · Kindle', font=F_SM, fill=(225, 220, 210, int(255 * a)), anchor='mm')
    d.text((540, 1250), 'Education, not financial advice', font=F_SM, fill=(255, 255, 255, int(200 * a)),
           stroke_width=3, stroke_fill=(15, 12, 10, int(200 * a)), anchor='mm')
    img.alpha_composite(ov)

# ---------------------------------------------------------------- domino taps (synthesized wood knocks)
def taps(path):
    sr = 48000; n = int((END + 0.5) * sr); y = np.zeros(n)
    rng = np.random.default_rng(7)
    ep = json.load(open('/home/user/w4/tools/domino-house/episodes.json'))['pilot1']
    f0, dt = ep['beats']['chain_start'], ep['fall_dt']
    hits = [f0 + i * dt + 0.42 for i in range(len(ep['chain']))] + [f0 + len(ep['chain']) * dt + 0.45]
    for k, h in enumerate(hits):
        t = new_of_old(h); i = int(t * sr); L = int(0.09 * sr)
        tt = np.arange(L) / sr
        body = np.sin(2 * np.pi * (950 - 120 * (k == len(hits) - 1) * 4) * tt) * np.exp(-tt * 55)
        click = rng.standard_normal(L) * np.exp(-tt * 260)
        s = 0.6 * body + 0.4 * click
        y[i:i + L] += s * (0.20 if k < len(hits) - 1 else 0.30)
    import soundfile as sf
    sf.write(path, y.astype(np.float32), sr)
    return [round(new_of_old(h), 2) for h in hits]

if __name__ == '__main__':
    out = sys.argv[1]
    print('speed range (old s per new s):', speeds())
    hit_times = taps('/home/user/p1c/taps.wav'); print('taps at', hit_times)
    nsrc = len([f for f in os.listdir(SRC) if f.endswith('.jpg')])
    nframes = int(round(END * FPS))
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920',
                            '-r', str(FPS), '-i', '-', '-i', NARR, '-i', '/home/user/p1c/taps.wav',
                            '-filter_complex', f'[1:a]volume=8.3dB,alimiter=limit=0.79:attack=3:release=60:level=disabled,adelay={int(A*1000)}:all=1,apad[v];[2:a]volume=1.0[t];'
                            f'[v][t]amix=inputs=2:normalize=0:duration=first,atrim=0:{END},'
                            f'afade=t=out:st={END-0.3}:d=0.3[a]',
                            '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20',
                            '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart',
                            out], stdin=subprocess.PIPE)
    for k in range(nframes):
        t = k / FPS
        o = float(old_of_new(t)); idx = min(nsrc - 1, max(0, int(round(o * FPS))))
        img = Image.open(f'{SRC}/s{idx + 1:05d}.jpg').convert('RGBA')
        caption(img, t); endcard(img, t)
        enc.stdin.write(img.convert('RGB').tobytes())
    enc.stdin.close(); enc.wait()
    print('frames', nframes, 'src', nsrc)

"""Kitchen Table: a warm, tactile visual language for the book account (test series, Dec 2026).

Everything lives on one cream paper tabletop lit from the upper left, the same world as the book cover:
ivory dominoes with real pips, thermal receipts, sticky notes, coins, a phone, a pump's rolling price
wheels. Objects cast soft shadows and drop in with weight. Ink type (Inter Black) carries the numbers, a
serif italic carries the author's own voice, and captions are inked with highlighter swipes on keywords.
Scenes hand off with a vertical whip pan across the table (motion-blurred) or a hard match cut.

Built on noir.py / bp.py (voice, caption timing, ffmpeg). Scene types are registered with a `k_` prefix.
See README section 12 and specs_test.py."""
import math, random, os
import numpy as np, skia, soundfile as sf
import bp, noir
from bp import W, H, FPS, clamp, ease, eout, ramp, TF, COVER
from noir import NoirVideo

HERE = os.path.dirname(os.path.abspath(__file__))
_FD = os.path.join(HERE, 'assets/fonts/')
FONTS = dict(TF)
for _k, _f in [('Mono', 'DejaVuSansMono.ttf'), ('MonoB', 'DejaVuSansMono-Bold.ttf'), ('SerifI', 'LiberationSerif-Italic.ttf'),
               ('SerifB', 'LiberationSerif-Bold.ttf'), ('SerifBI', 'LiberationSerif-BoldItalic.ttf')]:
    FONTS[_k] = skia.Typeface.MakeFromFile(_FD + _f) if os.path.exists(_FD + _f) else TF['Bold']

# ---------------------------------------------------------------- palette (warm paper world)
PAPER = (0.925, 0.898, 0.848)
INK = (0.13, 0.12, 0.11)
INK2 = (0.43, 0.40, 0.36)
RED = (0.72, 0.17, 0.14)
GREEN = (0.15, 0.49, 0.29)
AMBER = (0.86, 0.56, 0.10)
BLUE = (0.15, 0.36, 0.64)
IVORY = (0.968, 0.950, 0.905)
IVORY_D = (0.86, 0.83, 0.76)
RECEIPT = (0.988, 0.985, 0.975)
STICKY = (0.99, 0.87, 0.43)
SHADOW = (0.24, 0.16, 0.09)
HL = {'R': (0.98, 0.55, 0.48), 'G': (0.56, 0.86, 0.58), 'A': (1.0, 0.84, 0.30), 'B': (0.58, 0.78, 1.0)}
_CODE = {v: k for k, v in bp.COL.items()}
CL = {'R': RED, 'G': GREEN, 'A': AMBER, 'B': BLUE, 'W': INK, 'I': INK}

# ---------------------------------------------------------------- primitives
def F(face, size): return skia.Font(FONTS[face], size)

def pt(cl, a=1., fill=True, w=3., blur=0):
    p = skia.Paint(AntiAlias=True, Color4f=skia.Color4f(*cl, clamp(a)))
    p.setStyle(skia.Paint.kFill_Style if fill else skia.Paint.kStroke_Style)
    p.setStrokeWidth(w); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p

def tw(s, size, face='Black', track=0.):
    f = F(face, size)
    return sum(f.measureText(ch) for ch in s) + track * (len(s) - 1) if track else f.measureText(s)

def tx(c, s, x, y, size, cl=INK, a=1., face='Black', align='left', track=0.):
    if a <= 0 or not s: return
    f = F(face, size); p = pt(cl, a)
    total = tw(s, size, face, track)
    x0 = x - (total / 2 if align == 'center' else total if align == 'right' else 0)
    if track:
        for ch in s: c.drawString(ch, x0, y, f, p); x0 += f.measureText(ch) + track
    else: c.drawString(s, x0, y, f, p)

def wrap(s, size, maxw, face='Black', track=0.):
    out, cur = [], ''
    for word in s.split():
        t = (cur + ' ' + word).strip()
        if tw(t, size, face, track) > maxw and cur: out.append(cur); cur = word
        else: cur = t
    if cur: out.append(cur)
    return out

def mix(a, b, k): return tuple(a[i] * (1 - k) + b[i] * k for i in range(3))

def vt(P, f):
    """Scene time at fraction f of this scene's voice line."""
    return TableVideo.LEAD + f * P.get('_vo', 3.0)

def rr(l, t, r, b, rad): return skia.RRect.MakeRectXY(skia.Rect(l, t, r, b), rad, rad)

def shadow(c, shape, lift=1., a=1.):
    """Two-layer soft shadow (contact + ambient) for an RRect or Path; light from the upper left."""
    draw = c.drawRRect if isinstance(shape, skia.RRect) else c.drawPath
    c.save(); c.translate(1 + 1.5 * lift, 2 + 2.5 * lift); draw(shape, pt(SHADOW, 0.20 * a, blur=2 + 1.5 * lift)); c.restore()
    c.save(); c.translate(8 * lift, 15 * lift); draw(shape, pt(SHADOW, 0.15 * a, blur=8 + 11 * lift)); c.restore()

def marker(c, pts, cl=RED, k=1., w=12, a=0.85):
    """Hand-drawn marker stroke along points, drawn on by k."""
    if k <= 0.002: return
    p = skia.Path(); p.moveTo(*pts[0])
    for i in range(1, len(pts)):
        if i + 1 < len(pts):
            mx, my = (pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2
            p.quadTo(pts[i][0], pts[i][1], mx, my)
        else: p.lineTo(*pts[i])
    q = pt(cl, a, False, w)
    if k < 1:
        pe = skia.TrimPathEffect.Make(0, max(k, 1e-3))
        if pe is not None: q.setPathEffect(pe)
    c.drawPath(p, q)

def strike(c, x0, x1, y, k, cl=RED, w=13, seed=1):
    rng = random.Random(seed)
    pts = [(x0 + (x1 - x0) * i / 6, y + rng.uniform(-5, 5) - 4 * i / 6) for i in range(7)]
    marker(c, pts, cl, k, w)

def sticky(c, cx, cy, w, h, rot, lines, a=1., size=40, face='SerifBI', head=None, lift=1., cl=STICKY, tcol=INK):
    if a <= 0: return
    c.save(); c.translate(cx, cy); c.rotate(rot)
    s = 1 + 0.12 * (lift - 1); c.scale(s, s)
    if a < 1: c.saveLayerAlpha(None, int(255 * a))
    r = rr(-w / 2, -h / 2, w / 2, h / 2, 3)
    shadow(c, r, lift)
    c.drawRRect(r, pt(cl))
    g = skia.GradientShader.MakeLinear([(0, -h / 2), (0, -h / 2 + 46)], [skia.Color4f(0, 0, 0, 0.06).toColor(), skia.Color4f(0, 0, 0, 0).toColor()])
    c.drawRect(skia.Rect(-w / 2, -h / 2, w / 2, -h / 2 + 46), skia.Paint(Shader=g))
    y = -h / 2 + 62
    if head: tx(c, head, -w / 2 + 30, y - 6, 22, INK2, 1, 'Bold', track=2); y += 44
    for ln in lines:
        tx(c, ln, -w / 2 + 30, y, size, tcol, 1, face); y += size * 1.16
    if a < 1: c.restore()
    c.restore()

def tag(c, cx, cy, lines, a=1., rot=0., w=None, size=28, cl=INK, lift=1., under=0., ucol=RED, check=0.):
    """Small paper label lying on the table."""
    if a <= 0: return
    w = w or max(tw(l, size, 'ExtraBold', 1) for l in lines) + 44
    h = 26 + len(lines) * size * 1.18
    c.save(); c.translate(cx, cy - 30 * (1 - a)); c.rotate(rot)
    if a < 1: c.saveLayerAlpha(None, int(255 * a))
    r = rr(-w / 2, -h / 2, w / 2, h / 2, 4); shadow(c, r, lift); c.drawRRect(r, pt(RECEIPT))
    for j, ln in enumerate(lines):
        y = -h / 2 + 13 + size * 0.95 + j * size * 1.18
        if under > 0 and j == len(lines) - 1:
            lw = tw(ln, size, 'ExtraBold', 1)
            marker(c, [(-lw / 2 - 6, y + 8), (lw / 2 + 6, y + 5)], ucol, under, 9, 0.8)
        tx(c, ln, 0, y, size, cl, 1, 'ExtraBold', 'center', track=1)
    if check > 0:
        marker(c, [(w / 2 + 2, -6), (w / 2 + 14, 8), (w / 2 + 36, -22)], GREEN, check, 7, 0.95)
    if a < 1: c.restore()
    c.restore()

def stamp(c, s, x, y, t, t0, cl=RED, size=44, rot=-8):
    a = ramp(t, t0, t0 + 0.08)
    if a <= 0: return
    sc = 1 + 0.6 * (1 - eout(ramp(t, t0, t0 + 0.16)))
    w_ = tw(s, size, 'Black', 4) + 44
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    c.saveLayerAlpha(None, int(255 * a * 0.88))
    c.drawRRect(rr(-w_ / 2, -size * 0.95, w_ / 2, size * 0.55, 8), pt(cl, 1, False, 5))
    tx(c, s, 0, size * 0.2, size, cl, 1, 'Black', 'center', track=4)
    # worn ink: knock a few specks out
    rng = random.Random(len(s))
    for _ in range(18):
        c.drawCircle(rng.uniform(-w_ / 2, w_ / 2), rng.uniform(-size, size * 0.5), rng.uniform(1, 3.2),
                     skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kDstOut, Color=skia.ColorBLACK))
    c.restore(); c.restore()

def source(c, s, y, a=1., x=540, cl=INK2):
    for i, ln in enumerate(wrap(s.upper(), 19, 880, 'SemiBold', 2)):
        tx(c, ln, x, y + i * 27, 19, cl, a * 0.95, 'SemiBold', 'center', track=2)

def title(c, lines, y, size, a=1., cl=INK, step=None, face='Black', track=0, x=540, align='center'):
    step = step or size * 1.02
    for i, ln in enumerate(lines):
        aa = a if not isinstance(a, (list, tuple)) else a[i]
        tx(c, ln, x, y + i * step, size, cl if not isinstance(cl, list) else cl[i], aa, face, align, track)

# ---------------------------------------------------------------- dominoes
PIPS = {0: [], 1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
        5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}

def _face(c, l, t, w, h, pips, pipcol=INK, light=1.0, tint=0.):
    """Ivory domino face in local rect (l, t, w, h). tint blends the ivory toward the cover red."""
    rad = w * 0.14
    c0, c1 = mix(IVORY, (1, 1, 1), 0.3 * light), mix(IVORY_D, IVORY, 0.35 * light)
    if tint > 0: c0, c1 = mix(c0, (0.86, 0.36, 0.31), tint), mix(c1, (0.70, 0.22, 0.18), tint)
    g = skia.GradientShader.MakeLinear([(l, t), (l + w, t + h)], [skia.Color4f(*c0, 1).toColor(), skia.Color4f(*c1, 1).toColor()])
    c.drawRRect(rr(l, t, l + w, t + h, rad), skia.Paint(AntiAlias=True, Shader=g))
    c.drawRRect(rr(l, t, l + w, t + h, rad), pt((0.55, 0.50, 0.42), 0.55, False, max(1.2, w * 0.025)))
    c.drawRRect(rr(l + w * 0.06, t + w * 0.06, l + w * 0.94, t + h - w * 0.06, rad * 0.8), pt((1, 1, 1), 0.35, False, max(1, w * 0.02)))
    my = t + h / 2
    c.drawLine(l + w * 0.18, my, l + w * 0.82, my, pt((0.40, 0.36, 0.30), 0.85, False, max(1.5, w * 0.035)))
    c.drawLine(l + w * 0.18, my + max(1.5, w * 0.03), l + w * 0.82, my + max(1.5, w * 0.03), pt((1, 1, 1), 0.6, False, max(1, w * 0.02)))
    r = w * 0.075
    for half, n in enumerate(pips):
        cy = t + h * (0.25 + 0.5 * half); cx = l + w / 2
        for (px, py) in PIPS[n]:
            x, y = cx + px * w * 0.26, cy + py * h * 0.13
            c.drawCircle(x, y, r, pt(pipcol))
            c.drawCircle(x + r * 0.25, y + r * 0.3, r * 0.45, pt((1, 1, 1), 0.18))

def dom_side(c, x, base, w, h, ang, pips=(3, 5), a=1., pipcol=INK):
    """Side view (cover style): domino standing on the floor at base, tipping right by ang degrees about its right foot."""
    if a <= 0: return
    if a < 1: c.saveLayerAlpha(None, int(255 * a))
    s = math.sin(math.radians(ang))
    c.drawOval(skia.Rect(x - 8, base - 7, x + w + h * s + 18, base + 9), pt(SHADOW, 0.30, blur=7))
    c.drawOval(skia.Rect(x + w * 0.2, base - 3, x + w + h * s * 0.9, base + 4), pt(SHADOW, 0.35, blur=2.5))
    c.save(); c.rotate(ang, x + w, base)
    _face(c, x, base - h, w, h, pips, pipcol, light=1 - 0.4 * s)
    c.restore()
    if a < 1: c.restore()

def dom_top(c, x, y, dirdeg, w, d, h, ang, pips=(2, 4), pipcol=INK):
    """Top-down: a domino standing at (x, y), face width w, thickness d, height h, falling toward dirdeg by ang degrees."""
    a = math.radians(ang)
    L = d * math.cos(a) + h * math.sin(a)
    hs = h * math.cos(a) + d * math.sin(a)
    c.save(); c.translate(x, y)
    # cast shadow (light upper-left) – offset in screen space before rotating
    c.save(); c.translate(0.20 * hs, 0.30 * hs); c.rotate(dirdeg)
    c.drawRRect(rr(-d / 2, -w / 2, -d / 2 + L, w / 2, 5), pt(SHADOW, 0.34, blur=3 + 0.04 * hs)); c.restore()
    c.save(); c.translate(2, 3); c.rotate(dirdeg)
    c.drawRRect(rr(-d / 2, -w / 2, -d / 2 + L, w / 2, 5), pt(SHADOW, 0.30, blur=2)); c.restore()
    c.rotate(dirdeg)
    fl = h * math.sin(a)
    if fl > 2:   # face, foreshortened along the fall direction
        c.save(); c.translate(-d / 2 + d * math.cos(a), 0); c.scale(fl / h, 1); c.rotate(-90)
        _face(c, -w / 2, 0, w, h, pips, pipcol, light=1); c.restore()
    # top end (the narrow side you see from above while it stands)
    ex = -d / 2 + fl
    g = skia.GradientShader.MakeLinear([(ex, 0), (ex + d * math.cos(a) + 0.01, 0)], [skia.Color4f(*IVORY, 1).toColor(), skia.Color4f(*IVORY_D, 1).toColor()])
    if d * math.cos(a) > 0.6:
        c.drawRRect(rr(ex, -w / 2, ex + d * math.cos(a), w / 2, 4), skia.Paint(AntiAlias=True, Shader=g))
        c.drawRRect(rr(ex, -w / 2, ex + d * math.cos(a), w / 2, 4), pt((0.38, 0.33, 0.27), 0.75, False, 1.8))
        c.drawLine(ex + d * math.cos(a) / 2, -w / 2 + 6, ex + d * math.cos(a) / 2, w / 2 - 6, pt((0.5, 0.45, 0.38), 0.35, False, 1.2))
    c.restore()

def coin_side(c, cx, y, w=86, th=12, a=1.):
    """One coin seen edge-on, bottom at y."""
    if a <= 0: return
    r = rr(cx - w / 2, y - th, cx + w / 2, y, th / 2)
    g = skia.GradientShader.MakeLinear([(cx - w / 2, 0), (cx + w / 2, 0)],
                                       [skia.Color4f(0.62, 0.62, 0.60, a).toColor(), skia.Color4f(0.92, 0.92, 0.90, a).toColor(), skia.Color4f(0.55, 0.55, 0.53, a).toColor()], [0, 0.35, 1])
    c.drawRRect(r, skia.Paint(AntiAlias=True, Shader=g))
    for i in range(14):
        xx = cx - w / 2 + 6 + i * (w - 12) / 13
        c.drawLine(xx, y - th + 3, xx, y - 3, pt((0.35, 0.35, 0.33), 0.35 * a, False, 1.2))
    c.drawRRect(r, pt((0.3, 0.3, 0.28), 0.5 * a, False, 1.2))

# ---------------------------------------------------------------- odometer wheels
def _wheel_pos(v, e, low):
    unit = 10 ** low
    if e == low: return v / unit
    q = v / 10 ** e; base = math.floor(q + 1e-9); rem = v - base * 10 ** e
    return base + ease(clamp((rem - (10 ** e - unit)) / unit))

def wheels(c, cx, cy, v, exps, ww, wh, fs, gap=10, dot_after=0, prefix=None, face='MonoB', drum=IVORY, ink=INK, spin=0.):
    """Mechanical number wheels. exps: e.g. [0, -1] for 6.2; dot drawn after index dot_after."""
    n = len(exps); dotw = ww * 0.35 if dot_after is not None else 0
    pw = (ww * 0.75 + gap) if prefix else 0
    total = n * ww + (n - 1) * gap + dotw + pw
    x = cx - total / 2; low = exps[-1]
    if prefix:
        tx(c, prefix, x + ww * 0.35, cy + fs * 0.36, fs * 0.8, drum, 1, face, 'center'); x += pw
    for i, e in enumerate(exps):
        pos = _wheel_pos(v, e, low) + 10 * i * spin    # spin: whole extra turns, lands on the same digits
        d0 = int(math.floor(pos)) % 10; fr = pos - math.floor(pos)
        r = skia.Rect(x, cy - wh / 2, x + ww, cy + wh / 2)
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(r, 8, 8), True)
        c.drawRect(r, pt(drum))
        f = F(face, fs)
        for k, dy in ((d0, -fr * wh), ((d0 + 1) % 10, (1 - fr) * wh)):
            s = str(k); c.drawString(s, x + ww / 2 - f.measureText(s) / 2, cy + fs * 0.36 - dy, f, pt(ink))
        g = skia.GradientShader.MakeLinear([(0, cy - wh / 2), (0, cy + wh / 2)],
                                           [skia.Color4f(0, 0, 0, 0.55).toColor(), skia.Color4f(0, 0, 0, 0).toColor(), skia.Color4f(0, 0, 0, 0).toColor(), skia.Color4f(0, 0, 0, 0.55).toColor()],
                                           [0, 0.3, 0.7, 1])
        c.drawRect(r, skia.Paint(Shader=g))
        c.restore()
        c.drawRRect(skia.RRect.MakeRectXY(r, 8, 8), pt((0, 0, 0), 0.6, False, 3))
        x += ww + gap
        if dot_after is not None and i == dot_after:
            c.drawCircle(x + dotw / 2 - gap / 2, cy + wh * 0.32, ww * 0.08, pt(drum)); x += dotw

def steel(c, l, t, r, b, rad=28, dark=False):
    rect = rr(l, t, r, b, rad); shadow(c, rect, 1.6)
    cols = [(0.30, 0.29, 0.28), (0.20, 0.19, 0.18)] if dark else [(0.80, 0.80, 0.79), (0.62, 0.62, 0.61)]
    g = skia.GradientShader.MakeLinear([(l, t), (r, b)], [skia.Color4f(*cols[0], 1).toColor(), skia.Color4f(*cols[1], 1).toColor()])
    c.drawRRect(rect, skia.Paint(AntiAlias=True, Shader=g))
    rng = random.Random(int(l + t))
    c.save(); c.clipRRect(rect, True)
    for i in range(int((b - t) / 3)):
        y = t + i * 3 + rng.uniform(0, 2)
        c.drawLine(l, y, r, y, pt((1, 1, 1) if rng.random() < 0.5 else (0, 0, 0), 0.035, False, 1))
    c.restore()
    c.drawRRect(rect, pt((1, 1, 1), 0.25, False, 2))
    for (sx, sy) in ((l + 26, t + 26), (r - 26, t + 26), (l + 26, b - 26), (r - 26, b - 26)):
        c.drawCircle(sx, sy, 8, pt((0.45, 0.45, 0.44))); c.drawLine(sx - 5, sy - 5, sx + 5, sy + 5, pt((0.25, 0.25, 0.24), 1, False, 2))

# ---------------------------------------------------------------- the table
def _paper_tex():
    rng = np.random.default_rng(11)
    from PIL import Image
    low = np.array(Image.fromarray(((rng.standard_normal((48, 27)) * 0.5 + 0.5).clip(0, 1) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)) / 255.0
    mid = np.array(Image.fromarray(((rng.standard_normal((240, 135)) * 0.5 + 0.5).clip(0, 1) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)) / 255.0
    fine = rng.standard_normal((H, W))
    fib = np.array(Image.fromarray(((rng.standard_normal((H // 2, W // 8)) * 0.5 + 0.5).clip(0, 1) * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)) / 255.0
    k = 1 + 0.016 * (low - 0.5) + 0.012 * (mid - 0.5) + 0.012 * fine + 0.010 * (fib - 0.5)
    img = np.dstack([np.clip(PAPER[i] * k * 255, 0, 255) for i in range(3)] + [np.full((H, W), 255.)]).astype(np.uint8)
    return skia.Image.fromarray(img)
TEX = _paper_tex()

def table(c):
    c.drawImage(TEX, 0, 0)

def light(c):
    g = skia.GradientShader.MakeRadial((360, 520), 1400, [skia.Color4f(1, 0.98, 0.94, 0.20).toColor(), skia.Color4f(1, 1, 1, 0).toColor()], [0, 0.6])
    c.drawPaint(skia.Paint(Shader=g))
    v = skia.GradientShader.MakeRadial((540, 900), 1250, [skia.Color4f(*SHADOW, 0).toColor(), skia.Color4f(*SHADOW, 0.30).toColor()], [0.55, 1.0])
    c.drawPaint(skia.Paint(Shader=v))

def floor_sweep(c, base):
    """Side-view scenes: the table meets a seamless paper backdrop (cover look)."""
    g = skia.GradientShader.MakeLinear([(0, base - 260), (0, base + 400)],
                                       [skia.Color4f(0, 0, 0, 0).toColor(), skia.Color4f(*SHADOW, 0.06).toColor(), skia.Color4f(1, 1, 1, 0.10).toColor()], [0, 0.39, 1])
    c.drawRect(skia.Rect(0, base - 260, W, base + 400), skia.Paint(Shader=g))

def cam(c, cx, cy, s):
    """Real camera: puts (cx, cy) at the screen centre, scaled by s."""
    c.translate(W / 2, H / 2); c.scale(s, s); c.translate(-cx, -cy)

def zoom(c, cx, cy, s):
    """Slow push: scales about (cx, cy) without moving it (layouts stay in screen coordinates)."""
    c.translate(cx, cy); c.scale(s, s); c.translate(-cx, -cy)

def drop(t, t0, dur=0.35):
    """Weight of an object being set down: returns (alpha, lift, dy)."""
    k = ramp(t, t0, t0 + dur)
    return min(1, k * 3), 1 + 3 * (1 - eout(k)), -60 * (1 - eout(k))

# ================================================================= SCENES
# --------------------------------------------------- k_grid: macro pull-out over 100 dominoes, N fall (t1 hook)
def sc_k_grid(c, t, d, P, fx=None):
    lit = P.get('lit', 43); rng = random.Random(P.get('seed', 5))
    cells = [(r, k) for r in range(10) for k in range(10)]
    target = (8, 4)
    fallen = set([target] + rng.sample([x for x in cells if x != target], lit - 1))
    def rowy(r): return 690 + r * 52 + r * r * 0.85
    def rows(r): return 0.56 + 0.049 * r
    def pos(r, k): s = rows(r); return 540 + (k - 4.5) * 88 * s, rowy(r), s
    times = {}
    tx0, ty0, _ = pos(*target)
    for (r, k) in fallen:
        x, y, _ = pos(r, k); dist = math.hypot(x - tx0, (y - ty0) * 2.2) / 600
        times[(r, k)] = 0.22 + dist * 0.95 + rng.uniform(0, 0.12) if (r, k) != target else 0.22
    if fx is not None:
        for i, ts in enumerate(sorted(times.values())):
            fx.append(('clack', ts + 0.28, 0.05 + 0.05 * (i == 0) + 0.03 * ((i % 3) == 0)))
        fx.append(('thud', 0.5, 0.22)); return
    # camera: starts at macro on the target domino, pulls out
    k = eout(ramp(t, 0.05, 1.3))
    s = 7.5 * (1 - k) + 1.0 * k
    fy = ty0 - 41 * rows(8)
    cx, cy = tx0 * (1 - k) + 540 * k, (fy - 140 / s) * (1 - k) + 960 * k
    c.save(); cam(c, cx, cy, s * (1 + 0.03 * ease(t / d)))
    for r in range(10):
        for kk in range(10):
            x, y, sc = pos(r, kk); w, h = 40 * sc, 82 * sc
            ang = 0.
            if (r, kk) in times:
                u = ramp(t, times[(r, kk)], times[(r, kk)] + 0.34); ang = 90 * u * u
                if u >= 1: ang = 90 - 5 * math.exp(-(t - times[(r, kk)] - 0.34) * 9) * abs(math.sin((t - times[(r, kk)]) * 30))
            e = math.radians(28); ph = h * math.cos(math.radians(ang) - e) / math.cos(e)
            c.drawOval(skia.Rect(x - w * 0.6, y - 5 * sc, x + w * 0.9 + (h * 0.4 * math.cos(math.radians(ang))), y + 7 * sc), pt(SHADOW, 0.28, blur=4 * sc))
            c.save(); c.translate(x, y); c.scale(1, max(0.05, ph / h))
            pr = random.Random(r * 10 + kk); pips = (pr.randint(0, 6), pr.randint(1, 6))
            fk = ramp(ang, 30, 80) if (r, kk) in times else 0
            _face(c, -w / 2, -h, w, h, pips, mix(INK, (1, 0.95, 0.92), fk), light=1 - 0.25 * ang / 90, tint=fk)
            c.restore()
    c.restore()
    # screen-fixed type: the number is there from frame 0, on a paper fade so it reads over the macro shot
    g = skia.GradientShader.MakeLinear([(0, 250), (0, 700)], [skia.Color4f(*PAPER, 0.94).toColor(), skia.Color4f(*PAPER, 0.94).toColor(), skia.Color4f(*PAPER, 0).toColor()], [0, 0.75, 1])
    c.drawRect(skia.Rect(0, 0, W, 700), skia.Paint(Shader=g))
    tx(c, P.get('big', '43%'), 540, 505, 230, RED, 1, 'Black', 'center')
    for i, ln in enumerate(P.get('sub', [])):
        tx(c, ln, 540, 575 + i * 50, 40, INK, 1, 'ExtraBold', 'center')
    a = ramp(t, 1.2, 1.5)
    tx(c, P.get('foot', ''), 540, 1300, 26, INK, a, 'ExtraBold', 'center', track=3)
    source(c, P.get('source', ''), 1342, a)

# --------------------------------------------------- k_odo: mechanical counter rolling a rate down (t1)
def sc_k_odo(c, t, d, P, fx=None):
    t0, t1 = vt(P, P.get('roll0', 0.25)), vt(P, P.get('roll1', 0.85))
    frm, to = P['frm'], P['to']
    if fx is not None:
        n = int(round(abs(frm - to) * 10))
        for i in range(n): fx.append(('tick', t0 + (t1 - t0) * ease((i + 0.5) / n) , 0.07))
        fx.append(('thud', t1, 0.25)); return
    c.save(); zoom(c, 540, 930, 1.0 + 0.05 * ease(t / d))
    a, lift, dy = drop(t, 0.0, 0.4)
    title(c, P.get('title', []), 420, 78, ramp(t, 0.05, 0.3))
    l, tp, r, b = 150, 640 + dy, 930, 1010 + dy
    steel(c, l, tp, r, b, 34, dark=True)
    tx(c, P.get('label', ''), 540, tp + 66, 26, (0.85, 0.82, 0.76), 1, 'Bold', 'center', track=5)
    v = frm + (to - frm) * ease(ramp(t, t0, t1))
    wheels(c, 520, tp + 210, v, [0, -1], 150, 190, 150, gap=14, dot_after=0)
    tx(c, '%', 520 + 210, tp + 262, 110, (0.9, 0.86, 0.8), 1, 'Black', 'left')
    # paper date tag flips
    k = ramp(t, (t0 + t1) / 2 - 0.1, (t0 + t1) / 2 + 0.1)
    tag(c, 540, b + 90, [P['d0'] if k < 0.5 else P['d1']], 1, -2, size=36, w=300, cl=INK if k < 0.5 else RED,
        under=eout(ramp(t, t1, t1 + 0.4)))
    c.restore()
    source(c, P.get('source', ''), 1330, ramp(t, 0.4, 0.8))

# --------------------------------------------------- k_chain: cover-style side-view chain (t1, t3)
def _chain_angles(t, n, ts, w, h, SP, end_cap):
    rest = math.degrees(math.asin(clamp((SP - w) / h)))
    raw = [90 * ramp(t, ts[i], ts[i] + 0.42) ** 2 for i in range(n)]
    ang = [0.] * n
    ang[-1] = min(raw[-1], end_cap)
    for i in range(n - 2, -1, -1): ang[i] = min(raw[i], rest + 0.82 * ang[i + 1])
    return ang, rest

def sc_k_chain(c, t, d, P, fx=None):
    L = P['labels']; n = len(L); term = P.get('terminal', False)
    ts = [vt(P, f) for f in P['falls']]
    w, h, SP, base = 104, 272, 210, 1085
    span = SP * (n - 1) + w + (260 if term else 0)
    x0 = 540 - span / 2
    tx0 = x0 + SP * (n - 1) + w + 118          # terminal left edge
    end_cap = math.degrees(math.asin(clamp(118 / h))) if term else 88
    hit = ts[-1] + 0.42 * math.sqrt(end_cap / 90)
    tsk = vt(P, P.get('strike', 0.1)); tch = vt(P, P.get('chain', 0.2))
    if fx is not None:
        fx.append(('thud', tsk, 0.18)); fx.append(('pop', tch, 0.12))
        for i in range(n):
            ang_hit = ts[i] + 0.42 * math.sqrt(min(1, (math.degrees(math.asin(clamp((SP - w) / h)))) / 90))
            fx.append(('clack', ang_hit if i < n - 1 else hit, 0.32))
            fx.append(('paper', ts[i] - 0.45, 0.10))
        if term: fx.append(('stamp', hit + 0.05, 0.30)); fx.append(('buzz', hit + 0.1, 0.22))
        return
    ang, rest = _chain_angles(t, n, ts, w, h, SP, end_cap)
    front = sum(ramp(t, ts[i], ts[i] + 0.5) for i in range(n)) / n
    # head fake typography
    a1 = ramp(t, 0.0, 0.2)
    tx(c, P.get('t1', 'YOUR FAULT?'), 540, 440, 92, INK, a1 * (1 - 0.55 * ramp(t, tsk, tsk + 0.3)), 'Black', 'center')
    w1 = tw(P.get('t1', 'YOUR FAULT?'), 92)
    strike(c, 540 - w1 / 2 - 14, 540 + w1 / 2 + 14, 410, eout(ramp(t, tsk, tsk + 0.25)))
    a2 = ramp(t, tch, tch + 0.15); dy2 = 26 * (1 - eout(ramp(t, tch, tch + 0.3)))
    tx(c, P.get('t2', "IT'S A CHAIN."), 540, 548 + dy2, 92, RED, a2, 'Black', 'center')
    pan = 0 if term else ease(front)
    c.save(); cam(c, 540 + 125 * pan, 960, 1.04 - 0.13 * pan)
    floor_sweep(c, base)
    # names sticky
    sa, sl, sdy = drop(t, tch + 0.25, 0.35)
    sticky(c, x0 + 150, 700 + sdy, 300, 110, -4, [P.get('names', 'MARCUS & TIA')], sa, 40, 'SerifBI', lift=sl)
    # terminal
    if term:
        sh = math.sin((t - hit) * 40) * 3 * math.exp(-(t - hit) * 6) if t > hit else 0
        c.save(); c.rotate(sh, tx0 + 85, base)
        steel(c, tx0, base - 300, tx0 + 170, base, 22, dark=True)
        scr = skia.Rect(tx0 + 18, base - 280, tx0 + 152, base - 190)
        dec = t > hit
        c.drawRRect(skia.RRect.MakeRectXY(scr, 8, 8), pt((0.80, 0.30, 0.26) if dec else (0.70, 0.78, 0.70)))
        tx(c, 'DECLINED' if dec else 'INSERT', tx0 + 85, base - 228, 24 if dec else 22, (1, 1, 1) if dec else (0.15, 0.2, 0.15), 1, 'MonoB', 'center')
        if not dec: tx(c, 'CARD', tx0 + 85, base - 202, 22, (0.15, 0.2, 0.15), 1, 'MonoB', 'center')
        for rr_ in range(4):
            for cc_ in range(3):
                c.drawRoundRect(skia.Rect(tx0 + 28 + cc_ * 40, base - 165 + rr_ * 36, tx0 + 60 + cc_ * 40, base - 140 + rr_ * 36), 5, 5, pt((0.42, 0.41, 0.40)))
        c.restore()
    pr = random.Random(3)
    for i in range(n):
        dom_side(c, x0 + i * SP, base, w, h, ang[i], (pr.randint(1, 6), pr.randint(1, 6)), 1, RED if ang[i] > 5 else INK)
    for i, lab in enumerate(L):
        ta, tl, tdy = drop(t, ts[i] - 0.5, 0.3)
        tag(c, x0 + i * SP + w / 2, base + 92 + tdy, lab, ta, [-3, 2, -2, 3][i % 4], w=198, size=23, lift=tl,
            under=eout(ramp(t, ts[i] + 0.2, ts[i] + 0.5)))
    if term and P.get('term_label'):
        ta, tl, tdy = drop(t, hit - 0.3, 0.3)
        tag(c, tx0 + 85, base + 92 + tdy, P['term_label'], ta, 2, w=200, size=25, lift=tl, under=eout(ramp(t, hit, hit + 0.3)))
    c.restore()

# --------------------------------------------------- k_buffer: coin stack catches the first domino (t1 step)
def sc_k_buffer(c, t, d, P, fx=None):
    L = P['labels']; n = len(L)
    w, h, base = 104, 272, 1105
    gaps = [250, 210, 210]
    xs = [0]
    for g in gaps[:n - 1]: xs.append(xs[-1] + g)
    x0 = 540 - (xs[-1] + w) / 2; xs = [x0 + x for x in xs]
    ncoin = 9; cth = 11
    stack_cx = xs[0] + w + 26 + 43
    tc = [vt(P, P.get('coins0', 0.05)) + i * (vt(P, P.get('coins1', 0.4)) - vt(P, P.get('coins0', 0.05))) / ncoin for i in range(ncoin)]
    tf = vt(P, P.get('fall', 0.5)); thp = vt(P, P.get('hardship', 0.68))
    hs = ncoin * cth; rest = math.degrees(math.atan(26 / hs))
    if fx is not None:
        for x in tc: fx.append(('clink', x + 0.22, 0.16))
        fx.append(('clack', tf + 0.42 * math.sqrt(rest / 90), 0.32)); fx.append(('rise', tf + 0.35, 0.18))
        fx.append(('paper', thp, 0.14)); return
    c.save(); zoom(c, 540, 960, 1.0 + 0.06 * ease(t / d))
    floor_sweep(c, base)
    title(c, P.get('title', []), 420, 84, ramp(t, 0.0, 0.25))
    raw = 90 * ramp(t, tf, tf + 0.42) ** 2
    ang0 = min(raw, rest)
    if raw >= rest: ang0 = rest - 2.5 * math.exp(-(t - tf - 0.42 * math.sqrt(rest / 90)) * 7) * abs(math.cos((t - tf) * 22))
    for i in range(ncoin):
        k = ramp(t, tc[i], tc[i] + 0.22)
        if k <= 0: continue
        y = base - i * cth - (1 - k * k) * 520
        coin_side(c, stack_cx + random.Random(i).uniform(-3, 3), y, a=min(1, k * 4))
    pr = random.Random(7)
    for i in range(n):
        dom_side(c, xs[i], base, w, h, ang0 if i == 0 else 0, (pr.randint(1, 6), pr.randint(1, 6)), 1, RED if i == 0 and t > tf else INK)
    caught = ramp(t, tf + 0.5, tf + 0.8)
    for i, lab in enumerate(L):
        tag(c, xs[i] + w / 2, base + 92, lab, ramp(t, 0.05 + i * 0.08, 0.3 + i * 0.08), [-3, 2, -2, 3][i % 4], w=198, size=23,
            under=eout(ramp(t, tf + 0.2, tf + 0.5)) if i == 0 else 0, check=eout(caught) if i > 0 else 0)
    ba, bl, bdy = drop(t, tc[-1], 0.3)
    tag(c, stack_cx - 40, base - 400 + bdy, [P.get('buffer', '$25 BUFFER')], ba, -4, size=30, cl=GREEN, lift=bl)
    marker(c, [(stack_cx - 10, base - 360), (stack_cx + 8, base - 250), (stack_cx + 4, base - hs - 30)], GREEN, eout(ramp(t, tc[-1] + 0.2, tc[-1] + 0.5)), 6, 0.9)
    ka = eout(ramp(t, tc[-1] + 0.45, tc[-1] + 0.6))
    marker(c, [(stack_cx - 14, base - hs - 52), (stack_cx + 4, base - hs - 30), (stack_cx + 20, base - hs - 54)], GREEN, ka, 6, 0.9)
    sa, sl, sdy = drop(t, thp, 0.35)
    sticky(c, 770, 690 + sdy, 390, 190, 3, P.get('note', []), sa, 34, 'SerifBI', head=P.get('note_head'), lift=sl)
    c.restore()
    source(c, 'General info, not financial advice', 1335, ramp(t, 0.5, 0.9))

# --------------------------------------------------- k_end: book end card with comment prompt (all)
def sc_k_end(c, t, d, P, fx=None):
    tst_, tnt_ = P.get('stamp_t', 1.25), P.get('note_t', 1.9)   # optional timing overrides (defaults = original)
    if fx is not None: fx.append(('paper', 0.42, 0.25)); fx.append(('thud', 0.45, 0.25)); fx.append(('stamp', tst_, 0.3)); fx.append(('paper', tnt_, 0.14)); return
    c.save(); zoom(c, 540, 900, 1.0 + 0.04 * ease(t / d))
    a, lift, dy = drop(t, 0.1, 0.42)
    # a domino lying on the table
    dom_top(c, 205, 1040, 200, 60, 22, 124, 90, (1, 4))
    dom_top(c, 880, 300 + 25, -20, 60, 22, 124, 90, (6, 2))
    if COVER is not None and a > 0:
        cw = 460; chh = cw * COVER.height() / COVER.width()
        c.save(); c.translate(540, 330 + chh / 2 + dy); c.rotate(-2.5); s = 1 + 0.06 * (lift - 1); c.scale(s, s)
        r = rr(-cw / 2, -chh / 2, cw / 2, chh / 2, 3)
        shadow(c, r, lift * 1.3)
        c.saveLayerAlpha(None, int(255 * a))
        c.drawImageRect(COVER, skia.Rect(-cw / 2, -chh / 2, cw / 2, chh / 2), skia.SamplingOptions(skia.FilterMode.kLinear))
        g = skia.GradientShader.MakeLinear([(-cw / 2, 0), (-cw / 2 + 22, 0)], [skia.Color4f(0, 0, 0, 0.18).toColor(), skia.Color4f(0, 0, 0, 0).toColor()])
        c.drawRect(skia.Rect(-cw / 2, -chh / 2, -cw / 2 + 22, chh / 2), skia.Paint(Shader=g))
        c.restore(); c.restore()
    stamp(c, 'OUT DEC 15', 300, 1060, t, tst_, RED, 46, rot=-7)
    tx(c, 'SAMUEL SPERA', 300, 1118, 22, INK2, ramp(t, tst_ + 0.15, tst_ + 0.45), 'Bold', 'center', track=5)
    sa, sl, sdy = drop(t, tnt_, 0.35)
    lines = wrap(P.get('prompt', ''), 40, 330, 'SerifBI')
    sticky(c, 750, 1110 + sdy, 400, 120 + 47 * len(lines), 3, lines, sa, 40, 'SerifBI', head='COMMENT BELOW', lift=sl)
    c.restore()
    tx(c, 'SHARE  ·  LIKE  ·  FOLLOW', 470, 1330, 24, INK, ramp(t, 2.4, 2.8), 'ExtraBold', 'center', track=4)

# --------------------------------------------------- k_deal: receipts dealt onto the table, N stamped (t2 hook)
def _mini_receipt(c, cx, cy, w, h, rot, lift, a, seed, head='GROCERY'):
    if a <= 0: return
    c.save(); c.translate(cx, cy); c.rotate(rot); s = 1 + 0.08 * (lift - 1); c.scale(s, s)
    p = skia.Path(); p.moveTo(-w / 2, -h / 2); p.lineTo(w / 2, -h / 2); p.lineTo(w / 2, h / 2)
    nz = 10
    for i in range(nz):
        x = w / 2 - (i + 0.5) * w / nz; p.lineTo(x, h / 2 - 7); p.lineTo(w / 2 - (i + 1) * w / nz, h / 2)
    p.close()
    if a < 1: c.saveLayerAlpha(None, int(255 * a))
    shadow(c, p, lift); c.drawPath(p, pt(RECEIPT))
    tx(c, head, 0, -h / 2 + 30, 16, INK, 1, 'MonoB', 'center', track=1)
    rng = random.Random(seed)
    for i in range(7):
        y = -h / 2 + 52 + i * 21
        c.drawRect(skia.Rect(-w / 2 + 14, y, -w / 2 + 14 + rng.uniform(40, 78), y + 6), pt(INK2, 0.55))
        c.drawRect(skia.Rect(w / 2 - 14 - 26, y, w / 2 - 14, y + 6), pt(INK2, 0.55))
    c.drawLine(-w / 2 + 12, h / 2 - 60, w / 2 - 12, h / 2 - 60, pt(INK2, 0.6, False, 1.5))
    tx(c, 'TOTAL', -w / 2 + 14, h / 2 - 34, 16, INK, 1, 'MonoB')
    c.drawRect(skia.Rect(w / 2 - 14 - 40, h / 2 - 46, w / 2 - 14, h / 2 - 36), pt(INK, 0.7))
    if a < 1: c.restore()
    c.restore()

def sc_k_deal(c, t, d, P, fx=None):
    lit = P.get('lit', [1, 4, 5, 8]); rng = random.Random(9)
    tsn = [0.04 + i * 0.07 for i in range(10)]
    tst = [vt(P, P.get('stamp0', 0.35)) + j * 0.2 for j in range(len(lit))]
    if fx is not None:
        for x in tsn: fx.append(('paper', x + 0.2, 0.09))
        for x in tst: fx.append(('stamp', x, 0.3))
        return
    c.save(); zoom(c, 540, 960, 1.0 + 0.04 * ease(t / d))
    for i in range(10):
        r_, k = divmod(i, 5)
        cx = 540 + (k - 2) * 176 + rng.uniform(-8, 8); cy = 800 + r_ * 285 + rng.uniform(-10, 10); rot = rng.uniform(-7, 7)
        a, lift, dy = drop(t, tsn[i], 0.3)
        _mini_receipt(c, cx, cy + dy, 150, 250, rot + 10 * (1 - a), lift, a, i, P.get('head', 'GROCERY'))
        if i in lit:
            stamp(c, P.get('stamp', 'CARD'), cx, cy + 10, t, tst[lit.index(i)], RED, 32, rot=-14 + rot)
    c.restore()
    tx(c, P.get('big', '4 IN 10'), 540, 480, 190, INK, 1, 'Black', 'center')
    for i, ln in enumerate(P.get('sub', [])):
        tx(c, ln, 540, 552 + i * 48, 40, INK, 1, 'ExtraBold', 'center')
    source(c, P.get('source', ''), 1342, ramp(t, 0.8, 1.2))

# --------------------------------------------------- k_cards: two generic cards with embossed stats (t2)
def _card(c, cx, cy, rot, big, line, base, a=1., lift=1.):
    if a <= 0: return
    w, h = 580, 366
    c.save(); c.translate(cx, cy); c.rotate(rot); s = 1 + 0.06 * (lift - 1); c.scale(s, s)
    r = rr(-w / 2, -h / 2, w / 2, h / 2, 26); shadow(c, r, lift * 1.2)
    g = skia.GradientShader.MakeLinear([(-w / 2, -h / 2), (w / 2, h / 2)], [skia.Color4f(*mix(base, (1, 1, 1), 0.12), 1).toColor(), skia.Color4f(*base, 1).toColor()])
    c.drawRRect(r, skia.Paint(AntiAlias=True, Shader=g))
    sh = skia.GradientShader.MakeLinear([(-w / 2, -h / 2), (w / 2, h / 2)], [skia.Color4f(1, 1, 1, 0).toColor(), skia.Color4f(1, 1, 1, 0.10).toColor(), skia.Color4f(1, 1, 1, 0).toColor()], [0.3, 0.45, 0.6])
    c.drawRRect(r, skia.Paint(AntiAlias=True, Shader=sh))
    # chip
    cg = skia.GradientShader.MakeLinear([(-w / 2 + 50, -40), (-w / 2 + 130, 20)], [skia.Color4f(0.93, 0.80, 0.50, 1).toColor(), skia.Color4f(0.72, 0.58, 0.32, 1).toColor()])
    c.drawRRect(rr(-w / 2 + 50, -h / 2 + 90, -w / 2 + 132, -h / 2 + 152, 10), skia.Paint(AntiAlias=True, Shader=cg))
    for yy in (-h / 2 + 110, -h / 2 + 131): c.drawLine(-w / 2 + 50, yy, -w / 2 + 132, yy, pt((0.5, 0.4, 0.2), 0.6, False, 1.5))
    c.drawLine(-w / 2 + 91, -h / 2 + 90, -w / 2 + 91, -h / 2 + 152, pt((0.5, 0.4, 0.2), 0.6, False, 1.5))
    for i in range(3):
        p = skia.Path(); p.addArc(skia.Rect(-w / 2 + 150 - 12 - i * 9, -h / 2 + 121 - 12 - i * 9, -w / 2 + 150 + 12 + i * 9, -h / 2 + 121 + 12 + i * 9), -45, 90)
        c.drawPath(p, pt((1, 1, 1), 0.6, False, 3))
    # embossed stat
    f = F('MonoB', 128)
    c.drawString(big, -w / 2 + 48 + 2, 95 + 3, f, pt((0, 0, 0), 0.45))
    c.drawString(big, -w / 2 + 48 - 1, 95 - 1, f, pt((1, 1, 1), 0.35))
    c.drawString(big, -w / 2 + 48, 95, f, pt((0.88, 0.88, 0.86)))
    tx(c, line, -w / 2 + 50, h / 2 - 42, 26, (0.9, 0.9, 0.88), 1, 'MonoB', track=1)
    c.restore()

def sc_k_cards(c, t, d, P, fx=None):
    t2 = vt(P, P.get('second', 0.5))
    if fx is not None: fx.append(('paper', 0.3, 0.2)); fx.append(('paper', t2 + 0.25, 0.2)); return
    c.save(); zoom(c, 540, 930, 1.0 + 0.04 * ease(t / d))
    inst = P.get('instant', False)   # optional: title and first card already on the table at frame 0 (for hooks)
    tx(c, P.get('title', ''), 540, 410, 30, INK, 1.0 if inst else ramp(t, 0, 0.3), 'ExtraBold', 'center', track=4)
    for j, (D, ts, rot, cy, sx) in enumerate(((P['top'], 0.0, -6, 700, 1), (P['bot'], t2, 4, 1060, -1))):
        k = 1.0 if inst and j == 0 else eout(ramp(t, ts, ts + 0.45)); lift = 1 + 2.5 * (1 - k)
        _card(c, 540 + sx * 700 * (1 - k), cy, rot + sx * 14 * (1 - k), D[0], D[1], D[2], min(1, k * 3), lift)
    c.restore()
    source(c, P.get('source', ''), 1342, ramp(t, 0.6, 1.0))

# --------------------------------------------------- k_print: thermal receipt prints the answer (t2 head fake)
def sc_k_print(c, t, d, P, fx=None):
    """A printer at the bottom of the frame feeds a receipt upward; it reads top to bottom as it grows, then tears off."""
    tp0, tp1 = vt(P, P.get('print0', 0.2)), vt(P, P.get('print1', 0.85))
    tsk = vt(P, P.get('strike', 0.12))
    if fx is not None:
        fx.append(('thud', tsk, 0.18))
        k = tp0
        while k < tp1: fx.append(('print', k, 0.10)); k += 0.36
        fx.append(('paper', tp1 + 0.15, 0.2)); return
    c.save(); zoom(c, 540, 900, 1.0 + 0.04 * ease(t / d))
    tx(c, P.get('t1', 'BAD WITH MONEY?'), 540, 420, 84, INK, ramp(t, 0, 0.2) * (1 - 0.55 * ramp(t, tsk, tsk + 0.3)), 'Black', 'center')
    w1 = tw(P.get('t1', 'BAD WITH MONEY?'), 84)
    strike(c, 540 - w1 / 2 - 12, 540 + w1 / 2 + 12, 392, eout(ramp(t, tsk, tsk + 0.25)))
    slot = 1225; RW = 520; total = P.get('length', 640)
    pk = ramp(t, tp0, tp1); steps = 14
    L = total * (math.floor(pk * steps) + ease((pk * steps) % 1)) / steps if pk < 1 else total
    tear = eout(ramp(t, tp1 + 0.1, tp1 + 0.55))
    if L > 1:
        c.save(); c.rotate(-2.5 * tear, 540, slot - L / 2); c.translate(0, -18 * tear)
        top = slot - L; bot = slot + 6 - 6 * tear
        p = skia.Path(); p.moveTo(540 - RW / 2, top)
        for i in range(14): p.lineTo(540 - RW / 2 + (i + 0.5) * RW / 14, top + 8); p.lineTo(540 - RW / 2 + (i + 1) * RW / 14, top)
        p.lineTo(540 + RW / 2, bot)
        if tear > 0:
            for i in range(14): p.lineTo(540 + RW / 2 - (i + 0.5) * RW / 14, bot - 8 * tear); p.lineTo(540 + RW / 2 - (i + 1) * RW / 14, bot)
        p.lineTo(540 - RW / 2, bot); p.close()
        shadow(c, p, 0.6 + 0.8 * tear)
        c.drawPath(p, pt(RECEIPT))
        c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
        for (s_, txt, size, face, cl_) in P['lines']:
            if txt == '---':
                q = pt(INK2, 0.7, False, 2); q.setPathEffect(skia.DashPathEffect.Make([8, 7], 0))
                c.drawLine(540 - RW / 2 + 30, top + s_, 540 + RW / 2 - 30, top + s_, q)
            else:
                tx(c, txt, 540, top + s_, size, CL.get(cl_, INK), 1, face, 'center', track=1)
        c.restore()
        c.restore()
    # printer body in front of the receipt
    steel(c, 170, slot - 6, 910, slot + 120, 22, dark=True)
    c.drawRoundRect(skia.Rect(250, slot - 4, 830, slot + 10), 4, 4, pt((0.03, 0.03, 0.03)))
    c.drawCircle(860, slot + 60, 8, pt((0.3, 0.85, 0.4) if pk < 1 else (0.55, 0.55, 0.55)))
    c.restore()
    source(c, P.get('source', ''), 1380, ramp(t, tp1, tp1 + 0.4))

# --------------------------------------------------- k_ring: a ring of dominoes that loops forever (t2 wow)
def sc_k_ring(c, t, d, P, fx=None):
    N = 18; R = 280; cx, cy = 540, 880
    w_, dd, hh = 60, 28, 118
    t0 = vt(P, P.get('start', 0.18)); t1 = vt(P, P.get('end', 0.92))
    step = (t1 - t0) / (N - 0.5)
    rest = math.degrees(math.asin(clamp((2 * math.pi * R / N - dd) / hh)))
    tr = t0 + N * step + 0.25
    t0b = tr + 0.6
    if fx is not None:
        for i in range(N): fx.append(('clack', t0 + i * step + 0.25, 0.20 + 0.06 * (i % 4 == 0)))
        fx.append(('rise', tr - 0.1, 0.2))
        for i in range(N): fx.append(('tick', tr + i * 0.03 + 0.2, 0.04))
        k = 0
        while t0b + k * step < d: fx.append(('clack', t0b + k * step + 0.25, 0.18)); k += 1
        return
    def angles(tt, start):
        raw = [90 * ramp(tt, start + i * step, start + i * step + 0.38) ** 2 for i in range(N)]
        ang = [0.] * N; ang[-1] = min(raw[-1], 74)
        for i in range(N - 2, -1, -1): ang[i] = min(raw[i], rest + 0.6 * ang[i + 1])
        return ang
    A1 = angles(t, t0); A2 = angles(t, t0b) if t > t0b else [0.] * N
    c.save(); zoom(c, cx, cy, 1.0 + 0.07 * ease(t / d))
    tx(c, P.get('names', 'ASHLEY & MIKE'), 540, 410, 30, INK, ramp(t, 0, 0.3), 'ExtraBold', 'center', track=5)
    pr = random.Random(2)
    order = sorted(range(N), key=lambda i: math.sin(math.radians(-135 + i * 360 / N)))   # paint back-to-front
    for i in order:
        th = -135 + i * 360 / N
        su = eout(ramp(t, tr + i * 0.03, tr + i * 0.03 + 0.25))
        ang = A1[i] * (1 - su) + A2[i]
        x, y = cx + R * math.cos(math.radians(th)), cy + R * math.sin(math.radians(th))
        dom_top(c, x, y, th + 90, w_, dd, hh, ang, (pr.randint(1, 6), pr.randint(1, 6)), RED if ang > 30 else INK)
    # tags at the diagonals
    TP = [(-135, 0), (-45, 4.5), (45, 9), (135, 13.5)]
    for j, lab in enumerate(P['labels']):
        th, idx = TP[j]
        x, y = cx + 425 * math.cos(math.radians(th)), cy + 425 * math.sin(math.radians(th))
        hit = t0 + idx * step
        tag(c, x, y, lab, ramp(t, hit - 0.6, hit - 0.35), [-4, 3, -3, 4][j], w=258, size=26,
            under=eout(ramp(t, hit + 0.1, hit + 0.4)), ucol=RED)
    ka = ramp(t, tr - 0.2, tr + 0.2)
    for k_, s_ in enumerate(P.get('center', ['AND', 'AGAIN.'])):
        tx(c, s_, cx, cy - 10 + k_ * 62, 60, RED, ka, 'Black', 'center')
    c.restore()
    source(c, P.get('source', ''), 1342, ramp(t, 0.8, 1.2))

# --------------------------------------------------- k_phone: find your APR, then call (t2 step)
def sc_k_phone(c, t, d, P, fx=None):
    tc = vt(P, P.get('circle', 0.3)); tcall = vt(P, P.get('call', 0.6))
    if fx is not None:
        fx.append(('paper', 0.25, 0.15)); fx.append(('tap', tc - 0.1, 0.2)); fx.append(('marker', tc, 0.18))
        fx.append(('tap', tcall - 0.1, 0.2)); fx.append(('ring', tcall + 0.2, 0.16)); fx.append(('paper', tcall + 0.5, 0.14)); return
    c.save(); zoom(c, 540, 860, 1.0 + 0.04 * ease(t / d))
    a, lift, dy = drop(t, 0.0, 0.4)
    c.save(); c.translate(530, 790 + dy); c.rotate(-4)
    pw, ph = 460, 880
    body = rr(-pw / 2, -ph / 2, pw / 2, ph / 2, 64); shadow(c, body, lift * 1.4)
    c.drawRRect(body, pt((0.09, 0.09, 0.10)))
    c.drawRRect(body, pt((0.35, 0.35, 0.36), 1, False, 3))
    sc = skia.Rect(-pw / 2 + 16, -ph / 2 + 16, pw / 2 - 16, ph / 2 - 16)
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(sc, 50, 50), True)
    kc = eout(ramp(t, tcall, tcall + 0.35))
    # app screen
    c.save(); c.translate(-pw * kc, 0)
    c.drawRect(sc, pt((0.975, 0.972, 0.965)))
    L = -pw / 2 + 50; R_ = pw / 2 - 50; y0 = -ph / 2 + 70
    tx(c, '9:41', L, y0, 22, INK, 1, 'Bold')
    c.drawRoundRect(skia.Rect(-60, y0 - 22, 60, y0 + 6), 14, 14, pt((0.09, 0.09, 0.10)))
    tx(c, 'Credit card', L, y0 + 90, 34, INK, 1, 'Bold'); tx(c, '••••', R_, y0 + 90, 26, INK2, 1, 'Bold', 'right')
    tx(c, 'Current balance', L, y0 + 160, 22, INK2, 1, 'SemiBold')
    c.drawRoundRect(skia.Rect(L, y0 + 180, L + 230, y0 + 232), 10, 10, pt((0.85, 0.84, 0.82)))
    rows = [('Minimum due', 90), ('Due date', 110), ('Purchase APR', 120), ('Cash advance APR', 120), ('Credit limit', 100)]
    for i, (lab, bw) in enumerate(rows):
        y = y0 + 320 + i * 82
        c.drawLine(L, y + 26, R_, y + 26, pt((0, 0, 0), 0.08, False, 1.5))
        bold = lab == 'Purchase APR'
        tx(c, lab, L, y, 25, INK if bold else INK2, 1, 'Bold' if bold else 'SemiBold')
        c.drawRoundRect(skia.Rect(R_ - bw, y - 22, R_, y + 2), 8, 8, pt((0.80, 0.79, 0.77) if not bold else (0.70, 0.69, 0.67)))
        if bold:
            kk = eout(ramp(t, tc, tc + 0.6))
            pts = [(L - 22 + (R_ - L + 44) / 2 + (R_ - L + 44) / 2 * math.cos(u) * (1 + 0.04 * j), y - 10 + 44 * math.sin(u) * (1 + 0.05 * j))
                   for j, u in enumerate([math.pi * (0.95 + 2.1 * q / 24) for q in range(25)])]
            marker(c, pts, RED, kk, 6, 0.9)
    c.restore()
    # call screen
    if kc > 0:
        c.save(); c.translate(pw * (1 - kc), 0)
        c.drawRect(sc, pt((0.12, 0.13, 0.13)))
        c.drawCircle(0, -150, 90, pt((0.3, 0.31, 0.31)))
        tx(c, '?', 0, -118, 90, (0.8, 0.8, 0.8), 1, 'Bold', 'center')
        tx(c, 'Card issuer', 0, 0, 40, (0.96, 0.96, 0.96), 1, 'Bold', 'center')
        dots = '.' * (1 + int(t * 3) % 3)
        tx(c, 'calling' + dots, -52, 50, 26, (0.7, 0.7, 0.7), 1, 'SemiBold')
        c.drawCircle(0, 300, 48, pt((0.85, 0.25, 0.22)))
        c.drawLine(-22, 300, 22, 300, pt((1, 1, 1), 1, False, 8))
        c.restore()
    c.restore()
    c.restore()
    # stickies on the table
    s1a, s1l, s1dy = drop(t, tc + 0.35, 0.35)
    sticky(c, 805, 1035 + s1dy, 330, 175, 5, P.get('note1', []), s1a, 38, 'SerifBI', head=P.get('head1'), lift=s1l)
    s2a, s2l, s2dy = drop(t, tcall + 0.45, 0.35)
    sticky(c, 250, 470 + s2dy, 370, 200, -4, P.get('note2', []), s2a, 36, 'SerifBI', head=P.get('head2'), lift=s2l)
    c.restore()
    source(c, 'General info, not financial advice', 1342, ramp(t, 0.5, 0.9))

# --------------------------------------------------- k_pump: pump price wheels (t3 hook + compare)
def sc_k_pump(c, t, d, P, fx=None):
    mode = P.get('mode', 'hook')
    if mode == 'hook':
        t0, t1 = 0.0, 1.0
        if fx is not None:
            for i in range(20): fx.append(('tick', t0 + (t1 - t0) * (1 - (1 - (i + 0.5) / 20) ** 0.5), 0.05))
            fx.append(('stamp', t1 + 0.25, 0.3)); return
        c.save(); zoom(c, 540, 940, 1.0 + 0.05 * ease(t / d))
        title(c, P.get('title', []), 395, 72, 1.0, [INK, INK, RED])
        steel(c, 130, 640, 950, 1150, 30)
        tx(c, 'PRICE PER GALLON', 540, 720, 26, (0.25, 0.25, 0.24), 1, 'Bold', 'center', track=6)
        c.drawRoundRect(skia.Rect(185, 760, 895, 1040), 18, 18, pt((0.07, 0.07, 0.07)))
        sp = 1 - eout(ramp(t, t0, t1))      # frame 0 already reads $4.00; each wheel spins whole turns and lands back on it
        wheels(c, 560, 900, P['to'], [0, -1, -2], 150, 220, 160, gap=14, dot_after=0, prefix='$', drum=(0.95, 0.93, 0.86), spin=sp)
        tx(c, 'REGULAR  ·  NATIONAL AVERAGE', 540, 1100, 22, (0.3, 0.3, 0.29), 1, 'Bold', 'center', track=3)
        stamp(c, P.get('stamp', 'TOPPED $4'), 790, 1185, t, t1 + 0.25, RED, 38, rot=-6)
        c.restore()
        tx(c, P.get('foot', ''), 540, 1290, 30, INK, ramp(t, 1.3, 1.6), 'ExtraBold', 'center', track=2)
        source(c, P.get('source', ''), 1342, ramp(t, 1.3, 1.7))
        return
    # compare: last year vs this year on a station-sign panel
    tr0, tr1 = vt(P, P.get('roll0', 0.05)), vt(P, P.get('roll1', 0.45))
    if fx is not None:
        for i in range(24): fx.append(('tick', tr0 + (tr1 - tr0) * ease((i + 0.5) / 24), 0.05))
        fx.append(('thud', tr1, 0.22)); return
    c.save(); zoom(c, 540, 900, 1.0 + 0.05 * ease(t / d))
    title(c, P.get('title', []), 420, 76, ramp(t, 0, 0.25))
    steel(c, 130, 560, 950, 1230, 30, dark=True)
    for j, (lab, frm, to) in enumerate(P['rows']):
        yy = 690 + j * 300
        tx(c, lab, 540, yy - 70, 28, (0.85, 0.82, 0.76), 1, 'Bold', 'center', track=5)
        v = frm + (to - frm) * ease(ramp(t, tr0, tr1)) if frm != to else to
        wheels(c, 540, yy + 60, v, [0, -1, -2], 130, 180, 136, gap=12, dot_after=0, prefix='$', drum=IVORY if j == 0 else (1.0, 0.92, 0.88),
               ink=INK if j == 0 else RED)
    c.restore()
    source(c, P.get('source', ''), 1342, ramp(t, 0.4, 0.8))

# --------------------------------------------------- k_plate: the fuel gauge is the plate (t3 wow)
def _pie(c, cx, cy, R):
    g = skia.GradientShader.MakeRadial((cx - 40, cy - 50), R * 1.2, [skia.Color4f(0.86, 0.64, 0.36, 1).toColor(), skia.Color4f(0.70, 0.46, 0.22, 1).toColor()])
    c.drawCircle(cx, cy, R, skia.Paint(AntiAlias=True, Shader=g))
    cp_ = skia.Path(); cp_.addCircle(cx, cy, R * 0.86); c.save(); c.clipPath(cp_, skia.ClipOp.kIntersect, True)
    c.drawCircle(cx, cy, R * 0.86, pt((0.50, 0.18, 0.16)))
    for k in range(-7, 8):        # lattice strips
        for sgn in (1, -1):
            c.save(); c.translate(cx, cy); c.rotate(45 * sgn)
            r_ = skia.Rect(k * 46 - 13, -R, k * 46 + 13, R)
            c.drawRect(r_.makeOffset(3, 4), pt(SHADOW, 0.35, blur=4))
            gg = skia.GradientShader.MakeLinear([(k * 46 - 13, 0), (k * 46 + 13, 0)], [skia.Color4f(0.93, 0.74, 0.46, 1).toColor(), skia.Color4f(0.78, 0.54, 0.28, 1).toColor()])
            c.drawRect(r_, skia.Paint(AntiAlias=True, Shader=gg))
            c.restore()
    c.restore()
    for i in range(36):   # crimped crust edge
        a_ = math.radians(i * 10); c.drawCircle(cx + R * 0.93 * math.cos(a_), cy + R * 0.93 * math.sin(a_), R * 0.075, pt((0.92, 0.72, 0.44), 0.9))
    rng = random.Random(4)
    for _ in range(160):
        a_ = rng.uniform(0, 6.28); rr_ = rng.uniform(0, R)
        c.drawCircle(cx + rr_ * math.cos(a_), cy + rr_ * math.sin(a_), rng.uniform(0.8, 2.2), pt((0.45, 0.28, 0.12), 0.25))

def sc_k_plate(c, t, d, P, fx=None):
    tl = vt(P, P.get('lights', 0.22)); g0, g1 = vt(P, P.get('sweep0', 0.3)), vt(P, P.get('sweep1', 0.78))
    if fx is not None:
        fx.append(('hum', 0.0, 0.16)); fx.append(('rise', tl - 0.2, 0.15))
        for i in range(9): fx.append(('tick', g0 + (g1 - g0) * ease(i / 8), 0.06))
        fx.append(('thud', g1, 0.2)); return
    cx, cy, R = 540, 905, 300
    E0, SW = 135, 270
    g = ease(ramp(t, g0, g1)); nd = E0 + SW * g
    dark = 1 - ease(ramp(t, tl, tl + 0.4)); P['_dark'] = dark
    c.save(); zoom(c, cx, cy, 1.0 + 0.06 * ease(t / d))
    # cutlery
    for sx in (-1, 1):
        x = cx + sx * 405
        mg = skia.GradientShader.MakeLinear([(x - 20, 0), (x + 20, 0)], [skia.Color4f(0.62, 0.62, 0.62, 1).toColor(), skia.Color4f(0.93, 0.93, 0.92, 1).toColor(), skia.Color4f(0.58, 0.58, 0.58, 1).toColor()])
        mp = skia.Paint(AntiAlias=True, Shader=mg)
        hnd = rr(x - 15, cy + 20, x + 15, cy + 300, 14); shadow(c, hnd, 0.6); c.drawRRect(hnd, mp)
        if sx < 0:
            p = skia.Path(); p.addRRect(rr(x - 26, cy - 150, x + 26, cy + 30, 18)); shadow(c, p, 0.6); c.drawPath(p, mp)
            for k in range(4): c.drawRoundRect(skia.Rect(x - 24 + k * 14, cy - 300, x - 16 + k * 14, cy - 130), 4, 4, mp)
        else:
            p = skia.Path(); p.moveTo(x - 15, cy + 30); p.lineTo(x - 15, cy - 270); p.quadTo(x + 22, cy - 230, x + 15, cy + 30); p.close()
            shadow(c, p, 0.6); c.drawPath(p, mp)
    # plate
    plate = skia.Path(); plate.addCircle(cx, cy, R); shadow(c, plate, 1.3)
    pg = skia.GradientShader.MakeRadial((cx - 80, cy - 90), R * 1.3, [skia.Color4f(1, 1, 0.99, 1).toColor(), skia.Color4f(0.90, 0.89, 0.86, 1).toColor()])
    c.drawCircle(cx, cy, R, skia.Paint(AntiAlias=True, Shader=pg))
    c.drawCircle(cx, cy, R * 0.80, pt((0.80, 0.78, 0.74), 0.7, False, 3))
    c.drawCircle(cx, cy, R * 0.80 - 4, pt((1, 1, 1), 0.7, False, 2))
    # pie: what's left after the needle has swept
    c.save()
    rem = skia.Path(); rem.moveTo(cx, cy); rem.arcTo(skia.Rect(cx - R, cy - R, cx + R, cy + R), nd, E0 + 360 - nd, False); rem.close()
    c.clipPath(rem, skia.ClipOp.kIntersect, True)
    _pie(c, cx, cy, R * 0.74)
    c.restore()
    # crumbs where the pie was
    rng = random.Random(8)
    for _ in range(40):
        a_ = rng.uniform(E0, nd) if nd > E0 + 1 else None
        if a_ is None: break
        rr_ = rng.uniform(40, R * 0.7)
        c.drawCircle(cx + rr_ * math.cos(math.radians(a_)), cy + rr_ * math.sin(math.radians(a_)), rng.uniform(1.5, 4), pt((0.75, 0.52, 0.26), 0.7))
    c.restore()
    # darkness (the dashboard at night), then the gauge markings glow on top
    if dark > 0: c.drawPaint(pt((0.03, 0.026, 0.024), 0.96 * dark))
    c.save(); zoom(c, cx, cy, 1.0 + 0.06 * ease(t / d))
    gl = dark
    rimc = mix(INK, (1, 0.93, 0.80), gl)
    for i in range(9):
        a_ = math.radians(E0 + SW * i / 8); big = i % 4 == 0
        r0, r1 = R * (0.835 if big else 0.86), R * 0.95
        p0 = (cx + r0 * math.cos(a_), cy + r0 * math.sin(a_)); p1 = (cx + r1 * math.cos(a_), cy + r1 * math.sin(a_))
        if gl > 0: c.drawLine(*p0, *p1, pt((1, 0.85, 0.6), 0.5 * gl, False, 12 if big else 8, blur=6))
        c.drawLine(*p0, *p1, pt(rimc, 0.9, False, 7 if big else 4))
    for lab, ang in (('E', E0), ('F', E0 + SW), ('½', E0 + SW / 2)):
        a_ = math.radians(ang); rr_ = R * 0.70 if lab != '½' else R * 0.70
        x, y = cx + R * 1.12 * math.cos(a_), cy + R * 1.12 * math.sin(a_) + 18
        tx(c, lab, x, y, 50 if lab != '½' else 40, mix(RED if lab == 'E' else INK, (1, 0.9, 0.75), gl), 1, 'Black', 'center')
    # low-fuel lamp
    lx, ly = cx - 120, cy + 215
    lc = mix(INK2, AMBER, max(gl, 0.0)); la = 0.35 + 0.65 * gl * (0.75 + 0.25 * math.sin(t * 9))
    if gl > 0: c.drawCircle(lx + 18, ly - 20, 60, pt(AMBER, 0.35 * gl * la, blur=26))
    c.drawRoundRect(skia.Rect(lx, ly - 52, lx + 34, ly + 6), 5, 5, pt(lc, la, False, 5))
    c.drawRect(skia.Rect(lx + 6, ly - 44, lx + 28, ly - 28), pt(lc, la))
    hp_ = skia.Path(); hp_.moveTo(lx + 34, ly - 40); hp_.lineTo(lx + 50, ly - 28); hp_.lineTo(lx + 50, ly - 4); c.drawPath(hp_, pt(lc, la, False, 5))
    # needle
    a_ = math.radians(nd)
    tipx, tipy = cx + R * 0.88 * math.cos(a_), cy + R * 0.88 * math.sin(a_)
    nx, ny = -math.sin(a_), math.cos(a_)
    p = skia.Path(); p.moveTo(cx + 12 * nx, cy + 12 * ny); p.lineTo(tipx, tipy); p.lineTo(cx - 12 * nx, cy - 12 * ny)
    p.lineTo(cx - 40 * math.cos(a_), cy - 40 * math.sin(a_)); p.close()
    if gl > 0: c.drawPath(p, pt((1, 0.35, 0.2), 0.6 * gl, blur=14))
    shadow(c, p, 0.7 * (1 - gl))
    c.drawPath(p, pt(mix(RED, (1, 0.45, 0.3), gl)))
    c.drawCircle(cx, cy, 30, pt(mix(INK, (0.2, 0.2, 0.2), gl))); c.drawCircle(cx - 6, cy - 7, 9, pt((1, 1, 1), 0.25))
    # tags after the sweep
    tka = ramp(t, g1 + 0.1, g1 + 0.45)
    tag(c, cx, cy + R + 62, [P.get('left', "WHAT'S LEFT TO EAT")], tka, -2, size=28, cl=RED, under=eout(ramp(t, g1 + 0.4, g1 + 0.8)))
    fa = ramp(t, g1, g1 + 0.3)
    a_f = math.radians(E0 + SW); tx(c, 'FULL', cx + R * 1.12 * math.cos(a_f), cy + R * 1.12 * math.sin(a_f) + 52, 22, GREEN, fa * (1 - gl), 'ExtraBold', 'center', track=3)
    c.restore()
    # the author's own line, set in serif like the book
    qc = mix(INK, (0.95, 0.92, 0.86), gl)
    for i, ln in enumerate(P.get('quote', [])):
        tx(c, ln, 540, 360 + i * 60, 52, qc, ramp(t, 0.1 + i * 0.25, 0.45 + i * 0.25), 'SerifI', 'center')
    tx(c, P.get('by', '— SAMUEL, TODAY'), 540, 360 + 60 * len(P.get('quote', [])), 22, mix(INK2, (0.8, 0.76, 0.7), gl), ramp(t, 0.8, 1.2), 'Bold', 'center', track=5)

# --------------------------------------------------- k_map: one-trip rule on a paper map (t3 step)
def sc_k_map(c, t, d, P, fx=None):
    tl = vt(P, P.get('loop', 0.18)); tsn = vt(P, P.get('sticky', 0.55))
    if fx is not None:
        fx.append(('paper', 0.2, 0.2)); fx.append(('marker', tl, 0.2)); fx.append(('paper', tsn, 0.15)); return
    c.save(); zoom(c, 540, 900, 1.0 + 0.05 * ease(t / d))
    title(c, P.get('title', []), 410, 84, ramp(t, 0, 0.25))
    tx(c, P.get('sub', ''), 540, 505, 32, INK2, ramp(t, 0.15, 0.4), 'ExtraBold', 'center', track=3)
    a, lift, dy = drop(t, 0.05, 0.4)
    c.save(); c.translate(0, dy); c.rotate(-2, 540, 900)
    l, tp, r, b = 110, 580, 970, 1250
    m = rr(l, tp, r, b, 4); shadow(c, m, lift)
    c.drawRRect(m, pt((0.965, 0.955, 0.925)))
    c.save(); c.clipRRect(m, True)
    c.drawRect(skia.Rect(640, 1010, 880, 1180), pt((0.78, 0.86, 0.72), 0.7))      # park
    for x in range(l + 40, r, 95): c.drawLine(x, tp, x, b, pt((0.82, 0.80, 0.75), 1, False, 14))
    for y in range(tp + 50, b, 95): c.drawLine(l, y, r, y, pt((0.82, 0.80, 0.75), 1, False, 14))
    c.drawLine(l, b - 40, r, tp + 120, pt((0.96, 0.86, 0.62), 1, False, 24))       # avenue
    for i in range(2):
        c.drawLine(l + 180 + i * 300, tp, l + 180 + i * 300, b, pt((1, 1, 1), 0.6, False, 3))
    c.restore()
    for k in range(4): c.drawLine(l + (r - l) * k / 3, tp, l + (r - l) * k / 3, b, pt(SHADOW, 0.08, False, 2))   # fold lines
    c.restore()
    pins = P['pins']   # [(label, x, y)]
    home = pins[0]
    # separate trips: grey dashed out-and-back, fading once the loop is drawn
    da = ramp(t, 0.3, 0.6) * (1 - 0.75 * ramp(t, tl, tl + 0.5))
    for (lab, x, y) in pins[1:]:
        p = skia.Path(); p.moveTo(home[1], home[2]); p.lineTo(home[1], y); p.lineTo(x, y)
        q = pt(INK2, 0.7 * da, False, 5); q.setPathEffect(skia.DashPathEffect.Make([14, 12], 0)); c.drawPath(p, q)
    # one loop in green marker
    loop = [(home[1], home[2])]
    for (lab, x, y) in pins[1:] + [home]:
        loop.append((loop[-1][0], y)); loop.append((x, y))
    pth = skia.Path(); pth.moveTo(*loop[0])
    for q_ in loop[1:]: pth.lineTo(*q_)
    q = pt(GREEN, 0.85, False, 13)
    kk = eout(ramp(t, tl, tl + 1.2))
    if kk < 1:
        pe = skia.TrimPathEffect.Make(0, max(kk, 1e-3))
        if pe is not None: q.setPathEffect(pe)
    if kk > 0.002: c.drawPath(pth, q)
    for i, (lab, x, y) in enumerate(pins):
        pa = ramp(t, 0.3 + i * 0.12, 0.5 + i * 0.12)
        if pa <= 0: continue
        yy = y - 30 * (1 - eout(pa))
        c.drawOval(skia.Rect(x - 14, y - 5, x + 14, y + 5), pt(SHADOW, 0.35, blur=3))
        p = skia.Path(); p.moveTo(x, yy); p.cubicTo(x - 30, yy - 40, x - 26, yy - 74, x, yy - 74); p.cubicTo(x + 26, yy - 74, x + 30, yy - 40, x, yy); p.close()
        c.drawPath(p, pt(RED if i else INK)); c.drawCircle(x, yy - 50, 9, pt((1, 1, 1)))
        tx(c, lab, x, yy - 92, 22, INK, pa, 'ExtraBold', 'center', track=2)
    sa, sl, sdy = drop(t, tsn, 0.35)
    sticky(c, 760, 1150 + sdy, 380, 200, 4, P.get('note', []), sa, 34, 'SerifBI', head=P.get('note_head'), lift=sl)
    c.restore()
    source(c, 'General info, not financial advice', 1342, ramp(t, 0.5, 0.9))

# ================================================================= wave-1 additions (Dec 2026). New scene types only;
# nothing above this line changes behaviour (k_deal gained an optional 'head', k_end optional 'stamp_t'/'note_t').

# --------------------------------------------------- k_flip: split-flap board (hook / before-after / rows). Values change
# by one flap per cell, so no invented in-between numbers are ever shown.
def _flap_half(c, x, y, w, h, ch, top, fs, scale=1., col=(0.96, 0.93, 0.86), shade=0.):
    mid = y + h / 2
    c.save(); c.translate(0, mid); c.scale(1, max(scale, 1e-3)); c.translate(0, -mid)
    c.clipRect(skia.Rect(x, y, x + w, mid) if top else skia.Rect(x, mid, x + w, y + h), True)
    base = (0.16, 0.155, 0.15) if top else (0.12, 0.115, 0.11)
    c.drawRRect(rr(x, y, x + w, y + h, 9), pt(mix(base, (0, 0, 0), shade)))
    if ch.strip():
        f = F('MonoB', fs); s = ch
        c.drawString(s, x + w / 2 - f.measureText(s) / 2, mid + fs * 0.36, f, pt(mix(col, (0.2, 0.2, 0.2), shade)))
    c.restore()

def flap(c, x, y, w, h, old, new, p, fs, col_old=(0.96, 0.93, 0.86), col_new=(0.96, 0.93, 0.86)):
    if p <= 0 or old == new and p < 1: _flap_half(c, x, y, w, h, old, True, fs, col=col_old); _flap_half(c, x, y, w, h, old, False, fs, col=col_old)
    elif p >= 1: _flap_half(c, x, y, w, h, new, True, fs, col=col_new); _flap_half(c, x, y, w, h, new, False, fs, col=col_new)
    else:
        _flap_half(c, x, y, w, h, new, True, fs, col=col_new)
        _flap_half(c, x, y, w, h, old, False, fs, col=col_old)
        if p < 0.5: _flap_half(c, x, y, w, h, old, True, fs, 1 - 2 * p, col_old, shade=0.5 * p)
        else: _flap_half(c, x, y, w, h, new, False, fs, 2 * p - 1, col_new, shade=0.5 * (1 - p))
    c.drawLine(x, y + h / 2, x + w, y + h / 2, pt((0.02, 0.02, 0.02), 1, False, 3))
    c.drawCircle(x + 3, y + h / 2, 3, pt((0.35, 0.35, 0.35))); c.drawCircle(x + w - 3, y + h / 2, 3, pt((0.35, 0.35, 0.35)))

def sc_k_flip(c, t, d, P, fx=None):
    """mode 'single': value shown from frame 0, stamp lands. mode 'change': frm flips to `to` at fraction `flip`.
    mode 'rows': several (label, value) rows, each underlined at its fraction in `marks`."""
    mode = P.get('mode', 'single'); tf = vt(P, P.get('flip', 0.5)); stg = 0.07
    ts = vt(P, P['stamp_f']) if 'stamp_f' in P else 0.75
    if mode == 'rows':
        rows = P['rows']; n = max(len(v) for _, v in rows)
    else:
        frm = P.get('frm', P.get('value', '')); to = P.get('to', P.get('value', ''))
        n = max(len(frm), len(to)); frm, to = frm.rjust(n), to.rjust(n)
    if fx is not None:
        fx.append(('paper', 0.05, 0.12))
        if mode == 'change':
            for i in range(n): fx.append(('tick', tf + i * stg + 0.11, 0.09))
            fx.append(('thud', tf + n * stg + 0.25, 0.18))
        if mode == 'rows':
            for j, f_ in enumerate(P.get('marks', [])): fx.append(('marker', vt(P, f_), 0.14))
        if P.get('stamp'): fx.append(('stamp', ts, 0.3))
        return
    c.save(); zoom(c, 540, 900, 1.0 + 0.05 * ease(t / d))
    tl = P.get('title', [])
    title(c, tl, 395, 74, 1.0, P.get('title_col', [INK] * (len(tl) - 1) + [RED]))
    if mode == 'rows':
        cw = min(92, 600 / n - 8); chh = cw * 1.45; fs = cw * 1.1
        top = 560; rowh = chh + 92
        l, r = 110, 970; b = top + 40 + rowh * len(rows)
        steel(c, l, top, r, b, 30, dark=True)
        for j, (lab, val) in enumerate(rows):
            y = top + 50 + j * rowh
            tx(c, lab, 540, y + 24, 26, (0.85, 0.82, 0.76), 1, 'Bold', 'center', track=5)
            val = val.rjust(n); x0 = 540 - (n * (cw + 8) - 8) / 2
            for i, ch in enumerate(val): flap(c, x0 + i * (cw + 8), y + 40, cw, chh, ch, ch, 1, fs)
            if j < len(P.get('marks', [])):
                k = eout(ramp(t, vt(P, P['marks'][j]), vt(P, P['marks'][j]) + 0.4))
                marker(c, [(x0 - 10, y + 40 + chh + 14), (x0 + n * (cw + 8) + 2, y + 40 + chh + 10)], AMBER, k, 9, 0.9)
        c.restore()
        source(c, P.get('source', ''), 1342, ramp(t, 0.5, 0.9))
        return
    cw = min(168, 760 / n - 10); chh = cw * 1.5; fs = cw * 1.12
    wtot = n * (cw + 10) - 10; x0 = 540 - wtot / 2
    top = 600; l, r = min(x0 - 60, 220), max(x0 + wtot + 60, 860); b = top + chh + 150
    steel(c, l, top, r, b, 30, dark=True)
    tx(c, P.get('label', ''), 540, top + 60, 25, (0.85, 0.82, 0.76), 1, 'Bold', 'center', track=5)
    cn = CL.get(P.get('to_col', 'W'), INK); cn = mix(cn, (1, 1, 1), 0.25) if P.get('to_col', 'W') != 'W' else (0.96, 0.93, 0.86)
    for i in range(n):
        p = ramp(t, tf + i * stg, tf + i * stg + 0.22) if mode == 'change' else 1
        flap(c, x0 + i * (cw + 10), top + 95, cw, chh, frm[i], to[i], p, fs, col_new=cn if mode == 'change' else (0.96, 0.93, 0.86))
    if mode == 'change' and P.get('d0'):
        k = ramp(t, tf + n * stg * 0.5, tf + n * stg * 0.5 + 0.12)
        tag(c, 540, b + 70, [P['d0'] if k < 0.5 else P['d1']], 1, -2, size=32, w=340, cl=INK if k < 0.5 else RED,
            under=eout(ramp(t, tf + n * stg + 0.2, tf + n * stg + 0.6)))
    elif P.get('tagline'):
        tag(c, 540, b + 70, [P['tagline']], 1, -2, size=30, w=None)
    for i, ln in enumerate(P.get('sub', [])):
        tx(c, ln, 540, b + 175 + i * 46, 36, INK, 1.0, 'ExtraBold', 'center')
    if P.get('stamp'): stamp(c, P['stamp'], 780, top - 10, t, ts, RED, 40, rot=-7)
    c.restore()
    source(c, P.get('source', ''), 1342, ramp(t, 0.5, 0.9))

# --------------------------------------------------- k_bill: a paper bill / statement / letter with one big real number
def sc_k_bill(c, t, d, P, fx=None):
    kind = P.get('kind', 'statement'); ts = vt(P, P.get('stamp_f', 0.6)); th = vt(P, P.get('circle_f', 0.3))
    if fx is not None:
        fx.append(('paper', 0.04, 0.16)); fx.append(('marker', th, 0.16))
        if P.get('stamp'): fx.append(('stamp', ts, 0.3))
        return
    hc = {'statement': INK, 'medical': BLUE, 'letter': INK2, 'utility': GREEN}.get(kind, INK)
    c.save(); zoom(c, 540, 900, 1.0 + 0.05 * ease(t / d))
    title(c, P.get('title', []), 400, 70, 1.0, P.get('title_col', INK))
    if kind == 'letter':   # envelope underneath, peeking out
        c.save(); c.rotate(6, 600, 1150)
        env = rr(250, 1010, 990, 1300, 6); shadow(c, env, 0.8); c.drawRRect(env, pt((0.95, 0.93, 0.89)))
        c.drawRRect(rr(330, 1120, 700, 1220, 6), pt((0.86, 0.85, 0.82)))
        c.drawRect(skia.Rect(345, 1140, 560, 1150), pt(INK2, 0.5)); c.drawRect(skia.Rect(345, 1170, 620, 1180), pt(INK2, 0.5))
        c.restore()
    l, tp, r, b = 150, 500, 930, 1225
    c.save(); c.rotate(-1.5, 540, 860)
    doc = rr(l, tp, r, b, 4); shadow(c, doc, 1.0); c.drawRRect(doc, pt(RECEIPT))
    c.drawRect(skia.Rect(l, tp, r, tp + 74), pt(hc, 0.92))
    tx(c, P.get('doc', 'STATEMENT'), l + 36, tp + 49, 28, (1, 1, 1), 1, 'Bold', track=4)
    if kind == 'medical':
        cx_, cy_ = r - 60, tp + 37
        c.drawRect(skia.Rect(cx_ - 7, cy_ - 22, cx_ + 7, cy_ + 22), pt((1, 1, 1))); c.drawRect(skia.Rect(cx_ - 22, cy_ - 7, cx_ + 22, cy_ + 7), pt((1, 1, 1)))
    else:
        c.drawRoundRect(skia.Rect(r - 92, tp + 18, r - 36, tp + 56), 6, 6, pt((1, 1, 1), 0.85))
    # name/address block as plain grey bars (no invented numbers)
    for i, wdt in enumerate((260, 210, 230)): c.drawRect(skia.Rect(l + 36, tp + 104 + i * 22, l + 36 + wdt, tp + 114 + i * 22), pt(INK2, 0.35))
    tx(c, P.get('head', ''), 540, tp + 230, 30, INK2, 1, 'Bold', 'center', track=3)
    big = P.get('big', ''); bs = P.get('big_size', 150)
    tx(c, big, 540, tp + 230 + bs * 0.95, bs, CL.get(P.get('big_col', 'R'), RED), 1, 'Black', 'center')
    bw = tw(big, bs)
    k = eout(ramp(t, th, th + 0.6))
    if k > 0:
        cyb = tp + 230 + bs * 0.62
        pts = [(540 + (bw / 2 + 46) * math.cos(u) * (1 + 0.004 * j), cyb + (bs * 0.52) * math.sin(u) * (1 + 0.005 * j))
               for j, u in enumerate([math.pi * (0.95 + 2.1 * q / 24) for q in range(25)])]
        marker(c, pts, RED, k, 7, 0.85)
    for i, ln in enumerate(P.get('sub', [])):
        tx(c, ln, 540, tp + 300 + bs + i * 42, 32, INK, 1, 'ExtraBold', 'center')
    y = tp + 330 + bs + 42 * len(P.get('sub', []))
    if kind == 'utility':
        tx(c, 'USAGE, LAST 12 MONTHS', l + 40, y + 20, 20, INK2, 1, 'Bold', track=2)
        hts = [70, 62, 44, 30, 24, 28, 34, 30, 26, 38, 60, 82]
        for i, hh in enumerate(hts):
            g_ = ramp(t, 0.1 + i * 0.04, 0.4 + i * 0.04)
            c.drawRect(skia.Rect(l + 40 + i * 58, y + 130 - hh * g_, l + 40 + i * 58 + 40, y + 130), pt(RED if i >= 10 else INK2, 0.75))
    else:
        for i, lab in enumerate(P.get('rows', [])):
            yy = y + 20 + i * 48
            c.drawLine(l + 36, yy + 14, r - 36, yy + 14, pt((0, 0, 0), 0.08, False, 1.5))
            tx(c, lab, l + 40, yy, 22, INK2, 1, 'MonoB')
            c.drawRoundRect(skia.Rect(r - 160, yy - 18, r - 40, yy), 5, 5, pt(INK2, 0.3))
    c.restore()
    if P.get('stamp'): stamp(c, P['stamp'], P.get('stamp_x', 720), P.get('stamp_y', 1150), t, ts, RED, 40, rot=-8)
    c.restore()
    source(c, P.get('source', ''), 1342, ramp(t, 0.4, 0.8))

# --------------------------------------------------- k_cal: December 2026 wall calendar, dates circled in marker
def sc_k_cal(c, t, d, P, fx=None):
    marks = P.get('marks', [])   # [(day, short, colour code, fraction)]
    if fx is not None:
        fx.append(('paper', 0.05, 0.16))
        for (_, _, _, f_) in marks: fx.append(('marker', vt(P, f_), 0.18))
        return
    c.save(); zoom(c, 540, 900, 1.0 + 0.05 * ease(t / d))
    tx(c, P.get('big', ''), 540, 470, P.get('big_size', 130), CL.get(P.get('big_col', 'R'), RED), 1, 'Black', 'center')
    for i, ln in enumerate(P.get('sub', [])):
        tx(c, ln, 540, 530 + i * 44, 36, INK, 1, 'ExtraBold', 'center')
    l, tp, r = 120, 620, 960; cwid = (r - l) / 7; rh = 98
    b = tp + 150 + rh * 5 + 20
    c.save(); c.rotate(-1.2, 540, 950)
    pg = rr(l, tp, r, b, 6); shadow(c, pg, 1.0); c.drawRRect(pg, pt(RECEIPT))
    c.drawRect(skia.Rect(l, tp, r, tp + 70), pt(RED, 0.9))
    for i in range(9):
        x = l + 60 + i * (r - l - 120) / 8
        c.drawCircle(x, tp + 2, 10, pt((0.3, 0.3, 0.3))); c.drawRoundRect(skia.Rect(x - 4, tp - 22, x + 4, tp + 12), 4, 4, pt((0.55, 0.55, 0.55)))
    tx(c, 'DECEMBER 2026', 540, tp + 48, 32, (1, 1, 1), 1, 'Black', 'center', track=6)
    for i, dn in enumerate('SMTWTFS'): tx(c, dn, l + cwid * (i + 0.5), tp + 112, 22, INK2, 1, 'Bold', 'center')
    gy = tp + 130
    for k in range(6): c.drawLine(l + 14, gy + k * rh, r - 14, gy + k * rh, pt((0, 0, 0), 0.10, False, 1.5))
    for i in range(1, 7): c.drawLine(l + i * cwid, gy, l + i * cwid, gy + 5 * rh, pt((0, 0, 0), 0.07, False, 1.5))
    def cell(day): k = day + 1; return l + (k % 7) * cwid, gy + (k // 7) * rh     # Dec 1, 2026 is a Tuesday
    today = P.get('today')
    for day in range(1, 32):
        x, y = cell(day)
        if day == today: c.drawRect(skia.Rect(x + 3, y + 3, x + cwid - 3, y + rh - 3), pt(STICKY, 0.8))
        past = today and day < today
        tx(c, str(day), x + 14, y + 34, 28, INK2 if past else INK, 0.55 if past else 1, 'Bold')
        if past: c.drawLine(x + 22, y + rh - 22, x + cwid - 22, y + 22, pt(INK2, 0.35, False, 3))
    # launch day, always marked in blue
    x, y = cell(15)
    if P.get('book', True): tx(c, 'BOOK', x + cwid / 2, y + rh - 18, 18, BLUE, 1, 'ExtraBold', 'center', track=1)
    for (day, short, col, f_) in marks:
        x, y = cell(day); k = eout(ramp(t, vt(P, f_), vt(P, f_) + 0.5)); cl_ = CL.get(col, RED)
        cx_, cy_ = x + cwid / 2, y + rh / 2
        pts = [(cx_ + cwid * 0.56 * math.cos(u) * (1 + 0.03 * j), cy_ + rh * 0.54 * math.sin(u) * (1 + 0.04 * j)) for j, u in enumerate([math.pi * (0.9 + 2.15 * q / 24) for q in range(25)])]
        marker(c, pts, cl_, k, 7, 0.9)
        tx(c, short, cx_, y + rh - 16, 19, cl_, ramp(t, vt(P, f_) + 0.2, vt(P, f_) + 0.4), 'Black', 'center', track=1)
    c.restore()
    for j, (lab, x_, y_, f_) in enumerate(P.get('notes', [])):
        sa, sl, sdy = drop(t, vt(P, f_), 0.35)
        sticky(c, x_, y_ + sdy, 340, 70 + 44 * len(lab), [-4, 3, -2][j % 3], lab, sa, 36, 'SerifBI', lift=sl)
    c.restore()
    source(c, P.get('source', ''), 1342, ramp(t, 0.4, 0.8))

# --------------------------------------------------- k_note: the usual advice on a sticky gets X'd, the real move lands
def sc_k_note(c, t, d, P, fx=None):
    tsk, trv = vt(P, P.get('strike', 0.15)), vt(P, P.get('reveal', 0.55))
    if fx is not None:
        fx.append(('paper', 0.05, 0.16)); fx.append(('marker', tsk, 0.2)); fx.append(('thud', tsk + 0.25, 0.16)); fx.append(('paper', trv, 0.2)); return
    c.save(); zoom(c, 540, 880, 1.0 + 0.05 * ease(t / d))
    tx(c, P.get('qhead', 'THE USUAL ADVICE'), 540, 400, 30, INK2, ramp(t, 0, 0.2), 'ExtraBold', 'center', track=5)
    a, lift, dy = drop(t, 0.0, 0.3)
    q = P['q']; qs = P.get('qsize', 74)
    sticky(c, 520, 640 + dy, 720, 150 + qs * 1.16 * len(q), -3, q, a, qs, 'SerifBI', lift=lift)
    k1 = eout(ramp(t, tsk, tsk + 0.3)); k2 = eout(ramp(t, tsk + 0.2, tsk + 0.5))
    hh = (150 + qs * 1.16 * len(q)) / 2
    marker(c, [(210, 640 - hh + 30), (520, 640), (830, 640 + hh - 20)], RED, k1, 16, 0.85)
    marker(c, [(830, 640 - hh + 20), (520, 650), (215, 640 + hh - 30)], RED, k2, 16, 0.85)
    sa, sl, sdy = drop(t, trv, 0.35)
    al = P['a']; as_ = P.get('asize', 58); acl = CL.get(P.get('a_col', 'G'), GREEN)
    ah = 130 + as_ * 1.16 * len(al)
    if sa > 0:
        c.save(); c.translate(560, 1000 + ah / 2 - 100 + sdy); c.rotate(2.5)
        s_ = 1 + 0.12 * (sl - 1); c.scale(s_, s_)
        if sa < 1: c.saveLayerAlpha(None, int(255 * sa))
        rect = rr(-370, -ah / 2, 370, ah / 2, 4); shadow(c, rect, sl); c.drawRRect(rect, pt(RECEIPT))
        for k in range(1, int(ah / 52)): c.drawLine(-370, -ah / 2 + 40 + k * 52, 370, -ah / 2 + 40 + k * 52, pt(BLUE, 0.12, False, 1.5))
        c.drawLine(-370, -ah / 2 + 52, 370, -ah / 2 + 52, pt(RED, 0.35, False, 2))
        tx(c, P.get('ahead', 'WHAT ACTUALLY HELPS'), -340, -ah / 2 + 38, 22, INK2, 1, 'Bold', track=3)
        for i, ln in enumerate(al): tx(c, ln, -340, -ah / 2 + 108 + i * as_ * 1.16, as_, acl, 1, 'SerifBI')
        if sa < 1: c.restore()
        c.restore()
    c.restore()
    if P.get('source'): source(c, P['source'], 1342, ramp(t, 0.4, 0.8))

# --------------------------------------------------- k_list: one free step, handwritten on a notepad and checked off
def sc_k_list(c, t, d, P, fx=None):
    items = P['items']; at = [vt(P, f_) for f_ in P['at']]
    if fx is not None:
        fx.append(('paper', 0.05, 0.16))
        for x in at: fx.append(('marker', x, 0.16)); fx.append(('tap', x + 0.75, 0.16))
        return
    c.save(); zoom(c, 540, 880, 1.0 + 0.05 * ease(t / d))
    title(c, P.get('title', []), 405, 76, ramp(t, 0, 0.2), P.get('title_col', INK))
    a, lift, dy = drop(t, 0.0, 0.35)
    l, tp, r = 140, 520 + 70 * (len(P.get('title', [])) - 1), 940
    b = min(1250, tp + 178 + sum(62 * len(x) + 40 for x in items) + 60)
    c.save(); c.translate(0, dy); c.rotate(-1.5, 540, 880)
    style = P.get('style', 'notepad')   # notepad | legal | index
    paper_ = {'legal': (0.99, 0.95, 0.72), 'index': (0.995, 0.993, 0.985)}.get(style, RECEIPT)
    pad = rr(l, tp, r, b, 6); shadow(c, pad, lift); c.drawRRect(pad, pt(paper_))
    if style == 'notepad': c.drawRect(skia.Rect(l, tp, r, tp + 34), pt(RED, 0.85))
    elif style == 'legal': c.drawRect(skia.Rect(l, tp, r, tp + 34), pt(INK2, 0.55))
    for y in range(int(tp + 120), int(b - 20), 62): c.drawLine(l + 10, y, r - 10, y, pt(BLUE, 0.16, False, 2))
    c.drawLine(l + 92, tp + 34, l + 92, b, pt(RED, 0.35, False, 2))
    tx(c, P.get('head', 'FREE STEP'), l + 112, tp + 102, 30, INK2, 1, 'Bold', track=4)
    y = tp + 178
    for i, lines in enumerate(items):
        k = ramp(t, at[i], at[i] + 0.7)
        tx(c, f'{i + 1}.', l + 46, y, 42, INK, ramp(t, at[i] - 0.05, at[i] + 0.1), 'SerifBI', 'center')
        for j, ln in enumerate(lines):
            if k <= 0: break
            wln = tw(ln, 42, 'SerifBI'); kj = clamp(k * len(lines) - j)
            if kj <= 0: continue
            c.save(); c.clipRect(skia.Rect(l + 100, y + j * 62 - 50, l + 112 + wln * kj, y + j * 62 + 16)); tx(c, ln, l + 112, y + j * 62, 42, INK, 1, 'SerifBI'); c.restore()
        ck = eout(ramp(t, at[i] + 0.75, at[i] + 1.0))
        marker(c, [(r - 92, y - 18), (r - 72, y + 4), (r - 36, y - 44)], GREEN, ck, 8, 0.95)
        y += 62 * len(lines) + 40
    c.restore()
    c.restore()
    source(c, 'General info, not financial advice', 1342, ramp(t, 0.5, 0.9))

for _k, _v in list(globals().items()):
    if _k.startswith('sc_k_'): bp.SCENE_FN[_k[3:]] = _v

# ================================================================= VIDEO
class TableVideo(NoirVideo):
    LEAD, TR = 0.08, 0.34

    def __init__(self, key, date, scenes, workdir, channel='book', speed=1.18):
        super().__init__(key, date, scenes, workdir, channel)
        self.SPEED = speed

    MAXGAP = 0.14   # punctuation pauses inside a line are shortened to this (short-form pacing)

    def voice(self, K):
        """Same as bp.Video.voice, plus tightening of long pauses inside each line (cache key marks it)."""
        self.vo = []
        for i, s in enumerate(self.scenes):
            path = f'{self.wd}/vo{i}.wav'; txt = path + '.txt'
            key = f"{self.VOICE}|{self.SPEED}|tight{self.MAXGAP}|{s['say']}"
            if not (os.path.exists(path) and os.path.exists(txt) and open(txt).read() == key):
                ph = K.tokenizer.phonemize(s['say'], 'en-us').replace('spˈiəɹə', 'spˈɛɹɑː')
                a, sr = K.create(ph, voice=self.VOICE, speed=self.SPEED, lang='en-us', is_phonemes=True)
                idx = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, idx[0] - 200):idx[-1] + 1200]
                loud = np.convolve(np.abs(a) > 0.01, np.ones(240) / 240, 'same') > 0
                keep = np.ones(len(a), bool); j = 0; mg = int(self.MAXGAP * sr)
                while j < len(a):
                    if not loud[j]:
                        k = j
                        while k < len(a) and not loud[k]: k += 1
                        if k - j > mg and k < len(a): keep[j + mg // 2:k - mg // 2] = False
                        j = k
                    else: j += 1
                a = a[keep]
                sf.write(path, a, sr); open(txt, 'w').write(key)
            self.vo.append(sf.info(path).duration)
        self.starts, self.durs = [], []; t = 0.0
        for i, s in enumerate(self.scenes):
            self.starts.append(t); self.durs.append(self.LEAD + self.vo[i] + s.get('pad', 0.6)); t += self.durs[-1]
        self.total = t
        self._captions()
        for i, sc in enumerate(self.scenes): sc.setdefault('P', {})['_vo'] = self.vo[i]

    def render_scene(self, c, i, T, dy=0.):
        s = self.scenes[i]
        c.save(); c.translate(0, dy)
        table(c)
        bp.SCENE_FN[s['type']](c, max(0., T - self.starts[i]), self.durs[i], s.get('P', {}))
        c.restore()

    def frame(self, c, fi):
        T = fi / FPS; n = len(self.scenes); h = self.TR / 2
        i = max([k for k in range(n) if self.starts[k] <= T] or [0])
        pair = None
        if i + 1 < n and T > self.starts[i + 1] - h and self.scenes[i + 1].get('tr', 'whip') == 'whip': pair = (i, i + 1, self.starts[i + 1])
        elif i > 0 and T < self.starts[i] + h and self.scenes[i].get('tr', 'whip') == 'whip': pair = (i - 1, i, self.starts[i])
        if pair:
            a, b, bt = pair; p = clamp((T - (bt - h)) / self.TR); off = ease(p) * H
            sig = 34 * math.sin(math.pi * p)
            if sig > 1: c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(0.1, sig)))
            self.render_scene(c, a, T, -off); self.render_scene(c, b, T, H - off)
            if sig > 1: c.restore()
        else:
            self.render_scene(c, i, T)
        light(c)
        dk = 0. if pair else self.scenes[i].get('P', {}).get('_dark', 0.)
        self._dk = dk
        # paper band behind captions so they always read (goes dark with the scene)
        band = mix(PAPER, (0.03, 0.026, 0.024), dk)
        y0 = CAP_Y - 115
        g = skia.GradientShader.MakeLinear([(0, y0), (0, y0 + 220)],
                                           [skia.Color4f(*band, 0).toColor(), skia.Color4f(*band, 0.88).toColor(), skia.Color4f(*band, 0.88).toColor(), skia.Color4f(*band, 0).toColor()], [0, 0.27, 0.68, 1])
        c.drawRect(skia.Rect(0, y0, W, y0 + 220), skia.Paint(Shader=g))
        self.draw_caption(c, T); self.draw_badge(c); self.grain(c, fi)

    def grain(self, c, fi):
        sh = bp._NOISE.makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, skia.SamplingOptions(), skia.Matrix.Translate((fi * 137) % 512, (fi * 71) % 512))
        p = skia.Paint(Shader=sh, Alphaf=0.05); p.setBlendMode(skia.BlendMode.kOverlay); c.drawPaint(p)

    def draw_caption(self, c, T):
        shown = [x for x in self.caps if x[0] <= T]
        if not shown: return
        cid = shown[-1][1]; si = cid[0]
        if T > self.starts[si] + self.durs[si] - 0.05: return
        words = [x for x in shown if x[1] == cid]; allw = [x for x in self.caps if x[1] == cid]
        size = 56
        while True:
            f = F('Black', size); sp = f.measureText(' ') * 1.1
            total = sum(f.measureText(w) for _, _, w, _ in allw) + sp * (len(allw) - 1)
            if total < 940 or size < 36: break
            size -= 2
        x = 540 - total / 2; y = CAP_Y
        for (ts, _, w, cl) in words:
            a = ramp(T, ts, ts + 0.06); dy = 8 * (1 - eout(ramp(T, ts, ts + 0.14)))
            code = _CODE.get(cl, 'W'); ww = f.measureText(w)
            if code in HL:
                k = eout(ramp(T, ts, ts + 0.18))
                hp = skia.Path(); hx0, hx1 = x - 8, x - 8 + (ww + 16) * k
                hp.moveTo(hx0, y - size * 0.62); hp.lineTo(hx1, y - size * 0.66); hp.lineTo(hx1 + 3, y + size * 0.14); hp.lineTo(hx0 - 2, y + size * 0.18); hp.close()
                c.drawPath(hp, pt(HL[code], 0.85 * a))
            c.drawString(w, x, y + dy, f, pt(mix(INK, (0.96, 0.93, 0.87), getattr(self, '_dk', 0.) * (0 if code in HL else 1)), a))
            x += ww + sp

    def draw_badge(self, c):
        s = self.badge_text(); size = 23
        w_ = tw(s, size, 'Bold', 3)
        c.save(); c.translate(540, BADGE_Y); c.rotate(-1.2)
        r = rr(-w_ / 2 - 30, -26, w_ / 2 + 30, 26, 6)
        shadow(c, r, 0.7); c.drawRRect(r, pt(RECEIPT))
        c.drawRRect(rr(-w_ / 2 - 24, -20, w_ / 2 + 24, 20, 4), pt(RED, 0.9, False, 2))
        tx(c, s, 0, 8, size, RED, 1, 'Bold', 'center', track=3)
        c.restore()

    def audio(self):
        sr = 24000; n = int((self.total + 0.6) * sr); voice = np.zeros(n); fx = np.zeros(n)
        tt = np.arange(n) / sr; rng = np.random.default_rng(len(self.key))
        def add(buf, s, at, g=1.):
            i = int(at * sr)
            if i >= n or i < 0: return
            j = min(n, i + len(s)); buf[i:j] += s[:j - i] * g
        def env(m, k): return np.exp(-np.linspace(0, k, m))
        def lp(x, k): return np.convolve(x, np.ones(k) / k, 'same')
        def tick(g): m = int(0.03 * sr); return np.sin(2 * np.pi * rng.uniform(1700, 2300) * np.arange(m) / sr) * env(m, 9) * g
        def whoosh(g=1.): m = int(0.38 * sr); e = np.sin(np.linspace(0, np.pi, m)) ** 2; return lp(rng.standard_normal(m), 30) * e * 0.5 * g
        def clack(g):   # ivory on ivory: short bright knock
            m = int(0.07 * sr); x = np.arange(m) / sr
            return (np.sin(2 * np.pi * 2350 * x) * 0.5 + np.sin(2 * np.pi * 1180 * x) * 0.6 + rng.standard_normal(m) * 0.35) * env(m, 22) * g
        def thud(g):
            m = int(0.25 * sr); x = np.arange(m) / sr
            return (np.sin(2 * np.pi * (90 - 120 * x) * x) * np.exp(-x * 18) + rng.standard_normal(m) * np.exp(-x * 40) * 0.3) * g
        def pop(g): m = int(0.09 * sr); x = np.linspace(0, 0.09, m); return np.sin(2 * np.pi * (600 - 3000 * x) * x) * np.exp(-x * 40) * g
        def rise(g): m = int(0.6 * sr); x = np.arange(m) / sr; return np.sin(2 * np.pi * (300 + 500 * x) * x) * np.sin(np.linspace(0, np.pi, m)) * g * 0.4
        def boom(g): m = int(1.6 * sr); x = np.arange(m) / sr; return np.sin(2 * np.pi * (48 - 10 * x) * x) * np.exp(-x * 2.2) * g
        def paper(g):   # paper set down: soft filtered noise slap
            m = int(0.16 * sr); return (lp(rng.standard_normal(m), 6) * env(m, 12) + lp(rng.standard_normal(m), 2) * env(m, 40) * 0.4) * g
        def clink(g):
            m = int(0.35 * sr); x = np.arange(m) / sr; f0 = rng.uniform(2900, 3400)
            return (np.sin(2 * np.pi * f0 * x) + 0.6 * np.sin(2 * np.pi * f0 * 1.52 * x) + 0.3 * np.sin(2 * np.pi * f0 * 2.7 * x)) * np.exp(-x * 14) * g * 0.6
        def stamp_(g):
            m = int(0.22 * sr); x = np.arange(m) / sr
            return (np.sin(2 * np.pi * (140 - 200 * x) * x) * np.exp(-x * 22) + lp(rng.standard_normal(m), 3) * np.exp(-x * 35) * 0.8) * g
        def printer(g):   # thermal printer burst
            m = int(0.32 * sr); x = np.arange(m) / sr
            am = (np.sin(2 * np.pi * 60 * x) > 0).astype(float) * 0.6 + 0.4
            return lp(rng.standard_normal(m), 3) * am * np.sin(np.linspace(0, np.pi, m)) ** 0.5 * g * 0.6
        def tap(g): m = int(0.04 * sr); return lp(rng.standard_normal(m), 4) * env(m, 18) * g
        def marker_(g): m = int(0.5 * sr); return lp(rng.standard_normal(m), 2) * np.sin(np.linspace(0, np.pi, m)) * (0.6 + 0.4 * np.sin(np.linspace(0, 40, m))) * g * 0.4
        def buzz(g): m = int(0.35 * sr); x = np.arange(m) / sr; return np.sign(np.sin(2 * np.pi * 220 * x)) * 0.3 * (x < 0.15) * g + np.sign(np.sin(2 * np.pi * 220 * x)) * 0.3 * (x > 0.2) * g
        def ring(g):
            m = int(1.0 * sr); x = np.arange(m) / sr
            return (np.sin(2 * np.pi * 440 * x) + np.sin(2 * np.pi * 480 * x)) * 0.25 * ((x % 0.5) < 0.35) * np.exp(-x * 1.2) * g
        def hum(g): m = int(2.0 * sr); x = np.arange(m) / sr; return (np.sin(2 * np.pi * 55 * x) + 0.4 * np.sin(2 * np.pi * 110 * x)) * np.sin(np.linspace(0, np.pi, m)) * g
        FX = dict(tick=tick, clack=clack, thud=thud, pop=pop, rise=rise, boom=boom, paper=paper, clink=clink, stamp=stamp_,
                  print=printer, tap=tap, marker=marker_, buzz=buzz, ring=ring, hum=hum)
        for i, s in enumerate(self.scenes):
            a, _ = sf.read(f'{self.wd}/vo{i}.wav'); add(voice, a, self.starts[i] + self.LEAD)
            if i and s.get('tr', 'whip') == 'whip': add(fx, whoosh(0.8), self.starts[i] - 0.2)
            ev = []; bp.SCENE_FN[s['type']](None, 0, self.durs[i], s.get('P', {}), fx=ev)
            for name, at, g in ev: add(fx, FX[name](g), self.starts[i] + at)
        # warm felt-piano bed (book chords), very low, ducked under the voice
        chords, step = self.ch['chords'], 0.46
        piano = np.zeros(n); m = int(1.6 * sr); x = np.arange(m) / sr; k = 0; t = 0.3
        while t < n / sr - 0.8:
            chd = chords[(k // 8) % 4]; f = chd[[0, 1, 2, 3, 2, 1, 2, 3][k % 8]]
            note = (np.sin(2 * np.pi * f * x) + 0.35 * np.sin(4 * np.pi * f * x)) * np.exp(-x * 3.0) * (1 - np.exp(-x * 200))
            i0 = int(t * sr); j0 = min(n, i0 + m); piano[i0:j0] += note[:j0 - i0] * (0.9 if k % 8 == 0 else 0.6); k += 1; t += step
        d0 = int(0.23 * sr); rev = piano.copy()
        for g in (0.45, 0.25, 0.12): rev[d0:] += piano[:-d0] * g; d0 += int(0.17 * sr)
        rev *= np.clip(tt / 0.6, 0, 1) * np.clip((n / sr - tt) / 1.5, 0, 1)
        envv = np.convolve((np.abs(voice) > 0.01).astype(float), np.ones(4800) / 4800, 'same')
        out = voice + fx * 0.9 + rev * 0.05 * (1 - 0.5 * np.clip(envv * 3, 0, 1))
        out /= max(1e-6, np.abs(out).max()) / 0.92
        sf.write(f'{self.wd}/mix.wav', out, sr)

from noir import CAP_Y, BADGE_Y

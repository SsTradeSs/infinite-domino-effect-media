"""Domino Noir, layer 1: drawing primitives, icons, the Blueprint scene library and the base Video renderer."""
import json, math, random, re, subprocess, os, datetime
import numpy as np, soundfile as sf, skia

W, H, FPS = 1080, 1920, 30
WHITE = (0.94, 0.95, 0.96); BLUE = (0.23, 0.64, 1.0); RED = (1.0, 0.27, 0.27)
GREEN = (0.30, 0.95, 0.55); GREY = (0.55, 0.58, 0.62); AMBER = (1.0, 0.75, 0.3)
COL = {'B': BLUE, 'R': RED, 'G': GREEN, 'W': WHITE, 'A': AMBER, 'Y': GREY}
HERE = os.path.dirname(os.path.abspath(__file__))
FONTDIR = next((d for d in [os.environ.get('DN_FONTS', ''), os.path.join(HERE, 'assets/fonts/'), '/usr/share/fonts/opentype/inter/']
                if d and os.path.exists(os.path.join(d, 'Inter-Black.otf'))), '/usr/share/fonts/opentype/inter/')
TF = {k: skia.Typeface.MakeFromFile(FONTDIR + f'Inter-{k}.otf') for k in ['Black', 'ExtraBold', 'Bold', 'SemiBold', 'Medium']}
_cover_path = os.environ.get('DN_COVER', os.path.join(HERE, 'assets/book_cover.jpg'))
COVER = skia.Image.open(_cover_path) if os.path.exists(_cover_path) else None
LAUNCH = datetime.date(2026, 12, 15)

def font(w, s): return skia.Font(TF[w], s)
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def eout(x): x = clamp(x); return 1 - (1 - x) ** 3
def ramp(t, a, b): return clamp((t - a) / (b - a)) if b > a else float(t >= a)
def col(c): return COL[c] if isinstance(c, str) else c

def paint(c, a=1., w=3., fill=False, trim=None, blur=0, dash=None):
    p = skia.Paint(AntiAlias=True, Color4f=skia.Color4f(*col(c), clamp(a)))
    p.setStyle(skia.Paint.kFill_Style if fill else skia.Paint.kStroke_Style)
    p.setStrokeWidth(w); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if trim is not None and trim < 1:
        pe = skia.TrimPathEffect.Make(0, max(trim, 1e-3))
        if pe is not None: p.setPathEffect(pe)
    if dash: p.setPathEffect(skia.DashPathEffect.Make(dash, 0))
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p

def stroke(c, path, cl=WHITE, a=1., w=3., trim=1., glow=True):
    if trim <= 0.002 or a <= 0: return
    if glow: c.drawPath(path, paint(cl, a * 0.35, w * 3, trim=trim, blur=6))
    c.drawPath(path, paint(cl, a, w, trim=trim))

def line(*pts):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    return p

def rect(l, t, r, b, rr=0):
    p = skia.Path()
    if rr: p.addRRect(skia.RRect.MakeRectXY(skia.Rect(l, t, r, b), rr, rr))
    else: p.addRect(skia.Rect(l, t, r, b))
    return p

def circ(x, y, r):
    p = skia.Path(); p.addCircle(x, y, r); return p

def tw(s, size, w='Bold', track=0.):
    f = font(w, size)
    return sum(f.measureText(ch) for ch in s) + track * (len(s) - 1) if track else f.measureText(s)

def text(c, s, x, y, size, cl=WHITE, a=1., w='Bold', align='left', track=0.):
    if a <= 0: return
    f = font(w, size); p = paint(cl, a, fill=True)
    total = tw(s, size, w, track)
    x0 = x - (total / 2 if align == 'center' else total if align == 'right' else 0)
    if track:
        for ch in s:
            c.drawString(ch, x0, y, f, p); x0 += f.measureText(ch) + track
    else:
        c.drawString(s, x0, y, f, p)

def wrap(s, size, maxw, w='Bold', track=0.):
    out, cur = [], ''
    for word in s.split():
        t = (cur + ' ' + word).strip()
        if tw(t, size, w, track) > maxw and cur: out.append(cur); cur = word
        else: cur = t
    if cur: out.append(cur)
    return out

def person(c, x, y, u, cl=WHITE, a=1., glow=False):
    p = paint(cl, a, fill=True)
    if glow:
        g = paint(cl, a * 0.55, fill=True, blur=u * 0.18)
        c.drawCircle(x, y - u * 0.82, u * 0.16, g)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - u * 0.2, y - u * 0.6, x + u * 0.2, y), u * 0.14, u * 0.14), g)
    c.drawCircle(x, y - u * 0.82, u * 0.15, p)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - u * 0.19, y - u * 0.6, x + u * 0.19, y), u * 0.15, u * 0.15), p)

def seated(c, x, y, u, cl=WHITE, a=1.):
    p = paint(cl, a, fill=True)
    c.drawCircle(x + u * 0.05, y - u * 0.62, u * 0.15, p)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - u * 0.17, y - u * 0.44, x + u * 0.19, y + u * 0.02), u * 0.13, u * 0.13), p)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - u * 0.05, y - u * 0.06, x + u * 0.38, y + u * 0.07), u * 0.06, u * 0.06), p)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x + u * 0.27, y - u * 0.02, x + u * 0.37, y + u * 0.42), u * 0.05, u * 0.05), p)

def camera(c, cx, cy, s):
    c.translate(W / 2, H / 2); c.scale(s, s); c.translate(-cx, -cy)

def push(c, t, d, cx=540, cy=930, s0=1.0, s1=1.08):
    camera(c, cx, cy, s0 + (s1 - s0) * ease(t / d))

def source(c, s, y, a, x=540):
    for i, ln in enumerate(wrap(s.upper(), 19, 900, 'Medium', 2)):
        text(c, ln, x, y + i * 28, 19, GREY, a * 0.95, 'Medium', 'center', track=2)

def bracket(c, x0, x1, y, k, up=True, cl=WHITE, a=0.8):
    s = 16 if up else -16
    stroke(c, line((x0, y + s), (x0, y), (x1, y), (x1, y + s)), cl, a, 2.5, trim=k)

def callout(c, x, y, x2, y2, label, cl, t, t0, size=28, side='right'):
    k = eout(ramp(t, t0, t0 + 0.5))
    ex = x2 + (50 if side == 'right' else -50)
    avail = (990 - ex) if side == 'right' else (ex - 90)
    lines = wrap(label, size, avail, 'ExtraBold', 2)
    while (len(lines) > 2 or max(tw(l, size, 'ExtraBold', 2) for l in lines) > avail) and size > 18:
        size -= 2; lines = wrap(label, size, avail, 'ExtraBold', 2)
    stroke(c, line((x, y), (x2, y2), (ex, y2)), cl, 1, 2.4, trim=k)
    c.drawCircle(x, y, 5, paint(cl, ramp(t, t0, t0 + 0.1), fill=True))
    a = ramp(t, t0 + 0.35, t0 + 0.6)
    for j, ln in enumerate(lines):
        yy = y2 + size * 0.35 + (j - (len(lines) - 1) / 2) * size * 1.15
        text(c, ln, ex + (10 if side == 'right' else -10), yy, size, cl, a, 'ExtraBold', 'left' if side == 'right' else 'right', track=2)

def stamp(c, s, x, y, t, t0, cl=RED, size=44, rot=-7):
    a = ramp(t, t0, t0 + 0.12)
    if a <= 0: return
    sc = 1 + 0.45 * (1 - eout(ramp(t, t0, t0 + 0.22)))
    w_ = tw(s, size, 'Black', 5) + 50
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    stroke(c, rect(-w_ / 2, -size * 0.95, w_ / 2, size * 0.55), cl, a, 5)
    text(c, s, 0, size * 0.18, size, cl, a, 'Black', 'center', track=5)
    c.restore()

# ------------------------------------------------------------------ icons (drawn into box centred at cx, cy, size s)
def icon(c, name, cx, cy, s, k=1., cl=WHITE, a=1.):
    u = s / 2
    def L(*pts): stroke(c, line(*[(cx + px * u, cy + py * u) for px, py in pts]), cl, a, 3.2, trim=k)
    def R(l, t, r, b, rr=0): stroke(c, rect(cx + l * u, cy + t * u, cx + r * u, cy + b * u, rr * u), cl, a, 3.2, trim=k)
    def C(x, y, r): stroke(c, circ(cx + x * u, cy + y * u, r * u), cl, a, 3.2, trim=k)
    if name == 'gift':
        R(-0.8, -0.2, 0.8, 0.9); R(-0.9, -0.45, 0.9, -0.2); L((0, -0.45), (0, 0.9))
        p = skia.Path(); p.moveTo(cx, cy - 0.45 * u); p.cubicTo(cx - 0.5 * u, cy - 1.1 * u, cx - 0.75 * u, cy - 0.5 * u, cx, cy - 0.45 * u)
        p.moveTo(cx, cy - 0.45 * u); p.cubicTo(cx + 0.5 * u, cy - 1.1 * u, cx + 0.75 * u, cy - 0.5 * u, cx, cy - 0.45 * u)
        stroke(c, p, cl, a, 3.2, trim=k)
    elif name == 'tag':
        L((-0.35, -0.9), (0.35, -0.9), (0.6, -0.6), (0.6, 0.9), (-0.6, 0.9), (-0.6, -0.6), (-0.35, -0.9)); C(0, -0.6, 0.1)
        L((0, -0.7), (-0.25, -1.05), (0.1, -1.15))
    elif name == 'thermo':
        R(-0.16, -0.95, 0.16, 0.45, 0.16); C(0, 0.68, 0.3)
        for i in range(6): L((0.22, -0.8 + i * 0.22), (0.38, -0.8 + i * 0.22))
    elif name == 'phone':
        R(-0.5, -0.95, 0.5, 0.95, 0.12); L((-0.12, 0.82), (0.12, 0.82)); L((-0.5, -0.78), (0.5, -0.78)); L((-0.5, 0.7), (0.5, 0.7))
    elif name == 'cart':
        L((-0.95, -0.6), (-0.7, -0.6), (-0.45, 0.35), (0.65, 0.35), (0.85, -0.35), (-0.6, -0.35)); C(-0.3, 0.65, 0.14); C(0.5, 0.65, 0.14)
        L((-0.4, -0.1), (0.75, -0.1))
    elif name == 'envelope':
        R(-0.9, -0.55, 0.9, 0.55); L((-0.9, -0.55), (0, 0.1), (0.9, -0.55))
    elif name == 'card':
        R(-0.9, -0.55, 0.9, 0.55, 0.08); L((-0.9, -0.25), (0.9, -0.25)); L((-0.65, 0.25), (-0.15, 0.25))
    elif name == 'health':
        R(-0.85, -0.6, 0.85, 0.6, 0.1); L((-0.1, -0.35), (0.1, -0.35), (0.1, -0.1), (0.35, -0.1), (0.35, 0.1), (0.1, 0.1), (0.1, 0.35), (-0.1, 0.35),
                                          (-0.1, 0.1), (-0.35, 0.1), (-0.35, -0.1), (-0.1, -0.1), (-0.1, -0.35))
    elif name == 'board':
        R(-0.95, -0.75, 0.95, 0.75)
        for (x, y) in [(-0.55, -0.35), (0.25, -0.4), (-0.4, 0.3), (0.45, 0.28)]:
            R(x - 0.28, y - 0.22, x + 0.28, y + 0.22); C(x, y - 0.22, 0.04)
    elif name == 'calendar':
        R(-0.85, -0.75, 0.85, 0.8); L((-0.85, -0.4), (0.85, -0.4)); L((-0.45, -0.9), (-0.45, -0.6)); L((0.45, -0.9), (0.45, -0.6))
        for i in range(1, 4): L((-0.85 + i * 0.425, -0.4), (-0.85 + i * 0.425, 0.8))
        for j in range(1, 3): L((-0.85, -0.4 + j * 0.4), (0.85, -0.4 + j * 0.4))
    elif name == 'car':
        L((-0.95, 0.3), (-0.95, -0.05), (-0.6, -0.15), (-0.35, -0.5), (0.35, -0.5), (0.6, -0.15), (0.95, -0.05), (0.95, 0.3), (-0.95, 0.3))
        C(-0.5, 0.35, 0.18); C(0.5, 0.35, 0.18); L((-0.3, -0.15), (-0.15, -0.42), (0.3, -0.42), (0.42, -0.15), (-0.3, -0.15))
    elif name == 'crate':
        R(-0.8, -0.6, 0.8, 0.7); L((-0.8, -0.6), (-0.5, -0.9), (1.0, -0.9), (0.8, -0.6)); L((1.0, -0.9), (1.0, 0.4), (0.8, 0.7))
        L((-0.8, 0.05), (0.8, 0.05))
    elif name == 'store':
        L((-0.9, -0.3), (-0.75, -0.8), (0.75, -0.8), (0.9, -0.3), (-0.9, -0.3)); R(-0.8, -0.3, 0.8, 0.85); R(-0.25, 0.25, 0.25, 0.85)
        R(-0.65, -0.05, -0.38, 0.25); R(0.38, -0.05, 0.65, 0.25)
    elif name == 'table':
        L((-0.95, 0.1), (0.95, 0.1)); L((-0.8, 0.1), (-0.8, 0.7)); L((0.8, 0.1), (0.8, 0.7))
        for x in (-0.55, 0, 0.55): stroke(c, line((cx + (x - 0.18) * u, cy + 0.06 * u), (cx + (x + 0.18) * u, cy + 0.06 * u)), cl, a, 6, trim=k)
        if k > 0.5:
            for x in (-0.95, 0.95): person(c, cx + x * u * 1.25, cy + 0.7 * u, u * 0.9, cl, a * ramp(k, 0.5, 1))
    elif name == 'house':
        L((-0.9, 0.9), (-0.9, -0.2), (0, -0.95), (0.9, -0.2), (0.9, 0.9), (-0.9, 0.9)); R(-0.2, 0.35, 0.2, 0.9); R(0.35, -0.05, 0.65, 0.25)
    elif name == 'chat':
        R(-0.9, -0.6, 0.9, 0.4, 0.15); L((-0.4, 0.4), (-0.55, 0.75), (-0.1, 0.4))

# ------------------------------------------------------------------ scene types
GX0, GS, GU = 540 - 4.5 * 82, 82, 52
def gpos(r, k, gy=540): return GX0 + k * GS, gy + r * GS * 0.95

def sc_crowd(c, t, d, P, fx=None):
    """Grid of 100; `lit` light up. P: lit, top, label, source, me(bool), counter(bool), litcol, zoom"""
    rng = random.Random(P.get('seed', 3))
    order = [(r, k) for r in range(10) for k in range(10)]
    rng.shuffle(order)
    lit_n = P.get('lit', 0); lc = col(P.get('litcol', 'B'))
    t0, t1 = 0.5, max(1.2, d * 0.7)
    frac = eout(ramp(t, t0, t1)); n = int(round(frac * lit_n))
    if fx is not None:
        fx += [('tick', t0 + (t1 - t0) * (1 - (1 - (i + 1) / max(1, lit_n)) ** (1 / 3)), 0.05) for i in range(0, lit_n, max(1, lit_n // 25))]
        return
    gy = 560; push(c, t, d, 540, 930, 1.0, 1.07)
    lit = set(order[:n])
    for r in range(10):
        for k in range(10):
            x, y = gpos(r, k, gy)
            if (r, k) in lit: person(c, x, y, GU, lc, 1, glow=True)
            else: person(c, x, y, GU, WHITE, 0.88)
    x0, x1 = gpos(0, 0)[0] - 30, gpos(0, 9)[0] + 30; yb = gy - GU - 40
    bracket(c, x0, x1, yb, eout(ramp(t, 0.1, 0.8)))
    if P.get('counter', True) and lit_n:
        text(c, f'{n}', 528, yb - 34, 66, lc, 1, 'Black', 'right')
        text(c, '/ 100', 540, yb - 34, 40, WHITE, 0.9, 'Bold')
    else:
        text(c, P.get('top', '100 PEOPLE'), 540, yb - 36, 26, WHITE, ramp(t, 0.3, 0.8), 'SemiBold', 'center', track=3)
    yb2 = gpos(9, 0, gy)[1] + 46
    bracket(c, x0, x1, yb2, eout(ramp(t, 0.8, 1.5)), up=False, a=0.6)
    a = ramp(t, 1.0, 1.6)
    if P.get('label'): text(c, P['label'], 540, yb2 + 42, 26, lc, a, 'ExtraBold', 'center', track=3)
    if P.get('source'): source(c, P['source'], yb2 + 80, a)

def sc_counter(c, t, d, P, fx=None):
    """Big animated number. P: frm, to, pre, suf, dec, top, bottom, source, icon, col"""
    if fx is not None: fx.append(('tick', 0.4, 0.08)); fx.append(('pop', min(d - 0.4, 0.4 + d * 0.55), 0.18)); return
    push(c, t, d, 540, 900, 0.98, 1.06)
    cl = col(P.get('col', 'B'))
    if P.get('icon'): icon(c, P['icon'], 540, 560, 300, eout(ramp(t, 0, 0.9)), WHITE, 0.9)
    k = eout(ramp(t, 0.4, 0.4 + d * 0.55))
    v = P['frm'] + (P['to'] - P['frm']) * k
    dec = P.get('dec', 0)
    s = f"{P.get('pre', '')}{v:,.{dec}f}{P.get('suf', '')}"
    y = 940 if P.get('icon') else 900
    text(c, P.get('top', ''), 540, y - 150, 30, WHITE, ramp(t, 0.1, 0.5), 'SemiBold', 'center', track=4)
    text(c, s, 540, y, 170, cl, ramp(t, 0.2, 0.5), 'Black', 'center')
    stroke(c, line((250, y + 60), (830, y + 60)), WHITE, 0.25, 2, glow=False)
    stroke(c, line((250, y + 60), (250 + 580 * k, y + 60)), cl, 1, 4)
    text(c, P.get('bottom', ''), 540, y + 130, 30, WHITE, ramp(t, 0.8, 1.2), 'ExtraBold', 'center', track=3)
    if P.get('source'): source(c, P['source'], y + 190, ramp(t, 1.0, 1.4))

def sc_bars(c, t, d, P, fx=None):
    """Vertical bars. P: title, bars [(label, value or None, col)], unit, source, max"""
    B = P['bars']
    if fx is not None:
        for i in range(len(B)): fx.append(('tick', 0.5 + i * 0.35, 0.1))
        return
    push(c, t, d, 540, 920, 0.98, 1.05)
    n = len(B); gap = 760 / n; bw = min(150, gap * 0.6)
    neg = any(v is not None and v < 0 for _, v, _ in B)
    base, hmax, laby = (900, 300, 1290) if neg else (1180, 560, 1230)
    mx = P.get('max') or max(abs(v) for _, v, _ in B if v is not None) or 1
    text(c, P.get('title', ''), 540, 470, 32, WHITE, ramp(t, 0, 0.5), 'ExtraBold', 'center', track=3)
    stroke(c, line((140, base), (940, base)), WHITE, 0.7, 2.5, trim=eout(ramp(t, 0, 0.6)))
    unit = P.get('unit', '%'); dec = P.get('dec', 0)
    for i, (lab, v, cl) in enumerate(B):
        x = 160 + gap * i + (gap - bw) / 2; t0 = 0.5 + i * 0.35
        k = eout(ramp(t, t0, t0 + 0.8)); cl = col(cl)
        if v is None:
            h = hmax * 0.45
            c.drawPath(rect(x, base - h, x + bw, base), paint(cl, 0.8 * ramp(t, t0, t0 + 0.3), 3, dash=[12, 10]))
            text(c, '?', x + bw / 2, base - h - 30, 70, cl, ramp(t, t0 + 0.3, t0 + 0.6), 'Black', 'center')
        else:
            h = hmax * abs(v) / mx * k
            top, bot = (base - h, base) if v >= 0 else (base, base + h)
            c.drawRect(skia.Rect(x, top, x + bw, bot), paint(cl, 0.18, fill=True))
            stroke(c, rect(x, top, x + bw, bot), cl, 1, 3)
            sv = abs(v) * k
            s = f"${sv:,.{dec}f}" if unit == '$' else f"{sv:,.{dec}f}{unit}"
            if P.get('sign'): s = ('+' if v > 0 else '−') + s
            ty = base - h - 24 if v >= 0 else base + h + 62
            text(c, s, x + bw / 2, ty, 52 if n <= 3 else 44, cl, ramp(t, t0, t0 + 0.3), 'Black', 'center')
        ly = laby if neg else base + 50
        for j, ln in enumerate(wrap(lab, 24, gap - 10, 'ExtraBold', 1)):
            text(c, ln, x + bw / 2, ly + j * 32, 24, WHITE, ramp(t, t0, t0 + 0.4), 'ExtraBold', 'center', track=1)
    base = max(base, laby - 50) if neg else base
    if P.get('source'): source(c, P['source'], base + 150, ramp(t, 1.0, 1.5))

def sc_ledger(c, t, d, P, fx=None):
    """Cash-flow panel. P: title, rows [(label, value)], tag, stamp, bal_label, final_col"""
    rows = P['rows']; step = (d - 1.6) / len(rows)
    if fx is not None:
        for i in range(len(rows)): fx.append(('tick', 0.5 + i * step, 0.1))
        if P.get('stamp'): fx.append(('thud', d - 1.0, 0.3))
        return
    push(c, t, d, 540, 930, 0.97, 1.04)
    l, tp, r = 150, 470, 930; b = tp + 230 + len(rows) * 74 + 170
    k = eout(ramp(t, 0, 0.7))
    stroke(c, rect(l, tp, r, b), BLUE, 0.9, 2.5, trim=k)
    stroke(c, line((l, tp + 90), (r, tp + 90)), BLUE, 0.7, 2, trim=k)
    a = ramp(t, 0.3, 0.7)
    text(c, P.get('title', 'MONTHLY CASH FLOW'), l + 30, tp + 58, 30, BLUE, a, 'ExtraBold', track=3)
    text(c, P.get('tag', 'ILLUSTRATIVE'), r - 30, tp + 56, 18, GREY, a, 'SemiBold', 'right', track=2)
    bal = 0
    for i, (lab, v) in enumerate(rows):
        t0 = 0.5 + i * step; ai = ramp(t, t0, t0 + 0.25)
        if ai <= 0: continue
        bal += v * eout(ramp(t, t0, t0 + 0.35))
        y = tp + 160 + i * 74
        cl = GREEN if v > 0 and i else (WHITE if i == 0 else WHITE)
        if i == len(rows) - 1 and P.get('last_red', True) and v < 0: cl = RED
        text(c, lab, l + 30 - 20 * (1 - ai), y, 30, cl, ai, 'SemiBold', track=1)
        text(c, ('+$' if v > 0 else '−$' if v < 0 else '$') + f'{abs(v):,}', r - 30, y, 30, cl, ai, 'Bold', 'right')
        stroke(c, line((l + 30, y + 24), (r - 30, y + 24)), WHITE, 0.15, 1, trim=eout(ramp(t, t0, t0 + 0.4)), glow=False)
    yb = b - 60
    stroke(c, line((l, yb - 76), (r, yb - 76)), BLUE, 0.7, 2, trim=k)
    v = int(round(bal)); cl = RED if v < 0 else (WHITE if v > 150 else AMBER)
    text(c, P.get('bal_label', 'LEFT THIS MONTH'), l + 30, yb, 26, GREY, k, 'SemiBold', track=2)
    text(c, ('−$' if v < 0 else '$') + f'{abs(v):,}', r - 30, yb + 10, 84, cl, k, 'Black', 'right')
    if P.get('stamp'): stamp(c, P['stamp'], 540, yb - 150, t, d - 1.0, RED, 50)

def sc_stamp(c, t, d, P, fx=None):
    """Head fake. P: q (question), s (stamp), icon (or 'seated'), s_col"""
    if fx is not None: fx.append(('pop', 0.8, 0.2)); fx.append(('thud', 1.05, 0.35)); return
    push(c, t, d, 540, 960, 1.0, 1.08)
    ic = P.get('icon', 'seated')
    k = eout(ramp(t, 0, 0.6))
    if ic == 'seated':
        stroke(c, line((300, 1180), (780, 1180)), WHITE, 0.7, 2.5, trim=k)
        stroke(c, line((520, 1060), (740, 1060)), WHITE, 0.9, 2.5, trim=k)
        stroke(c, line((540, 1060), (540, 1180)), WHITE, 0.8, 2.2, trim=k)
        stroke(c, line((720, 1060), (720, 1180)), WHITE, 0.8, 2.2, trim=k)
        seated(c, 430, 1080, 170, BLUE, ramp(t, 0.2, 0.6))
        for i in range(3):
            stroke(c, rect(600 + i * 30, 1030 - i * 8, 660 + i * 30, 1058 - i * 8), WHITE, ramp(t, 0.3 + i * 0.1, 0.5 + i * 0.1), 2, glow=False)
    else:
        icon(c, ic, 540, 1060, 300, k, WHITE, 0.9)
    q = P['q']; size = 44 if len(q) < 18 else 36
    qw = tw(q, size, 'ExtraBold', 3) + 70
    a = ramp(t, 0.25, 0.55)
    c.drawPath(rect(540 - qw / 2, 700, 540 + qw / 2, 790), paint(WHITE, 0.9 * a, 2.5, dash=[12, 9]))
    text(c, q, 540, 762, size, WHITE, a, 'ExtraBold', 'center', track=3)
    stroke(c, line((540, 790), (540, 880)), WHITE, 0.6 * a, 2, glow=False)
    ks = eout(ramp(t, 0.75, 1.0))
    if ks > 0: stroke(c, line((540 - qw / 2 - 8, 750), (540 - qw / 2 - 8 + (qw + 16) * ks, 744)), RED, 1, 6)
    stamp(c, P['s'], 540, 640, t, 1.05, col(P.get('s_col', 'R')), 48 if len(P['s']) < 16 else 38, rot=-6)

DOM_SP, DOM_W, DOM_H, DOM_BASE = 250, 64, 300, 1180
def _dominoes(c, t, labels, t0, first_col=RED, upright_from=None, up_k=0., x0=200):
    stroke(c, line((x0 - 140, DOM_BASE), (x0 + DOM_SP * len(labels) + 60, DOM_BASE)), WHITE, 0.6, 2)
    for i, lab in enumerate(labels):
        x = x0 + i * DOM_SP; ts = t0 + i * 0.32
        ang = (80 if i == len(labels) - 1 else 33) * ramp(t, ts, ts + 0.3) ** 2
        cl = WHITE
        if upright_from is not None and i >= upright_from:
            ang *= (1 - up_k); cl = tuple(WHITE[j] * (1 - up_k) + GREEN[j] * up_k for j in range(3))
        c.save(); c.rotate(ang, x + DOM_W, DOM_BASE)
        stroke(c, rect(x, DOM_BASE - DOM_H, x + DOM_W, DOM_BASE), cl, 1, 3)
        stroke(c, line((x + 12, DOM_BASE - DOM_H / 2), (x + DOM_W - 12, DOM_BASE - DOM_H / 2)), cl, 0.6, 2, glow=False)
        c.restore()
        a = ramp(t, ts - 0.3, ts)
        if a > 0:
            stroke(c, line((x + DOM_W / 2, DOM_BASE + 14), (x + DOM_W / 2, DOM_BASE + 54)), WHITE, 0.6 * a, 1.8, glow=False)
            for j, ln in enumerate(wrap(lab, 26, 230, 'ExtraBold', 1)):
                text(c, ln, x + DOM_W / 2, DOM_BASE + 92 + j * 32, 26, first_col if i == 0 else WHITE, a, 'ExtraBold', 'center', track=1)

def sc_chain(c, t, d, P, fx=None):
    """P: labels (4-6)"""
    L = P['labels']
    if fx is not None:
        for i in range(len(L)): fx.append(('clack', 0.15 + i * 0.32 + 0.28, 0.22))
        return
    span = DOM_SP * (len(L) - 1)
    camera(c, 420 + (span - 360) * ease(t / d), 1060, 1.0)
    _dominoes(c, t, L, 0.15)

def sc_break(c, t, d, P, fx=None):
    """P: labels, idx (domino that gets caught), label"""
    L = P['labels']; idx = P.get('idx', 2)
    if fx is not None: fx.append(('tick', 0.8, 0.12)); fx.append(('rise', d * 0.55, 0.3)); return
    p = eout(ramp(t, 0, 0.9))
    cxw = 200 + DOM_SP * (len(L) - 1) / 2 + 30
    camera(c, (200 + DOM_SP * (len(L) - 1)) * (1 - p) + cxw * p, 1020, 1.0 * (1 - p) + 0.78 * p)
    up = eout(ramp(t, d * 0.5, d * 0.8))
    _dominoes(c, t + 10, L, 0.15, upright_from=idx, up_k=up)
    bx = 200 + idx * DOM_SP - 60; k = eout(ramp(t, 0.8, 1.4))
    stroke(c, rect(bx - 40, DOM_BASE - DOM_H - 80, bx + 120, DOM_BASE + 30), BLUE, 1, 4, trim=k)
    cx, cy = bx + 40, DOM_BASE - DOM_H / 2
    for i, rr in enumerate([180, 240]):
        c.save(); c.rotate(t * (20 if i else -14), cx, cy)
        c.drawPath(circ(cx, cy, rr), paint(BLUE, 0.55 * ramp(t, 1.0 + i * 0.15, 1.5), 2.5, dash=[18, 14]))
        c.restore()
    a = ramp(t, 1.3, 1.7)
    stroke(c, line((bx + 120, DOM_BASE - DOM_H - 80), (bx + 200, DOM_BASE - DOM_H - 160), (bx + 560, DOM_BASE - DOM_H - 160)), BLUE, a, 3)
    text(c, P.get('label', 'BREAK POINT'), bx + 210, DOM_BASE - DOM_H - 176, 44, BLUE, a, 'Black', track=3)

def sc_icon(c, t, d, P, fx=None):
    """Big icon with callouts. P: icon, callouts [(text, col)], title, sub"""
    co = P.get('callouts', [])
    if fx is not None:
        for i in range(len(co)): fx.append(('tick', 0.9 + i * 0.45, 0.1))
        return
    push(c, t, d, 540, 930, 0.97, 1.07)
    k = eout(ramp(t, 0, 1.0))
    icon(c, P['icon'], 540, 930, 420, k, col(P.get('icol', 'W')), 1)
    if P.get('title'): text(c, P['title'], 540, 560, 34, WHITE, ramp(t, 0.2, 0.6), 'ExtraBold', 'center', track=4)
    spots = [(-1, 760), (1, 860), (-1, 1000), (1, 1110), (-1, 1180)]
    for i, (txt, cl) in enumerate(co):
        side, y = spots[i]
        x = 540 + side * 120; x2 = 540 + side * 200
        callout(c, x, y, x2, y - 50, txt, col(cl), t, 0.9 + i * 0.45, 30, 'right' if side > 0 else 'left')
    if P.get('sub'): text(c, P['sub'], 540, 1280, 30, col(P.get('subcol', 'B')), ramp(t, 1.2, 1.6), 'ExtraBold', 'center', track=3)
    if P.get('source'): source(c, P['source'], 1330, ramp(t, 1.2, 1.6))

def sc_house(c, t, d, P, fx=None):
    """Cutaway house with callouts. P: callouts [(text, col, (x,y))], heat(bool)"""
    co = P.get('callouts', [])
    if fx is not None:
        for i in range(len(co)): fx.append(('tick', 1.1 + i * 0.45, 0.1))
        return
    push(c, t, d, 540, 880, 0.98, 1.06)
    k = eout(ramp(t, 0, 1.1))
    l, r, tp, b, fl = 170, 910, 560, 1200, 880
    stroke(c, line((l - 40, b), (r + 40, b)), WHITE, 0.9, 3, trim=k)
    stroke(c, line((l, b), (l, tp), (540, 390), (r, tp), (r, b)), WHITE, 1, 3, trim=k)
    stroke(c, line((l, fl), (r, fl)), WHITE, 0.9, 2.5, trim=eout(ramp(k, 0.3, 1)))
    stroke(c, line((560, fl), (560, b)), WHITE, 0.9, 2.5, trim=eout(ramp(k, 0.4, 1)))
    stroke(c, line((620, tp), (620, fl)), WHITE, 0.9, 2.5, trim=eout(ramp(k, 0.45, 1)))
    k2 = eout(ramp(k, 0.5, 1))
    stroke(c, rect(220, 690, 330, 790), WHITE, 0.7, 2, trim=k2)
    stroke(c, line((660, 840), (660, 790), (860, 790), (860, 840)), WHITE, 0.8, 2.2, trim=k2)
    stroke(c, line((300, 1100), (500, 1100)), WHITE, 0.9, 2.5, trim=k2)
    stroke(c, line((320, 1100), (320, 1200)), WHITE, 0.8, 2.2, trim=k2)
    stroke(c, line((480, 1100), (480, 1200)), WHITE, 0.8, 2.2, trim=k2)
    if P.get('heat'):   # radiator + thermostat
        stroke(c, rect(640, 1080, 860, 1180, 8), WHITE, 0.9, 2.5, trim=k2)
        for i in range(6): stroke(c, line((670 + i * 32, 1090), (670 + i * 32, 1170)), WHITE, 0.6, 2, trim=k2, glow=False)
        stroke(c, rect(720, 960, 790, 1030, 8), BLUE, 1, 2.5, trim=k2)
        for i in range(3):
            hx = 690 + i * 60; wv = ramp(t, 1.4, 2.0) * 0.8
            p = skia.Path(); p.moveTo(hx, 1060)
            for j in range(4): p.quadTo(hx + (12 if j % 2 else -12), 1050 - j * 14 - 7, hx, 1046 - j * 14 - 14)
            stroke(c, p, RED, wv * (0.6 + 0.4 * math.sin(t * 4 + i)), 2.5)
    if k2 > 0.3:
        seated(c, 265, 1125, 120, BLUE, ramp(k2, 0.3, 0.8))
        if not P.get('heat'): person(c, 760, 1200, 120, WHITE, ramp(k2, 0.4, 0.9))
    for i, (txt, cl, (x, y)) in enumerate(co):
        side = 1 if x < 540 else -1
        callout(c, x, y, x + side * 120, y - 80, txt, col(cl), t, 1.1 + i * 0.45, 26, 'right' if side > 0 else 'left')

def sc_compare(c, t, d, P, fx=None):
    """Two households, same shock. P: event, left/right dicts {name, cushion, outcome, col}"""
    if fx is not None: fx.append(('thud', 1.0, 0.3)); fx.append(('tick', 1.8, 0.1)); fx.append(('tick', 2.2, 0.1)); return
    push(c, t, d, 540, 930, 0.98, 1.05)
    text(c, P['event'], 540, 520, 38, AMBER, ramp(t, 0.1, 0.5), 'Black', 'center', track=4)
    stroke(c, line((540, 560), (540, 1300)), WHITE, 0.35, 2, trim=eout(ramp(t, 0, 0.8)), glow=False)
    for side, key in ((-1, 'left'), (1, 'right')):
        D = P[key]; cx = 540 + side * 245; cl = col(D.get('col', 'W'))
        text(c, D['name'], cx, 650, 30, WHITE, ramp(t, 0.2, 0.6), 'ExtraBold', 'center', track=3)
        person(c, cx, 900, 200, cl, ramp(t, 0.3, 0.7), glow=key == 'right')
        # cushion bar
        bw, bh = 300, 40; by = 980; full = D['cushion_frac']
        stroke(c, rect(cx - bw / 2, by, cx + bw / 2, by + bh, 8), WHITE, 0.7, 2, trim=eout(ramp(t, 0.4, 0.9)), glow=False)
        hit = eout(ramp(t, 1.0, 1.6)) * D.get('hit', 0)
        fw = bw * max(0, full - hit)
        if fw > 2: c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(cx - bw / 2, by, cx - bw / 2 + fw, by + bh), 8, 8), paint(cl, 0.85, fill=True))
        text(c, D['cushion'], cx, by + 90, 26, GREY, ramp(t, 0.5, 0.9), 'SemiBold', 'center', track=2)
        for j, ln in enumerate(wrap(D['outcome'], 30, 400, 'ExtraBold', 1)):
            text(c, ln, cx, 1180 + j * 40, 30, cl, ramp(t, 1.8 + (0.4 if side > 0 else 0), 2.2 + (0.4 if side > 0 else 0)), 'ExtraBold', 'center', track=1)
    # falling shock icon
    yk = eout(ramp(t, 0.4, 1.0))
    for side in (-1, 1):
        icon(c, P.get('icon', 'car'), 540 + side * 245, 640 + 120 * yk + 70, 110, ramp(t, 0.4, 0.6), AMBER, 1 - ramp(t, 1.0, 1.3))

def sc_chat(c, t, d, P, fx=None):
    """Phone with chat. P: msgs [(who 'me'|'ai', text)], source"""
    M = P['msgs']; step = (d - 0.8) / max(1, len(M))
    if fx is not None:
        for i in range(len(M)): fx.append(('tick', 0.5 + i * step, 0.1))
        return
    push(c, t, d, 540, 930, 0.98, 1.05)
    k = eout(ramp(t, 0, 0.7))
    stroke(c, rect(270, 420, 810, 1400, 50), WHITE, 1, 3, trim=k)
    stroke(c, line((270, 520), (810, 520)), WHITE, 0.6, 2, trim=k)
    text(c, P.get('header', 'AI ASSISTANT'), 540, 485, 24, GREY, ramp(t, 0.3, 0.6), 'SemiBold', 'center', track=3)
    y = 580
    for i, (who, msg) in enumerate(M):
        t0 = 0.5 + i * step; a = ramp(t, t0, t0 + 0.25)
        lines = wrap(msg, 26, 340, 'SemiBold')
        h = 30 + len(lines) * 34
        if a > 0:
            me = who == 'me'; x0 = 420 if me else 300; x1 = 780 if me else 660
            cl = BLUE if me else WHITE
            yy = y + 20 * (1 - a)
            stroke(c, rect(x0, yy, x1, yy + h, 22), cl, a, 2.5, glow=False)
            if me: c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0, yy, x1, yy + h), 22, 22), paint(BLUE, 0.15 * a, fill=True))
            for j, ln in enumerate(lines): text(c, ln, x0 + 20, yy + 42 + j * 34, 26, cl, a, 'SemiBold')
        y += h + 26
    if P.get('source'): source(c, P['source'], 1450, ramp(t, 1.0, 1.4))

def sc_timeline(c, t, d, P, fx=None):
    """12 months with a dot path above/below a line. P: vals (12 floats, <0 below), label, line_label"""
    V = P['vals']
    if fx is not None:
        for i in range(12): fx.append(('tick', 0.4 + i * 0.12, 0.05))
        return
    push(c, t, d, 540, 930, 0.98, 1.05)
    x0, x1, y0 = 130, 950, 930
    stroke(c, line((x0, y0), (x1, y0)), RED, 0.8, 2.5, trim=eout(ramp(t, 0, 0.6)))
    text(c, P.get('line_label', 'BASIC-NEEDS LINE'), x1, y0 + 44, 22, RED, ramp(t, 0.3, 0.6), 'SemiBold', 'right', track=2)
    M = 'JFMAMJJASOND'
    pts = []
    for i, v in enumerate(V):
        x = x0 + 40 + i * (x1 - x0 - 80) / 11; y = y0 - v * 200
        pts.append((x, y))
        text(c, M[i], x, 1260, 26, GREY, ramp(t, 0.2 + i * 0.05, 0.5 + i * 0.05), 'Bold', 'center')
    k = eout(ramp(t, 0.4, 0.4 + 12 * 0.12))
    stroke(c, line(*pts), BLUE, 1, 3.5, trim=k)
    for i, (x, y) in enumerate(pts):
        a = ramp(t, 0.4 + i * 0.12, 0.5 + i * 0.12)
        cl = RED if V[i] < 0 else BLUE
        c.drawCircle(x, y, 10, paint(cl, a, fill=True))
    text(c, P.get('title', ''), 540, 600, 32, WHITE, ramp(t, 0.1, 0.5), 'ExtraBold', 'center', track=4)
    if P.get('label'): text(c, P['label'], 540, 1340, 26, BLUE, ramp(t, 1.6, 2.0), 'ExtraBold', 'center', track=3)
    if P.get('source'): source(c, P['source'], 1380, ramp(t, 1.6, 2.0))

def sc_flow(c, t, d, P, fx=None):
    """Vertical flow of icons. P: nodes [(icon, label, sub, col)], title"""
    N = P['nodes']
    if fx is not None:
        for i in range(len(N)): fx.append(('tick', 0.3 + i * 0.6, 0.1))
        return
    push(c, t, d, 540, 930, 0.98, 1.05)
    gap = 720 / max(1, len(N) - 1) if len(N) > 1 else 0
    if P.get('title'): text(c, P['title'], 540, 440, 32, WHITE, ramp(t, 0, 0.4), 'ExtraBold', 'center', track=4)
    for i, (ic, lab, sub, cl) in enumerate(N):
        y = 520 + i * gap; t0 = 0.3 + i * 0.6; k = eout(ramp(t, t0, t0 + 0.6)); cl = col(cl)
        icon(c, ic, 330, y + 40, 150, k, cl, 1)
        text(c, lab, 470, y + 40, 38, cl, ramp(t, t0 + 0.2, t0 + 0.5), 'Black', track=2)
        if sub: text(c, sub, 470, y + 84, 24, GREY, ramp(t, t0 + 0.3, t0 + 0.6), 'SemiBold', track=2)
        if i < len(N) - 1:
            stroke(c, line((330, y + 130), (330, y + gap - 50)), WHITE, 0.6, 2.5, trim=eout(ramp(t, t0 + 0.4, t0 + 0.8)))
            ka = ramp(t, t0 + 0.7, t0 + 0.8)
            stroke(c, line((315, y + gap - 65), (330, y + gap - 50), (345, y + gap - 65)), WHITE, 0.6 * ka, 2.5)
    if P.get('source'): source(c, P['source'], 1400, ramp(t, 1.5, 2.0))

def sc_book(c, t, d, P, fx=None):
    if fx is not None: fx.append(('boom', 0.2, 0.45)); return
    push(c, t, d, 540, 900, 1.05, 1.0)
    g = 0.08 * ramp(t, 0, 0.6)
    for x in range(0, W + 1, 60): stroke(c, line((x, -200), (x, H + 200)), BLUE, g, 1, glow=False)
    for y in range(-180, H + 200, 60): stroke(c, line((-200, y), (W + 200, y)), BLUE, g, 1, glow=False)
    cw = 560; chh = cw * COVER.height() / COVER.width()
    l, tp = 540 - cw / 2, 820 - chh / 2
    rv = eout(ramp(t, 0.25, 1.3))
    c.drawRect(skia.Rect(l - 6, tp - 6, l + cw + 6, tp + chh + 6), paint(BLUE, 0.6 * rv, fill=True, blur=40))
    c.save(); c.clipRect(skia.Rect(l, tp, l + cw, tp + chh * rv))
    c.drawImageRect(COVER, skia.Rect(l, tp, l + cw, tp + chh), skia.SamplingOptions(skia.FilterMode.kLinear))
    c.restore()
    if 0 < rv < 1: stroke(c, line((l - 20, tp + chh * rv), (l + cw + 20, tp + chh * rv)), BLUE, 1, 3)
    k = eout(ramp(t, 0, 0.8)); m = 26
    for (x, y, sx, sy) in [(l - m, tp - m, 1, 1), (l + cw + m, tp - m, -1, 1), (l - m, tp + chh + m, 1, -1), (l + cw + m, tp + chh + m, -1, -1)]:
        stroke(c, line((x, y + sy * 60), (x, y), (x + sx * 60, y)), BLUE, 1, 4, trim=k)
    a = ramp(t, 1.2, 1.6); yl = tp + chh + 110
    text(c, 'BY SAMUEL SPERA', 540, yl, 30, WHITE, a, 'Bold', 'center', track=6)
    text(c, 'PAPERBACK  ·  HARDCOVER  ·  KINDLE', 540, yl + 52, 24, GREY, a, 'SemiBold', 'center', track=3)

SCENE_FN = {k[3:]: v for k, v in globals().items() if k.startswith('sc_')}

# ------------------------------------------------------------------ video
class Video:
    LEAD, TR = 0.3, 0.35

    def __init__(self, key, date, scenes, workdir):
        self.key, self.date, self.scenes, self.wd = key, date, scenes, workdir
        os.makedirs(workdir, exist_ok=True)

    def voice(self, K):
        self.vo = []
        for i, s in enumerate(self.scenes):
            path = f'{self.wd}/vo{i}.wav'
            txt = path + '.txt'; vname = getattr(self, 'VOICE', 'am_michael'); key = f"{vname}|{getattr(self, 'SPEED', 1.0)}|{s['say']}"
            if not (os.path.exists(path) and os.path.exists(txt) and open(txt).read() == key):
                ph = K.tokenizer.phonemize(s['say'], 'en-us').replace('spˈiəɹə', 'spˈɛɹɑː')
                a, sr = K.create(ph, voice=vname, speed=getattr(self, 'SPEED', 1.0), lang='en-us', is_phonemes=True)
                idx = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, idx[0] - 200):idx[-1] + 1200]
                sf.write(path, a, sr); open(txt, 'w').write(key)
            self.vo.append(sf.info(path).duration)
        self.starts, self.durs = [], []; t = 0.25
        for i, s in enumerate(self.scenes):
            self.starts.append(t); self.durs.append(self.LEAD + self.vo[i] + s.get('pad', 0.6)); t += self.durs[-1]
        self.total = t
        self._captions()

    def _captions(self):
        self.caps = []
        for i, s in enumerate(self.scenes):
            toks = []
            for m in re.finditer(r'\[([^|\]]+)\|(\w)\]|(\S+)', s['cap']):
                if m.group(3): toks.append((m.group(3), WHITE))
                else: toks += [(w, COL[m.group(2)]) for w in m.group(1).split()]
            t0 = self.starts[i] + self.LEAD; dur = self.vo[i]
            wts = [len(w) + 3 for w, _ in toks]; acc = 0; chunk = 0; n_in = 0
            for j, (w, cl) in enumerate(toks):
                self.caps.append((t0 + dur * acc / sum(wts), (i, chunk), w, cl))
                acc += wts[j]; n_in += 1
                if n_in >= 4 or w.endswith(('.', ',', '?', ':')): chunk += 1; n_in = 0

    def badge_text(self):
        days = (LAUNCH - self.date).days
        return f'OUT DEC 15  ·  {days} DAYS' if days > 1 else ('OUT TOMORROW  ·  DEC 15' if days == 1 else 'OUT NOW')

    def draw_caption(self, c, T):
        shown = [x for x in self.caps if x[0] <= T]
        if not shown: return
        cid = shown[-1][1]; si = cid[0]
        if T > self.starts[si] + self.durs[si] - 0.05: return
        words = [x for x in shown if x[1] == cid]
        allw = [x for x in self.caps if x[1] == cid]
        size = 50
        while True:
            f = font('ExtraBold', size); sp = f.measureText(' ')
            total = sum(f.measureText(w) for _, _, w, _ in allw) + sp * (len(allw) - 1)
            if total < 980 or size < 34: break
            size -= 2
        x = 540 - total / 2; y = getattr(self, 'CAP_Y', 1590)
        for (ts, _, w, cl) in words:
            a = ramp(T, ts, ts + 0.08); dy = 10 * (1 - eout(ramp(T, ts, ts + 0.15)))
            c.drawString(w, x, y + dy, f, paint((0, 0, 0), 0.8 * a, fill=True, blur=8))
            c.drawString(w, x, y + dy, f, paint(cl, a, fill=True))
            x += f.measureText(w) + sp

    def draw_badge(self, c):
        s = self.badge_text(); size = 28
        w_ = tw(s, size, 'Bold', 3)
        r = skia.Rect(540 - w_ / 2 - 28, 108, 540 + w_ / 2 + 28, 166)
        c.drawRRect(skia.RRect.MakeRectXY(r, 29, 29), paint((0, 0, 0), 0.55, fill=True))
        c.drawRRect(skia.RRect.MakeRectXY(r, 29, 29), paint(BLUE, 0.9, 2))
        text(c, s, 540, 147, size, WHITE, 1, 'Bold', 'center', track=3)

    def render_scene(self, c, i, T, alpha=1., zoom=1.):
        s = self.scenes[i]
        c.save()
        if zoom != 1: c.translate(W / 2, H / 2); c.scale(zoom, zoom); c.translate(-W / 2, -H / 2)
        if alpha < 1: c.saveLayerAlpha(None, int(255 * alpha))
        SCENE_FN[s['type']](c, T - self.starts[i], self.durs[i], s.get('P', {}))
        if alpha < 1: c.restore()
        c.restore()

    def frame(self, c, fi):
        T = fi / FPS
        c.clear(skia.Color(4, 5, 7))
        n = len(self.scenes)
        i = max([k for k in range(n) if self.starts[k] <= T] or [0])
        end = self.starts[i] + self.durs[i]
        if T > end - self.TR and i + 1 < n:
            p = ease((T - (end - self.TR)) / self.TR); self.render_scene(c, i, T, 1 - p, 1 + 0.6 * p * p)
        elif i > 0 and T < self.starts[i] + self.TR:
            p = ease((T - self.starts[i]) / self.TR); self.render_scene(c, i, T, p, 0.86 + 0.14 * p)
        else:
            self.render_scene(c, i, T)
        sc = skia.GradientShader.MakeLinear([(0, 1420), (0, 1560)], [skia.ColorSetARGB(0, 0, 0, 0), skia.ColorSetARGB(200, 3, 4, 6)])
        c.drawRect(skia.Rect(0, 1420, W, 1700), skia.Paint(Shader=sc))
        sc2 = skia.GradientShader.MakeLinear([(0, 1700), (0, 1800)], [skia.ColorSetARGB(200, 3, 4, 6), skia.ColorSetARGB(0, 0, 0, 0)])
        c.drawRect(skia.Rect(0, 1700, W, 1800), skia.Paint(Shader=sc2))
        self.draw_caption(c, T); self.draw_badge(c); grain(c, fi)

    def audio(self):
        sr = 24000; n = int((self.total + 0.6) * sr); voice = np.zeros(n); fx = np.zeros(n)
        tt = np.arange(n) / sr; rng = np.random.default_rng(len(self.key))
        root = [55, 49, 58.27, 51.91][len(self.key) % 4]
        bed = np.sin(2 * np.pi * root * tt) * 0.5 + np.sin(2 * np.pi * root * 1.5 * tt) * 0.3 + np.sin(2 * np.pi * root * 2 * tt) * 0.12
        bed *= (0.75 + 0.25 * np.sin(2 * np.pi * 0.11 * tt)) * 0.05
        bed *= np.clip(tt / 1.5, 0, 1) * np.clip((self.total + 0.6 - tt) / 1.5, 0, 1)
        def add(buf, s, at, g=1.):
            i = int(at * sr)
            if i >= n: return
            j = min(n, i + len(s)); buf[i:j] += s[:j - i] * g
        def tick(g):
            m = int(0.035 * sr); e = np.exp(-np.linspace(0, 10, m)); return np.sin(2 * np.pi * rng.uniform(1600, 2400) * np.arange(m) / sr) * e * g
        def whoosh():
            m = int(0.45 * sr); e = np.sin(np.linspace(0, np.pi, m)) ** 2
            return np.convolve(rng.standard_normal(m), np.ones(40) / 40, 'same') * e * 0.35
        def clack(g):
            m = int(0.08 * sr); e = np.exp(-np.linspace(0, 14, m))
            return (rng.standard_normal(m) * 0.5 + np.sin(2 * np.pi * 420 * np.arange(m) / sr)) * e * g
        def thud(g):
            m = int(0.25 * sr); x = np.arange(m) / sr
            return (np.sin(2 * np.pi * (90 - 120 * x) * x) * np.exp(-x * 18) + rng.standard_normal(m) * np.exp(-x * 40) * 0.3) * g
        def pop(g):
            m = int(0.09 * sr); x = np.linspace(0, 0.09, m); return np.sin(2 * np.pi * (600 - 3000 * x) * x) * np.exp(-x * 40) * g
        def rise(g):
            m = int(0.6 * sr); x = np.arange(m) / sr; return np.sin(2 * np.pi * (300 + 500 * x) * x) * np.sin(np.linspace(0, np.pi, m)) * g * 0.4
        def boom(g):
            m = int(1.6 * sr); x = np.arange(m) / sr; return np.sin(2 * np.pi * (48 - 10 * x) * x) * np.exp(-x * 2.2) * g
        FX = dict(tick=tick, clack=clack, thud=thud, pop=pop, rise=rise, boom=boom)
        for i, s in enumerate(self.scenes):
            a, _ = sf.read(f'{self.wd}/vo{i}.wav'); add(voice, a, self.starts[i] + self.LEAD)
            if i: add(fx, whoosh(), self.starts[i] - self.TR)
            ev = []; SCENE_FN[s['type']](None, 0, self.durs[i], s.get('P', {}), fx=ev)
            for name, at, g in ev: add(fx, FX[name](g), self.starts[i] + at)
        env = np.convolve((np.abs(voice) > 0.01).astype(float), np.ones(4800) / 4800, 'same')
        mix = voice + fx * 0.9 + bed * (1 - 0.45 * np.clip(env * 3, 0, 1))
        mix /= max(1e-6, np.abs(mix).max()) / 0.92
        sf.write(f'{self.wd}/mix.wav', mix, sr)

    def render(self, out, stills=None):
        surf = skia.Surface(W, H)
        if stills:
            for ts in stills:
                self.frame(surf.getCanvas(), int(ts * FPS)); surf.makeImageSnapshot().save(f'{self.wd}/still_{ts:.1f}.png')
            return
        self.audio()
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                               '-i', f'{self.wd}/mix.wav', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '24', '-pix_fmt', 'yuv420p',
                               '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
        for fi in range(int(self.total * FPS) + 1):
            self.frame(surf.getCanvas(), fi)
            ff.stdin.write(surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
        ff.stdin.close(); ff.wait()

_NOISE = skia.Image.fromarray(np.dstack([np.random.default_rng(1).integers(0, 255, (512, 512), dtype=np.uint8)] * 3 + [np.full((512, 512), 255, np.uint8)]))
_VG = skia.GradientShader.MakeRadial((540, 960), 1250, [skia.ColorSetARGB(0, 0, 0, 0), skia.ColorSetARGB(190, 0, 0, 0)], [0.45, 1.0])
def grain(c, fi):
    sh = _NOISE.makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, skia.SamplingOptions(),
                           skia.Matrix.Translate((fi * 137) % 512, (fi * 71) % 512))
    p = skia.Paint(Shader=sh, Alphaf=0.035); p.setBlendMode(skia.BlendMode.kScreen); c.drawPaint(p)
    c.drawPaint(skia.Paint(Shader=_VG))

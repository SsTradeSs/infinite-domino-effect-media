"""Domino Noir, layer 3: the Reel cut (reality.is.your.choice, Dec 2026).

What changes from layer 2:
- One continuous narration take per video (voices/takes/<key>.wav). Pictures cut on the words under
  her voice, so there are no silent gaps between scenes. Beat times come from voices/align.py.
- Many short beats (one picture per phrase, ~2-3 s) instead of 6-7 long scenes.
- Words live inside the scene (label pills, ticking readouts). The subtitle bar is off by default
  (set CAPTIONS = True on the video to bring it back, word-timed from the take).
- A bigger prop library: desks + monitors with camera push-ins, phone dashboards, gauges, rings,
  flip clocks, a sun/moon day cycle, year timelines, split screens, gears, goal pedestals, crowds.

Every scene is fn(c, t, d, P, fx=None) like the other layers: t = time since the beat started,
d = beat length, P['_lead'] / P['_vo'] = when her words start / how long they run inside the beat.
"""
import math, os, json, re
import numpy as np, skia, soundfile as sf
import bp, noir
from bp import (W, H, FPS, WHITE, BLUE, RED, GREEN, GREY, AMBER, COL, paint, stroke, line, rect, circ, text, tw, wrap,
                camera, push, clamp, ease, eout, ramp, col, icon, source, font, grain)
from noir import (GROUND, INK, DOTS, spotlight, ground, hero, coin, pill, money, xmark, at, CHANNELS, SAFE_S, SAFE_Y, NoirVideo)

HERE = os.path.dirname(os.path.abspath(__file__))
DIM = (0.42, 0.44, 0.47)

# ---------------------------------------------------------------- helpers
def eback(x, s=1.4):
    x = clamp(x); x -= 1; return x * x * ((s + 1) * x + s) + 1

def num(v, P):
    dec = P.get('dec', 0); pre, suf = P.get('pre', ''), P.get('suf', '')
    return ('−' if v < 0 else '') + pre + f'{abs(v):,.{dec}f}' + suf

def big(c, s, x, y, size, cl=WHITE, a=1., w='Black', maxw=940):
    if a <= 0: return
    while size > 40 and font(w, size).measureText(s) > maxw: size -= 4
    f = font(w, size); w_ = f.measureText(s)
    c.drawString(s, x - w_ / 2, y, f, paint(cl, 0.32 * a, fill=True, blur=18))
    c.drawString(s, x - w_ / 2, y, f, paint(cl, a, fill=True))

def label(c, s, x, y, a=1., size=24, cl=GREY):
    text(c, s, x, y, size, cl, a, 'SemiBold', 'center', track=4)

def stage(c, t, d, x=540, s0=1.0, s1=1.05, cx=540, cy=960, spot=1., g=True, wb=560):
    push(c, t, d, cx, cy, s0, s1)
    if g: ground(c, eout(ramp(t, 0, 0.35)))
    if spot > 0: spotlight(c, x, spot * clamp(ramp(t, 0, 0.2) * (0.9 + 0.1 * math.sin(t * 13)) if t < 0.35 else spot), wb=wb)

def figure(c, x, y=GROUND, u=230, lit=True, a=1.):
    if lit: hero(c, x, y, u, a)
    else: bp.person(c, x, y, u, DIM, a * 0.85)

def holder(c, x, y, u, prop, a=1., lit=True):
    """A small prop held at the figure's right hand."""
    if not prop or a <= 0: return
    hx, hy = x + u * 0.36, y - u * 0.36
    stroke(c, line((x + u * 0.16, y - u * 0.46), (hx - u * 0.08, hy)), WHITE if lit else DIM, a, 7, glow=False)
    ico(c, prop, hx + u * 0.05, hy, u * 0.26, a, WHITE if lit else DIM)

def dotpath(c, pts, k, a=1., r=4, gap=26, cl=WHITE):
    """Glowing dotted tracer along a polyline, revealed to fraction k."""
    segs = list(zip(pts[:-1], pts[1:])); L = sum(math.dist(p, q) for p, q in segs); n = int(L / gap)
    for i in range(int(n * k) + 1):
        s = i * gap; acc = 0
        for p, q in segs:
            l = math.dist(p, q)
            if acc + l >= s:
                u = (s - acc) / l if l else 0; x, y = p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u
                head = i >= int(n * k) - 1 and k < 1
                c.drawCircle(x, y, r * (2.2 if head else 1), paint(cl, a * (0.35 if head else 0.25), fill=True, blur=8))
                c.drawCircle(x, y, r * (1.5 if head else 1), paint(cl, a, fill=True))
                break
            acc += l

def qpts(p0, p1, p2, n=40):
    return [((1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * p1[0] + u * u * p2[0], (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * p1[1] + u * u * p2[1])
            for u in (i / n for i in range(n + 1))]

def rrect(c, l, t_, r, b, rr, cl=WHITE, a=1., w=3., fill=None, k=1., glow=True):
    if fill is not None: c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(l, t_, r, b), rr, rr), paint(fill, a, fill=True))
    stroke(c, rect(l, t_, r, b, rr), cl, a, w, trim=k, glow=glow)

# ---------------------------------------------------------------- icons (line art, centred, s = size)
def gear_path(cx, cy, r, n=10, rot=0.):
    p = skia.Path(); ro, ri = r, r * 0.8
    for i in range(n * 4):
        ang = rot + i * math.pi * 2 / (n * 4); rr = ro if (i % 4) in (1, 2) else ri
        x, y = cx + rr * math.cos(ang), cy + rr * math.sin(ang)
        (p.moveTo if i == 0 else p.lineTo)(x, y)
    p.close(); p.addCircle(cx, cy, r * 0.32); return p

def ico(c, name, x, y, s, a=1., cl=WHITE, k=1., v=0.):
    if a <= 0: return
    u = s / 2; w = max(2.5, s * 0.045)
    def L(*pts): stroke(c, line(*[(x + px * u, y + py * u) for px, py in pts]), cl, a, w, trim=k)
    def C(px, py, r): stroke(c, circ(x + px * u, y + py * u, r * u), cl, a, w, trim=k)
    def R(l, t_, r, b, rr=0.): stroke(c, rect(x + l * u, y + t_ * u, x + r * u, y + b * u, rr * u), cl, a, w, trim=k)
    if name == 'box':
        R(-0.8, -0.6, 0.8, 0.8, 0.06); L((-0.8, -0.2), (0.8, -0.2))
        text(c, '★', x, y + 0.5 * u, 0.75 * u, cl, a, 'Bold', 'center')
    elif name == 'check':
        R(-0.8, -0.8, 0.8, 0.8, 0.22); L((-0.4, 0.0), (-0.1, 0.32), (0.45, -0.32))
    elif name == 'xbox':
        R(-0.8, -0.8, 0.8, 0.8, 0.22); L((-0.35, -0.35), (0.35, 0.35)); L((0.35, -0.35), (-0.35, 0.35))
    elif name == 'lock':
        R(-0.6, -0.1, 0.6, 0.85, 0.12)
        p = skia.Path(); p.addArc(skia.Rect(x - 0.38 * u, y - 0.75 * u, x + 0.38 * u, y + 0.05 * u), 180, 180)
        stroke(c, p, cl, a, w, trim=k); L((-0.38, -0.35), (-0.38, -0.1)); L((0.38, -0.35), (0.38, -0.1)); C(0, 0.35, 0.1)
    elif name == 'battery':
        R(-0.9, -0.45, 0.8, 0.45, 0.12); L((0.88, -0.18), (0.88, 0.18))
        f = clamp(v);
        if f > 0: c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 0.78 * u, y - 0.33 * u, x + (-0.78 + 1.46 * f) * u, y + 0.33 * u), 0.06 * u, 0.06 * u),
                              paint(cl if f > 0.25 else RED, a, fill=True))
    elif name == 'brain':
        for sx in (-1, 1):
            p = skia.Path(); p.moveTo(x + sx * 0.06 * u, y - 0.75 * u)
            p.cubicTo(x + sx * 0.9 * u, y - 1.0 * u, x + sx * 1.15 * u, y + 0.1 * u, x + sx * 0.7 * u, y + 0.55 * u)
            p.cubicTo(x + sx * 0.45 * u, y + 0.85 * u, x + sx * 0.1 * u, y + 0.7 * u, x + sx * 0.06 * u, y + 0.55 * u)
            stroke(c, p, cl, a, w, trim=k)
            q = skia.Path(); q.moveTo(x + sx * 0.25 * u, y - 0.45 * u); q.quadTo(x + sx * 0.75 * u, y - 0.4 * u, x + sx * 0.45 * u, y - 0.05 * u)
            q.quadTo(x + sx * 0.8 * u, y + 0.1 * u, x + sx * 0.45 * u, y + 0.38 * u); stroke(c, q, cl, a * 0.8, w * 0.8, trim=k)
    elif name == 'bubble':
        R(-0.85, -0.6, 0.85, 0.45, 0.3); L((-0.25, 0.45), (-0.45, 0.8), (0.05, 0.45))
        if v: text(c, str(v), x, y + 0.08 * u, 0.75 * u, cl, a, 'Black', 'center')
        else:
            for dx in (-0.35, 0, 0.35): c.drawCircle(x + dx * u, y - 0.07 * u, 0.07 * u, paint(cl, a, fill=True))
    elif name == 'clock':
        C(0, 0, 0.85); L((0, 0), (0, -0.55)); L((0, 0), (0.4, 0.2))
    elif name == 'gear':
        stroke(c, gear_path(x, y, 0.85 * u, 8, v), cl, a, w, trim=k)
    elif name == 'crown':
        L((-0.8, 0.5), (-0.8, -0.4), (-0.4, 0.05), (0, -0.6), (0.4, 0.05), (0.8, -0.4), (0.8, 0.5), (-0.8, 0.5))
    elif name == 'rocket':
        p = skia.Path(); p.moveTo(x, y - 0.95 * u); p.cubicTo(x + 0.5 * u, y - 0.5 * u, x + 0.4 * u, y + 0.3 * u, x + 0.3 * u, y + 0.55 * u)
        p.lineTo(x - 0.3 * u, y + 0.55 * u); p.cubicTo(x - 0.4 * u, y + 0.3 * u, x - 0.5 * u, y - 0.5 * u, x, y - 0.95 * u); stroke(c, p, cl, a, w, trim=k)
        C(0, -0.25, 0.14); L((-0.3, 0.2), (-0.65, 0.6), (-0.3, 0.55)); L((0.3, 0.2), (0.65, 0.6), (0.3, 0.55))
    elif name == 'dollar':
        C(0, 0, 0.85); text(c, '$', x, y + 0.36 * u, 1.0 * u, cl, a, 'Black', 'center')
    elif name == 'laptop':
        R(-0.7, -0.6, 0.7, 0.35, 0.06); L((-0.95, 0.55), (0.95, 0.55), (0.75, 0.35), (-0.75, 0.35), (-0.95, 0.55))
    elif name == 'mask':
        p = skia.Path(); p.addOval(skia.Rect(x - 0.9 * u, y - 0.55 * u, x + 0.9 * u, y + 0.55 * u)); stroke(c, p, cl, a, w, trim=k)
        C(-0.38, -0.05, 0.18); C(0.38, -0.05, 0.18)
    elif name == 'book':
        L((0, -0.6), (-0.9, -0.75), (-0.9, 0.65), (0, 0.8), (0.9, 0.65), (0.9, -0.75), (0, -0.6), (0, 0.8))
    elif name == 'watch':
        C(0, 0, 0.5); R(-0.3, -0.95, 0.3, -0.5, 0.1); R(-0.3, 0.5, 0.3, 0.95, 0.1); L((0, 0), (0, -0.28)); L((0, 0), (0.2, 0.1))
    elif name == 'cap':
        L((-0.95, -0.2), (0, -0.6), (0.95, -0.2), (0, 0.2), (-0.95, -0.2)); L((-0.55, 0.0), (-0.55, 0.5), (0.55, 0.5), (0.55, 0.0))
        L((0.95, -0.2), (0.95, 0.4))
    elif name == 'star':
        pts = [(math.cos(-math.pi / 2 + i * math.pi / 5) * (0.9 if i % 2 == 0 else 0.4), math.sin(-math.pi / 2 + i * math.pi / 5) * (0.9 if i % 2 == 0 else 0.4)) for i in range(11)]
        L(*pts)
    elif name == 'target':
        C(0, 0, 0.85); C(0, 0, 0.5); C(0, 0, 0.15)
    elif name == 'camera':
        R(-0.9, -0.5, 0.9, 0.7, 0.12); L((-0.35, -0.5), (-0.2, -0.75), (0.2, -0.75), (0.35, -0.5)); C(0, 0.1, 0.38)
    elif name == 'eye':
        p = skia.Path(); p.moveTo(x - 0.95 * u, y); p.quadTo(x, y - 0.95 * u, x + 0.95 * u, y); p.quadTo(x, y + 0.95 * u, x - 0.95 * u, y)
        stroke(c, p, cl, a, w, trim=k); C(0, 0, 0.28)
    else:
        icon(c, name, x, y, s, k, cl, a)

# ---------------------------------------------------------------- desk + monitor (re-used by several scenes)
def desk(c, x, u=1., a=1., lit=True, screen=None, t=0., P=None, y=GROUND, chair=True):
    """Seated figure at a desk facing a monitor. Returns the screen rect (l, t, r, b)."""
    cl = WHITE if lit else DIM; aa = a * (1 if lit else 0.8)
    def X(v): return x + v * u
    def Y(v): return y - v * u
    if chair:
        stroke(c, line((X(-175), Y(340)), (X(-175), Y(150)), (X(-40), Y(150))), cl, aa * 0.9, 4 * u, glow=False)
        stroke(c, line((X(-150), Y(150)), (X(-150), Y(0))), cl, aa * 0.9, 4 * u, glow=False)
        stroke(c, line((X(-65), Y(150)), (X(-65), Y(0))), cl, aa * 0.9, 4 * u, glow=False)
    # figure
    p = paint(cl, aa, fill=True)
    if lit:
        g = skia.GradientShader.MakeRadial((X(-95), Y(260)), 220 * u, [skia.Color4f(1, 1, 1, 0.22 * a).toColor(), skia.Color4f(1, 1, 1, 0).toColor()])
        c.drawCircle(X(-95), Y(260), 220 * u, skia.Paint(AntiAlias=True, Shader=g))
    c.drawCircle(X(-92), Y(345), 34 * u, p)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(X(-140), Y(300), X(-45), Y(150)), 30 * u, 30 * u), p)
    stroke(c, line((X(-70), Y(255)), (X(10), Y(215)), (X(55), Y(212))), cl, aa, 13 * u, glow=False)
    # desk
    stroke(c, line((X(-20), Y(200)), (X(360), Y(200))), cl, aa, 4 * u, glow=False)
    stroke(c, line((X(0), Y(200)), (X(0), Y(0))), cl, aa * 0.8, 3.5 * u, glow=False)
    stroke(c, line((X(340), Y(200)), (X(340), Y(0))), cl, aa * 0.8, 3.5 * u, glow=False)
    # monitor
    l, tp, r, b = X(85), Y(470), X(345), Y(265)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(l, tp, r, b), 12 * u, 12 * u), paint(INK, a * 0.95, fill=True))
    rrect(c, l, tp, r, b, 12 * u, cl, aa, 3.5 * u)
    stroke(c, line((X(215), Y(265)), (X(215), Y(205))), cl, aa, 4 * u, glow=False)
    stroke(c, line((X(170), Y(203)), (X(260), Y(203))), cl, aa, 5 * u, glow=False)
    if screen: draw_screen(c, screen, (l, tp, r, b), t, P or {}, a if lit else a * 0.6)
    return l, tp, r, b

def draw_screen(c, S, box, t, P, a):
    l, tp, r, b = box; w = r - l; h = b - tp; cx = (l + r) / 2; z = w / 260
    kind = S.get('kind', 'number'); t0, t1 = at(P, S.get('from', 0.1)), at(P, S.get('to', 0.7))
    p = eout(ramp(t, t0, t1))
    if S.get('label'): text(c, S['label'], l + 16 * z, tp + 30 * z, 11 * z, GREY, a, 'Bold', track=2)
    if kind == 'number':
        v = S['frm'] + (S['to_v'] - S['frm']) * p
        big(c, num(v, S), cx, tp + h * 0.62, 44 * z, col(S.get('col', 'W')), a, maxw=w - 24 * z)
        if S.get('sub'): text(c, S['sub'], cx, tp + h * 0.82, 10 * z, GREY, a, 'SemiBold', 'center', track=2)
    elif kind == 'bar':
        y = tp + h * 0.55
        rrect(c, l + 18 * z, y - 7 * z, r - 18 * z, y + 7 * z, 7 * z, WHITE, a * 0.5, 2 * z, glow=False)
        f = S.get('f0', 0.02) + (S.get('f1', 0.05) - S.get('f0', 0.02)) * p
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(l + 18 * z, y - 7 * z, l + 18 * z + (w - 36 * z) * f, y + 7 * z), 7 * z, 7 * z), paint(col(S.get('col', 'W')), a, fill=True))
        text(c, S.get('lo', ''), l + 18 * z, y + 30 * z, 11 * z, WHITE, a, 'Bold'); text(c, S.get('hi', ''), r - 18 * z, y + 30 * z, 11 * z, WHITE, a, 'Bold', 'right')
        if S.get('lo_t'): text(c, S['lo_t'], l + 18 * z, y - 18 * z, 8 * z, GREY, a, 'SemiBold', track=2)
        if S.get('hi_t'): text(c, S['hi_t'], r - 18 * z, y - 18 * z, 8 * z, GREY, a, 'SemiBold', 'right', track=2)
        if S.get('sub'): text(c, S['sub'], cx, b - 16 * z, 9 * z, GREY, a, 'SemiBold', 'center', track=2)
    elif kind == 'type':
        s = S['text']; n = int(len(s) * p); rrect(c, l + 20 * z, tp + h * 0.38, r - 20 * z, tp + h * 0.68, 6 * z, WHITE, a * 0.8, 2 * z, glow=False)
        fs = 26 * z
        while fs > 10 * z and font('Black', fs).measureText(s) > w - 70 * z: fs -= z
        f = font('Black', fs); tx = l + 32 * z
        c.drawString(s[:n], tx, tp + h * 0.6, f, paint(WHITE, a, fill=True))
        if (t * 2) % 1 < 0.6: stroke(c, line((tx + f.measureText(s[:n]) + 3 * z, tp + h * 0.44), (tx + f.measureText(s[:n]) + 3 * z, tp + h * 0.63)), WHITE, a, 2 * z, glow=False)
    elif kind == 'rows':
        for i, (txt, val) in enumerate(S['rows']):
            ti = t0 + i * (t1 - t0) / max(1, len(S['rows'])); ai = ramp(t, ti, ti + 0.2) * a
            if ai <= 0: continue
            y = tp + 52 * z + i * 40 * z; dx = 30 * z * (1 - eout(ramp(t, ti, ti + 0.25)))
            rrect(c, l + 14 * z + dx, y, r - 14 * z + dx, y + 32 * z, 8 * z, WHITE, ai * 0.6, 1.5 * z, glow=False)
            text(c, txt, l + 26 * z + dx, y + 21 * z, 10 * z, WHITE, ai, 'Bold', track=1)
            text(c, val, r - 26 * z + dx, y + 21 * z, 12 * z, RED if val.startswith(('−', '-')) else GREEN, ai, 'Black', 'right')
    elif kind == 'text':
        for j, ln in enumerate(S['text'].split('\n')):
            big(c, ln, cx, tp + h * 0.5 + j * 32 * z, 26 * z, col(S.get('col', 'W')), a * ramp(t, t0, t0 + 0.2), maxw=w - 20 * z)
    elif kind == 'chart':
        up = S.get('up', True); pts = []
        for i in range(31):
            u_ = i / 30; yy = (0.85 - 0.6 * u_ ** 2.2) if up else (0.25 + 0.55 * u_ ** 1.4)
            yy += 0.03 * math.sin(i * 1.7)
            pts.append((l + 18 * z + (w - 36 * z) * u_, tp + h * yy))
        stroke(c, line(*pts), col(S.get('col', 'G' if up else 'R')), a, 3 * z, trim=p)

# ---------------------------------------------------------------- scenes
def sc_stat(c, t, d, P, fx=None):
    """Big ticking readout over the hero. P: label, frm, to, pre, suf, dec, col, pill, sub, prop, hero, source, done"""
    te = at(P, P.get('done', 0.6))
    if fx is not None:
        fx += [('tick', 0.15 + i * (te - 0.15) / 12, 0.035) for i in range(12)]; fx.append(('pop', te, 0.12)); return
    stage(c, t, d, s0=1.0, s1=1.04)
    a = ramp(t, 0, 0.2); cl = col(P.get('col', 'W'))
    v = P['frm'] + (P['to'] - P['frm']) * eout(ramp(t, 0.1, te))
    if P.get('pill'): pill(c, P['pill'], 540, 455, a, 24, **({'cl': col(P['pill_col'])} if P.get('pill_col') else {}))
    label(c, P.get('label', ''), 540, 575, a, 26)
    big(c, num(v, P), 540, 735, P.get('size', 150), cl, a)
    if P.get('sub'): text(c, P['sub'], 540, 815, 28, WHITE, ramp(t, te - 0.15, te + 0.15), 'ExtraBold', 'center', track=3)
    if P.get('hero', True):
        figure(c, 540, GROUND, 230); holder(c, 540, GROUND, 230, P.get('prop'), ramp(t, 0.1, 0.3))
    if P.get('source'): source(c, P['source'], GROUND + 80, ramp(t, 0.3, 0.6))

def sc_gauge(c, t, d, P, fx=None):
    """Semicircle meter. P: title, left, right, frm, to (0..1), marks (int), mark ('x'|'check'), marks_label, colour (bool)"""
    tn = at(P, P.get('swing', 0.5))
    if fx is not None: fx.append(('tick', 0.2, 0.08)); fx.append(('thud', tn, 0.22)); return
    stage(c, t, d, spot=0.5, s0=1.02, s1=1.06)
    cx, cy, R = 540, 960, 310; k = eout(ramp(t, 0, 0.4)); a = ramp(t, 0, 0.25)
    pth = skia.Path(); pth.addArc(skia.Rect(cx - R, cy - R, cx + R, cy + R), 180, 180); stroke(c, pth, WHITE, 0.9, 4, trim=k)
    for i in range(21):
        ang = math.radians(180 + i * 9); r0 = R - (34 if i % 5 == 0 else 20)
        stroke(c, line((cx + r0 * math.cos(ang), cy + r0 * math.sin(ang)), (cx + (R - 6) * math.cos(ang), cy + (R - 6) * math.sin(ang))), WHITE, 0.7 * a, 2.5, glow=False)
    pos = P.get('frm', 0.5) + (P.get('to', 0.1) - P.get('frm', 0.5)) * eback(ramp(t, 0.2, tn), 1.8)
    pos += 0.012 * math.sin(t * 9) * ramp(t, tn, tn + 0.3)
    ang = math.radians(180 + 180 * clamp(pos, -0.05, 1.05))
    ncl = (RED if pos < 0.4 else (AMBER if pos < 0.65 else GREEN)) if P.get('colour', True) else WHITE
    tx, ty = cx + (R - 60) * math.cos(ang), cy + (R - 60) * math.sin(ang)
    c.drawCircle(tx, ty, 60, paint(ncl, 0.3 * a, fill=True, blur=30))
    stroke(c, line((cx, cy), (tx, ty)), WHITE, a, 6)
    c.drawCircle(cx, cy, 14, paint(WHITE, a, fill=True))
    text(c, P.get('left', ''), cx - R + 10, cy + 55, 24, WHITE, a, 'ExtraBold', 'center', track=3)
    text(c, P.get('right', ''), cx + R - 10, cy + 55, 24, WHITE, a, 'ExtraBold', 'center', track=3)
    if P.get('title'): pill(c, P['title'], cx, cy - R - 70, a, 24)
    n = P.get('marks', 0)
    for i in range(n):
        ti = at(P, 0.35 + 0.45 * i / max(1, n)); ai = ramp(t, ti, ti + 0.15)
        ico(c, 'xbox' if P.get('mark', 'x') == 'x' else 'check', cx + (i - (n - 1) / 2) * 80, cy + 140, 54 * (0.8 + 0.2 * eback(ramp(t, ti, ti + 0.25))), ai,
            RED if P.get('mark', 'x') == 'x' else GREEN)
    if P.get('marks_label'): label(c, P['marks_label'], cx, cy + 215, ramp(t, at(P, 0.6), at(P, 0.75)), 22, WHITE)

def sc_ring(c, t, d, P, fx=None):
    """Progress ring with a readout. P: title, label, frm, to (percent), suf, target, prop, col"""
    te = at(P, P.get('done', 0.6))
    if fx is not None: fx += [('tick', 0.2 + i * (te - 0.2) / 10, 0.03) for i in range(10)]; fx.append(('pop', te, 0.1)); return
    stage(c, t, d, spot=0.6, s0=1.0, s1=1.05)
    cx, cy, R = 540, 790, 205; a = ramp(t, 0, 0.25); cl = col(P.get('col', 'W'))
    c.drawPath(circ(cx, cy, R + 34), paint(WHITE, 0.35 * a, 2, dash=[8, 10]))
    stroke(c, circ(cx, cy, R), WHITE, 0.18 * a, 12, glow=False)
    v = P['frm'] + (P['to'] - P['frm']) * eout(ramp(t, 0.15, te))
    pth = skia.Path(); pth.addArc(skia.Rect(cx - R, cy - R, cx + R, cy + R), -90, 360 * clamp(v / 100))
    stroke(c, pth, cl, a, 12)
    label(c, P.get('label', ''), cx, cy - 50, a, 24, WHITE)
    big(c, num(v, dict(P, suf=P.get('suf', '%'))), cx, cy + 45, 92, WHITE, a)
    if P.get('title'): pill(c, P['title'], cx, cy - R - 85, a, 24)
    if P.get('target'): label(c, P['target'], cx, cy + R + 75, ramp(t, 0.3, 0.5), 22, WHITE)
    if P.get('hero', True): figure(c, 540, GROUND, 190); holder(c, 540, GROUND, 190, P.get('prop'), a)

def sc_desk(c, t, d, P, fx=None):
    """Seated worker at a monitor; camera can push into the screen. P: screen (dict), pill, zoom (voice fraction or None), lit, window, others"""
    zt = at(P, P['zoom']) if P.get('zoom') is not None else None
    if fx is not None:
        fx.append(('tick', 0.2, 0.06))
        if zt: fx.append(('rise', zt - 0.1, 0.22))
        return
    x0 = 330
    zk = ease(ramp(t, zt, zt + 0.7)) if zt is not None else 0
    l, tp, r, b = x0 + 85, GROUND - 470, x0 + 345, GROUND - 265
    mx, my = (l + r) / 2, (tp + b) / 2
    cx, cy = 560 + (mx - 560) * zk, 1000 + (my - 1000) * zk
    camera(c, cx, cy, (1.0 + 0.03 * t / d) * (1 + 1.7 * zk))
    ground(c, eout(ramp(t, 0, 0.35)))
    spotlight(c, 470, 0.8 * ramp(t, 0, 0.2), wb=620)
    if P.get('window', False):
        rrect(c, 640, 470, 860, 690, 6, WHITE, 0.7, 3); stroke(c, line((750, 470), (750, 690)), WHITE, 0.7, 3, glow=False)
        stroke(c, line((640, 580), (860, 580)), WHITE, 0.7, 3, glow=False)
        c.drawCircle(810, 520, 20, paint(WHITE, 0.8, fill=True))
    for i, ox in enumerate(P.get('others', [])):
        desk(c, ox, 0.55, 0.5, False, y=GROUND - 520)
    desk(c, x0, 1.0, 1, P.get('lit', True), P.get('screen'), t, P)
    if P.get('pill'): pill(c, P['pill'], 540, 460, ramp(t, 0.1, 0.3) * (1 - zk), 24)

def sc_desks(c, t, d, P, fx=None):
    """Two floors of workers; most fade out, one keeps going. P: pill, fade (voice fraction), keep (index 0..5), counter (label)"""
    tf = at(P, P.get('fade', 0.4))
    if fx is not None: fx.append(('thud', tf, 0.18)); fx.append(('pop', tf + 0.6, 0.1)); return
    push(c, t, d, 540, 960, 1.0, 1.04)
    keep = P.get('keep', 4); kf = eout(ramp(t, tf, tf + 0.6))
    for fl, y in enumerate((860, GROUND)):
        c.drawPath(line((60, y), (1020, y)), paint(WHITE, 0.35, 2, dash=[10, 10]))
        for j, x in enumerate((215, 515, 815)):
            i = fl * 3 + j; me = i == keep
            if me: spotlight(c, x + 40, 0.3 + 0.7 * kf, top=y - 560, ground=y, wt=60, wb=320)
            a = 1 if me else 1 - 0.8 * kf
            desk(c, x, 0.62, a, me or kf < 0.5, {'kind': 'chart', 'up': me, 'from': 0, 'to': 0.9} if me else None, t, P, y=y)
    if P.get('pill'): pill(c, P['pill'], 540, 380 + 0 * kf, ramp(t, tf + 0.1, tf + 0.35), 24)
    if P.get('counter'):
        n = 6 - int(5 * kf); label(c, P['counter'], 540, 470, ramp(t, 0, 0.2), 22, WHITE)
        big(c, f'{n} / 6', 540, 545, 60, GREEN if kf > 0.9 else WHITE, ramp(t, 0, 0.2))

def sc_dash(c, t, d, P, fx=None):
    """Phone dashboard. P: header, frm, to, pre, dec, sub, rows [(txt, val)], tag, col"""
    te = at(P, P.get('done', 0.7))
    if fx is not None:
        fx += [('tick', 0.2 + i * (te - 0.2) / 14, 0.035) for i in range(14)]
        fx += [('pop', at(P, 0.25 + 0.5 * i / max(1, len(P.get('rows', [])))), 0.1) for i in range(len(P.get('rows', [])))]
        return
    push(c, t, d, 540, 900, 1.06, 1.0)
    spotlight(c, 540, 0.5, wb=760); ground(c, 1)
    l, tp, r, b = 300, 430, 780, 1230; k = eout(ramp(t, 0, 0.35)); a = ramp(t, 0.1, 0.3)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(l, tp, r, b), 64, 64), paint(INK, 0.95, fill=True))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(l - 6, tp - 6, r + 6, b + 6), 70, 70), paint(WHITE, 0.25, 8, blur=14))
    rrect(c, l, tp, r, b, 64, WHITE, 0.95, 4, k=k)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(480, tp + 22, 600, tp + 54), 16, 16), paint(WHITE, 0.9 * k, fill=True))
    text(c, P.get('header', 'REVENUE'), l + 44, tp + 140, 22, WHITE, a, 'Bold', track=3)
    v = P['frm'] + (P['to'] - P['frm']) * eout(ramp(t, 0.2, te)); cl = col(P.get('col', 'W'))
    f = font('Black', 74); s = num(v, dict(P, pre=P.get('pre', '$')))
    while f.measureText(s) > r - l - 80: f = font('Black', f.getSize() - 4)
    c.drawString(s, l + 44, tp + 230, f, paint(cl, 0.3 * a, fill=True, blur=14)); c.drawString(s, l + 44, tp + 230, f, paint(cl, a, fill=True))
    if P.get('sub'): text(c, P['sub'], l + 44, tp + 290, 20, GREY, a, 'SemiBold', track=3)
    for i, (txt, val) in enumerate(P.get('rows', [])):
        ti = at(P, 0.25 + 0.5 * i / max(1, len(P['rows']))); ai = ramp(t, ti, ti + 0.2)
        if ai <= 0: continue
        y = tp + 340 + i * 112; dx = 60 * (1 - eout(ramp(t, ti, ti + 0.3)))
        rrect(c, l + 30 + dx, y, r - 30 + dx, y + 88, 22, WHITE, ai * (1 if i == len(P['rows']) - 1 else 0.6), 2.5, glow=i == len(P['rows']) - 1)
        neg = val.startswith(('−', '-'))
        c.drawCircle(l + 80 + dx, y + 44, 22, paint(WHITE, ai, fill=True)); text(c, '$', l + 80 + dx, y + 53, 24, INK, ai, 'Black', 'center')
        text(c, txt, l + 120 + dx, y + 52, 20, WHITE, ai, 'Bold', track=2)
        text(c, val, r - 56 + dx, y + 56, 32, RED if neg else WHITE, ai, 'Black', 'right')
    if P.get('tag'): pill(c, P['tag'], 540, b + 70, ramp(t, 0.3, 0.6), 20, filled=False, cl=GREY)
    if P.get('source'): source(c, P['source'], b + 140, ramp(t, 0.4, 0.7))

def sc_versus(c, t, d, P, fx=None):
    """Split screen, two lives side by side. P: left/right dict(tag, frm, to, pre, suf, dec, value, sub, prop, lit), title"""
    if fx is not None: fx.append(('clack', 0.15, 0.25)); fx.append(('pop', at(P, 0.5), 0.12)); return
    push(c, t, d, 540, 960, 1.0, 1.04)
    k = eout(ramp(t, 0, 0.4))
    stroke(c, line((540, 420), (540, 420 + (GROUND + 160 - 420) * k)), WHITE, 0.8, 3)
    if P.get('title'): pill(c, P['title'], 540, 360, ramp(t, 0, 0.2), 22)
    for side, x in (('left', 285), ('right', 795)):
        D = P[side]; lit = D.get('lit', side == 'right')
        ts = 0.1 if side == 'left' else at(P, D.get('at', 0.45)); a = ramp(t, ts, ts + 0.25)
        c.drawPath(line((x - 220, GROUND), (x + 220, GROUND)), paint(WHITE, 0.35 * a, 2, dash=[10, 10]))
        if lit: spotlight(c, x, a, top=380, wt=60, wb=380)
        pill(c, D.get('tag', ''), x, 520, a, 22, filled=lit, cl=WHITE if lit else GREY)
        cl = col(D.get('col', 'W' if lit else 'Y'))
        if 'to' in D:
            v = D.get('frm', 0) + (D['to'] - D.get('frm', 0)) * eout(ramp(t, ts + 0.1, ts + max(0.6, d * 0.45)))
            big(c, num(v, D), x, 660, 84, cl, a, maxw=430)
        elif D.get('value'): big(c, D['value'], x, 660, 84, cl, a, maxw=430)
        if D.get('sub'): text(c, D['sub'], x, 715, 22, GREY, a, 'SemiBold', 'center', track=3)
        if D.get('prop'): ico(c, D['prop'], x, 900, 170, a, WHITE if lit else DIM, k=eout(ramp(t, ts, ts + 0.5)))
        figure(c, x, GROUND, 200, lit, a)

def sc_windows(c, t, d, P, fx=None):
    """Two browser windows over two people. P: years (a, b), left/right dict(kind lock|tiles|text, label, tiles, value, value_label)"""
    tm = at(P, P.get('move', 0.3))
    if fx is not None: fx.append(('rise', tm, 0.2)); fx.append(('pop', tm + 0.5, 0.12)); return
    push(c, t, d, 540, 900, 1.0, 1.04)
    ground(c); a = ramp(t, 0, 0.25)
    if P.get('years'):
        ya, yb = P['years']; y = 470; m = eout(ramp(t, tm, tm + 0.6))
        stroke(c, line((260, y), (820, y)), WHITE, 0.6 * a, 2, glow=False)
        text(c, str(ya), 330, y - 30, 28, WHITE if m < 0.5 else GREY, a, 'Bold', 'center', track=3)
        text(c, str(yb), 750, y - 30, 28, WHITE if m >= 0.5 else GREY, a, 'Bold', 'center', track=3)
        mx = 540 + 0 * m; c.drawCircle(mx, y, 26, paint(WHITE, 0.3 * a, fill=True, blur=12)); c.drawCircle(mx, y, 15, paint(WHITE, a, fill=True))
    for side, (l, r, x) in (('left', (90, 500, 295)), ('right', (580, 990, 785))):
        D = P[side]; lit = D.get('lit', side == 'right'); cl = WHITE if lit else DIM
        tp, b = 640, 920; aa = a if side == 'left' else ramp(t, tm, tm + 0.3)
        if aa <= 0: continue
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(l, tp, r, b), 18, 18), paint(INK, 0.9 * aa, fill=True))
        rrect(c, l, tp, r, b, 18, cl, aa, 3)
        stroke(c, line((l, tp + 44), (r, tp + 44)), cl, aa * 0.7, 2, glow=False)
        for j in range(3): c.drawCircle(l + 26 + j * 22, tp + 22, 6, paint(cl, aa, fill=True))
        kind = D.get('kind', 'text')
        if kind == 'lock':
            ico(c, 'lock', (l + r) / 2, tp + 130, 80, aa, cl); text(c, D.get('label', ''), (l + r) / 2, b - 40, 20, cl, aa, 'Bold', 'center', track=3)
        elif kind == 'tiles':
            tl = D.get('tiles', ['$29', '$49', '$99'])
            for j, pr in enumerate(tl):
                tx = l + 40 + j * ((r - l - 80) / len(tl)); tw_ = (r - l - 80) / len(tl) - 16
                aj = ramp(t, tm + 0.15 + j * 0.12, tm + 0.35 + j * 0.12) * aa
                rrect(c, tx, tp + 80, tx + tw_, tp + 190, 12, cl, aj, 2.5)
                ico(c, D.get('tile_icon', 'box'), tx + tw_ / 2, tp + 135, 52, aj, cl)
                text(c, pr, tx + tw_ / 2, tp + 228, 22, cl, aj, 'Black', 'center')
        else:
            big(c, D.get('label', ''), (l + r) / 2, tp + 175, 40, cl, aa, maxw=r - l - 40)
        if D.get('value'):
            label(c, D.get('value_label', ''), x, tp - 95, aa, 20, WHITE)
            big(c, D['value'], x, tp - 30, 64, col(D.get('col', 'W')), aa, maxw=380)
        figure(c, x, GROUND, 200, lit, aa)

def sc_flip(c, t, d, P, fx=None):
    """Flip-clock digits. P: frm, to (strings, same length), sub (small boxed text), side (label, value), prop, flip (voice fraction)"""
    t0 = at(P, P.get('flip', 0.2)); n = len(P['to'])
    if fx is not None: fx += [('clack', t0 + i * 0.14, 0.22) for i in range(n)]; return
    stage(c, t, d, spot=0.45, s0=1.0, s1=1.05)
    a = ramp(t, 0, 0.2); cw, ch, gap = min(180, 840 / n - 20), 240, 20
    x0 = 540 - (n * cw + (n - 1) * gap) / 2; y0 = 500
    for i in range(n):
        x = x0 + i * (cw + gap); ti = t0 + i * 0.14; p = ramp(t, ti, ti + 0.22)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x, y0, x + cw, y0 + ch), 22, 22), paint(INK, a, fill=True))
        rrect(c, x, y0, x + cw, y0 + ch, 22, WHITE, a, 4)
        ch_ = P['frm'][i] if p < 0.5 else P['to'][i]; sy = abs(1 - 2 * p) if 0 < p < 1 else 1
        c.save(); c.translate(0, y0 + ch / 2); c.scale(1, max(0.02, sy)); c.translate(0, -(y0 + ch / 2))
        big(c, ch_, x + cw / 2, y0 + ch * 0.72, 170, WHITE, a, maxw=cw - 10)
        c.restore()
        stroke(c, line((x, y0 + ch / 2), (x + cw, y0 + ch / 2)), INK, a, 5, glow=False)
    if P.get('sub'):
        sw = tw(P['sub'], 40, 'Bold', 3) + 60
        rrect(c, 540 - sw / 2, y0 + ch + 50, 540 + sw / 2, y0 + ch + 120, 14, WHITE, a * 0.8, 2.5, glow=False)
        text(c, P['sub'], 540, y0 + ch + 100, 40, WHITE, a, 'Bold', 'center', track=3)
    if P.get('side'):
        lb, vv = P['side']; label(c, lb, 250, 1000, ramp(t, 0.3, 0.5), 20, WHITE); big(c, vv, 250, 1070, 56, WHITE, ramp(t, 0.3, 0.5), maxw=300)
    figure(c, 540, GROUND, 210); holder(c, 540, GROUND, 210, P.get('prop'), a)

def sc_cycle(c, t, d, P, fx=None):
    """Sun and moon orbit the hero; a counter ticks each pass. P: label, n, bubble ('!', '$' or ''), pill, start"""
    n = P.get('n', 3); t0 = at(P, 0.0); per = max(0.5, (P.get('_vo', 3) * 0.95) / n)
    if fx is not None: fx += [('tick', t0 + (i + 1) * per, 0.12) for i in range(n)]; return
    stage(c, t, d, s0=1.02, s1=1.06)
    cx, cy, R = 540, GROUND, 440; a = ramp(t, 0, 0.25)
    pth = skia.Path(); pth.addArc(skia.Rect(cx - R, cy - R, cx + R, cy + R), 180, 180)
    c.drawPath(pth, paint(WHITE, 0.4 * a, 2, dash=[8, 10]))
    ph = max(0, t - t0) / per; i = int(ph); f = ph - i
    if i < n or f < 0.05:
        ang = math.radians(180 + 180 * min(1, f)); sx, sy = cx + R * math.cos(ang), cy + R * math.sin(ang)
        if i % 2 == 0:
            c.drawCircle(sx, sy, 60, paint(WHITE, 0.3 * a, fill=True, blur=24)); c.drawCircle(sx, sy, 20, paint(WHITE, a, fill=True))
            for j in range(8):
                ra = j * math.pi / 4 + t
                stroke(c, line((sx + 30 * math.cos(ra), sy + 30 * math.sin(ra)), (sx + 42 * math.cos(ra), sy + 42 * math.sin(ra))), WHITE, a, 3, glow=False)
        else:
            c.drawCircle(sx, sy, 24, paint(WHITE, a, fill=True)); c.drawCircle(sx + 11, sy - 8, 21, paint((0.04, 0.04, 0.045), 1, fill=True))
    cnt = min(n, int(max(0, t - t0) / per))
    label(c, P.get('label', 'DAYS'), 860, 470, a, 20, WHITE)
    big(c, f'×{cnt}' if P.get('times', True) else str(cnt), 860, 560, 76, WHITE, a, maxw=300)
    if P.get('pill'): pill(c, P['pill'], 540, 470, a, 22)
    figure(c, 540, GROUND, 230)
    if P.get('bubble') is not None:
        pb = 1 + 0.06 * math.sin(t * 6); ico(c, 'bubble', 540, GROUND - 330, 90 * pb, a, WHITE, v=P['bubble'] or 0)
        c.drawPath(circ(540, GROUND - 330, 85), paint(WHITE, 0.25 * a, 2))

def sc_years(c, t, d, P, fx=None):
    """A year timeline; the same thought bubble repeats over the years while the hero stays put (or walks).
    P: years [..], bubble, pill, walk (bool), stop (index the bubbles stop at), counter_label"""
    Y = P['years']; n = len(Y); stop = P.get('stop', n)
    if fx is not None: fx += [('pop', at(P, 0.1 + 0.8 * i / max(1, stop)), 0.08) for i in range(stop)]; return
    push(c, t, d, 540, 960, 1.0, 1.03)
    ground(c, 1); x0, x1 = 140, 940; a = ramp(t, 0, 0.2)
    xs = [x0 + (x1 - x0) * i / max(1, n - 1) for i in range(n)]
    for x, yr in zip(xs, Y):
        stroke(c, line((x, GROUND - 12), (x, GROUND + 12)), WHITE, 0.7 * a, 2.5, glow=False)
        text(c, str(yr), x, GROUND + 55, 22, GREY, a, 'Bold', 'center', track=2)
    k = 0
    for i in range(stop):
        ti = at(P, 0.1 + 0.8 * i / max(1, stop)); ai = ramp(t, ti, ti + 0.15)
        if ai <= 0: continue
        k = i
        bx = xs[i]; by = GROUND - 340 - 10 * math.sin(t * 3 + i)
        ico(c, 'bubble', bx, by, 72 * eback(ramp(t, ti, ti + 0.3)), ai * (0.45 if i < stop - 1 else 1), WHITE, v=P.get('bubble', '$'))
        if i: stroke(c, line((bx, by + 36), (bx, by + 54)), WHITE, 0.3 * ai, 2, glow=False)
    hx = xs[k] if P.get('walk') else xs[0]
    spotlight(c, hx, 1, wb=360); figure(c, hx, GROUND, 200)
    if P.get('pill'): pill(c, P['pill'], 540, 520, a, 22)
    if P.get('counter_label'):
        label(c, P['counter_label'], 540, 620, a, 20, WHITE); big(c, str(k + 1 if t > at(P, 0.1) else 0), 540, 700, 72, WHITE, a)

def sc_tracer(c, t, d, P, fx=None):
    """Two nodes joined by a sparkle tracer; checkboxes tick in. P: left (icon), right (icon), right_label, checks, battery (from, to, label), ring"""
    tl = at(P, P.get('link', 0.55))
    if fx is not None: fx.append(('rise', 0.2, 0.15)); fx.append(('pop', tl, 0.15)); fx += [('tick', tl + 0.2 + i * 0.25, 0.1) for i in range(P.get('checks', 0))]; return
    push(c, t, d, 540, 900, 1.0, 1.05)
    a = ramp(t, 0, 0.2); lx, ly, rx, ry = 290, 830, 790, 830
    c.drawCircle(lx, ly, 130, paint(WHITE, 0.12 * a, fill=True, blur=50))
    ico(c, P.get('left', 'brain'), lx, ly, 200, a, WHITE, k=eout(ramp(t, 0, 0.5)))
    if P.get('battery'):
        f0, f1, lb = P['battery']; v = f0 + (f1 - f0) * ramp(t, 0.2, tl)
        ico(c, 'battery', lx + 10, ly + 210, 110, a, WHITE, v=v)
        text(c, '⚡', lx - 80, ly + 222, 34, WHITE, a, 'Bold', 'center')
        label(c, lb, lx + 10, ly + 280, a, 18, WHITE)
    k = eout(ramp(t, 0.25, tl))
    pts = qpts((lx + 120, ly - 10), (540, ly - 170), (rx - 95, ry))
    dotpath(c, pts, k, a, 4, 30)
    p = ramp(t, tl, tl + 0.5); R_ = 80
    c.drawCircle(rx, ry, R_ + 40, paint(WHITE, 0.2 * p, fill=True, blur=30))
    stroke(c, circ(rx, ry, R_), WHITE, 0.35 * a, 5, glow=False)
    pth = skia.Path(); pth.addArc(skia.Rect(rx - R_, ry - R_, rx + R_, ry + R_), -90, 360 * (0.15 + 0.85 * p)); stroke(c, pth, WHITE, a, 6)
    ico(c, P.get('right', 'dollar'), rx, ry, 100, a, WHITE)
    if P.get('right_label'): label(c, P['right_label'], rx, ry + R_ + 50, p, 20, WHITE)
    for i, (cx, cy) in enumerate([(rx, ry - 230), (rx, ry + 230), (rx - 230, ry + 230)][:P.get('checks', 0)]):
        ti = tl + 0.2 + i * 0.25; ai = ramp(t, ti, ti + 0.15)
        ico(c, 'check', cx, cy, 70 * eback(ramp(t, ti, ti + 0.3)), ai, GREEN)

def sc_goal(c, t, d, P, fx=None):
    """Hero, a dotted arc of coins, a prize on a pedestal; optional tall pole and notes under the ground.
    P: prize, progress, pole (label), note_l (top, big), note_r (top, big)"""
    if fx is not None: fx += [('tick', 0.3 + i * 0.12, 0.06) for i in range(6)]; fx.append(('pop', 1.2, 0.15)); return
    push(c, t, d, 540, 960, 1.0, 1.05)
    ground(c, 1); spotlight(c, 220, 1, wb=380); a = ramp(t, 0, 0.2)
    figure(c, 220, GROUND, 200)
    px = 600; k = eout(ramp(t, 0.05, 0.4))
    stroke(c, rect(px - 80, GROUND - 230, px + 80, GROUND), WHITE, 0.9, 3.5, trim=k)
    stroke(c, line((px - 100, GROUND - 230), (px + 100, GROUND - 230)), WHITE, 0.9, 4, trim=k)
    bob = 6 * math.sin(t * 2.5); coin(c, px, GROUND - 300 + bob, 50, ramp(t, 0.2, 0.4))
    if P.get('prize'): label(c, P['prize'], px, GROUND - 380 + bob, ramp(t, 0.3, 0.5), 22, WHITE)
    pts = qpts((260, GROUND - 330), (420, GROUND - 520), (px - 60, GROUND - 320), 6)
    pr = P.get('progress', 0.7) * eout(ramp(t, 0.3, at(P, 0.8)))
    for i, (x, y) in enumerate(pts[1:-1]):
        if (i + 1) / len(pts) <= pr: coin(c, x, y, 16, 0.9, '$')
        else: c.drawPath(circ(x, y, 14), paint(WHITE, 0.3, 2, dash=[4, 5]))
    if P.get('pole'):
        stroke(c, line((880, 380), (880, GROUND)), WHITE, 0.8, 3, trim=k); stroke(c, line((910, 380), (910, GROUND)), WHITE, 0.8, 3, trim=k)
        pill(c, P['pole'], 960, 520, ramp(t, 0.6, 0.8), 20)
    for x, key in (((px if P.get('pole') else 300), 'note_l'), ((895 if P.get('pole') else 790), 'note_r')):
        if P.get(key):
            top, bigv = P[key]; aa = ramp(t, at(P, 0.4), at(P, 0.55))
            label(c, top, x, GROUND + 55, aa, 18, GREY); big(c, bigv, x, GROUND + 120, 50, WHITE, aa, maxw=330)

def sc_pick(c, t, d, P, fx=None):
    """Crowd grid; a coin arcs from the hero to the one person who buys. P: label, frm, to, pre, suf, pill, target (row, col)"""
    tf = at(P, P.get('fly', 0.35))
    if fx is not None: fx.append(('rise', tf, 0.15)); fx.append(('pop', tf + 0.55, 0.15)); return
    push(c, t, d, 540, 960, 1.0, 1.04)
    ground(c, 1); a = ramp(t, 0, 0.2)
    rows, cols, gx, gy, sx, sy = 7, 8, 360, 690, 74, 68
    tr, tc = P.get('target', (2, 5)); lit = ramp(t, tf + 0.5, tf + 0.7)
    for r_ in range(rows):
        for k_ in range(cols):
            x, y = gx + k_ * sx, gy + r_ * sy; me = (r_, k_) == (tr, tc)
            if me and lit > 0: c.drawCircle(x, y - 22, 50, paint(WHITE, 0.35 * lit, fill=True, blur=20))
            bp.person(c, x, y, 52, WHITE if me and lit > 0.5 else DIM, a * (0.9 if me else 0.45))
    spotlight(c, 200, 1, wb=360); figure(c, 200, GROUND, 190); holder(c, 200, GROUND, 190, 'box', a)
    if t > tf:
        p = eout(ramp(t, tf, tf + 0.55)); pts = qpts((290, GROUND - 120), (420, 520), (gx + tc * sx, gy + tr * sy - 30), 30)
        j = int(p * 30); x, y = pts[j]
        if p < 1: coin(c, x, y, 18, 1)
        dotpath(c, pts[:j + 1] if j > 1 else pts[:2], 1, 0.35, 2.5, 18)
    if 'to' in P:
        v = P.get('frm', 0) + (P['to'] - P.get('frm', 0)) * eout(ramp(t, 0.1, max(0.6, at(P, 0.6))))
        label(c, P.get('label', 'YOUR MONEY'), 540, 450, a, 22, WHITE); big(c, num(v, P), 540, 560, 100, WHITE, a)
    if P.get('pill'): pill(c, P['pill'], 540, 625, ramp(t, tf + 0.5, tf + 0.7), 22, filled=False)

def sc_gears(c, t, d, P, fx=None):
    """Hero inside a machine of turning gears, small things wired to its hands. P: pill, spokes [icon names], speed"""
    if fx is not None: fx.append(('rise', 0.1, 0.2)); return
    push(c, t, d, 540, 960, 1.04, 1.0)
    a = ramp(t, 0, 0.3); sp = P.get('speed', 0.6)
    for i, (x, y, r) in enumerate([(220, 690, 105), (870, 700, 120), (230, 1210, 90), (860, 1220, 100), (540, 520, 70), (560, 1390, 80)]):
        stroke(c, gear_path(x, y, r, 10, t * sp * (1 if i % 2 else -1)), WHITE, 0.75 * a, 3)
    stroke(c, line((390, 1060), (690, 1060)), WHITE, 0.9 * a, 4, glow=False)
    spotlight(c, 540, 0.8, wb=420, ground=1060)
    hero(c, 540, 1060, 220)
    for side in (-1, 1): stroke(c, line((540 + side * 30, 1060 - 140), (540 + side * 110, 1060 - 175)), WHITE, a, 12, glow=False)
    for i, nm in enumerate(P.get('spokes', ['calendar', 'dollar', 'clock', 'check'])[:4]):
        side = -1 if i % 2 == 0 else 1; row = i // 2
        ex, ey = 540 + side * 330, 880 + row * 230; ai = ramp(t, 0.2 + i * 0.12, 0.4 + i * 0.12)
        stroke(c, line((540 + side * 115, 1060 - 175), (ex - side * 50, ey)), WHITE, 0.5 * ai, 2, glow=False)
        c.drawCircle(ex, ey, 46, paint(INK, ai, fill=True)); stroke(c, circ(ex, ey, 46), WHITE, ai, 2.5, glow=False)
        ico(c, nm, ex, ey, 52, ai, WHITE)
    if P.get('pill'): pill(c, P['pill'], 540, 400, a, 22)

def sc_loop(c, t, d, P, fx=None):
    """Rat race loop vs a staircase. P: left_tag, right_tag, left_sub, right_sub, climb (voice fraction to reach the top)"""
    if fx is not None: fx += [('tick', 0.4 + i * 0.3, 0.06) for i in range(6)]; return
    push(c, t, d, 540, 960, 1.0, 1.04)
    a = ramp(t, 0, 0.2)
    stroke(c, line((540, 420), (540, GROUND + 140)), WHITE, 0.8 * a, 3)
    # loop
    cx, cy, rx, ry = 275, 1100, 200, 70
    pth = skia.Path(); pth.addOval(skia.Rect(cx - rx, cy - ry, cx + rx, cy + ry)); stroke(c, pth, WHITE, 0.8 * a, 3)
    pth2 = skia.Path(); pth2.addOval(skia.Rect(cx - rx - 40, cy - ry - 20, cx + rx + 40, cy + ry + 20)); c.drawPath(pth2, paint(WHITE, 0.3 * a, 2, dash=[6, 8]))
    ang = t * 3.2; fxp, fyp = cx + rx * math.cos(ang), cy + ry * math.sin(ang)
    bp.person(c, fxp, fyp, 120, DIM, a)
    pill(c, P.get('left_tag', 'MORE HOURS'), 275, 540, a, 20, filled=False, cl=GREY)
    if P.get('left_sub'): big(c, P['left_sub'], 275, 680, 56, DIM, a, maxw=420)
    # stairs
    steps = 6; sx0, sy0, sw, sh = 600, GROUND, 65, 68
    pts = [(sx0, sy0)]
    for i in range(steps): pts += [(sx0 + i * sw, sy0 - (i + 1) * sh), (sx0 + (i + 1) * sw, sy0 - (i + 1) * sh)]
    stroke(c, line(*pts), WHITE, a, 3.5, trim=eout(ramp(t, 0, 0.5)))
    tc_ = at(P, P.get('climb', 0.85)); st = min(steps - 1, int(steps * ramp(t, 0.3, tc_)))
    hx, hy = sx0 + st * sw + sw / 2, sy0 - (st + 1) * sh
    spotlight(c, hx, 1, top=350, ground=hy, wt=50, wb=240); hero(c, hx, hy, 150)
    pill(c, P.get('right_tag', 'OWN A PIECE'), 790, 540, ramp(t, 0.2, 0.4), 20)
    if P.get('right_sub'): big(c, P['right_sub'], 790, 680, 56, WHITE, ramp(t, 0.2, 0.4), maxw=420)

def sc_magnet(c, t, d, P, fx=None):
    """A magnet pulls coins up off the ground. P: label (on magnet), sub (pill under), pull (voice fraction), n"""
    tp_ = at(P, P.get('pull', 0.4))
    if fx is not None: fx.append(('rise', tp_ - 0.1, 0.2)); fx += [('pop', tp_ + 0.4 + i * 0.1, 0.08) for i in range(3)]; return
    push(c, t, d, 540, 900, 1.0, 1.05)
    ground(c, 1); a = ramp(t, 0, 0.2)
    sw = 3 * math.sin(t * 2.2)
    c.save(); c.rotate(sw, 540, 420)
    R_, x, y = 190, 540, 640
    pth = skia.Path(); pth.addArc(skia.Rect(x - R_, y - R_, x + R_, y + R_), 180, 180)
    pth.lineTo(x + R_, y + 200); pth.lineTo(x + R_ - 110, y + 200); pth.lineTo(x + R_ - 110, y)
    pth.arcTo(skia.Rect(x - R_ + 110, y - R_ + 110, x + R_ - 110, y + R_ - 110), 0, -180, False)
    pth.lineTo(x - R_ + 110, y + 200); pth.lineTo(x - R_, y + 200); pth.close()
    c.drawPath(pth, paint(WHITE, 0.12 * a, fill=True, blur=20)); stroke(c, pth, WHITE, a, 4)
    for sx in (-1, 1):
        c.drawRect(skia.Rect(x + sx * (R_ - 55) - 55, y + 150, x + sx * (R_ - 55) + 55, y + 200), paint(WHITE, a, fill=True))
    text(c, P.get('label', 'MIND'), x, y - R_ + 52, 26, WHITE, a, 'Black', 'center', track=4)
    c.restore()
    n = P.get('n', 3); xs = [200 + i * (680 / (2 * n)) for i in range(2 * n + 1)]
    pulled = 0
    for i, gx in enumerate(xs):
        if i % 2 == 0: ico(c, 'check', gx, GROUND - 45, 60, a * 0.8, WHITE); continue
        j = i // 2; ti = tp_ + j * 0.12; p = eout(ramp(t, ti, ti + 0.5))
        tx = 540 + (-1 if j % 2 == 0 else 1) * (R_ - 55); ty = 640 + 260 + 20 * (j // 2)
        coin(c, gx + (tx - gx) * p, GROUND - 50 + (ty - (GROUND - 50)) * p, 34, a)
        pulled += p >= 1
    if P.get('sub'): pill(c, P['sub'], 540, 1010, ramp(t, tp_ + 0.5, tp_ + 0.7), 20)

def sc_notify(c, t, d, P, fx=None):
    """Phone on a stand pinging; hero in the light. P: pill, n (notifications), icon"""
    n = P.get('n', 3)
    if fx is not None: fx += [('pop', at(P, 0.1 + 0.7 * i / max(1, n)), 0.12) for i in range(n)]; return
    stage(c, t, d, x=690, s0=1.0, s1=1.05)
    a = ramp(t, 0, 0.2); x, y = 330, 880
    rrect(c, x - 85, y - 140, x + 85, y + 140, 30, WHITE, a, 4, fill=INK)
    stroke(c, line((x, y + 140), (x, GROUND)), WHITE, a, 3, glow=False); stroke(c, line((x - 70, GROUND), (x + 70, GROUND)), WHITE, a, 4, glow=False)
    ico(c, P.get('icon', 'bubble'), x, y, 90, a, WHITE)
    cnt = sum(1 for i in range(n) if t > at(P, 0.1 + 0.7 * i / max(1, n)))
    if cnt:
        tl = at(P, 0.1 + 0.7 * (cnt - 1) / max(1, n)); pulse = ramp(t, tl, tl + 0.6)
        c.drawPath(circ(x + 85, y - 140, 32 + 50 * pulse), paint(WHITE, 0.6 * (1 - pulse), 3))
        c.drawCircle(x + 85, y - 140, 32, paint(WHITE, 1, fill=True)); text(c, str(cnt), x + 85, y - 128, 32, INK, 1, 'Black', 'center')
    figure(c, 690, GROUND, 230)
    if P.get('pill'): pill(c, P['pill'], 540, 470, ramp(t, 0.2, 0.4), 22)

def sc_couch(c, t, d, P, fx=None):
    """Comfortable armchair under string lights. P: pill, label, frm, to (count), suf"""
    if fx is not None: fx.append(('tick', 0.3, 0.08)); return
    push(c, t, d, 540, 960, 1.0, 1.05)
    ground(c, 1); a = ramp(t, 0, 0.25)
    pts = qpts((150, 800), (540, 960), (930, 800), 12)
    stroke(c, line(*pts), WHITE, 0.5 * a, 2, glow=False)
    for i, (x, y) in enumerate(pts[1:-1]):
        tw_ = 0.6 + 0.4 * math.sin(t * 4 + i * 1.7)
        c.drawCircle(x, y + 18, 26, paint(AMBER, 0.25 * a * tw_, fill=True, blur=14)); c.drawCircle(x, y + 18, 9, paint(WHITE, a * tw_, fill=True))
    cx = 540; y = GROUND
    stroke(c, line((cx - 170, y), (cx - 170, y - 150)), WHITE, a, 4, glow=False); stroke(c, line((cx + 170, y), (cx + 170, y - 150)), WHITE, a, 4, glow=False)
    rrect(c, cx - 210, y - 240, cx - 130, y - 110, 30, WHITE, a, 4); rrect(c, cx + 130, y - 240, cx + 210, y - 110, 30, WHITE, a, 4)
    rrect(c, cx - 150, y - 420, cx + 150, y - 150, 40, WHITE, a, 4)
    hero(c, cx, y - 150, 220)
    if P.get('pill'): pill(c, P['pill'], 540, 440, a, 22)
    if 'to' in P:
        v = P.get('frm', 0) + (P['to'] - P.get('frm', 0)) * eout(ramp(t, 0.2, at(P, 0.6)))
        label(c, P.get('label', ''), 540, 545, a, 20, WHITE); big(c, num(v, P), 540, 650, 96, WHITE, a)

def sc_word(c, t, d, P, fx=None):
    """One big thesis line over the hero (re-hook / punchline). P: lines, col, hero, pill"""
    if fx is not None:
        fx.append(('thud', 0.12, 0.2))
        if P.get('punch'): fx.append(('boom', 0.02, 0.5)); fx.append(('clack', 0.02, 0.35))
        return
    pk = 0.
    if P.get('punch'):   # swear spike: slam-in zoom + white flash on the first frames
        pk = 1 - eout(ramp(t, 0, 0.22)); c.save(); c.translate(540, 700); c.scale(1 + 0.18 * pk, 1 + 0.18 * pk); c.translate(-540, -700)
    stage(c, t, d, s0=1.04, s1=1.0, spot=0.7)
    for i, ln in enumerate(P['lines']):
        a = ramp(t, 0.05 + i * 0.18, 0.25 + i * 0.18)
        big(c, ln, 540, 600 + i * 110 + 20 * (1 - eout(a)), 96, col(P.get('col', 'W')) if i == len(P['lines']) - 1 else WHITE, a)
    if P.get('pill'): pill(c, P['pill'], 540, 460, ramp(t, 0, 0.2), 22)
    if P.get('hero', True): figure(c, 540, GROUND, 210)
    if P.get('punch'):
        c.restore()
        fl = 1 - ramp(t, 0, 0.16)
        if fl > 0: c.drawRect(skia.Rect(-400, -600, 1480, 2600), paint(WHITE, 0.55 * fl, fill=True))

for _k, _v in list(globals().items()):
    if _k.startswith('sc_'): bp.SCENE_FN[_k[3:]] = _v

# ---------------------------------------------------------------- the video
class ReelVideo(NoirVideo):
    """One continuous take; beats cut on her words. voices/takes/<key>.wav + <key>.json (from voices/align.py)."""
    CAPTIONS = False
    MUSIC = False   # Samuel adds Instagram's own audio when he posts; voice + sound effects only
    TR = 0.2; DROP = 160; HEAD = 0.25; TAIL = 1.9; EARLY = 0.12

    def voice(self, K=None):
        base = os.path.join(HERE, 'voices', 'takes', self.key)
        if not os.path.exists(base + '.json'):
            raise SystemExit(f'{self.key}: no take — run voices/align.py first')
        J = json.load(open(base + '.json')); self.take = base + '.wav'; self.words = J['words']
        beats = J['beats']; assert len(beats) == len(self.scenes), f'{self.key}: {len(beats)} timed beats vs {len(self.scenes)} in spec'
        vdur = sf.info(self.take).duration
        self.starts, self.durs, self.vo = [], [], []
        cuts = [0.0] + [self.HEAD + b['start'] - self.EARLY for b in beats[1:]] + [self.HEAD + vdur + self.TAIL]
        for i, sc in enumerate(self.scenes):
            s0, s1 = cuts[i], cuts[i + 1]
            self.starts.append(s0); self.durs.append(s1 - s0)
            P = sc.setdefault('P', {})
            P['_lead'] = self.HEAD + beats[i]['start'] - s0; P['_vo'] = max(0.4, beats[i]['end'] - beats[i]['start']); self.vo.append(P['_vo'])
        self.total = cuts[-1]
        self.caps = []
        if self.CAPTIONS:
            for w in self.words:
                bi = max(k for k in range(len(self.starts)) if self.starts[k] <= self.HEAD + w['start'])
                self.caps.append((self.HEAD + w['start'], (bi, w.get('chunk', 0)), w['w'].upper(), WHITE))

    def frame(self, c, fi):
        T = fi / FPS
        c.clear(skia.Color(10, 10, 11)); c.drawImage(DOTS, 0, 0)
        n = len(self.scenes)
        i = max([k for k in range(n) if self.starts[k] <= T] or [0])
        end = self.starts[i] + self.durs[i]
        if T > end - self.TR and i + 1 < n:
            p = ease((T - (end - self.TR)) / self.TR); self.render_scene(c, i, T, 1 - p, 1 + 0.12 * p)
        elif i > 0 and T < self.starts[i] + self.TR:
            p = ease((T - self.starts[i]) / self.TR); self.render_scene(c, i, T, p, 0.96 + 0.04 * p)
        else:
            self.render_scene(c, i, T)
        if self.CAPTIONS: self.draw_caption(c, T)
        self.draw_badge(c); grain(c, fi)

    def render_scene(self, c, i, T, alpha=1., zoom=1.):
        s = self.scenes[i]
        c.save()
        if zoom != 1: c.translate(W / 2, H / 2); c.scale(zoom, zoom); c.translate(-W / 2, -H / 2)
        if alpha < 1: c.saveLayerAlpha(None, int(255 * alpha))
        c.translate(0, self.DROP); c.translate(540, SAFE_Y); c.scale(SAFE_S, SAFE_S); c.translate(-540, -SAFE_Y)
        bp.SCENE_FN[s['type']](c, T - self.starts[i], self.durs[i], s.get('P', {}))
        if alpha < 1: c.restore()
        c.restore()

    def draw_badge(self, c):
        s = self.ch['handle']; size = 20; w_ = tw(s, size, 'Bold', 2)
        r = skia.Rect(540 - w_ / 2 - 22, 215, 540 + w_ / 2 + 22, 257)
        c.drawRRect(skia.RRect.MakeRectXY(r, 21, 21), paint(INK, 0.5, fill=True))
        c.drawRRect(skia.RRect.MakeRectXY(r, 21, 21), paint(WHITE, 0.45, 1.5))
        text(c, s, 540, 243, size, WHITE, 0.8, 'Bold', 'center', track=2)

    def audio(self):
        sr = 24000; n = int((self.total + 0.3) * sr); fx = np.zeros(n); voice = np.zeros(n)
        rng = np.random.default_rng(len(self.key))
        a, vsr = sf.read(self.take); assert vsr == sr
        i0 = int(self.HEAD * sr); voice[i0:i0 + len(a)] += a[:n - i0]
        def add(buf, s, at_, g=1.):
            i = int(at_ * sr)
            if 0 <= i < n: j = min(n, i + len(s)); buf[i:j] += s[:j - i] * g
        def tick(g):
            m = int(0.035 * sr); e = np.exp(-np.linspace(0, 10, m)); return np.sin(2 * np.pi * rng.uniform(1600, 2400) * np.arange(m) / sr) * e * g
        def whoosh(g=0.2):
            m = int(0.3 * sr); e = np.sin(np.linspace(0, np.pi, m)) ** 2
            return np.convolve(rng.standard_normal(m), np.ones(30) / 30, 'same') * e * g
        def clack(g):
            m = int(0.08 * sr); e = np.exp(-np.linspace(0, 14, m)); return (rng.standard_normal(m) * 0.5 + np.sin(2 * np.pi * 420 * np.arange(m) / sr)) * e * g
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
        for k, s in enumerate(self.scenes):
            if k: add(fx, whoosh(0.16), self.starts[k] - 0.15)
            ev = []; bp.SCENE_FN[s['type']](None, 0, self.durs[k], s.get('P', {}), fx=ev)
            for name, at_, g in ev: add(fx, FX[name](g), self.starts[k] + at_)
        tt = np.arange(n) / sr
        root = [55, 49, 58.27, 51.91][len(self.key) % 4]
        bed = (np.sin(2 * np.pi * root * tt) * 0.5 + np.sin(2 * np.pi * root * 1.5 * tt) * 0.3) * (0.75 + 0.25 * np.sin(2 * np.pi * 0.11 * tt)) * 0.05
        bed *= np.clip(tt / 1.0, 0, 1) * np.clip((self.total + 0.3 - tt) / 1.5, 0, 1)
        env = np.convolve((np.abs(voice) > 0.01).astype(float), np.ones(4800) / 4800, 'same')
        mix = voice + fx * 0.7 + (bed * (1 - 0.45 * np.clip(env * 3, 0, 1)) if self.MUSIC else 0)
        mix /= max(1e-6, np.abs(mix).max()) / 0.92
        sf.write(f'{self.wd}/mix.wav', mix, sr)
        if self.MUSIC: self._piano()   # felt-piano bed from layer 2 (channel chords) under the whole reel

    def _piano(self):
        mix, sr = sf.read(f'{self.wd}/mix.wav'); n = len(mix); tt = np.arange(n) / sr
        chords, step = self.ch['chords'], self.ch['step']
        piano = np.zeros(n); m = int(1.6 * sr); x = np.arange(m) / sr; k = 0; t = 0.4
        while t < n / sr - 1.0:
            ch = chords[(k // 8) % 4]; f = ch[[0, 1, 2, 3, 2, 1, 2, 3][k % 8]]
            note = (np.sin(2 * np.pi * f * x) + 0.35 * np.sin(4 * np.pi * f * x) + 0.12 * np.sin(6 * np.pi * f * x)) * np.exp(-x * 3.2) * (1 - np.exp(-x * 200))
            i = int(t * sr); j = min(n, i + m); piano[i:j] += note[:j - i] * (0.9 if k % 8 == 0 else 0.6); k += 1; t += step
        d = int(0.23 * sr); rev = piano.copy()
        for g in (0.45, 0.25, 0.12): rev[d:] += piano[:-d] * g; d += int(0.17 * sr)
        rev *= np.clip(tt / 1.0, 0, 1) * np.clip((n / sr - tt) / 2.0, 0, 1)
        mix = mix + rev * 0.035; mix /= max(1e-6, np.abs(mix).max()) / 0.92
        sf.write(f'{self.wd}/mix.wav', mix, sr)

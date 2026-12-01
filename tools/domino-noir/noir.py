"""Domino Noir, layer 2: the finished house style.
Noir stage (charcoal dot grid, overhead spotlight, glowing hero, grain + vignette) carrying
Blueprint's drawing language (draw-on line art, callouts, icons, ledgers, crowds, stamps).
Channel profiles decide the badge, voice, music and end card. See README.md."""
import math, random, os, shutil
import numpy as np, skia, soundfile as sf
import bp
from bp import (W, H, FPS, WHITE, BLUE, RED, GREEN, GREY, AMBER, COL, paint, stroke, line, rect, circ, text, tw, wrap,
                person, seated, camera, push, clamp, ease, eout, ramp, col, icon, source, font, COVER, Video, grain)

GROUND = 1240
INK = (0.04, 0.04, 0.045)

# ---------------------------------------------------------------- stage
def _dots():
    s = skia.Surface(W, H); c = s.getCanvas(); c.clear(skia.Color(10, 10, 11))
    p = paint(WHITE, 0.07, fill=True)
    for y in range(20, H, 38):
        for x in range(20, W, 38): c.drawCircle(x, y, 1.6, p)
    return s.makeImageSnapshot()
DOTS = _dots()

def spotlight(c, x, a=1., top=-80, ground=GROUND, wt=110, wb=560):
    if a <= 0: return
    p = skia.Path(); p.moveTo(x - wt / 2, top); p.lineTo(x + wt / 2, top); p.lineTo(x + wb / 2, ground); p.lineTo(x - wb / 2, ground); p.close()
    sh = skia.GradientShader.MakeLinear([(0, top), (0, ground)], [skia.Color4f(1, 1, 1, 0.20 * a).toColor(), skia.Color4f(1, 1, 1, 0.06 * a).toColor()])
    pt = skia.Paint(AntiAlias=True, Shader=sh); pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 28))
    c.drawPath(p, pt)
    g = skia.GradientShader.MakeRadial((x, ground / 0.12), wb * 0.55, [skia.Color4f(1, 1, 1, 0.30 * a).toColor(), skia.Color4f(1, 1, 1, 0).toColor()])
    c.save(); c.scale(1, 0.12); c.drawCircle(x, ground / 0.12, wb * 0.55, skia.Paint(AntiAlias=True, Shader=g)); c.restore()

def ground(c, k=1., y=GROUND):
    if k > 0: c.drawPath(line((60, y), (60 + 960 * k, y)), paint(WHITE, 0.35, 2, dash=[10, 10]))

def hero(c, x, y=GROUND, u=230, a=1., cl=WHITE):
    g = skia.GradientShader.MakeRadial((x, y - u * 0.45), u * 0.9, [skia.Color4f(*col(cl), 0.35 * a).toColor(), skia.Color4f(1, 1, 1, 0).toColor()])
    c.drawCircle(x, y - u * 0.45, u * 0.9, skia.Paint(AntiAlias=True, Shader=g))
    person(c, x, y, u, cl, a, glow=True)

def coin(c, x, y, r, a=1., label='$', cl=WHITE):
    if a <= 0: return
    c.drawCircle(x, y, r * 1.6, paint(cl, 0.25 * a, fill=True, blur=r * 0.6))
    c.drawCircle(x, y, r, paint(cl, a, fill=True))
    c.drawCircle(x, y, r * 0.78, paint(INK, a * 0.9, max(2, r * 0.06)))
    text(c, label, x, y + r * 0.36, r * 1.0, INK, a, 'Black', 'center')

def pill(c, s, x, y, a=1., size=24, filled=True, cl=WHITE, tc=None):
    if a <= 0: return
    w_ = tw(s, size, 'Bold', 2) + size * 1.6; h_ = size * 1.75
    r = skia.Rect(x - w_ / 2, y - h_ / 2, x + w_ / 2, y + h_ / 2)
    if filled:
        c.drawRRect(skia.RRect.MakeRectXY(r, h_ / 2, h_ / 2), paint(cl, 0.25 * a, fill=True, blur=10))
        c.drawRRect(skia.RRect.MakeRectXY(r, h_ / 2, h_ / 2), paint(cl, 0.95 * a, fill=True))
        text(c, s, x, y + size * 0.36, size, tc or INK, a, 'Bold', 'center', track=2)
    else:
        c.drawRRect(skia.RRect.MakeRectXY(r, h_ / 2, h_ / 2), paint(cl, 0.9 * a, 2.5))
        text(c, s, x, y + size * 0.36, size, tc or cl, a, 'Bold', 'center', track=2)

def counter(c, label, value, x, y, a=1., size=120, cl=WHITE, lab_col=GREY):
    text(c, label, x, y - size * 0.95, 24, lab_col, a, 'SemiBold', 'center', track=4)
    f = font('Black', size); w_ = f.measureText(value)
    c.drawString(value, x - w_ / 2, y, f, paint(cl, 0.35 * a, fill=True, blur=18))
    c.drawString(value, x - w_ / 2, y, f, paint(cl, a, fill=True))

def money(v, pre='$', dec=0):
    s = f'{abs(v):,.{dec}f}'
    return ('−' if v < 0 else '') + pre + s

def xmark(c, x, y, r, a=1., cl=RED):
    if a <= 0: return
    c.drawCircle(x, y, r, paint(cl, a, 4))
    d = r * 0.42
    stroke(c, line((x - d, y - d), (x + d, y + d)), cl, a, 5); stroke(c, line((x + d, y - d), (x - d, y + d)), cl, a, 5)

# ---------------------------------------------------------------- scenes
def at(P, f):
    """Scene time at fraction f of this scene's voice line."""
    return P.get('_lead', 0.3) + f * P.get('_vo', 3.0)

def sc_phone(c, t, d, P, fx=None):
    """Banking-app hook. P: app, label, frm, to, sub, rows[(txt,val)], pill, source"""
    t0, t1 = 0.6, 0.6 + d * 0.55
    if fx is not None:
        fx += [('tick', t0 + (t1 - t0) * i / 18, 0.05) for i in range(18)]; fx.append(('pop', t1, 0.15)); return
    push(c, t, d, 540, 900, 1.0, 1.06)
    spotlight(c, 540, ramp(t, 0, 0.4), wb=760)
    l, tp, r, b = 290, 300, 790, 1280
    k = eout(ramp(t, 0, 0.6))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(l, tp, r, b), 70, 70), paint(INK, 0.92 * k, fill=True))
    stroke(c, rect(l, tp, r, b, 70), WHITE, 0.95, 3.5, trim=k)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(470, tp + 22, 610, tp + 56), 17, 17), paint(WHITE, 0.9 * k, fill=True))
    a = ramp(t, 0.3, 0.6)
    text(c, '9:41', l + 60, tp + 50, 22, WHITE, a, 'Bold')
    text(c, P.get('app', 'MY BANK'), 540, tp + 140, 22, GREY, a, 'SemiBold', 'center', track=4)
    text(c, P.get('label', 'SAVINGS'), 540, tp + 230, 26, WHITE, a, 'SemiBold', 'center', track=3)
    p = eout(ramp(t, t0, t1)); v = P['frm'] + (P['to'] - P['frm']) * p
    f = font('Black', 104); s = money(v, dec=0); w_ = f.measureText(s)
    clv = RED if p > 0.05 and P['to'] < P['frm'] else WHITE
    c.drawString(s, 540 - w_ / 2, tp + 360, f, paint(clv, 0.3 * a, fill=True, blur=16))
    c.drawString(s, 540 - w_ / 2, tp + 360, f, paint(clv, a, fill=True))
    text(c, P.get('sub', ''), 540, tp + 420, 24, GREY, ramp(t, t1 - 0.2, t1 + 0.3), 'SemiBold', 'center', track=3)
    # sparkline sliding down
    pts = [(l + 50 + i * 20, tp + 560 + (math.sin(i * 0.9) * 10) + (i * 7 if P['to'] < P['frm'] else -i * 7)) for i in range(21)]
    stroke(c, line(*pts), clv, 0.9, 3, trim=eout(ramp(t, t0, t1)))
    for i, (txt, val) in enumerate(P.get('rows', [])):
        ai = ramp(t, t1 + 0.1 + i * 0.25, t1 + 0.35 + i * 0.25); y = tp + 770 + i * 80
        if ai <= 0: continue
        stroke(c, line((l + 40, y + 28), (r - 40, y + 28)), WHITE, 0.15 * ai, 1, glow=False)
        text(c, txt, l + 50, y, 24, WHITE, ai, 'SemiBold', track=1)
        text(c, val, r - 50, y, 24, RED if val.startswith('−') else GREEN, ai, 'Bold', 'right')
    if P.get('pill'): pill(c, P['pill'], 540, b + 70, ramp(t, t1, t1 + 0.3), 22)
    if P.get('source'): source(c, P['source'], b + 130, ramp(t, t1, t1 + 0.4))

def sc_spot(c, t, d, P, fx=None):
    """Hero in spotlight; coins float away. P: n_coins, pill, counter(label, frm, to), dim(n others)"""
    n = P.get('n_coins', 7)
    if fx is not None: fx.append(('rise', 0.4, 0.2)); return
    push(c, t, d, 540, 960, 1.04, 1.0)
    ground(c, eout(ramp(t, 0, 0.6)))
    spotlight(c, 540, clamp(ramp(t, 0, 0.25) * (0.85 + 0.15 * math.sin(t * 17)) if t < 0.5 else 1))
    for i in range(P.get('dim', 0)):
        xx = 540 + (i - (P['dim'] - 1) / 2) * 170 + (60 if i >= P['dim'] / 2 else -60)
        person(c, xx, GROUND, 170, GREY, 0.25)
    hero(c, 540, GROUND, 240)
    rng = random.Random(4)
    for i in range(n):
        st = 0.3 + i * 0.25; pp = ramp(t, st, st + 2.2)
        if pp <= 0: continue
        x0 = 540 + rng.uniform(-60, 60); dx = rng.uniform(-260, 260)
        y = GROUND - 330 - eout(pp) * 700; x = x0 + dx * eout(pp)
        coin(c, x, y, 34 * (1 - 0.4 * pp), (1 - pp) * 0.95)
    if P.get('counter'):
        lab, frm, to = P['counter']; v = frm + (to - frm) * eout(ramp(t, 0.4, d * 0.7))
        counter(c, lab, money(v), 540, 560, ramp(t, 0.1, 0.4), 110, RED if to < frm else WHITE)
    if P.get('pill'): pill(c, P['pill'], 540, 700, ramp(t, 0.8, 1.1), 24)

def sc_split(c, t, d, P, fx=None):
    """Stacked comparison. P: top/bot dicts {tag, icon, label, frm, to, col}, mid"""
    if fx is not None:
        fx += [('tick', 0.6 + i * 0.07, 0.04) for i in range(14)]; fx.append(('pop', 1.7, 0.15)); return
    push(c, t, d, 540, 900, 1.0, 1.04)
    c.drawPath(line((60, 900), (1020, 900)), paint(WHITE, 0.3 * ramp(t, 0, 0.4), 2, dash=[10, 10]))
    for half, (key, cy) in enumerate((('top', 600), ('bot', 1200))):
        D = P[key]; cl = col(D.get('col', 'W')); st = 0.2 + half * 0.6
        a = ramp(t, st, st + 0.3)
        spotlight(c, 300, a * 0.8, top=cy - 380, ground=cy + 120, wt=60, wb=320)
        icon(c, D.get('icon', 'cart'), 300, cy - 10, 210, eout(ramp(t, st, st + 0.7)), WHITE, a)
        pill(c, D['tag'], 300, cy - 210, a, 22, filled=half == 0)
        v = D['frm'] + (D['to'] - D['frm']) * eout(ramp(t, st + 0.3, st + 1.3))
        counter(c, D['label'], money(v, pre=D.get('pre', '$'), dec=D.get('dec', 0)) + D.get('suf', ''), 720, cy + 30, a, 100, cl)
    if P.get('mid'): pill(c, P['mid'], 540, 900, ramp(t, 1.6, 1.9), 22, filled=False, cl=AMBER)
    if P.get('source'): source(c, P['source'], 1420, ramp(t, 1.4, 1.8))

def sc_scale(c, t, d, P, fx=None):
    """Balance scale. P: left(label,col), right(label,col), tilt(deg, + = left down), title"""
    if fx is not None: fx.append(('thud', 0.9, 0.3)); fx.append(('tick', 1.6, 0.1)); return
    push(c, t, d, 540, 900, 1.0, 1.05)
    spotlight(c, 540, ramp(t, 0, 0.4), wb=700)
    ground(c)
    k = eout(ramp(t, 0, 0.7))
    stroke(c, line((540, GROUND), (540, 640)), WHITE, 1, 4, trim=k)
    stroke(c, line((440, GROUND), (640, GROUND)), WHITE, 1, 4, trim=k)
    ang = P.get('tilt', 14) * eout(ramp(t, 0.7, 1.6)) * (1 + 0.06 * math.sin(t * 3) * ramp(t, 1.6, 2.2))
    rad = math.radians(ang); L = 270
    lx, ly = 540 - L * math.cos(rad), 640 + L * math.sin(rad)
    rx, ry = 540 + L * math.cos(rad), 640 - L * math.sin(rad)
    stroke(c, line((lx, ly), (rx, ry)), WHITE, 1, 4, trim=k)
    c.drawCircle(540, 640, 12, paint(WHITE, k, fill=True))
    for (px, py, D, side) in ((lx, ly, P['left'], -1), (rx, ry, P['right'], 1)):
        cl = col(D[1]); a = ramp(t, 0.5, 0.9)
        stroke(c, line((px, py), (px - 100, py + 200)), WHITE, 0.7 * a, 2, glow=False)
        stroke(c, line((px, py), (px + 100, py + 200)), WHITE, 0.7 * a, 2, glow=False)
        pth = skia.Path(); pth.moveTo(px - 110, py + 200); pth.quadTo(px, py + 285, px + 110, py + 200); pth.close()
        c.drawPath(pth, paint(cl, 0.15 * a, fill=True)); stroke(c, pth, cl, a, 3)
        for j, ln in enumerate(D[0].split('\n')):
            text(c, ln, px, py + 290 + j * 34, 28, cl, ramp(t, 0.8, 1.1), 'Black', 'center', track=2)
    if P.get('title'): pill(c, P['title'], 540, 470, ramp(t, 0.2, 0.5), 24)

def sc_curve(c, t, d, P, fx=None):
    """Chart with glowing tracer + counter. P: frm, to, label, xl, xr, shape('down'|'up'), source, col"""
    if fx is not None:
        fx += [('tick', 0.5 + i * (d * 0.6) / 20, 0.04) for i in range(20)]; return
    push(c, t, d, 540, 900, 1.0, 1.05)
    x0, y0, x1, y1 = 170, 1260, 930, 640
    k = eout(ramp(t, 0, 0.6))
    stroke(c, line((x0, y1 - 40), (x0, y0), (x1 + 20, y0)), WHITE, 0.8, 2.5, trim=k, glow=False)
    p = eout(ramp(t, 0.5, 0.5 + d * 0.6)); cl = col(P.get('col', 'R'))
    down = P.get('shape', 'down') == 'down'
    def yv(u): return (y1 + (y0 - 120 - y1) * (u ** 1.6)) if down else (y0 - 40 - (y0 - 40 - y1) * (u ** 2.4))
    N = 60; pts = [(x0 + (x1 - x0) * i / N, yv(i / N)) for i in range(N + 1)]
    stroke(c, line(*pts), cl, 1, 4, trim=p)
    tx, ty = x0 + (x1 - x0) * p, yv(p)
    c.drawCircle(tx, ty, 46, paint(cl, 0.35, fill=True, blur=20)); c.drawCircle(tx, ty, 12, paint(WHITE, 1, fill=True))
    c.drawPath(line((tx, ty), (tx, y0)), paint(WHITE, 0.25, 1.5, dash=[6, 8]))
    v = P['frm'] + (P['to'] - P['frm']) * p
    counter(c, P.get('label', ''), money(v, dec=P.get('dec', 0)), 540, 520, ramp(t, 0.1, 0.4), 110, cl)
    text(c, P.get('xl', ''), x0, y0 + 50, 26, GREY, ramp(t, 0.3, 0.6), 'Bold', 'center')
    text(c, P.get('xr', ''), x1, y0 + 50, 26, GREY, ramp(t, 0.3 + d * 0.5, 0.6 + d * 0.5), 'Bold', 'center')
    if P.get('source'): source(c, P['source'], y0 + 110, ramp(t, 1.0, 1.4))

def sc_xpill(c, t, d, P, fx=None):
    """Head fake. Hero in spotlight, advice pill gets X'd, truth pill appears. P: q, a, a_col, strike, reveal (voice fractions)"""
    ts, tr = at(P, P.get('strike', 0.2)), at(P, P.get('reveal', 0.64))
    if fx is not None: fx.append(('pop', 0.5, 0.15)); fx.append(('thud', ts, 0.3)); fx.append(('rise', tr - 0.2, 0.25)); return
    push(c, t, d, 540, 960, 1.0, 1.06)
    ground(c); spotlight(c, 540, 1)
    hero(c, 540, GROUND, 240)
    a = ramp(t, 0.4, 0.7); dim = 1 - 0.6 * ramp(t, ts, ts + 0.3)
    qw = tw(P['q'], 30, 'Bold', 2)
    stroke(c, line((540, GROUND - 270), (540, 820)), WHITE, 0.5 * a, 2, glow=False)
    pill(c, P['q'], 540, 780, a * dim, 30, filled=False)
    if t > ts: stroke(c, line((540 - qw / 2 - 30, 780), (540 - qw / 2 - 30 + (qw + 60) * eout(ramp(t, ts, ts + 0.2)), 780)), RED, 1, 5)
    xmark(c, 540 + qw / 2 + 70, 740, 34 * eout(ramp(t, ts - 0.1, ts + 0.1)), ramp(t, ts - 0.1, ts))
    k = eout(ramp(t, tr, tr + 0.35))
    stroke(c, line((540, 760), (540, 760 - 80 * k)), col(P.get('a_col', 'B')), 0.6 * k, 2, glow=False)
    pill(c, P['a'], 540, 640 + 20 * (1 - k), k, 30, cl=col(P.get('a_col', 'B')))

def sc_globe(c, t, d, P, fx=None):
    """Rotating wireframe globe + big counter. P: label, frm, to, pill, ring(people count)"""
    if fx is not None:
        fx += [('tick', 0.3 + i * 0.06, 0.035) for i in range(25)]; return
    push(c, t, d, 540, 920, 1.0, 1.05)
    cx, cy, R = 540, 1000, 300; k = eout(ramp(t, 0, 0.7))
    c.drawCircle(cx, cy, R * 1.2, paint(WHITE, 0.08, fill=True, blur=60))
    stroke(c, circ(cx, cy, R), WHITE, 0.9, 3, trim=k)
    rot = t * 0.5
    for i in range(6):
        ph = (rot + i * math.pi / 6) % math.pi; wv = abs(math.cos(ph)) * R
        p = skia.Path(); p.addOval(skia.Rect(cx - wv, cy - R, cx + wv, cy + R))
        stroke(c, p, WHITE, 0.55, 2, trim=k, glow=False)
    for j in range(1, 5):
        yy = cy - R + j * 2 * R / 5; hw = math.sqrt(max(0, R * R - (yy - cy) ** 2))
        p = skia.Path(); p.addOval(skia.Rect(cx - hw, yy - hw * 0.12, cx + hw, yy + hw * 0.12))
        stroke(c, p, WHITE, 0.45, 2, trim=k, glow=False)
    v = P['frm'] + (P['to'] - P['frm']) * eout(ramp(t, 0.3, 0.3 + d * 0.5))
    counter(c, P.get('label', ''), money(v, pre=P.get('pre', ''), dec=0), 540, 560, ramp(t, 0.1, 0.4), 104, WHITE)
    if P.get('pill'): pill(c, P['pill'], 540, cy + R + 70, ramp(t, 1.0, 1.3), 22)

def sc_chainspot(c, t, d, P, fx=None):
    """Signature: dominoes light up as they tip, spotlight rides the front. P: labels, last_col"""
    L = P['labels']; n = len(L); t0 = 0.45
    st = max(0.34, P.get('_vo', 3.0) * 0.7 / n)
    if fx is not None:
        for i in range(n): fx.append(('clack', t0 + i * st + 0.3, 0.26))
        return
    SP, x0, base, DW, DH = 250, 200, 1150, 70, 300
    front = clamp((t - t0) / st, 0, n - 1)
    span = SP * (n - 1) + DW
    cam = x0 + span / 2 if span < 700 else clamp(x0 + SP * front, x0 + 330, x0 + span - 330)
    c.save(); camera(c, cam, 980, 1.0)
    fx_ = x0 + SP * front + DW
    spotlight(c, fx_, 1, top=-300, ground=base, wt=100, wb=520)
    c.drawPath(line((x0 - 200, base), (x0 + span + 200, base)), paint(WHITE, 0.35, 2, dash=[10, 10]))
    for i, lab in enumerate(L):
        x = x0 + i * SP; ts = t0 + i * st
        k = eout(ramp(t, ts, ts + 0.32))
        ang = (86 if i == n - 1 else 37) * k
        c.save(); c.rotate(ang, x + DW, base)
        r = skia.Rect(x, base - DH, x + DW, base)
        if k > 0:
            c.drawRect(r, paint(WHITE, 0.45 * k, fill=True, blur=26))
            c.drawRect(r, paint(WHITE, 0.95 * k, fill=True))
            stroke(c, line((x + 12, base - DH / 2), (x + DW - 12, base - DH / 2)), INK, k, 3, glow=False)
            c.drawCircle(x + DW / 2, base - DH * 0.25, 7, paint(INK, k, fill=True))
            c.drawCircle(x + DW / 2, base - DH * 0.75, 7, paint(INK, k, fill=True))
        stroke(c, rect(x, base - DH, x + DW, base), WHITE, 0.55 + 0.45 * k, 3, glow=False)
        c.restore()
        a = ramp(t, ts - 0.35, ts)
        if a > 0:
            cl = col(P.get('last_col', 'G')) if i == n - 1 and k > 0.5 else (WHITE if k > 0.5 else GREY)
            for j, ln in enumerate(wrap(lab, 28, 230, 'ExtraBold', 1)):
                text(c, ln, x + DW / 2, base + 70 + j * 34, 28, cl, a, 'ExtraBold', 'center', track=1)
    c.restore()

def sc_pedestal(c, t, d, P, fx=None):
    """Book on a lit pedestal. P: out (str), pill"""
    if fx is not None: fx.append(('boom', 0.25, 0.45)); fx.append(('rise', 0.1, 0.25)); return
    push(c, t, d, 540, 900, 1.06, 1.0)
    ground(c); spotlight(c, 540, clamp(ramp(t, 0, 0.3)), wb=700)
    k = eout(ramp(t, 0.1, 0.8))
    stroke(c, rect(420, GROUND - 200, 660, GROUND), WHITE, 0.9, 3, trim=k)
    stroke(c, line((400, GROUND - 200), (680, GROUND - 200)), WHITE, 0.9, 3, trim=k)
    if COVER is None: return
    cw = 330; chh = cw * COVER.height() / COVER.width()
    bob = math.sin(t * 2.2) * 8; yb = GROUND - 218 - chh + bob - 40 * (1 - eout(ramp(t, 0.3, 1.0)))
    a = ramp(t, 0.3, 0.9)
    c.drawRect(skia.Rect(540 - cw / 2 - 10, yb - 10, 540 + cw / 2 + 10, yb + chh + 10), paint(WHITE, 0.35 * a, fill=True, blur=40))
    c.saveLayerAlpha(None, int(255 * a))
    c.drawImageRect(COVER, skia.Rect(540 - cw / 2, yb, 540 + cw / 2, yb + chh), skia.SamplingOptions(skia.FilterMode.kLinear))
    c.restore()
    pill(c, P.get('pill', 'THE INFINITE DOMINO EFFECT'), 540, 285, ramp(t, 0.8, 1.1), 26)
    text(c, P.get('out', 'OUT DEC 15'), 540, 392, 64, WHITE, ramp(t, 1.0, 1.3), 'Black', 'center', track=4)
    text(c, 'PAPERBACK  ·  HARDCOVER  ·  KINDLE', 540, 442, 22, GREY, ramp(t, 1.2, 1.5), 'SemiBold', 'center', track=3)

def sc_title(c, t, d, P, fx=None):
    """Closing thesis card that loops back to the hook. P: lines, big, big_col"""
    if fx is not None: fx.append(('tick', 0.3, 0.1)); return
    push(c, t, d, 540, 960, 1.0, 1.04)
    spotlight(c, 540, 0.6, wb=640)
    for i, ln in enumerate(P['lines']):
        text(c, ln, 540, 640 + i * 96, 84, (0.78, 0.79, 0.8), ramp(t, 0.1 + i * 0.25, 0.5 + i * 0.25), 'Black', 'center', track=3)
    if P.get('big'):
        counter(c, P.get('big_label', ''), P['big'], 540, 1060 + 96 * (len(P['lines']) - 2), ramp(t, 0.6, 0.9), 130, col(P.get('big_col', 'R')))


# ---------------------------------------------------------------- reality.is.your.choice scenes
BOX = dict(L=330, T=830, R=730, B=1240, dx=100, dy=-100)

def _box_edges():
    L, T, R, B, dx, dy = BOX['L'], BOX['T'], BOX['R'], BOX['B'], BOX['dx'], BOX['dy']
    f = [(L, T), (R, T), (R, B), (L, B)]; k = [(x + dx, y + dy) for x, y in f]
    back = [(k[i], k[(i + 1) % 4]) for i in range(4)]
    front = [(f[i], f[(i + 1) % 4]) for i in range(4)]
    side = [(f[i], k[i]) for i in range(4)]
    return back, front + side

def sc_box(c, t, d, P, fx=None):
    """The box: hero trapped in a wireframe cube, labelled walls. Optional break at a voice fraction.
    P: walls [up to 4 labels], title, break (voice fraction), wall_col"""
    tb = at(P, P['break']) if P.get('break') is not None else None
    nw = max(1, len(P.get('walls', [])[:4]))
    if P.get('walls_f') is not None:
        P['walls_t'] = at(P, P['walls_f']); P['walls_stagger'] = max(0.25, (at(P, 0.9) - P['walls_t']) / max(1, nw - 1))
    if fx is not None:
        fx.append(('thud', 0.5, 0.2))
        if P.get('walls_t', 0.9) > 0.2:
            for i in range(len(P.get('walls', []))): fx.append(('tick', P.get('walls_t', 0.9) + i * P.get('walls_stagger', 0.35), 0.08))
        if tb: fx.append(('rise', tb - 0.5, 0.3)); fx.append(('boom', tb, 0.5))
        return
    push(c, t, d, 540, 960, 1.0, 1.05)
    kb = eout(ramp(t, tb, tb + 0.9)) if tb else 0.
    shake = 0.
    if tb and tb - 0.35 < t < tb: shake = 5 * math.sin(t * 90)
    ground(c, eout(ramp(t, 0, 0.6)))
    spotlight(c, 580, 0.45 + 0.55 * kb, wb=620)
    k = eout(ramp(t, 0.1, 0.9))
    back, front = _box_edges()
    cx = (BOX['L'] + BOX['R'] + BOX['dx']) / 2; cy = (BOX['T'] + BOX['B'] + BOX['dy']) / 2
    def edge(p, q, a, w):
        if kb > 0:
            mx, my = (p[0] + q[0]) / 2 - cx, (p[1] + q[1]) / 2 - cy; n = math.hypot(mx, my) or 1
            ox, oy = mx / n * 320 * kb, my / n * 320 * kb + 120 * kb * kb
            c.save(); c.translate(ox, oy); c.rotate(25 * kb * (1 if mx > 0 else -1), (p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
            stroke(c, line(p, q), WHITE, a * (1 - kb), w, trim=k, glow=False); c.restore()
        else:
            stroke(c, line((p[0] + shake, p[1]), (q[0] + shake, q[1])), WHITE, a, w, trim=k, glow=w > 3)
    for p, q in back: edge(p, q, 0.35, 2.5)
    hero(c, 580, 1190, 200, 0.75 + 0.25 * kb)
    for p, q in front: edge(p, q, 0.95, 3.5)
    slots = [(270, 600), (810, 600), (270, 690), (810, 690)]
    for i, lab in enumerate(P.get('walls', [])[:4]):
        w0, ws = P.get('walls_t', 0.9), P.get('walls_stagger', 0.35)
        sx, sy = slots[i]; a = ramp(t, w0 + i * ws, w0 + 0.3 + i * ws) * (1 - kb)
        if a <= 0: continue
        corner = (BOX['L'], BOX['T']) if sx < 540 else (BOX['R'] + BOX['dx'], BOX['T'] + BOX['dy'])
        c.drawPath(line((sx, sy + 22), corner), paint(WHITE, 0.3 * a, 1.5, dash=[5, 7]))
        pill(c, lab, sx, sy, a, 22, filled=False, cl=col(P.get('wall_col', 'W')))
    if P.get('title'): pill(c, P['title'], 540, 470, ramp(t, 0.3, 0.6), 26)

def sc_switch(c, t, d, P, fx=None):
    """The choice: dark room, hero beside a wall switch; flips ON at a voice fraction.
    P: off (pill text), on (pill text), flip (voice fraction), on_col"""
    tf = at(P, P.get('flip', 0.6))
    if fx is not None: fx.append(('clack', tf, 0.35)); fx.append(('rise', tf + 0.05, 0.25)); return
    push(c, t, d, 540, 960, 1.0, 1.05)
    kon = eout(ramp(t, tf, tf + 0.25))
    ground(c, eout(ramp(t, 0, 0.6)))
    spotlight(c, 430, 0.12 + 0.88 * kon, wb=560)
    hero(c, 430, GROUND, 230, 0.55 + 0.45 * kon)
    x, y = 720, 980
    r = skia.Rect(x - 50, y - 85, x + 50, y + 85)
    c.drawRRect(skia.RRect.MakeRectXY(r, 14, 14), paint(INK, 0.9, fill=True))
    stroke(c, rect(x - 50, y - 85, x + 50, y + 85, 14), WHITE, 0.9, 3, trim=eout(ramp(t, 0.1, 0.7)))
    ang = 160 - 140 * kon   # lever points down (OFF) then flips up (ON)
    c.save(); c.rotate(ang, x, y)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 14, y - 62, x + 14, y), 10, 10), paint(WHITE, 0.95, fill=True))
    c.restore()
    text(c, 'ON', x, y - 110, 22, GREEN if kon > 0.5 else GREY, 1, 'Bold', 'center', track=3)
    text(c, 'OFF', x, y + 125, 22, GREY if kon > 0.5 else WHITE, 1, 'Bold', 'center', track=3)
    a = ramp(t, 0.3, 0.6)
    pill(c, P.get('off', 'WAITING'), 430, 760, a * (1 - kon), 26, filled=False, cl=GREY)
    pill(c, P.get('on', 'CHOOSING'), 430, 760 - 16 * (1 - kon), kon, 26, cl=col(P.get('on_col', 'G')))

def sc_door(c, t, d, P, fx=None):
    """Brand end card: backlit doorway, silhouette walking in, brand title + handle.
    P: lines (title lines), handle, sub"""
    if fx is not None: fx.append(('rise', 0.2, 0.3)); fx.append(('boom', 0.9, 0.4)); return
    push(c, t, d, 540, 960, 1.04, 1.0)
    ground(c)
    dl, dr, dt, db = 430, 650, 800, GROUND
    ko = eout(ramp(t, 0.3, 1.4))
    sp = skia.Path(); sp.moveTo(dl, db); sp.lineTo(dr, db); sp.lineTo(dr + 260, db + 170); sp.lineTo(dl - 260, db + 170); sp.close()
    sh = skia.GradientShader.MakeLinear([(0, db), (0, db + 170)], [skia.Color4f(1, 1, 1, 0.28 * ko).toColor(), skia.Color4f(1, 1, 1, 0).toColor()])
    c.drawPath(sp, skia.Paint(AntiAlias=True, Shader=sh))
    c.drawRect(skia.Rect(dl - 40, dt - 40, dr + 40, db), paint(WHITE, 0.45 * ko, fill=True, blur=60))
    c.drawRect(skia.Rect(dl, dt, dr, db), paint(WHITE, 0.97 * ko, fill=True))
    pw = (dr - dl) * (1 - ko)
    if pw > 1:
        c.drawRect(skia.Rect(dl, dt, dl + pw, db), paint(INK, 1, fill=True))
        stroke(c, rect(dl, dt, dl + pw, db), WHITE, 0.9, 3, glow=False)
    stroke(c, rect(dl - 14, dt - 14, dr + 14, db), WHITE, 0.95, 4, trim=eout(ramp(t, 0, 0.6)))
    w = eout(ramp(t, 0.8, d * 0.8))
    u = 260 - 70 * w; fy = 1330 - 92 * w
    person(c, 540, fy, u, INK, ramp(t, 0.6, 0.9))
    ls = P.get('lines', ['REALITY IS', 'YOUR CHOICE.'])
    for i, ln in enumerate(ls):
        text(c, ln, 540, 430 + i * 96, 84, (0.86, 0.87, 0.88), ramp(t, 0.5 + i * 0.25, 0.9 + i * 0.25), 'Black', 'center', track=3)
    yh = 430 + 96 * (len(ls) - 1) + 90
    if P.get('handle'): pill(c, P['handle'], 540, yh, ramp(t, 1.1, 1.4), 24)
    if P.get('sub'): text(c, P['sub'], 540, yh + 62, 22, GREY, ramp(t, 1.3, 1.6), 'SemiBold', 'center', track=3)

for _k, _v in list(globals().items()):
    if _k.startswith('sc_'): bp.SCENE_FN[_k[3:]] = _v

# ---------------------------------------------------------------- channels
import datetime as _dt
CHANNELS = {
    # The Infinite Domino Effect book account: countdown badge, book pedestal ending.
    'book': dict(badge='countdown', voice='am_michael', speed=1.0, launch=_dt.date(2026, 12, 15),
                 chords=[[220.0, 261.63, 329.63, 440.0], [174.61, 220.0, 261.63, 349.23], [261.63, 329.63, 392.0, 523.25], [196.0, 246.94, 293.66, 392.0]],
                 step=0.42),
    # reality.is.your.choice: handle badge, deeper voice, darker progression, doorway ending.
    'reality': dict(badge='handle', handle='reality.is.your.choice', voice='am_fenrir', speed=0.98,
                    chords=[[146.83, 174.61, 220.0, 293.66], [116.54, 146.83, 174.61, 233.08], [174.61, 220.0, 261.63, 349.23], [130.81, 164.81, 196.0, 261.63]],
                    step=0.46),
}
BP_TYPES = {'crowd', 'counter', 'bars', 'ledger', 'stamp', 'chain', 'break', 'icon', 'house', 'compare', 'chat', 'timeline', 'flow', 'book'}

# Instagram/TikTok safe zone: content is scaled into the band between the top UI and the caption/like-button UI.
SAFE_S, SAFE_Y = 0.9, 380
CAP_Y, BADGE_Y = 1450, 235

class NoirVideo(Video):
    def __init__(self, key, date, scenes, workdir, channel='book'):
        super().__init__(key, date, scenes, workdir)
        self.ch = CHANNELS[channel]; self.channel = channel
        self.VOICE, self.SPEED, self.CAP_Y = self.ch['voice'], self.ch.get('speed', 1.0), CAP_Y

    def voice(self, K):
        # House voices (Higgsfield RYC-London-DJ / RYC-Narrator): if voices/lines/<key>/vo<i>.wav exist,
        # use them instead of Kokoro. They are made by voices/make_lines.py (24 kHz mono, polished).
        ext = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'voices', 'lines', self.key)
        if all(os.path.exists(f'{ext}/vo{i}.wav') for i in range(len(self.scenes))):
            vname = getattr(self, 'VOICE', 'am_michael'); spd = getattr(self, 'SPEED', 1.0)
            for i, s in enumerate(self.scenes):
                shutil.copy(f'{ext}/vo{i}.wav', f'{self.wd}/vo{i}.wav')
                open(f'{self.wd}/vo{i}.wav.txt', 'w').write(f"{vname}|{spd}|{s['say']}")
        super().voice(K)
        for i, sc in enumerate(self.scenes):
            sc.setdefault('P', {})['_vo'] = self.vo[i]

    def render_scene(self, c, i, T, alpha=1., zoom=1.):
        s = self.scenes[i]
        c.save()
        if zoom != 1: c.translate(W / 2, H / 2); c.scale(zoom, zoom); c.translate(-W / 2, -H / 2)
        if alpha < 1: c.saveLayerAlpha(None, int(255 * alpha))
        c.translate(540, SAFE_Y); c.scale(SAFE_S, SAFE_S); c.translate(-540, -SAFE_Y)
        if s['type'] in BP_TYPES and s.get('P', {}).get('spot', True):
            spotlight(c, 540, 0.4 * ramp(T - self.starts[i], 0, 0.4), top=-120, ground=1320, wt=160, wb=980)
        bp.SCENE_FN[s['type']](c, T - self.starts[i], self.durs[i], s.get('P', {}))
        if alpha < 1: c.restore()
        c.restore()

    def frame(self, c, fi):
        T = fi / FPS
        c.clear(skia.Color(10, 10, 11)); c.drawImage(DOTS, 0, 0)
        n = len(self.scenes)
        i = max([k for k in range(n) if self.starts[k] <= T] or [0])
        end = self.starts[i] + self.durs[i]
        if T > end - self.TR and i + 1 < n:
            p = ease((T - (end - self.TR)) / self.TR); self.render_scene(c, i, T, 1 - p, 1 + 0.25 * p)
        elif i > 0 and T < self.starts[i] + self.TR:
            p = ease((T - self.starts[i]) / self.TR); self.render_scene(c, i, T, p, 0.94 + 0.06 * p)
        else:
            self.render_scene(c, i, T)
        y0 = CAP_Y - 140
        sc = skia.GradientShader.MakeLinear([(0, y0), (0, y0 + 100)], [skia.ColorSetARGB(0, 0, 0, 0), skia.ColorSetARGB(210, 8, 8, 9)])
        c.drawRect(skia.Rect(0, y0, W, y0 + 160), skia.Paint(Shader=sc))
        sc2 = skia.GradientShader.MakeLinear([(0, y0 + 160), (0, y0 + 260)], [skia.ColorSetARGB(210, 8, 8, 9), skia.ColorSetARGB(0, 0, 0, 0)])
        c.drawRect(skia.Rect(0, y0 + 160, W, y0 + 260), skia.Paint(Shader=sc2))
        self.draw_caption(c, T); self.draw_badge(c); grain(c, fi)

    def badge_text(self):
        if self.ch['badge'] == 'handle': return self.ch['handle']
        days = (self.ch['launch'] - self.date).days
        return f'OUT DEC 15  ·  {days} DAYS' if days > 1 else ('OUT TOMORROW  ·  DEC 15' if days == 1 else 'OUT NOW')

    def draw_badge(self, c):
        s = self.badge_text(); handle = self.ch['badge'] == 'handle'; size = 24
        w_ = tw(s, size, 'Bold', 2 if handle else 3)
        r = skia.Rect(540 - w_ / 2 - 26, BADGE_Y - 25, 540 + w_ / 2 + 26, BADGE_Y + 25)
        c.drawRRect(skia.RRect.MakeRectXY(r, 25, 25), paint(INK, 0.6, fill=True))
        c.drawRRect(skia.RRect.MakeRectXY(r, 25, 25), paint(WHITE, 0.7, 2))
        text(c, s, 540, BADGE_Y + 9, size, WHITE, 0.95, 'Bold', 'center', track=2 if handle else 3)

    def audio(self):
        super().audio()
        mix, sr = sf.read(f'{self.wd}/mix.wav'); n = len(mix); tt = np.arange(n) / sr
        chords, step = self.ch['chords'], self.ch['step']
        piano = np.zeros(n); m = int(1.6 * sr); x = np.arange(m) / sr
        k = 0; t = 0.4
        while t < n / sr - 1.0:
            ch = chords[(k // 8) % 4]; f = ch[[0, 1, 2, 3, 2, 1, 2, 3][k % 8]]
            note = (np.sin(2 * np.pi * f * x) + 0.35 * np.sin(4 * np.pi * f * x) + 0.12 * np.sin(6 * np.pi * f * x)) * np.exp(-x * 3.2) * (1 - np.exp(-x * 200))
            i = int(t * sr); j = min(n, i + m); piano[i:j] += note[:j - i] * (0.9 if k % 8 == 0 else 0.6)
            k += 1; t += step
        d = int(0.23 * sr); rev = piano.copy()
        for g in (0.45, 0.25, 0.12): rev[d:] += piano[:-d] * g; d += int(0.17 * sr)
        rev *= np.clip(tt / 1.0, 0, 1) * np.clip((n / sr - tt) / 2.0, 0, 1)
        mix = mix + rev * 0.035
        mix /= max(1e-6, np.abs(mix).max()) / 0.92
        sf.write(f'{self.wd}/mix.wav', mix, sr)

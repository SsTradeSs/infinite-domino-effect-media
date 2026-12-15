"""Kitchen Table + household mix (book account, Dec 2026).

Adds one scene to the Kitchen Table engine, registered like the others:
  k_house   flat 2D editorial couple (Marcus & Tia) sitting behind the table, their monthly money-left counter,
            five $100 bills that tear away as costs arrive, and thermal receipts dropped onto a pile.
            Chain several k_house scenes with tr='cut' so the table reads as one continuous shot.
P: start (money at scene start), events [(frac, LABEL, '+$100', delta)], pile [(LABEL, amount)] receipts already down,
   mood0/mood1 (0 happy -> 1 worried), short (frac for the "$N SHORT" stamp), intro (True on the first scene).
Everything else (voice, captions, whip pans, badge, end card, mix) comes from wow / wow2."""
import math, random
import skia
import bp
from bp import W, H, clamp, ease, eout, ramp
import wow, wow2
from wow import tx, tw, pt, rr, shadow, stamp, vt, mix, INK, INK2, RED, GREEN, AMBER, RECEIPT, SHADOW

TABLE_Y = 760
WALL = (0.80, 0.71, 0.62)
SKIN_M, SKIN_T = (0.55, 0.37, 0.27), (0.84, 0.66, 0.52)
HAIR_M, HAIR_T = (0.16, 0.12, 0.10), (0.36, 0.20, 0.13)
SHIRT_M, SHIRT_T = (0.28, 0.38, 0.47), (0.77, 0.38, 0.19)
SAGE, SAGE_D = (0.80, 0.85, 0.76), (0.33, 0.45, 0.34)


def _wall(c):
    g = skia.GradientShader.MakeLinear([(0, 0), (0, TABLE_Y)], [skia.Color4f(*mix(WALL, (1, 1, 1), 0.06), 1).toColor(),
                                                                skia.Color4f(*mix(WALL, SHADOW, 0.10), 1).toColor()])
    c.drawRect(skia.Rect(0, 0, W, TABLE_Y), skia.Paint(Shader=g))
    c.drawRect(skia.Rect(0, TABLE_Y - 16, W, TABLE_Y), pt(mix(WALL, SHADOW, 0.35)))
    g2 = skia.GradientShader.MakeLinear([(0, TABLE_Y), (0, TABLE_Y + 60)], [skia.Color4f(*SHADOW, 0.16).toColor(), skia.Color4f(*SHADOW, 0).toColor()])
    c.drawRect(skia.Rect(0, TABLE_Y, W, TABLE_Y + 60), skia.Paint(Shader=g2))


def _person(c, cx, base, skin, hair, shirt, mood, long_hair, rise=1.0, blink=0., flinch=0., look=0., hand=0., hand_side=-1):
    """Flat editorial figure, head and shoulders above the table edge; 2.5D via a soft cast shadow on the wall.
    blink 0..1 closes the eyes, flinch 0..1 a small recoil, look 0..1 glances down at the table, hand 0..1 raises a hand to the forehead."""
    c.save(); c.clipRect(skia.Rect(0, 0, W, TABLE_Y - 8)); c.translate(cx, base + 300 * (1 - rise) + 10 * flinch)
    hy = -300 + 6 * look
    body = skia.Path(); body.addRRect(rr(-170, -180, 170, 40, 110))
    head = skia.Path(); head.addOval(skia.Rect(-82, hy - 95, 82, hy + 95))
    for shp in (body, head):
        c.save(); c.translate(16, 10); c.drawPath(shp, pt(SHADOW, 0.16, blur=14)); c.restore()
    if long_hair: c.drawRRect(rr(-104, hy - 70, 104, hy + 150, 90), pt(hair))
    c.drawPath(body, pt(shirt))
    p = skia.Path(); p.moveTo(-38, -180); p.lineTo(38, -180); p.lineTo(0, -125); p.close(); c.drawPath(p, pt(mix(shirt, (0, 0, 0), 0.15)))
    c.drawRect(skia.Rect(-30, hy + 60, 30, -172), pt(mix(skin, (0, 0, 0), 0.1)))
    c.save(); c.translate(0, hy); c.scale(1 + 0.03 * flinch, 1 - 0.04 * flinch); c.translate(0, -hy)
    c.drawPath(head, pt(skin))
    if long_hair:
        c.drawArc(skia.Rect(-90, hy - 108, 90, hy + 60), 180, 180, False, pt(hair))
        c.drawArc(skia.Rect(-90, hy - 100, 20, hy + 20), 180, 90, True, pt(hair))
    else:
        c.drawArc(skia.Rect(-86, hy - 104, 86, hy + 20), 185, 170, False, pt(hair))
    ey, ex = hy + 5 + 7 * look, 34
    for sx in (-1, 1):
        if blink > 0.5: c.drawLine(sx * ex - 10, ey, sx * ex + 10, ey, pt(INK, 1, False, 5))
        else: c.drawOval(skia.Rect(sx * ex - 9, ey - 9 * (1 - blink), sx * ex + 9, ey + 9 * (1 - blink)), pt(INK))
        tilt = mood * 14 + 6 * flinch
        c.drawLine(sx * (ex + 22), hy - 27, sx * (ex - 20), hy - 27 - tilt, pt(mix(hair, INK, 0.3), 1, False, 7))
    my = hy + 50; k = (1 - mood) - mood * 0.6
    if flinch > 0.3: k = min(k, -0.2)
    m = skia.Path(); m.moveTo(-34, my); m.quadTo(0, my + 36 * k, 34, my)
    c.drawPath(m, pt((0.43, 0.20, 0.16), 1, False, 7))
    if mood < 0.5:
        for sx in (-1, 1): c.drawOval(skia.Rect(sx * 55 - 14, my - 24, sx * 55 + 14, my - 4), pt(mix(skin, (1, 0.6, 0.5), 0.2), 1 - 2 * mood))
    c.restore()
    for sx in (-1, 1):
        if sx == hand_side and hand > 0:
            e_ = ease(hand)
            hx, hy2 = sx * 118 + (sx * 34 - sx * 118) * e_, -2 + (hy - 60 + 2) * e_
            ex_, ey_ = sx * 150 + (sx * 125 - sx * 150) * e_, -30 + (hy + 70 + 30) * e_   # elbow rises beside the cheek
            q = pt(mix(shirt, (0, 0, 0), 0.08), 1, False, 58); c.drawLine(ex_, ey_, hx + sx * 10, hy2 + 18, q)
            c.drawLine(sx * 128, -175, ex_, ey_, q)
            c.drawOval(skia.Rect(hx - 38, hy2 - 28, hx + 38, hy2 + 28), pt(skin))
            continue
        c.drawRRect(rr(sx * 150 - 45, -70, sx * 150 + 45, 60, 40), pt(mix(shirt, (0, 0, 0), 0.08)))
        c.drawOval(skia.Rect(sx * 118 - 36, -30, sx * 118 + 36, 26), pt(skin))
    c.restore()


def _bill100(c, x, y, frac, rot, a=1., ghost=False):
    bw, bh = 176, 84
    c.save(); c.translate(x + bw / 2, y + bh / 2); c.rotate(rot)
    r = rr(-bw / 2, -bh / 2, bw / 2, bh / 2, 4)
    if ghost or frac <= 0.01:
        q = pt(INK2, 0.35 * a, False, 2.5); q.setPathEffect(skia.DashPathEffect.Make([10, 8], 0)); c.drawRRect(r, q); c.restore(); return
    cw = bw * frac
    clip = skia.Path(); clip.moveTo(-bw / 2, -bh / 2); clip.lineTo(-bw / 2 + cw, -bh / 2)
    if frac < 1:
        for j in range(1, 11): clip.lineTo(-bw / 2 + cw - (7 if j % 2 else 0), -bh / 2 + j * bh / 10)
    else: clip.lineTo(bw / 2, bh / 2)
    clip.lineTo(-bw / 2, bh / 2); clip.close()
    c.clipPath(clip, skia.ClipOp.kIntersect, True)
    shadow(c, r, 0.5, a)
    c.drawRRect(r, pt(SAGE, a))
    c.drawRRect(rr(-bw / 2 + 7, -bh / 2 + 7, bw / 2 - 7, bh / 2 - 7, 3), pt(SAGE_D, 0.7 * a, False, 2))
    c.drawOval(skia.Rect(-26, -30, 26, 30), pt(SAGE_D, 0.5 * a, False, 2))
    tx(c, '$', 0, 14, 38, SAGE_D, 0.85 * a, 'Black', 'center')
    tx(c, '100', -bw / 2 + 14, -bh / 2 + 26, 20, SAGE_D, 0.85 * a, 'Black')
    tx(c, '100', bw / 2 - 14, bh / 2 - 12, 20, SAGE_D, 0.85 * a, 'Black', 'right')
    c.restore()


def _receipt(c, cx, cy, rot, label, amt, a=1., lift=1.):
    """Compact thermal receipt lying under its domino."""
    if a <= 0: return
    rw, rh = 158, 96
    c.save(); c.translate(cx, cy); c.rotate(rot); s = 1 + 0.12 * (lift - 1); c.scale(s, s)
    p = skia.Path(); p.moveTo(-rw / 2, -rh / 2); p.lineTo(rw / 2, -rh / 2); p.lineTo(rw / 2, rh / 2)
    for i in range(10): p.lineTo(rw / 2 - (i + 0.5) * rw / 10, rh / 2 - 7); p.lineTo(rw / 2 - (i + 1) * rw / 10, rh / 2)
    p.close()
    if a < 1: c.saveLayerAlpha(None, int(255 * a))
    shadow(c, p, lift); c.drawPath(p, pt(RECEIPT))
    tx(c, label, 0, -rh / 2 + 26, 17 if len(label) < 11 else 15, INK, 1, 'MonoB', 'center')
    q = pt(INK2, 0.6, False, 1.5); q.setPathEffect(skia.DashPathEffect.Make([5, 5], 0))
    c.drawLine(-rw / 2 + 12, -rh / 2 + 38, rw / 2 - 12, -rh / 2 + 38, q)
    tx(c, amt, 0, rh / 2 - 18, 36, GREEN if label.startswith('RAISE') else RED, 1, 'MonoB', 'center')
    if a < 1: c.restore()
    c.restore()


SLOTS = 6
def _slot_x(k): return 115 + k * 170
DOM_Y, REC_Y, BILL_Y = 1150, 1262, 1000
_PIPS = [(3, 5), (2, 6), (4, 1), (5, 3), (6, 2), (1, 4)]
_BX0 = (W - 5 * 176 - 4 * 16) / 2


def sc_k_house(c, t, d, P, fx=None):
    ev = P.get('events', []); done = P.get('done', []); intro = P.get('intro', False)
    tsh = vt(P, P['short']) if P.get('short') is not None else None
    n0 = len(done); good = P.get('stamp_green', False)
    if fx is not None:
        if intro: fx.append(('paper', 0.35, 0.18))
        for (f, *_r) in ev:
            te = vt(P, f); fx.append(('clack', te, 0.3)); fx.append(('paper', te + 0.15, 0.2)); fx.append(('thud', te + 0.22, 0.22))
        if tsh is not None: fx.append(('stamp', tsh, 0.3))
        return
    _wall(c)
    T0 = P.get('_t0', 0.)
    mood = P.get('mood0', 0) + (P.get('mood1', 0) - P.get('mood0', 0)) * ease(ramp(t, 0.0, max(0.5, d * 0.9)))
    fl = 0.; lk = 0.
    for (f, *_r) in ev:
        te = vt(P, f) + 0.22
        if t >= te: fl = max(fl, math.exp(-(t - te) * 7) * math.sin(min(1, (t - te) / 0.08) * math.pi / 2)); lk = max(lk, ramp(t, te, te + 0.15) * (1 - ramp(t, te + 0.9, te + 1.2)))
    if tsh is not None and t >= tsh and not good: fl = max(fl, math.exp(-(t - tsh) * 6)); lk = max(lk, ramp(t, tsh, tsh + 0.2))
    def blink(ph):
        u = (t + T0 + ph) % 3.3; return 1. if u < 0.11 else 0.
    hand = ramp(t, tsh + 0.15, tsh + 0.6) if (tsh is not None and not good) else 0.
    bob = math.sin((t + T0) * 1.6) * 3
    am = P.get('couple') == 'am'   # Ashley and Mike instead of Marcus and Tia
    sm, hm, shm = ((0.70, 0.50, 0.36), (0.30, 0.20, 0.12), (0.30, 0.48, 0.40)) if am else (SKIN_M, HAIR_M, SHIRT_M)
    st, ht, sht = ((0.92, 0.75, 0.62), (0.80, 0.62, 0.32), (0.50, 0.36, 0.55)) if am else (SKIN_T, HAIR_T, SHIRT_T)
    _person(c, 280, TABLE_Y + 40 + bob, sm, hm, shm, mood, False, eout(ramp(t, 0.05, 0.6)) if intro else 1.0,
            blink(0.0), fl, lk)
    _person(c, 800, TABLE_Y + 40 - bob, st, ht, sht, mood, True, eout(ramp(t, 0.15, 0.7)) if intro else 1.0,
            blink(1.4), fl * 0.8, lk, hand, -1)
    # money: the counter rolls, the bills step down when the piece flies off
    card = P.get('mode') == 'card'
    v0 = P.get('start', 500.); v = v0; vs = v0
    U = P.get('unit', 100.)   # dollars per paper bill (5 bills on the table)
    for (f, lab, amt, dl) in ev:
        te = vt(P, f) + 0.22
        v += (dl if card else -dl) * eout(ramp(t, te, te + 0.6))
        if t >= te: vs -= dl
    if P.get('roll'):
        f0, f1, to = P['roll']; rr_ = (to - v0) * ease(ramp(t, vt(P, f0), vt(P, f1))); v += rr_; vs += rr_
    ca = ramp(t, 0.3, 0.6) if intro else 1.0
    tx(c, P.get('label', 'OWED ON THE CARD' if card else 'MONEY LEFT THIS MONTH'), 540, 812, 26, INK2, ca, 'Bold', 'center', track=4)
    pulse = 0.
    for (f, *_r) in ev:
        te = vt(P, f) + 0.22
        if te <= t < te + 0.7: pulse = max(pulse, math.sin((t - te) / 0.7 * math.pi))
    s = ('−' if v < -0.5 else '') + P.get('pre', '$') + (f'{abs(v):,.1f}' if P.get('dec') else f'{abs(round(v)):,}') + P.get('suf', '')
    col = (RED if v > 0.5 else GREEN) if card else (RED if v < U else INK)
    if P.get('vcol'): col = {'R': RED, 'G': GREEN, 'I': INK}[P['vcol']]
    tx(c, s, 540, 955 - 4 * pulse, 150 * (1 + 0.06 * pulse), col, ca, 'Black', 'center')
    if card:
        sw = 0.
        for (f, *_r) in ev:
            te = vt(P, f)
            if te <= t < te + 0.5: sw = max(sw, math.sin((t - te) / 0.5 * math.pi))
        ba = eout(ramp(t, 0.45, 0.85)) if intro else 1.0
        ka = min(1, ba * 2) * (1 - ramp(t, tsh, tsh + 0.3) if tsh is not None else 1)
        if ba > 0 and ka > 0: _card(c, 540 + 30 * sw, BILL_Y + 30 - 40 * (1 - ba), -4 + 6 * sw, ka)
    else:
      for k in range(5):
        ba = eout(ramp(t, 0.45 + 0.08 * k, 0.8 + 0.08 * k)) if intro else 1.0
        if ba <= 0: continue
        _bill100(c, _BX0 + k * 192, BILL_Y - 40 * (1 - ba), clamp((vs - U * k) / U), [-2, 1.5, -1, 2, -1.5][k], min(1, ba * 2))
    # domino row: one domino per cost, each with its receipt underneath
    for k in range(SLOTS):
        x = _slot_x(k); ang = 0.; lab = amt = None; ra = 0.; lift = 1.; dy = 0.
        if k < n0: ang = 90.; lab, amt = done[k]; ra = 1.
        elif k - n0 < len(ev):
            f, lab, amt, dl = ev[k - n0]; te = vt(P, f)
            ang = 90 * ease(ramp(t, te, te + 0.22)) ** 1.6
            ra, lift, dy = wow.drop(t, te + 0.1, 0.3)
            if t < te + 0.1: ra = 0.
        pa = ramp(t, 0.6 + 0.05 * k, 0.9 + 0.05 * k) if intro else 1.0
        if pa <= 0: continue
        c.save()
        if pa < 1: c.saveLayerAlpha(None, int(255 * pa))
        last = (k == SLOTS - 1)
        dom_top(c, x, DOM_Y, -90, 54, 20, 104, ang, _PIPS[k], RED if (last and ang > 30) else INK)
        if pa < 1: c.restore()
        c.restore()
        if lab: _receipt(c, x, REC_Y + dy, [-3, 2, -2, 3, -2, 2][k], lab, amt, ra, lift)
        elif pa >= 1:
            q = pt(INK2, 0.25, False, 2); q.setPathEffect(skia.DashPathEffect.Make([8, 7], 0))
            c.drawRRect(rr(x - 72, REC_Y - 42, x + 72, REC_Y + 42, 4), q)
    # the money that leaves: pieces of the bills fly from the bills into that cost's receipt
    vb = v0
    for j, (f, lab, amt, dl) in enumerate([] if card else ev):
        te = vt(P, f) + 0.22; va = vb - dl
        u = ramp(t, te, te + 0.55)
        if 0 < u < 1:
            tgx, tgy = _slot_x(n0 + j), REC_Y
            for k in range(5):
                lo, hi = max(va, U * k), min(vb, U * k + U)
                if hi <= lo: continue
                fr = (hi - lo) / U; sx0 = _BX0 + k * 192 + 176 * ((lo - U * k) / U) + 88 * fr
                e = ease(u); px = sx0 + (tgx - sx0) * e; py = BILL_Y + 42 + (tgy - BILL_Y - 42) * e - 140 * math.sin(math.pi * e)
                c.save(); c.translate(px, py); c.rotate(-25 * e + 8 * k); sc = 1 - 0.55 * e; c.scale(sc, sc)
                _bill100(c, -88 * fr, -42, 1, 0, 1 - ramp(u, 0.75, 1.0), False) if fr >= 0.99 else _piece(c, fr, 1 - ramp(u, 0.75, 1.0))
                c.restore()
        vb = va
    if tsh is not None:
        stamp(c, P.get('stamp_text') or f'${abs(round(v0 - sum(e[3] for e in ev)))} SHORT', 540, 1050, t, tsh,
              GREEN if P.get('stamp_green') else RED, 50, rot=-6)


def _card(c, cx, cy, rot, a):
    """a plain credit card on the table (no brand)"""
    c.save(); c.translate(cx, cy); c.rotate(rot); c.scale(0.68, 0.68)
    r = rr(-170, -66, 170, 66, 14); shadow(c, r, 1.6, a)
    c.drawRRect(r, pt((0.17, 0.22, 0.30), a))
    c.drawRect(skia.Rect(-170, -40, 170, -14), pt((0.06, 0.07, 0.09), a))
    c.drawRRect(rr(-140, 2, -92, 38, 5), pt(AMBER, a))
    tx(c, '2% A MONTH', 40, 32, 24, (0.85, 0.87, 0.9), a, 'Bold', 'center', track=1)
    tx(c, 'CARD', 130, 58, 18, (0.7, 0.74, 0.8), a, 'ExtraBold', 'center', track=3)
    c.restore()


def _piece(c, fr, a):
    bw, bh = 176 * fr, 84
    r = rr(-bw / 2, -bh / 2, bw / 2, bh / 2, 4); shadow(c, r, 1.6, a)
    c.drawRRect(r, pt(SAGE, a)); c.drawRRect(rr(-bw / 2 + 6, -bh / 2 + 7, bw / 2 - 6, bh / 2 - 7, 3), pt(SAGE_D, 0.6 * a, False, 2))
    if bw > 60: tx(c, '$', 0, 14, 38, SAGE_D, 0.85 * a, 'Black', 'center')


def sc_k_end3(c, t, d, P, fx=None):
    """k_end2 plus a small domino chain that keeps toppling along the bottom while the closing line plays."""
    if fx is not None:
        wow2.sc_k_end2(c, t, d, P, fx)
        for i in range(9): fx.append(('clack', 0.9 + i * (d - 1.6) / 9 + 0.2, 0.12 if i < 8 else 0.22))
        return
    wow2.sc_k_end2(c, t, d, P, fx)
    n = 9; base = 1290; sp = 96
    for i in range(n):
        ti = 0.9 + i * (d - 1.6) / n
        ang = (72 if i < n - 1 else 90) * ease(ramp(t, ti, ti + (0.25 if i < n - 1 else 0.35)))
        dom_side(c, 110 + i * sp, base, 24, 70, ang, _PIPS[i % 6], 1, RED if i == n - 1 else INK)


for _k, _v in [('k_house', sc_k_house), ('k_end3', sc_k_end3)]: bp.SCENE_FN[_k] = _v
from wow import dom_top, dom_side


class MixVideo(wow2.W2Video):
    """W2Video with the household scene available. The V4 intro is joined in front by make_mix.sh."""
    pass

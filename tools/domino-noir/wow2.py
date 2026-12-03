"""Kitchen Table, wave 2 additions (book account, Dec 11-17, 2026).

New scenes (registered like the wow.py ones, `k_` prefix):
  k_gift    hook: wrapped gift boxes are set down under a big number; some get a stamp (holiday debt)
  k_env     step: cash slides into a labelled envelope; sticky note (set the number first)
  k_text    step: phone group chat, bubbles arrive in turn (say it to the family)
  k_tear    hook: tear-off desk calendar, a day page tears away to the next (launch countdown)
  k_launch  hook: the book cover set down at frame 0 with a date stamp and a sticky stat (launch day)
  k_end2    end card with date-aware stamp and footer (OUT DEC 15 / OUT TOMORROW / OUT TODAY / OUT NOW)

W2Video: TableVideo at 1.12x (copy trimmed instead of sped up), the 'Illustrative example household'
footnote (P['_illus']), and a badge that reads OUT TODAY on Dec 15 and OUT NOW after.
Nothing in wow.py changed except one optional k_cal flag (book=False hides the blue BOOK label on the 15th)."""
import math, random
import skia
import bp
from bp import W, H, clamp, ease, eout, ramp, COVER
import wow
from wow import (TableVideo, tx, tw, wrap, pt, rr, shadow, marker, sticky, tag, stamp, source, title, drop, zoom,
                 dom_top, dom_side, mix, vt, CL, INK, INK2, RED, GREEN, AMBER, BLUE, IVORY, RECEIPT, STICKY, PAPER, F)

GI = 'General info, not financial advice'


# --------------------------------------------------- k_gift: wrapped gifts set down under a big number
_WRAP = [((0.72, 0.17, 0.14), (0.96, 0.90, 0.78)), ((0.15, 0.40, 0.27), (0.93, 0.80, 0.45)), ((0.94, 0.91, 0.84), (0.72, 0.17, 0.14)),
         ((0.66, 0.52, 0.36), (0.94, 0.92, 0.86)), ((0.15, 0.30, 0.52), (0.95, 0.88, 0.62)), ((0.94, 0.91, 0.84), (0.15, 0.40, 0.27))]

def _gift(c, cx, cy, w, h, rot, col, rib, lift=1., a=1., seed=0):
    if a <= 0: return
    c.save(); c.translate(cx, cy); c.rotate(rot); s = 1 + 0.08 * (lift - 1); c.scale(s, s)
    if a < 1: c.saveLayerAlpha(None, int(255 * a))
    r = rr(-w / 2, -h / 2, w / 2, h / 2, 6); shadow(c, r, lift)
    g = skia.GradientShader.MakeLinear([(-w / 2, -h / 2), (w / 2, h / 2)], [skia.Color4f(*mix(col, (1, 1, 1), 0.10), 1).toColor(), skia.Color4f(*mix(col, (0, 0, 0), 0.10), 1).toColor()])
    c.drawRRect(r, skia.Paint(AntiAlias=True, Shader=g))
    rng = random.Random(seed)   # faint paper pattern: small dots
    for _ in range(int(w * h / 1400)):
        c.drawCircle(rng.uniform(-w / 2 + 6, w / 2 - 6), rng.uniform(-h / 2 + 6, h / 2 - 6), 2.2, pt(mix(col, (1, 1, 1), 0.35), 0.5))
    rw = max(16, w * 0.11)
    c.drawRect(skia.Rect(-rw / 2, -h / 2, rw / 2, h / 2), pt(rib)); c.drawRect(skia.Rect(-w / 2, -rw / 2, w / 2, rw / 2), pt(rib))
    c.drawLine(-rw / 2, -h / 2, -rw / 2, h / 2, pt((0, 0, 0), 0.12, False, 1.5)); c.drawLine(-w / 2, rw / 2, w / 2, rw / 2, pt((0, 0, 0), 0.12, False, 1.5))
    # bow: two loops and a knot
    for sg in (-1, 1):
        c.save(); c.rotate(sg * 32)
        lp = skia.Rect(0 if sg > 0 else -rw * 2.6, -rw * 0.75, rw * 2.6 if sg > 0 else 0, rw * 0.75)
        c.drawOval(lp.makeOffset(2, 3), pt((0, 0, 0), 0.18, blur=3)); c.drawOval(lp, pt(rib))
        c.drawOval(lp.makeInset(rw * 0.45, rw * 0.35), pt(mix(rib, (0, 0, 0), 0.25), 0.55))
        c.restore()
    c.drawCircle(0, 0, rw * 0.62, pt(mix(rib, (0, 0, 0), 0.08)))
    if a < 1: c.restore()
    c.restore()

def sc_k_gift(c, t, d, P, fx=None):
    lit = P.get('lit', []); n = 6
    tsn = [0.03 + i * 0.08 for i in range(n)]
    tst = [vt(P, P.get('stamp0', 0.4)) + j * 0.22 for j in range(len(lit))]
    if fx is not None:
        for x in tsn: fx.append(('paper', x + 0.2, 0.1))
        fx.append(('thud', tsn[-1] + 0.25, 0.12))
        for x in tst: fx.append(('stamp', x, 0.3))
        return
    c.save(); zoom(c, 540, 960, 1.0 + 0.045 * ease(t / d))
    rng = random.Random(P.get('seed', 4))
    spots = [(300, 820, 300, 220), (700, 790, 330, 250), (230, 1080, 250, 250), (530, 1060, 290, 210), (830, 1090, 250, 280), (560, 1250, 0, 0)]
    for i in range(5):
        cx, cy, w, h = spots[i]
        col, rib = _WRAP[(i + P.get('seed', 4)) % len(_WRAP)]
        a, lift, dy = drop(t, tsn[i], 0.32)
        _gift(c, cx, cy + dy, w, h, rng.uniform(-8, 8) + 8 * (1 - a), col, rib, lift, a, seed=i)
        if i in lit:
            stamp(c, P.get('stamp', 'ON THE CARD'), cx, cy + 10, t, tst[lit.index(i)], RED, P.get('stamp_size', 30), rot=-12 + rng.uniform(-4, 4))
    c.restore()
    # number is on screen from frame 0, on a paper fade
    g = skia.GradientShader.MakeLinear([(0, 250), (0, 690)], [skia.Color4f(*PAPER, 0.95).toColor(), skia.Color4f(*PAPER, 0.95).toColor(), skia.Color4f(*PAPER, 0).toColor()], [0, 0.8, 1])
    c.drawRect(skia.Rect(0, 0, W, 690), skia.Paint(Shader=g))
    tx(c, P.get('big', ''), 540, 490, P.get('big_size', 200), CL.get(P.get('big_col', 'R'), RED), 1, 'Black', 'center')
    for i, ln in enumerate(P.get('sub', [])):
        tx(c, ln, 540, 560 + i * 48, 38, INK, 1, 'ExtraBold', 'center')
    a = ramp(t, 0.9, 1.3)
    if P.get('foot'): tx(c, P['foot'], 540, 1300, 26, INK, a, 'ExtraBold', 'center', track=3)
    source(c, P.get('source', ''), 1342, a)


# --------------------------------------------------- k_env: cash goes into a labelled envelope (step)
def _bill(c, cx, cy, rot, a=1.):
    if a <= 0: return
    w, h = 330, 140
    c.save(); c.translate(cx, cy); c.rotate(rot)
    r = rr(-w / 2, -h / 2, w / 2, h / 2, 4); shadow(c, r, 0.5, a)
    c.drawRRect(r, pt((0.80, 0.85, 0.76), a))
    c.drawRRect(rr(-w / 2 + 10, -h / 2 + 10, w / 2 - 10, h / 2 - 10, 3), pt((0.33, 0.45, 0.34), 0.7 * a, False, 2.5))
    c.drawOval(skia.Rect(-42, -48, 42, 48), pt((0.33, 0.45, 0.34), 0.5 * a, False, 2.5))
    tx(c, '$', 0, 22, 60, (0.30, 0.42, 0.31), 0.8 * a, 'Black', 'center')
    for sx in (-1, 1): tx(c, '$', sx * (w / 2 - 34), -h / 2 + 42, 26, (0.30, 0.42, 0.31), 0.8 * a, 'Black', 'center')
    c.restore()

def sc_k_env(c, t, d, P, fx=None):
    tb = [vt(P, f_) for f_ in P.get('bills', [0.25, 0.35, 0.45])]; tn = vt(P, P.get('note_f', 0.7)); tw_ = vt(P, P.get('write', 0.1))
    if fx is not None:
        fx.append(('paper', 0.05, 0.16)); fx.append(('marker', tw_, 0.14))
        for x in tb: fx.append(('paper', x + 0.25, 0.12))
        fx.append(('paper', tn, 0.14)); fx.append(('tap', tn + 0.6, 0.14)); return
    c.save(); zoom(c, 540, 900, 1.0 + 0.05 * ease(t / d))
    title(c, P.get('title', []), 405, 78, ramp(t, 0, 0.2), P.get('title_col', INK))
    others = P.get('others', [])
    for j, lab in enumerate(others[:1]):   # one side envelope, already on the table (bottom left)
        ox, oy, rot = 250, 1180, -8
        c.save(); c.translate(ox, oy); c.rotate(rot)
        e = rr(-160, -95, 160, 95, 4); shadow(c, e, 0.8); c.drawRRect(e, pt((0.93, 0.90, 0.83)))
        p = skia.Path(); p.moveTo(-160, -95); p.lineTo(0, 10); p.lineTo(160, -95); c.drawPath(p, pt((0.6, 0.55, 0.48), 0.5, False, 2))
        tx(c, lab, 0, 62, 34, INK, 1, 'SerifBI', 'center')
        c.restore()
    cx, cy, w, h = 540, 860, 600, 340
    a, lift, dy = drop(t, 0.0, 0.35)
    c.save(); c.translate(0, dy); c.rotate(-2, cx, cy)
    back = rr(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 6); shadow(c, back, lift * 1.2)
    c.drawRRect(back, pt((0.86, 0.82, 0.74)))
    # open flap above the envelope
    fp = skia.Path(); fp.moveTo(cx - w / 2, cy - h / 2); fp.lineTo(cx, cy - h / 2 - 150); fp.lineTo(cx + w / 2, cy - h / 2); fp.close()
    c.drawPath(fp, pt((0.90, 0.86, 0.78))); c.drawPath(fp, pt((0.6, 0.55, 0.48), 0.4, False, 2))
    for i, x in enumerate(tb):
        k = eout(ramp(t, x, x + 0.45))
        if k <= 0: continue
        _bill(c, cx + 20 - i * 14 + 260 * (1 - k), cy - h / 2 + 10 - i * 12 - 160 * (1 - k) + 70 * k, -6 + i * 5 + 20 * (1 - k), min(1, k * 4))
    # front pocket
    fr = skia.Path(); fr.moveTo(cx - w / 2, cy - h / 2 + 60); fr.lineTo(cx, cy + 30); fr.lineTo(cx + w / 2, cy - h / 2 + 60)
    fr.lineTo(cx + w / 2, cy + h / 2); fr.lineTo(cx - w / 2, cy + h / 2); fr.close()
    c.drawPath(fr, pt((0.95, 0.92, 0.86))); c.drawPath(fr, pt((0.6, 0.55, 0.48), 0.45, False, 2))
    lab = P.get('label', 'GIFTS'); kw = ramp(t, tw_, tw_ + 0.5)
    if kw > 0:
        lw = tw(lab, 64, 'SerifBI')
        c.save(); c.clipRect(skia.Rect(cx - lw / 2 - 10, cy + 40, cx - lw / 2 + (lw + 20) * kw, cy + 160)); tx(c, lab, cx, cy + 120, 64, INK, 1, 'SerifBI', 'center'); c.restore()
        marker(c, [(cx - lw / 2 - 10, cy + 140), (cx + lw / 2 + 10, cy + 136)], CL.get(P.get('label_col', 'G'), GREEN), eout(ramp(t, tw_ + 0.4, tw_ + 0.8)), 8, 0.85)
    c.restore()
    sa, sl, sdy = drop(t, tn, 0.35)
    nl = P.get('note', [])
    sticky(c, P.get('note_x', 790), P.get('note_y', 1185) + sdy, 400, 110 + 44 * len(nl), 4, nl, sa, 38, 'SerifBI', head=P.get('note_head'), lift=sl)
    c.restore()
    source(c, P.get('source', GI), 1342, ramp(t, 0.5, 0.9))


# --------------------------------------------------- k_text: group chat on a phone (step)
def sc_k_text(c, t, d, P, fx=None):
    msgs = P['msgs']   # [(side 'me'|'them', text, fraction, name)]
    if fx is not None:
        fx.append(('paper', 0.2, 0.15))
        for m in msgs: fx.append(('pop', vt(P, m[2]), 0.14 if m[0] == 'me' else 0.1))
        if P.get('note'): fx.append(('paper', vt(P, P.get('note_f', 0.8)), 0.14))
        return
    c.save(); zoom(c, 540, 860, 1.0 + 0.04 * ease(t / d))
    title(c, P.get('title', []), 395, 70, ramp(t, 0, 0.2))
    a, lift, dy = drop(t, 0.0, 0.4)
    c.save(); c.translate(560, 860 + dy); c.rotate(3)
    pw, ph = 500, 760
    body = rr(-pw / 2, -ph / 2, pw / 2, ph / 2, 60); shadow(c, body, lift * 1.4)
    c.drawRRect(body, pt((0.09, 0.09, 0.10))); c.drawRRect(body, pt((0.35, 0.35, 0.36), 1, False, 3))
    sc = skia.Rect(-pw / 2 + 16, -ph / 2 + 16, pw / 2 - 16, ph / 2 - 16)
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(sc, 46, 46), True)
    c.drawRect(sc, pt((0.975, 0.972, 0.965)))
    c.drawRect(skia.Rect(sc.left(), sc.top(), sc.right(), sc.top() + 120), pt((0.93, 0.92, 0.90)))
    c.drawRoundRect(skia.Rect(-60, sc.top() + 14, 60, sc.top() + 40), 13, 13, pt((0.09, 0.09, 0.10)))
    tx(c, P.get('header', 'Family'), 0, sc.top() + 96, 30, INK, 1, 'Bold', 'center')
    tx(c, '<', sc.left() + 30, sc.top() + 96, 34, BLUE, 1, 'Bold')
    y = sc.top() + 150; L, R_ = sc.left() + 22, sc.right() - 22
    for (side, text, f_, *rest) in msgs:
        ta = vt(P, f_); k = eout(ramp(t, ta, ta + 0.25))
        lines = wrap(text, 32, 330, 'SemiBold')
        bh = 30 + 40 * len(lines); bw = max(tw(l, 32, 'SemiBold') for l in lines) + 44
        if side == 'me' and t < ta and t > ta - 0.9:     # typing dots
            dx = R_ - 100
            c.drawRoundRect(skia.Rect(dx, y, R_, y + 56), 28, 28, pt((0.86, 0.86, 0.85)))
            for q in range(3): c.drawCircle(dx + 28 + q * 22, y + 28, 6, pt(INK2, 0.4 + 0.6 * (int(t * 6) % 3 == q)))
        if k <= 0: break
        name = rest[0] if rest else None
        if name and side != 'me': tx(c, name, L + 14, y + 4, 20, INK2, k, 'Bold'); y += 26
        x0 = R_ - bw if side == 'me' else L
        c.save(); c.translate(0, 18 * (1 - k))
        c.drawRoundRect(skia.Rect(x0, y, x0 + bw, y + bh), 24, 24, pt(BLUE if side == 'me' else (0.88, 0.88, 0.87), k))
        for j, ln in enumerate(lines): tx(c, ln, x0 + 22, y + 48 + j * 40, 32, (1, 1, 1) if side == 'me' else INK, k, 'SemiBold')
        c.restore()
        y += bh + 18
    c.restore(); c.restore()
    if P.get('note'):
        sa, sl, sdy = drop(t, vt(P, P.get('note_f', 0.8)), 0.35)
        sticky(c, 250, 1150 + sdy, 360, 110 + 44 * len(P['note']), -5, P['note'], sa, 36, 'SerifBI', head=P.get('note_head'), lift=sl)
    c.restore()
    source(c, P.get('source', GI), 1342, ramp(t, 0.5, 0.9))


# --------------------------------------------------- k_tear: tear-off desk calendar (launch countdown)
_DOW = {11: 'FRIDAY', 12: 'SATURDAY', 13: 'SUNDAY', 14: 'MONDAY', 15: 'TUESDAY', 16: 'WEDNESDAY', 17: 'THURSDAY'}

def _page(c, l, tp, r, b, day, extra=None, ex_col=RED):
    c.drawRect(skia.Rect(l, tp, r, b), pt(RECEIPT))
    c.drawRect(skia.Rect(l, tp, r, tp + 86), pt(RED, 0.92))
    tx(c, 'DECEMBER', (l + r) / 2, tp + 60, 40, (1, 1, 1), 1, 'Black', 'center', track=8)
    tx(c, str(day), (l + r) / 2, tp + 380, 300, INK, 1, 'Black', 'center')
    tx(c, _DOW.get(day, ''), (l + r) / 2, tp + 450, 34, INK2, 1, 'Bold', 'center', track=6)
    if extra: tx(c, extra, (l + r) / 2, tp + 520, 34, ex_col, 1, 'Black', 'center', track=3)

def sc_k_tear(c, t, d, P, fx=None):
    frm, to = P.get('frm', 13), P.get('to', 14); tt = vt(P, P.get('tear', 0.35)); ts = vt(P, P.get('stamp_f', 0.7))
    if fx is not None:
        fx.append(('paper', 0.05, 0.12)); fx.append(('paper', tt, 0.28));
        if P.get('stamp'): fx.append(('stamp', ts, 0.3))
        if P.get('note'): fx.append(('paper', vt(P, P.get('note_f', 0.8)), 0.14))
        return
    c.save(); zoom(c, 540, 880, 1.0 + 0.05 * ease(t / d))
    title(c, P.get('title', []), 400, 76, 1.0, P.get('title_col', INK))
    l, tp, r, b = 250, 565, 830, 1155
    # stand + page block
    base = rr(l - 40, b - 10, r + 40, b + 70, 14); shadow(c, base, 1.2)
    c.drawRRect(base, pt((0.30, 0.22, 0.16)))
    for k in range(6): c.drawLine(l + 4, b - 4 - k * 4, r - 4, b - 4 - k * 4, pt((0.78, 0.75, 0.70), 0.9, False, 2))
    shadow(c, rr(l, tp, r, b - 20, 2), 1.0)
    _page(c, l, tp, r, b - 20, to, P.get('extra'), CL.get(P.get('extra_col', 'R'), RED))
    if P.get('stamp'): stamp(c, P['stamp'], 540, b - 120, t, ts, CL.get(P.get('stamp_col', 'R'), RED), 44, rot=-6)
    # binding rings
    for i in range(5):
        x = l + 60 + i * (r - l - 120) / 4
        c.drawRoundRect(skia.Rect(x - 7, tp - 26, x + 7, tp + 18), 6, 6, pt((0.55, 0.55, 0.55)))
    # the old page, torn away
    k = ramp(t, tt, tt + 0.55)
    if k < 1:
        e = ease(k)
        c.save(); c.translate(-260 * e, -420 * e); c.rotate(-38 * e, l, tp)
        if k > 0: c.saveLayerAlpha(None, int(255 * (1 - k)))
        pg = rr(l, tp, r, b - 20, 2); shadow(c, pg, 1 + 3 * e)
        _page(c, l, tp, r, b - 20, frm, P.get('extra0'))
        if k > 0: c.restore()
        c.restore()
    if P.get('note'):
        sa, sl, sdy = drop(t, vt(P, P.get('note_f', 0.8)), 0.35)
        sticky(c, P.get('note_x', 800), P.get('note_y', 1170) + sdy, 380, 110 + 44 * len(P['note']), 5, P['note'], sa, 38, 'SerifBI',
               head=P.get('note_head'), lift=sl)
    c.restore()
    source(c, P.get('source', ''), 1342, ramp(t, 0.6, 1.0))


# --------------------------------------------------- k_launch: the cover on the table at frame 0 (launch day)
def sc_k_launch(c, t, d, P, fx=None):
    ts = vt(P, P.get('stamp_f', 0.1)); tn = vt(P, P.get('note_f', 0.55))
    if fx is not None:
        fx.append(('thud', 0.05, 0.2)); fx.append(('stamp', ts, 0.35)); fx.append(('paper', tn, 0.15)); return
    c.save(); zoom(c, 540, 860, 1.0 + 0.05 * ease(t / d))
    tx(c, P.get('head', "IT'S OUT."), 540, 395, 88, RED, 1, 'Black', 'center')
    dom_top(c, 905, 520, -20, 60, 22, 124, 90, (6, 2))
    if COVER is not None:
        cw = 470; chh = cw * COVER.height() / COVER.width()
        c.save(); c.translate(530, 455 + chh / 2); c.rotate(-2)
        r = rr(-cw / 2, -chh / 2, cw / 2, chh / 2, 3); shadow(c, r, 1.4)
        c.drawImageRect(COVER, skia.Rect(-cw / 2, -chh / 2, cw / 2, chh / 2), skia.SamplingOptions(skia.FilterMode.kLinear))
        g = skia.GradientShader.MakeLinear([(-cw / 2, 0), (-cw / 2 + 22, 0)], [skia.Color4f(0, 0, 0, 0.18).toColor(), skia.Color4f(0, 0, 0, 0).toColor()])
        c.drawRect(skia.Rect(-cw / 2, -chh / 2, -cw / 2 + 22, chh / 2), skia.Paint(Shader=g))
        c.restore()
    stamp(c, P.get('stamp', 'OUT TODAY'), 330, 1150, t, ts, CL.get(P.get('stamp_col', 'G'), GREEN), 52, rot=-8)
    tx(c, 'SAMUEL SPERA', 330, 1222, 24, INK2, ramp(t, ts + 0.15, ts + 0.45), 'Bold', 'center', track=5)
    nl = P.get('note', [])
    if nl:
        sa, sl, sdy = drop(t, tn, 0.35)
        sticky(c, 790, 1120 + sdy, 380, 110 + 44 * len(nl), 4, nl, sa, 38, 'SerifBI', head=P.get('note_head'), lift=sl)
    c.restore()
    if P.get('source'): source(c, P['source'], 1342, ramp(t, tn, tn + 0.4))


# --------------------------------------------------- k_end2: end card, wording follows the post date
def sc_k_end2(c, t, d, P, fx=None):
    tst_, tnt_ = P.get('stamp_t', 1.25), P.get('note_t', 0.3)
    if fx is not None: fx.append(('paper', 0.42, 0.25)); fx.append(('thud', 0.45, 0.25)); fx.append(('stamp', tst_, 0.3)); fx.append(('paper', tnt_, 0.14)); return
    c.save(); zoom(c, 540, 900, 1.0 + 0.04 * ease(t / d))
    a, lift, dy = drop(t, 0.1, 0.42)
    if len(P.get('stamp', 'OUT DEC 15')) <= 10: dom_top(c, 205, 1040, 200, 60, 22, 124, 90, (1, 4))
    dom_top(c, 880, 325, -20, 60, 22, 124, 90, (6, 2))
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
    st = P.get('stamp', 'OUT DEC 15')
    stamp(c, st, 300, 1060, t, tst_, RED if st != 'OUT NOW' and st != 'OUT TODAY' else GREEN, 46 if len(st) <= 11 else 40, rot=-7)
    tx(c, 'SAMUEL SPERA', 300, 1118, 22, INK2, ramp(t, tst_ + 0.15, tst_ + 0.45), 'Bold', 'center', track=5)
    sa, sl, sdy = drop(t, tnt_, 0.35)
    lines = wrap(P.get('prompt', ''), 40, 330, 'SerifBI')
    sticky(c, 750, 1110 + sdy, 400, 120 + 47 * len(lines), 3, lines, sa, 40, 'SerifBI', head='COMMENT BELOW', lift=sl)
    c.restore()
    tx(c, P.get('foot', 'SHARE  ·  LIKE  ·  FOLLOW'), 470, 1330, 24, INK, ramp(t, 2.4, 2.8), 'ExtraBold', 'center', track=4)


for _k, _v in list(globals().items()):
    if _k.startswith('sc_k_'): bp.SCENE_FN[_k[3:]] = _v


# ================================================================= VIDEO
class W2Video(TableVideo):
    """TableVideo at 1.12x with the illustrative-household footnote and a launch-aware badge."""
    def __init__(self, key, date, scenes, workdir, channel='book', speed=1.12):
        super().__init__(key, date, scenes, workdir, channel, speed=speed)

    def badge_text(self):
        days = (self.ch['launch'] - self.date).days
        if days > 1: return f'OUT DEC 15  ·  {days} DAYS'
        if days == 1: return 'OUT TOMORROW  ·  DEC 15'
        if days == 0: return 'OUT TODAY  ·  DEC 15'
        return 'OUT NOW'

    def render_scene(self, c, i, T, dy=0.):
        super().render_scene(c, i, T, dy)
        note = self.scenes[i].get('P', {}).get('_illus')
        if note:
            c.save(); c.translate(0, dy)
            tx(c, note.upper(), 540, 1342, 19, INK2, 0.95, 'SemiBold', 'center', track=2)
            c.restore()

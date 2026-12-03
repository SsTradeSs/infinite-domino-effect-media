"""Kitchen Table, wave 3 additions (book account, Dec 18-25, 2026).

New scene (registered like the wow.py ones, `k_` prefix):
  k_ask   hook for the "a question we ask every video" posts: an index card with the comment question is set
          down, a speech-bubble tab on its corner, and the stakes number sits under it from frame 0
          (amber marker underline lands on the spoken word). No commenters are shown or invented.

Also: the tear-off calendar (wow2.k_tear) learns the weekdays for Dec 18-31, 2026.
W3Video is wow2.W2Video unchanged (1.12x voice, illustrative-household footnote, badge reads OUT NOW after Dec 15)."""
import math
import skia
import bp
import wow2
from wow2 import W2Video
from wow import (tx, tw, wrap, pt, rr, shadow, marker, source, drop, zoom, ease, eout, ramp, vt,
                 CL, INK, INK2, RED, AMBER, BLUE, RECEIPT)

# Dec 1, 2026 is a Tuesday.
wow2._DOW.update({18: 'FRIDAY', 19: 'SATURDAY', 20: 'SUNDAY', 21: 'MONDAY', 22: 'TUESDAY', 23: 'WEDNESDAY', 24: 'THURSDAY',
                  25: 'FRIDAY', 26: 'SATURDAY', 27: 'SUNDAY', 28: 'MONDAY', 29: 'TUESDAY', 30: 'WEDNESDAY', 31: 'THURSDAY'})


# --------------------------------------------------- k_ask: the comment question on an index card, stakes number below
def sc_k_ask(c, t, d, P, fx=None):
    tm = vt(P, P.get('mark', 0.5))
    if fx is not None:
        fx.append(('paper', 0.05, 0.18)); fx.append(('marker', tm, 0.16)); return
    c.save(); zoom(c, 540, 860, 1.0 + 0.045 * ease(t / d))
    tx(c, P.get('head', 'A QUESTION WE ASK EVERY VIDEO'), 540, 392, 27, INK2, 1, 'ExtraBold', 'center', track=4)
    qs = P.get('qsize', 62)
    lines = wrap(P['q'], qs, 690, 'SerifBI')
    ch = 128 + qs * 1.18 * len(lines); cy = 455 + ch / 2
    a, lift, dy = drop(t, 0.0, 0.3)
    if a > 0:
        c.save(); c.translate(540, cy + dy); c.rotate(-1.8)
        s_ = 1 + 0.08 * (lift - 1); c.scale(s_, s_)
        if a < 1: c.saveLayerAlpha(None, int(255 * a))
        card = rr(-410, -ch / 2, 410, ch / 2, 5); shadow(c, card, lift); c.drawRRect(card, pt(RECEIPT))
        c.drawLine(-410, -ch / 2 + 58, 410, -ch / 2 + 58, pt(RED, 0.35, False, 2))
        for k in range(1, int(ch / 70) + 1):
            y = -ch / 2 + 58 + k * qs * 1.18
            if y < ch / 2 - 12: c.drawLine(-410, y + 14, 410, y + 14, pt(BLUE, 0.12, False, 1.5))
        # speech-bubble tab on the corner: this is the comment prompt
        bx, by = 330, -ch / 2 + 2
        bub = skia.Path(); bub.addRRect(rr(bx - 52, by - 40, bx + 52, by + 26, 16))
        bub.moveTo(bx - 20, by + 24); bub.lineTo(bx - 34, by + 46); bub.lineTo(bx - 2, by + 24); bub.close()
        shadow(c, bub, 0.6); c.drawPath(bub, pt(AMBER))
        for q in range(3): c.drawCircle(bx - 22 + q * 22, by - 7, 6, pt((1, 1, 1), 0.95))
        tx(c, 'COMMENT PROMPT', -380, -ch / 2 + 40, 20, INK2, 1, 'Bold', track=3)
        for i, ln in enumerate(lines):
            tx(c, ln, -378, -ch / 2 + 58 + (i + 1) * qs * 1.18 - 6, qs, INK, 1, 'SerifBI')
        if a < 1: c.restore()
        c.restore()
    # the stakes number, on screen from frame 0
    big = P.get('big', ''); bs = P.get('big_size', 150)
    yb = max(cy + ch / 2 + 60 + bs * 0.78, P.get('big_y', 0))
    tx(c, big, 540, yb, bs, CL.get(P.get('big_col', 'R'), RED), 1, 'Black', 'center')
    bw = tw(big, bs)
    k = eout(ramp(t, tm, tm + 0.45))
    marker(c, [(540 - bw / 2 - 14, yb + 22), (540 + bw / 2 + 14, yb + 16)], AMBER, k, 11, 0.85)
    for i, ln in enumerate(P.get('sub', [])):
        tx(c, ln, 540, yb + 78 + i * 46, 36, INK, 1, 'ExtraBold', 'center')
    c.restore()
    source(c, P.get('source', ''), 1342, ramp(t, 0.5, 0.9))


for _k, _v in list(globals().items()):
    if _k.startswith('sc_k_'): bp.SCENE_FN[_k[3:]] = _v

W3Video = W2Video

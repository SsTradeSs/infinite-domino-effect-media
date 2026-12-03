"""Still artwork in Domino Noir: Facebook profile picture + phone wallpaper for the book.
usage: python3 art.py   -> out/book_profile_1080.png, out/book_wallpaper_1080x1920.png"""
import os, sys, math, warnings; warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.chdir(HERE)
import skia
import noir
from noir import (WHITE, GREY, BLUE, INK, DOTS, spotlight, paint, stroke, line, rect, text, grain)
from bp import COVER
os.makedirs('out', exist_ok=True)

def save(surface, path):
    surface.makeImageSnapshot().save(path, skia.kPNG); print('wrote', path)

def domino(c, x, base, dw, dh, ang=0., lit=0., a=1.):
    c.save(); c.rotate(ang, x + dw, base)
    r = skia.Rect(x, base - dh, x + dw, base)
    if lit > 0:
        c.drawRect(r, paint(WHITE, 0.5 * lit, fill=True, blur=dw * 0.45))
        c.drawRect(r, paint(WHITE, 0.96 * lit, fill=True))
        stroke(c, line((x + dw * .17, base - dh / 2), (x + dw * .83, base - dh / 2)), INK, lit, max(2, dw * .045), glow=False)
        for f in (.25, .75): c.drawCircle(x + dw / 2, base - dh * f, dw * .1, paint(INK, lit, fill=True))
    stroke(c, rect(x, base - dh, x + dw, base), WHITE, a * (0.5 + 0.5 * lit), max(2, dw * .045), glow=False)
    c.restore()

def stage(c, h):
    c.clear(skia.Color(10, 10, 11)); c.drawImage(DOTS, 0, 0)

# ------------------------------------------------------------------ profile picture (1080 square, safe inside the circle crop)
def profile():
    S = 1080; s = skia.Surface(S, S); c = s.getCanvas(); stage(c, S)
    base = 720
    spotlight(c, 520, 1, top=-120, ground=base, wt=150, wb=760)
    c.drawPath(line((90, base), (990, base)), paint(WHITE, 0.3, 2, dash=[10, 10]))
    dw, dh = 80, 270
    domino(c, 130, base, dw, dh, 0, 0, 0.9)
    domino(c, 245, base, dw, dh, 0, 0, 0.9)
    domino(c, 360, base, dw, dh, 22, 1.0)
    domino(c, 490, base, dw, dh, 58, 0.4, 0.8)
    domino(c, 625, base, dw, dh, 84, 0.0, 0.6)
    grain(c, 3); save(s, 'out/book_profile_1080.png')

# ------------------------------------------------------------------ phone wallpaper (1080x1920)
def wallpaper():
    W, H = 1080, 1920; s = skia.Surface(W, H); c = s.getCanvas(); stage(c, H)
    spotlight(c, 540, 1, top=-160, ground=1460, wt=180, wb=1000)
    base = 1460
    c.drawPath(line((60, base), (1020, base)), paint(WHITE, 0.3, 2, dash=[10, 10]))
    # pedestal
    stroke(c, rect(400, base - 190, 680, base), WHITE, 0.9, 3)
    stroke(c, line((378, base - 190), (702, base - 190)), WHITE, 0.9, 3)
    # cover, glowing
    cw = 380; ch = cw * COVER.height() / COVER.width(); yb = base - 190 - 30 - ch
    c.drawRect(skia.Rect(540 - cw / 2 - 12, yb - 12, 540 + cw / 2 + 12, yb + ch + 12), paint(WHITE, 0.38, fill=True, blur=46))
    c.drawImageRect(COVER, skia.Rect(540 - cw / 2, yb, 540 + cw / 2, yb + ch), skia.SamplingOptions(skia.FilterMode.kLinear))
    # small domino run along the floor, tipping toward the book's right
    dw, dh = 26, 90
    xs = [90, 150, 210, 270]
    for i, x in enumerate(xs): domino(c, x, base, dw, dh, 0, 0, 0.7)
    domino(c, 330, base, dw, dh, 22, 1.0)
    for i, (x, ang, lit) in enumerate([(745, 18, .9), (800, 50, .5), (865, 80, .2), (935, 88, 0)]):
        domino(c, x, base, dw, dh, ang, lit, 0.7)
    # type (kept clear of the top clock area and bottom controls)
    text(c, 'THE INFINITE', 540, 1610, 52, WHITE, 0.96, 'Black', 'center', track=6)
    text(c, 'DOMINO EFFECT', 540, 1672, 52, WHITE, 0.96, 'Black', 'center', track=6)
    text(c, 'SAMUEL SPERA', 540, 1730, 24, GREY, 1, 'Bold', 'center', track=7)
    grain(c, 5); save(s, 'out/book_wallpaper_1080x1920.png')

profile(); wallpaper()

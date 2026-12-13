"""Hook card PNG (1080x1920, transparent) in the style of hook_h07.png.
usage: python3 make_hook.py OUT.png "LINE ONE" "LINE TWO" "*RED LINE*"   (a line wrapped in * gets the red box)"""
import sys, os
DN = '/home/user/sstradess/infinite-domino-effect-media/tools/domino-noir'
sys.path.insert(0, DN); os.chdir(DN)
import skia
from wow import F, tw
out, lines = sys.argv[1], sys.argv[2:]
SIZE, LH, PADY = 90, 108, 48
INK, RED, CARD = skia.Color(27, 26, 24), skia.Color(190, 52, 40), skia.Color(250, 246, 238)
size = SIZE
while max(tw(l.strip('*'), size) for l in lines) > 930: size -= 2
h = PADY * 2 + LH * len(lines) * size / SIZE
bottom = 1747; top = min(bottom - h, 1290)   # tall enough to cover the caption line under it
offy = ((bottom - top) - h) / 2
surf = skia.Surface(1080, 1920); c = surf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
sh = skia.Paint(AntiAlias=True, Color=skia.Color(0, 0, 0, 70)); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 18))
c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(38, top + 10, 1042, bottom + 14), 26, 26), sh)
c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(38, top, 1042, bottom), 26, 26), skia.Paint(AntiAlias=True, Color=CARD))
f = F('Black', size); lh = LH * size / SIZE
for i, l in enumerate(lines):
    red = l.startswith('*'); t = l.strip('*'); w = tw(t, size)
    base = top + offy + PADY + lh * i + lh * 0.5 + size * 0.36
    if red:
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(540 - w / 2 - 22, base - size * 0.86, 540 + w / 2 + 22, base + size * 0.24), 10, 10),
                    skia.Paint(AntiAlias=True, Color=RED))
    c.drawString(t, 540 - w / 2, base, f, skia.Paint(AntiAlias=True, Color=skia.ColorWHITE if red else INK))
surf.makeImageSnapshot().save(out, skia.kPNG)

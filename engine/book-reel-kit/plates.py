"""Book reel kit: disclaimer plate template (DEV-36).

One dark end-card plate carries everything the money-content bar asks for, so it can't be forgotten or
made unreadable again (Hub send-back on pilot 1, Dec 17: disclaimer hard to read, not on the dark plate):

    OUT NOW                              (rust accent, the cover's accent colour)
    Link in bio                          (the call to action)
    Paperback · Hardcover · Kindle       (formats, re-check on Amazon on post day)
    ─────────
    Education, not financial advice      (RULEBOOK 4, money content)
  No AI-voice line on screen (Sam, Dec 20: "none of the videos should display that at all"). The AI-voice
  disclosure goes in the post copy and the platforms' AI labels instead (kit check-video fails a video that shows it).

Use in a compose script:
    from plates import end_plate, example_tag
    end_plate(img_rgba, t, t0=END_CARD)                       # fades in over 0.25 s from t0
    example_tag(img_rgba, t, (20.75, 24.0), 'Book example, Ch. 3: $500 left → $70')

Preview: python plates.py preview out.png [--bg frame.jpg]
All boxes sit inside the 9:16 safe area (y 270-1370). kit.py gates checks the plate on the video at
PLATE_BOX / AI_BOX, so keep these constants if you move things.
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, '..', '..', 'tools', 'domino-noir', 'assets', 'fonts') + os.sep
W, H = 1080, 1920
SAFE = (270, 1370)
PLATE_BOX = (90, 272, 990, 556)          # main dark plate
AI_Y = (1282, 1338)                      # where an AI-voice plate would sit: check-video fails if one shows (Sam, Dec 20)
INK = (20, 16, 14)                       # plate colour (near-black, warm)
PAPER = (225, 220, 210)                  # off-white text (the cover's paper)
RUST = (232, 160, 90)                    # the cover's rust accent, only for OUT NOW

LINES = dict(top='OUT NOW', cta='Link in bio', formats='Paperback · Hardcover · Kindle',
             disclaimer='Education, not financial advice',
             ai=None)   # Sam, Dec 20: never on screen; pass lines={'ai': ...} only if Sam asks for it back


def _f(name, size):
    p = FONT + name
    return ImageFont.truetype(p, size) if os.path.exists(p) else ImageFont.load_default()


F_BIG, F_MID, F_SM, F_TAG = (_f('Inter-Black.otf', 92), _f('Inter-Bold.otf', 46), _f('Inter-Medium.otf', 40),
                             _f('Inter-SemiBold.otf', 36))


def end_plate(img, t, t0, fade=0.25, lines=None):
    """Draw the end-card plate on an RGBA frame for time t (seconds); nothing before t0."""
    if t < t0:
        return img
    L = dict(LINES, **(lines or {}))
    a = min(1.0, (t - t0) / fade) if fade else 1.0
    ov = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    x0, y0, x1, y1 = PLATE_BOX
    d.rounded_rectangle(PLATE_BOX, 36, fill=INK + (int(225 * a),))
    cx = (x0 + x1) // 2
    d.text((cx, y0 + 38), L['top'], font=F_MID, fill=RUST + (int(255 * a),), anchor='mm')
    d.text((cx, y0 + 114), L['cta'], font=F_BIG, fill=(255, 255, 255, int(255 * a)), anchor='mm')
    d.text((cx, y0 + 185), L['formats'], font=F_SM, fill=PAPER + (int(255 * a),), anchor='mm')
    d.line((200, y0 + 217, 880, y0 + 217), fill=PAPER + (int(80 * a),), width=2)
    d.text((cx, y0 + 250), L['disclaimer'], font=F_SM, fill=PAPER + (int(255 * a),), anchor='mm')
    if L.get('ai'):
        w = d.textlength(L['ai'], font=F_TAG)
        d.rounded_rectangle((cx - w / 2 - 24, AI_Y[0], cx + w / 2 + 24, AI_Y[1]), 28, fill=INK + (int(200 * a),))
        d.text((cx, sum(AI_Y) // 2), L['ai'], font=F_TAG, fill=PAPER + (int(255 * a),), anchor='mm')
    img.alpha_composite(ov)
    return img


def example_tag(img, t, window, text, y=1160):
    """Label a book number on screen as the book's worked example, not a claim about the viewer."""
    t0, t1 = window
    if not (t0 <= t < t1):
        return img
    a = max(0.0, min(1.0, (t - t0) / 0.2, (t1 - t) / 0.12))
    ov = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    w = d.textlength(text, font=F_TAG)
    d.rounded_rectangle((540 - w / 2 - 26, y - 30, 540 + w / 2 + 26, y + 30), 30, fill=INK + (int(215 * a),))
    d.text((540, y), text, font=F_TAG, fill=(240, 235, 225, int(255 * a)), anchor='mm')
    img.alpha_composite(ov)
    return img


if __name__ == '__main__':
    if len(sys.argv) < 3 or sys.argv[1] != 'preview':
        sys.exit(__doc__)
    bg = sys.argv[sys.argv.index('--bg') + 1] if '--bg' in sys.argv else None
    img = (Image.open(bg).convert('RGB').resize((W, H)) if bg else Image.new('RGB', (W, H), (150, 140, 128))).convert('RGBA')
    end_plate(img, 1.0, 0.0)
    d = ImageDraw.Draw(img)
    for y in SAFE:
        d.line((0, y, W, y), fill=(0, 200, 255, 255), width=2)
    img.convert('RGB').save(sys.argv[2], quality=92)
    print('wrote', sys.argv[2], '(blue lines = safe area y 270-1370)')

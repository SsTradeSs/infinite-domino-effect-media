"""Pilot 1 compose v10 (Dec 18, Hub round 2): the stamp beat has its own high shot (old 8.06-9.60) so all four
stamped labels read; every video frame from the cut to the row (3.36 s) to the cut to the wide (15.05 s) is a
frame rendered at its own exact scene time (EXACT/oNNNNNN.jpg, scene ms), so no held or blended frames; the
book starts to tip right after the last hit and falls in 0.75 s, landing before the cut; a camera jolt on the
punch line's impact (19.55 s). usage: python compose_pilot1_v10.py OUT.mp4 | --times (print the exact times)

Pilot 1 compose v8 (Dec 18): v7 fresh-eyes compose fixes on the same v7 frames: a clear push-in on the
opening, louder and brighter taps (the hits land on the words, so they must cut through the voice), a quiet
synthesized pad (own loop, no licence) under the whole piece and the end card, the $500/$70 notebook
blurred (never spoken, so not readable), "Link in bio" timed to the voice, the house shot ends once the house
is gone, slow camera creeps cross-faded between neighbouring frames (no stutter), the caption band inside
the safe zone, the AI-voice line on screen from 19.8 s.

Pilot 1 compose v7 (Dec 18): v7 scene frames (127-628 re-rendered) over v6, plus the v6 fresh-eyes
compose fixes: louder taps and room tone, a slow push-in on the opening, captions broken on phrases with a
dark band over the white cover, no notebook tag, end card after "bio" is spoken, compact plate, larger and
longer AI-voice line.

Pilot 1 compose v6 (Dec 18): the v6 scene (real topple, kitchen, house from the front), rendered on
SamPC with full-rate windows. Same timing, captions, end card and mastering as v5; the wide shot needs
no grade or push-in any more (the scene itself is lit and framed for it).

Pilot 1 compose v5 (Hub send-back fixes, Dec 17): opens on the readable envelope using
frames rendered at every frame (no blended frames in the letter shot), wide shot brightened and
pushed in, disclaimer on the end card's dark plate, audio mastered to -14 LUFS / -1.0 dBTP.

Pilot 1 compose: retime the rendered 3D frames to Sam's approved one-take narration,
add word captions, domino taps, end card. Audio is never retimed; only the picture is.

usage: python compose.py OUT.mp4
"""
import json, math, os, re, subprocess, sys
import numpy as np
from scipy.interpolate import PchipInterpolator
from PIL import Image, ImageDraw, ImageFont

FPS = 30
A = 0.40                       # narration starts here in the video
W = os.environ.get('P1C', '/home/user/p1c')
NARR = W + '/aud/narration_full.wav'                  # Sam's approved one-take (v4-continuous-turbo)
WORDS = json.load(open(W + '/aud/words_med.json'))    # whisper medium.en word times
WORDS[-3:] = [[25.45, 25.60], [25.60, 25.72], [25.78, 26.28]]   # v8: 'Link in bio' measured on the waveform (+0.40 = 25.85-26.68 in the video)
FR = os.environ.get('P1F', '/home/user/p1v6')   # v6 frames: FR/full (every rendered frame), FR/src30
SRC = FR + '/src30'     # 30 fps smoothed source frames, s00001.jpg = old t 0
FULL = FR + '/full'
EXACT = FR + '/exact'   # v10: oNNNNNN.jpg = the scene rendered at exactly NNNNNN ms (one per video frame in EXACT_WIN)
EXACT_WINS = [(1.2, 15.40), (18.30, 20.90)]   # old time: opening to the cut to the wide, and the house shot (no repeated frames)     # frames rendered at EVERY frame (fNNNN.jpg = old t (N-1)/30); used unblended
LETTER_END = 2.80      # old time: the first ~1.75 s of the video use only frames rendered at every frame
WIDE = (15.40, 18.30)  # old time of the wide shot: brightened and pushed in
END_CARD = 26.75   # v7: after "bio" is spoken (ends 26.68)
FONT = '/home/user/infinite-domino-effect-media/tools/domino-noir/assets/fonts/'
SCRIPT = ("Every week I get a letter marked Open Immediately. Car payment. Insurance. I know I owe it. "
          "But nobody prints what it really costs. Every payment knocks into something else: groceries, "
          "a night out, savings, a first home. I call it the Infinite Domino Effect, when paying for today "
          "uses up tomorrow. I'm a finance student at Aurora University, and I wrote the book on it. "
          "The Infinite Domino Effect. Link in bio.")
END = 29.4                     # v7: 0.8 s longer so the end card holds 2.65 s

# (old scene time the frames were rendered for, new time on the narration) - every story beat on its word
ANCH = [(1.2, 0.0),                                  # the curve keeps v13's start (rendered times depend on it); v13b overrides 0-3.36 s in the frame loop
        (4.20, 3.36), (4.25, 3.41), (4.55, 3.71),    # cut to row; CAR PAYMENT set down on "Car"
        (5.82, 4.34), (6.12, 4.64),                  # INSURANCE on "Insurance"
        (6.60, 5.26), (6.95, 5.61),                  # amber warning on "I know I owe it"
        (8.03, 6.50),                                # v10: end of the row shot
        (8.06, 6.52), (9.12, 7.58),                  # v10: cut to the stamp shot on "But"; labels stamp on "prints"
        (9.25, 8.019), (9.40, 8.526), (9.53, 8.966), (9.60, 8.98),   # v8c: two curves split at the cut; cut later (still in the pause), so the follow shot plays at 1x on real frames;                                # cut to follow, in the pause before "Every payment"
        (10.45, 9.84), (11.97, 11.56), (12.73, 12.28), (13.49, 13.24), (14.25, 13.98),  # each domino on its word
        (14.525, 14.22),                             # v10: the book starts to tip 0.1 s after the last hit, on "home"
        (15.275, 14.95),                             # v10: ... and lies flat before "I" (0.75 s fall, about 1x)
        (15.40, 15.05),                              # cut to wide on "I call it"
        (18.30, 17.00), (18.58, 17.26), (18.80, 17.665), (19.20, 18.4), (19.60, 19.136), (19.86, 19.61), (20.30, 19.82), (20.40, 20.15),  # house shot; v13: lands on 'tomorrow' (19.61), then the camera drops in on it, held to 20.15 (Hub round 2, fix 1)
        (20.90, 20.16),                              # v13: cut to the book 0.3 s into "I'm a finance student"
        (21.32, 20.50), (21.82, 21.00),              # notebook slides in
        (23.50, 22.45), (24.10, 23.05),              # book glow on "and I wrote the book"
        (25.30, 24.04),                              # cover title on "The Infinite Domino Effect"
        (27.50, 25.98),                              # end card on "Link in bio"
        (31.0 - 1 / 30, END)]
JUMP = 20.155      # v8: the house shot ends at old 19.95 and the cover starts at old 20.90: two curves, a hard cut between
SPLITS = [6.51, 8.973, JUMP]   # v10: a curve per shot   # v8c: one curve per piece, so the speed never sags at a cut
_edges = [-1.0] + SPLITS + [99.0]
_pc = [PchipInterpolator([n for o, n in ANCH if a < n < b], [o for o, n in ANCH if a < n < b]) for a, b in zip(_edges, _edges[1:])]
def old_of_new(t):
    t = np.asarray(t, dtype=float); out = np.zeros_like(t)
    for (a, b), p in zip(zip(_edges, _edges[1:]), _pc):
        lo = min(n for o, n in ANCH if a < n < b); hi = max(n for o, n in ANCH if a < n < b)
        m = (t > a) & (t <= b) if a > -1 else (t <= b)
        out = np.where(m, p(np.clip(t, lo, hi)), out)
    return out
new_grid = np.linspace(0, END, 4000); old_grid = old_of_new(new_grid)
new_of_old = lambda o: float(np.interp(o, old_grid, new_grid))

def speeds():
    sp = np.gradient(old_grid, new_grid)
    return float(sp.min()), float(sp.max())

# ---------------------------------------------------------------- captions
toks = SCRIPT.split(); assert len(toks) == len(WORDS)
words = [(w[0] + A, w[1] + A, t) for w, t in zip(WORDS, toks)]
PHRASES = ("Every week | I get a letter | marked Open Immediately. | Car payment. | Insurance. | I know I owe it. | "
           "But nobody prints | what it really costs. | Every payment | knocks into | something else: | groceries, | "
           "a night out, | savings, | a first home. | I call it | the Infinite | Domino Effect, | when paying | for today | "
           "uses up tomorrow. | I'm a finance student | at Aurora University, | and I wrote | the book on it. | "
           "The Infinite | Domino Effect. | Link in bio.")   # v7: captions break on phrases, not every 3 words
sizes = [len(p.split()) for p in PHRASES.split('|')]
assert sum(sizes) == len(words), (sum(sizes), len(words))
chunks, k = [], 0
for n_ in sizes:
    chunks.append(words[k:k + n_]); k += n_
F_CAP = ImageFont.truetype(FONT + 'Inter-ExtraBold.otf', 74)
CAP_Y_EARLY, CAP_Y_LATE = 1320, 1190   # inside the safe zone (y 270-1370)

def caption(img, t):
    if t >= END_CARD: return
    live = None
    for i, c in enumerate(chunks):
        start = c[0][0] - 0.05 if i else 0.0   # v12: the first caption is up from frame 0; v13e: the rest lead by 0.05 s (fresh-eyes v13d measured 120-200 ms lead against the 150 ms bar)
        for cut_ in (BOOK_SHOT[0], TAIL[0]):
            if start < cut_ <= c[0][0]: start = cut_   # never lead across a cut
        stop = chunks[i + 1][0][0] - 0.05 if i + 1 < len(chunks) else c[-1][1] + 0.3
        stop = min(stop, c[-1][1] + 0.6)
        if start <= t < stop: live = c
    if not live: return
    d = ImageDraw.Draw(img)
    parts = [w[2] for w in live]
    font = F_CAP
    for size in (74, 68, 62, 58):
        font = ImageFont.truetype(FONT + 'Inter-ExtraBold.otf', size)
        tot = sum(d.textlength(p, font=font) for p in parts) + d.textlength(' ', font=font) * (len(parts) - 1)
        if tot <= 960: break
    space = d.textlength(' ', font=font)
    widths = [d.textlength(p, font=font) for p in parts]
    tw_ = sum(widths) + space * (len(parts) - 1)
    x = (1080 - tw_) / 2
    CAP_Y = CAP_Y_LATE if t >= BOOK_SHOT[0] else CAP_Y_EARLY   # v13: one line up from the book shot on (the AI line takes the kit slot)
    ov = Image.new('RGBA', img.size, (0, 0, 0, 0))   # v12: one caption style for the whole video, a soft dark pill hugging the words
    ImageDraw.Draw(ov).rounded_rectangle((x - 34, CAP_Y - 58, x + tw_ + 34, CAP_Y + 48), 40, fill=(18, 14, 12, 140))
    img.alpha_composite(ov); d = ImageDraw.Draw(img)
    for w, p, wd in zip(live, parts, widths):
        on = w[0] - 0.05 <= t
        d.text((x, CAP_Y), p, font=font, fill=(255, 255, 255) if on else (190, 186, 180),
               stroke_width=7, stroke_fill=(15, 12, 10), anchor='lm')
        x += wd + space

# ---------------------------------------------------------------- end card (over the cover close-up)
F_BIG = ImageFont.truetype(FONT + 'Inter-Black.otf', 92)
F_MID = ImageFont.truetype(FONT + 'Inter-Bold.otf', 46)
F_SM = ImageFont.truetype(FONT + 'Inter-Medium.otf', 40)
def endcard(img, t):
    t0 = END_CARD
    if t < t0: return
    a = min(1.0, (t - t0) / 0.25)
    ov = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.rounded_rectangle((90, 272, 990, 520), 36, fill=(20, 16, 14, int(240 * a)))   # v7: compact, clear of the cover title   # v7: compact, clear of the cover title; v9: more opaque (the zoomed cover is brighter behind it)
    d.text((540, 304), 'OUT NOW', font=F_MID, fill=(232, 160, 90, int(255 * a)), anchor='mm')
    d.text((540, 370), 'Link in bio', font=F_BIG, fill=(255, 255, 255, int(255 * a)), anchor='mm')
    d.text((540, 432), 'Paperback · Hardcover · Kindle', font=F_SM, fill=(225, 220, 210, int(255 * a)), anchor='mm')
    d.line((200, 460, 880, 460), fill=(225, 220, 210, int(80 * a)), width=2)
    d.text((540, 490), 'Education, not financial advice', font=F_SM, fill=(225, 220, 210, int(255 * a)), anchor='mm')
    ai = "Narrated with an AI clone of the author's voice"   # disclosure travels with the file, not only the caption
    w = d.textlength(ai, font=F_SM)   # the kit's AI-voice plate position (plates.AI_Y 1282-1338)
    d.rounded_rectangle((540 - w / 2 - 28, 1272, 540 + w / 2 + 28, 1344), 36, fill=(20, 16, 14, 215))   # v13: no fade, it is already there
    d.text((540, 1308), ai, font=F_SM, fill=(240, 235, 225, 255), anchor='mm')
    img.alpha_composite(ov)

# ---------------------------------------------------------------- label for the notebook math (facts file: Ch. 3)
F_TAG = ImageFont.truetype(FONT + 'Inter-SemiBold.otf', 36) if os.path.exists(FONT + 'Inter-SemiBold.otf') else F_SM
NB_TAG = (0.0, 0.0)           # v7: dropped (the math is never spoken and it crowded the bio line)        # notebook has settled beside the book .. end card
def nb_tag(img, t):
    if not (NB_TAG[0] <= t < NB_TAG[1]): return
    a = min(1.0, (t - NB_TAG[0]) / 0.2, (NB_TAG[1] - t) / 0.12)
    ov = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    txt = 'Book example, Ch. 3: $500 left → $70'
    w = d.textlength(txt, font=F_TAG)
    d.rounded_rectangle((540 - w / 2 - 26, 1130, 540 + w / 2 + 26, 1190), 30, fill=(20, 16, 14, int(215 * a)))
    d.text((540, 1160), txt, font=F_TAG, fill=(240, 235, 225, int(255 * a)), anchor='mm')
    img.alpha_composite(ov)

# ---------------------------------------------------------------- domino taps (synthesized wood knocks)

# ---------------------------------------------------------------- v9: one sound per on-screen effect (video times)
# Every effect on the direction card's effect list has its own sound; all are synthesized here (no licence needed).
SFX = [  # (video time s, kind, gain, what it marks)
    (0.05, 'paper', 0.30, 'envelope push-in'),
    (0.30, 'setdown', 0.22, 'v13b: the envelope lands on the table (the visible event before 1.5 s, Hub round 2 fix 3)'),
    (3.41, 'setdown', 0.50, 'CAR PAYMENT set down on "Car"'),
    (4.34, 'setdown', 0.50, 'INSURANCE set down on "Insurance"'),
    (5.26, 'swell', 0.22, 'v13: music only (a warm swell under "I know I owe it"); the amber glow left the effect list'),
    (5.26, 'paper', 0.18, 'v13b: punch-in cut onto the two bills on "I know I owe it"'),
    (7.06, 'stamp', 0.45, 'GROCERIES stamped on "prints"'),
    (7.16, 'stamp', 0.40, 'NIGHT OUT stamped'),
    (7.26, 'stamp', 0.40, 'SAVINGS stamped'),
    (7.36, 'stamp', 0.45, 'FIRST HOME stamped'),
    (17.26, 'slide', 0.10, 'the house slides away on "when paying for today"'),
    (19.61, 'boom', 0.60, 'v12: the house tips off the table edge on "tomorrow" and hits the floor in frame (the punch line)'),
    (24.00, 'setdown', 0.25, 'v13: cut to the fallen chain leading into the book on "The Infinite Domino Effect."'),
    (22.45, 'setdown', 0.35, 'punch-in cut to the title on "and I wrote the book on it"'),
    (23.72, 'shimmer', 0.06, 'book glow blooms after "I wrote the book on it."'),
    (26.75, 'paper', 0.25, 'end card in'),
]

def sfx(sr, n_total):
    rng = np.random.default_rng(11); y = np.zeros(n_total)
    from scipy.signal import butter, sosfilt
    for t, kind, g, _ in SFX:
        i = int(t * sr)
        if kind == 'setdown':      # a wooden domino put down: low knock and a short scuff
            L = int(0.16 * sr); tt = np.arange(L) / sr
            s = np.sin(2 * np.pi * 240 * tt) * np.exp(-tt * 28) + 0.5 * np.sin(2 * np.pi * 520 * tt) * np.exp(-tt * 45)
            s += 0.35 * sosfilt(butter(2, [800, 3000], 'band', fs=sr, output='sos'), rng.standard_normal(L)) * np.exp(-tt * 60)
        elif kind == 'stamp':      # a rubber stamp hitting wood: thump plus a paper slap
            L = int(0.20 * sr); tt = np.arange(L) / sr
            s = np.sin(2 * np.pi * (150 - 60 * tt) * tt) * np.exp(-tt * 22)
            s += 0.6 * sosfilt(butter(2, [1500, 5000], 'band', fs=sr, output='sos'), rng.standard_normal(L)) * np.exp(-tt * 90)
        elif kind == 'boom':       # the impact: a deep drop with a little crack on top
            L = int(0.9 * sr); tt = np.arange(L) / sr
            f = 95 * np.exp(-tt * 2.5) + 42
            s = np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-tt * 10.0)   # v13 (fix 7): about 0.1 s shorter again, clear of "I'm" at 19.84
            s += 0.5 * sosfilt(butter(2, [300, 2500], 'band', fs=sr, output='sos'), rng.standard_normal(L)) * np.exp(-tt * 30)
        elif kind == 'slide':      # the house scraping down the table: band noise that swells and fades
            L = int(1.0 * sr); tt = np.arange(L) / sr
            s = sosfilt(butter(2, [400, 2200], 'band', fs=sr, output='sos'), rng.standard_normal(L)) * np.sin(np.pi * tt / 1.0) ** 1.5
        elif kind == 'paper':      # a sheet sliding: soft high noise, quick in, slow out
            L = int(0.45 * sr); tt = np.arange(L) / sr
            s = sosfilt(butter(2, [1800, 6000], 'band', fs=sr, output='sos'), rng.standard_normal(L)) * (1 - np.exp(-tt * 40)) * np.exp(-tt * 7)
        elif kind == 'snap':       # v13: the camera snapping in on the envelope: a short rising air whip and a paper tick
            L = int(0.22 * sr); tt = np.arange(L) / sr
            s = sosfilt(butter(2, [1200, 5200], 'band', fs=sr, output='sos'), rng.standard_normal(L)) * (tt / 0.12) ** 2 * (tt < 0.12)
            s[int(0.12 * sr):] = sosfilt(butter(2, [2000, 6000], 'band', fs=sr, output='sos'), rng.standard_normal(L - int(0.12 * sr))) * np.exp(-np.arange(L - int(0.12 * sr)) / sr * 60)
        elif kind == 'swell':      # the amber warning: a warm two-note hum that swells in
            L = int(0.9 * sr); tt = np.arange(L) / sr
            s = (np.sin(2 * np.pi * 220 * tt) + 0.6 * np.sin(2 * np.pi * 330 * tt)) * np.sin(np.pi * tt / 0.9) ** 2
        elif kind == 'shimmer':    # the book glow: a soft high chord that blooms
            L = int(1.4 * sr); tt = np.arange(L) / sr
            s = sum(np.sin(2 * np.pi * f * tt) for f in (880, 1318.5, 1760)) / 3 * np.sin(np.pi * tt / 1.4) ** 2
        s = s / (np.abs(s).max() + 1e-9) * g
        y[i:i + len(s)] += s[:max(0, n_total - i)]
    return y

def taps(path):
    sr = 48000; n = int((END + 0.5) * sr); y = np.zeros(n)
    rng = np.random.default_rng(7)
    ep = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'episodes.json')))['pilot1']
    f0, dt = ep['beats']['chain_start'], ep['fall_dt']
    # v6: impact times from the topple simulation in domino_house.py (each domino hits the next 0.175 s after
    # its push; it clacks again, softer, when the next one tips away; the chain collapses as the book falls)
    n = len(ep['chain']); tb = f0 + (n - 1) * dt + 0.175 + 0.10   # v10: as domino_house.py (BOOK_DELAY 0.10)
    ev = [(f0 + i * dt + 0.175, 0.65) for i in range(n)]   # v8: louder again; every hit lands on a spoken word
    ev += [(f0 + (i + 1) * dt + 0.11, 0.28) for i in range(n - 1)]
    ev += [(tb + 0.12, 0.35), (tb + 0.20, 0.30), (tb + 0.25, 0.40), (tb + 0.75, 0.80)]   # v10: BOOK_FALL 0.75   # collapse, then the book lands
    ev.sort()
    hits = [h for h, g in ev]
    for k, (h, gain) in enumerate(ev):
        t = new_of_old(h); i = int(t * sr); L = int(0.09 * sr)
        tt = np.arange(L) / sr
        last = k == len(ev) - 1
        body = np.sin(2 * np.pi * (700 - 380 * last + 50 * rng.standard_normal()) * tt) * np.exp(-tt * 32)   # v7: lower, longer wood knock
        click = rng.standard_normal(L) * np.exp(-tt * 260)
        crack = np.diff(np.concatenate([[0], rng.standard_normal(L)])) * np.exp(-tt * 140)   # v8: bright 2-6 kHz crack, above the voice
        y[i:i + L] += (0.55 * body + 0.35 * click + 0.45 * crack) * gain
    y += sfx(sr, n_total=len(y))    # v9: a sound for every effect (Sam's reel bar, Dec 17)
    from scipy.signal import butter, sosfilt
    y = sosfilt(butter(4, 6500, 'low', fs=sr, output='sos'), y)   # v8c: no content above 6.5 kHz (the AAC encode overshot on the crack)
    import soundfile as sf
    sf.write(path, y.astype(np.float32), sr)
    return [round(new_of_old(h), 2) for h in hits]

# ---------------------------------------------------------------- v8: a quiet pad under everything (own synth, no licence)
PAD_LUFS = -35.5        # in the mix (voice about -24 there): about 13 LU under the voice after mastering
CHORDS = [(0.0, (110.0, 164.81, 220.0, 261.63)),      # Am   the letter, the costs
          (8.60, (87.31, 130.81, 220.0, 261.63)),     # F    the chain falls
          (14.98, (130.81, 196.0, 261.63, 329.63)),   # C    "I call it the Infinite Domino Effect"
          (19.80, (98.0, 146.83, 196.0, 246.94)),     # G    the author line
          (END_CARD, (110.0, 164.81, 220.0, 261.63))] # Am   end card
def pad(path):
    sr = 48000; n = int((END + 0.5) * sr); t = np.arange(n) / sr; y = np.zeros(n)
    for k, (t0, notes) in enumerate(CHORDS):
        t1 = CHORDS[k + 1][0] if k + 1 < len(CHORDS) else END + 0.5
        env = np.clip((t - t0 + 0.6) / 1.2, 0, 1) * np.clip((t1 + 0.6 - t) / 1.2, 0, 1)   # v8b: 1.2 s cross-fades (no swell at the cuts)
        for j, f in enumerate(notes):
            for det, oc, lv in ((-0.6, 1, 1.0), (0.6, 1, 1.0), (0.3, 2, 0.8), (0.2, 4, 0.25)):   # v8d: more of the pad in the 400 Hz-3 kHz band   # v8c: + an octave up, for phone speakers
                ph = 2 * np.pi * (f * oc + det) * t + j
                y += lv * env * (np.sin(ph) + 0.40 * np.sin(2 * ph) + 0.20 * np.sin(3 * ph) + 0.10 * np.sin(4 * ph)) / (1 + 0.3 * j)   # v8b: more mids for phone speakers
    y *= (0.85 + 0.15 * np.sin(2 * np.pi * 0.17 * t))                     # slow breathing
    y *= np.clip(t / 1.2, 0, 1) * np.clip((END - t) / 0.4, 0, 1)
    y *= 1 + 0.41 * np.clip((t - END_CARD + 0.3) / 0.6, 0, 1)        # v8d: +3 dB under the end card (no voice there)
    import soundfile as sf
    sf.write(path, (y / np.abs(y).max() * 0.5).astype(np.float32), sr)

# ---------------------------------------------------------------- wide shot: brighter and closer
ZOOM, ZCY = 1.30, 1010          # push in 30% around the table (y centre in the 1080x1920 frame)
LUT = (255 * (1 - (1 - np.arange(256) / 255) ** 1.75)).clip(0, 255).astype(np.uint8)  # lifts mids/shadows, keeps highlights
def wide_fix(img):
    w, h = int(1080 / ZOOM), int(1920 / ZOOM)
    x0, y0 = (1080 - w) // 2, max(0, min(1920 - h, ZCY - h // 2))
    img = img.crop((x0, y0, x0 + w, y0 + h)).resize((1080, 1920), Image.LANCZOS)
    return img.point(list(LUT) * 3)


# Windows (old seconds) where the smoothed in-between frames are NOT used: hard cuts (a blend across a
# cut is a cross-fade) and fast object moves (minterpolate ghosts them). There, a frame rendered at
# full rate is used if one exists, else the nearest real 15 fps frame. Never a blended frame.
NO_BLEND = [(4.15, 4.60), (5.80, 6.20), (9.535, 9.70), (10.40, 15.70), (18.25, 18.35),
            (18.55, 20.45), (20.85, 20.95), (21.30, 21.95)]


def exact_ms(o):
    # v10: Blender interpolates the camera between the last key of a shot (frame T(cut)-1) and the first key of the
    # next (T(cut)), so a subframe in that gap mixes two shots: hold the last whole frame of the shot instead
    for c in CUTS:
        last = (int(math.floor(c * FPS + 0.5)) - 1) / FPS   # old time of frame T(c)-1
        if last < o < c:
            o = last
    return int(round(o * 1000))


def source(o):
    """old time -> (path, kind)."""
    if any(a <= o < b for a, b in EXACT_WINS):
        ex = f'{EXACT}/o{exact_ms(o):06d}.jpg'
        if os.path.exists(ex):
            return ex, 'exact'
        near = min(_ALL_MS, key=lambda m: abs(m - o * 1000))   # v13b: the punch-line hold re-times the house shot; take the
        if abs(near - o * 1000) <= 25:                          # nearest rendered frame (within 25 ms, under a frame)
            return f'{EXACT}/o{near:06d}.jpg', 'exact'
        if not os.environ.get('PREVIEW'):
            raise SystemExit(f'missing exact-time frame {ex}: render it first (python compose_pilot1_v10.py --times)')
    x = min(932.0, max(0.0, o * FPS)); idx = int(round(x)); f = idx + 1
    full = f'{FULL}/f{f:04d}.jpg'
    if os.path.exists(full):
        return full, 'full'                                  # a real rendered frame (every odd one, plus evens rendered at full rate)
    if o < LETTER_END:
        if os.environ.get('PREVIEW'):
            return f'{FULL}/f{(idx // 2) * 2 + 1:04d}.jpg', 'full-preview'
        raise SystemExit(f'missing full-rate frame {full}: render it first (no blended frames in the opening)')
    if any(a <= o <= b for a, b in NO_BLEND):                # in-between frame here would be blended: take the nearest real one
        g = f - 1 if x < idx else f + 1
        return f'{FULL}/f{max(1, min(935, g)):04d}.jpg', 'nearest'
    s30 = f'{SRC}/s{idx + 1:05d}.jpg'
    if not os.path.exists(s30):                              # the smoothed run ends a frame or two early
        return f'{FULL}/f{min(931, (idx // 2) * 2 + 1):04d}.jpg', 'nearest'
    return s30, 'src30'


SNAP = 1.00
_ALL_MS = [int(v) for v in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'times_pilot1.txt')).read().split(',') if v.strip()]
_LETTER_MS = [int(v) for v in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'times_pilot1.txt')).read().split(',') if v.strip() and int(v) < 4190]
def nb_hide(img, path):
    """Erase the notebook's ink (unspoken $500/$70) in the wide's source frames, before any crop or push.
    v13d (fresh-eyes v13c nit): a blur box read as a glowing patch; now the page is cleaned to blank paper:
    find the paper (bright pixels, ink holes closed), then fill it with a max-filtered copy, so no box shows."""
    from PIL import ImageFilter
    bn = os.path.basename(path)
    if not (bn[:1] in 'fs' and bn[1:-4].isdigit() and 463 <= int(bn[1:-4]) <= 550):
        return img
    box = (815, 845, 1020, 925)
    reg = img.crop(box); L = reg.convert('L')
    h = sorted(L.tobytes()); thr = int(h[int(len(h) * 0.98)] * 0.70)
    paper = L.point(lambda v: 255 if v > thr else 0)
    paper = paper.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.MinFilter(15)).filter(ImageFilter.MinFilter(5))
    clean = reg.filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(1.5))
    out = Image.composite(clean, reg, paper.filter(ImageFilter.GaussianBlur(1.5)))
    img = img.copy(); img.paste(out, box[:2]); return img


ROW_PUNCH = (5.26, 6.515, 420, 960)   # v13b: start, end (the cut to the stamp shot), centre x, y
LAND_PUSH = (0.0, 0.0)   # v13: dropped (the scene camera now drops in on the landed house)
JOLT = (19.61, 19.85)   # v12: the house lands on the floor in frame at old 19.86 = video 19.61   # v11 (fresh-eyes v10 nit 1): the jolt lands as the house vanishes over the edge, not on an empty table   # v10: video time of the impact (the boom at 19.55) up to the cut to the book
CUTS = [4.20, 8.06, 9.60, 15.40, 18.30, 20.90]          # old times of the hard cuts: never fade across one
FADE_OFF = [(8.55, 9.10), (4.15, 4.60), (5.80, 6.20), (9.55, 10.45), (10.40, 15.70), (18.55, 20.45)]   # v8c: the follow shot (old 9.60-10.45) now has every frame rendered, so it fades between real frames   # fast object moves (falls, the house): a fade would double them
BOOK_SHOT, PUNCH, TITLE_CUT = (20.16, 24.00), 22.45, 24.00
TAIL = (24.00, 26.75)   # v13 (Hub round 2, fix 2): cut back to the fallen chain leading into the book on "The Infinite Domino Effect."
TAIL_STILL = os.path.join(os.environ.get('P1F', '/home/user/p1v10'), 'tail', 'o028000e.jpg')   # v13b
TAIL_OLD = 15.55        # old time of the wide frames it plays (at 1x, 15.55-18.30)   # v11: the book shot's digital camera (push, then punch-in cut)
NB_BLUR = 20.16                                      # v8: the notebook ($500/$70) is never spoken: keep it out of focus
def nb_blur(img, t):
    if t < NB_BLUR or TAIL[0] <= t < TAIL[1]: return img
    from PIL import ImageFilter
    top = img.crop((0, 0, 1080, 470)).filter(ImageFilter.GaussianBlur(40))   # v8b: stronger, the $70 still read through
    m = Image.new('L', (1080, 470), 255); md = ImageDraw.Draw(m)
    for y in range(430, 470): md.line((0, y, 1080, y), fill=int(255 * (470 - y) / 40))
    img.paste(top, (0, 0), m); return img
def ai_early(img, t):           # v8: the AI-voice line from the cut to the author line, before the end card takes it over
    if not (NB_BLUR <= t < END_CARD): return
    a = min(1.0, (t - NB_BLUR) / 0.25)
    ov = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    ai = "Narrated with an AI clone of the author's voice"; w = d.textlength(ai, font=F_SM)
    d.rounded_rectangle((540 - w / 2 - 28, 1272, 540 + w / 2 + 28, 1344), 36, fill=(20, 16, 14, int(215 * a)))   # v13 (fix 7): the same place
    d.text((540, 1308), ai, font=F_SM, fill=(240, 235, 225, int(255 * a)), anchor='mm')                         # as on the end card
    img.alpha_composite(ov)

# ---------------------------------------------------------------- audio: mix, then master to -14 LUFS / -1.0 dBTP
TARGET_I, CEIL_TP = -14.0, -1.0
def loud(path):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    tail = r[r.rindex('Summary:'):]
    I = float(re.search(r'I:\s+(-?[\d.]+) LUFS', tail).group(1))
    TP = float(re.search(r'Peak:\s+(-?[\d.]+) dBFS', tail).group(1))
    return I, TP

def master(mix, out):
    """Gain to the target, then a 4x-oversampled limiter so the TRUE peak stays under the ceiling.
    Only level changes: no EQ, no compression of the voice beyond the peak limiter."""
    gain = 0.0
    for _ in range(6):
        lim = 10 ** ((CEIL_TP - 1.6) / 20)   # v8: more headroom, the AAC encode adds about 0.6 dB of true peak
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mix, '-af',
                        f'volume={gain + 0.0:.2f}dB,aresample=192000,alimiter=limit={lim:.4f}:attack=1:release=50:level=disabled,aresample=48000',
                        '-c:a', 'pcm_f32le', out], check=True)
        I, TP = loud(out)
        if abs(I - TARGET_I) <= 0.2 and TP <= CEIL_TP: break
        gain += TARGET_I - I
    return I, TP, gain


if __name__ == '__main__':
    if sys.argv[1] == '--times':     # the exact scene times (ms) to render: one per video frame in EXACT_WIN
        ms = sorted({exact_ms(float(old_of_new(k / FPS))) for k in range(int(round(END * FPS)))
                     if any(a <= float(old_of_new(k / FPS)) < b for a, b in EXACT_WINS)})
        print(','.join(map(str, ms))); sys.exit(0)
    out = sys.argv[1]
    print('speed range (old s per new s):', speeds())
    hit_times = taps(W + '/taps.wav'); print('taps at', hit_times)
    pad(W + '/pad.wav'); pad_db = PAD_LUFS - loud(W + '/pad.wav')[0]
    mix = W + '/mix.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', NARR, '-i', W + '/taps.wav', '-i', W + '/pad.wav', '-filter_complex',
                    f'[0:a]aresample=48000,adelay={int(A*1000)}:all=1,apad,equalizer=f=5500:t=q:w=1.2:g=-4:enable=\'between(t,8.48,8.80)\'[v];[1:a]volume=0.85[t];[2:a]highpass=f=90,lowpass=f=2600,volume={pad_db:.2f}dB[p];anoisesrc=color=pink:amplitude=0.011:sample_rate=48000:seed=3,highpass=f=120,lowpass=f=3000,atrim=0:{END}[r];'
                    f'[v][t][r][p]amix=inputs=4:normalize=0:duration=first,atrim=0:{END},afade=t=out:st={END-0.3}:d=0.3[a]',
                    '-map', '[a]', '-c:a', 'pcm_f32le', mix], check=True)
    print('mix (before mastering): I %.1f LUFS, TP %.1f dBTP' % loud(mix))
    I, TP, g = master(mix, W + '/master.wav')
    print(f'master: I {I:.1f} LUFS, TP {TP:.1f} dBTP, gain {g:+.1f} dB')
    nframes = int(round(END * FPS))
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920',
                            '-r', str(FPS), '-i', '-', '-i', W + '/master.wav',
                            '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
                            '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-movflags', '+faststart',
                            out], stdin=subprocess.PIPE)
    log = []
    for k in range(nframes):
        t = k / FPS
        o = float(old_of_new(t))
        if t < 3.36:                         # v13b (fresh-eyes v13 hook): open as the envelope slides in and lands (old 1.13 = new 0.33),
            o = 0.80 + t * (4.18 - 0.80) / 3.36   # every frame rendered; after old 1.2 take the nearest exact-time frame (slow creep)
            if o >= 1.2:
                o = min(_LETTER_MS, key=lambda m: abs(m / 1000 - o)) / 1000
        if TAIL[0] <= t < TAIL[1]:           # v13 (fix 2): the tail plays the wide's frames (fallen chain into the book) at 1x
            o = TAIL_OLD + (t - TAIL[0])
        path, kind = source(o)
        if TAIL[0] <= t < TAIL[1]:           # v13b: the tail is a still of the END state (house gone, chain flat, book down),
            path, kind = TAIL_STILL, 'exact' # rendered with the wide camera at 28.0 s (IDH_FORCE_CAM=wide); the scene is static there
        img = Image.open(path).convert('RGB')
        sp = float(old_of_new(t + 0.5 / FPS) - old_of_new(t - 0.5 / FPS)) * FPS   # old s per new s
        fr = o * FPS - int(o * FPS)
        if (kind != 'exact' and sp < 0.85 and o >= LETTER_END and 0.15 < fr < 0.85 and not any(a <= o <= b for a, b in FADE_OFF)
                and not any((o < c and (int(o * FPS) + 1) / FPS > c - 1.9 / FPS) or c <= o < c + 2 / FPS for c in CUTS)):   # v8d: fade right up to the last frame before a cut, never across it
            p2, k2 = source((int(o * FPS) + 1) / FPS); p1, _ = source(int(o * FPS) / FPS)
            if p2 != p1:            # v8: a slow creep shows each frame 2-3 times (stutter): cross-fade the two neighbours
                img = Image.blend(Image.open(p1).convert('RGB'), Image.open(p2).convert('RGB'), fr); kind += '+fade'
        img = nb_hide(img, path)             # v13b (fresh-eyes v13b nit 1): the notebook's $500/$70 is half-legible in both wides: blur it
        bn = os.path.basename(path)
        fno = int(bn[1:5]) if bn.startswith('f') else (int(int(bn[1:7]) * FPS / 1000) + 1 if bn.startswith('o') else int(bn[1:6]))
        if int(WIDE[0] * FPS + 0.5) + 1 <= fno < int(WIDE[1] * FPS + 0.5) + 1:   # by the frame's own shot, not the remapped time
            kind += '+wide'                  # v6: no grade/push-in needed
            # v13 (Hub round 2, fix 5): 7 % tighter, framed low, so the ceiling lamp is fully out of the wide
            z, cy = 1.12, 1220; w_, h_ = 1080 / z, 1920 / z   # v13b: 12 %, the lamp rim was still in at 15.07-15.40 s
            img = img.resize((1080, 1920), Image.LANCZOS, box=(540 - w_ / 2, cy - cy / z, 540 + w_ / 2, cy - cy / z + h_))
        if TAIL[0] <= t < TAIL[1]:           # the tail: a slow push toward the book
            u = (t - TAIL[0]) / (TAIL[1] - TAIL[0]); z = 1.12 + 0.16 * (1 - (1 - u) ** 1.6); cx, cy = 700, 1500   # v13b: new end angle; anchored low so FIRST HOME rises clear of the captions
            w_, h_ = 1080 / z, 1920 / z; l_ = min(max(cx - cx / z, 0), 1080 - w_); t_ = min(max(cy - cy / z, 0), 1920 - h_)
            img = img.resize((1080, 1920), Image.LANCZOS, box=(l_, t_, l_ + w_, t_ + h_)); kind += '+tail'
        if 19.61 <= t < JUMP:                # v13b: lift the landed house (the hold read dark, 88/255): eases up over the drop-in
            from PIL import ImageEnhance
            img = ImageEnhance.Brightness(img).enhance(1.0 + 0.30 * min(1.0, (t - 19.61) / 0.21)); kind += '+lift'
        if t < 3.36:                         # v13b: the envelope slides in and lands (0-0.33 s, real frames), then a slow push
            z = 1.0 + 0.04 * (1 - (1 - max(0.0, t - 0.33) / 3.03) ** 1.6) if t > 0.33 else 1.0
            w_, h_ = 1080 / z, 1920 / z; cx, cy = 560, 1000   # centred on OPEN IMMEDIATELY, which stays whole
            l_ = min(max(cx - w_ / 2, 0), 1080 - w_); t_ = min(max(cy - h_ / 2, 0), 1920 - h_)
            img = img.resize((1080, 1920), Image.LANCZOS, box=(l_, t_, l_ + w_, t_ + h_))
        elif ROW_PUNCH[0] <= t < ROW_PUNCH[1]:   # v13b (fresh-eyes v13 nit 3): a hard punch-in cut onto the two bills on "I know I owe it"
            u = (t - ROW_PUNCH[0]) / (ROW_PUNCH[1] - ROW_PUNCH[0]); z = 1.22 + 0.04 * u
            w_, h_ = 1080 / z, 1920 / z; cx, cy = ROW_PUNCH[2], ROW_PUNCH[3]
            l_ = min(max(cx - w_ / 2, 0), 1080 - w_); t_ = min(max(cy - h_ / 2, 0), 1920 - h_)
            img = img.resize((1080, 1920), Image.LANCZOS, box=(l_, t_, l_ + w_, t_ + h_)); kind += '+rowpunch'
        elif t >= END_CARD:                  # v9: a hard cut into the end card (a tighter frame on the title, still pushing in),
            u = (t - END_CARD) / (END - END_CARD); z = 1.18 + 0.06 * u   # so it reads as its own short shot (reel_check: end card < 4 s, moving)
            cy = 500; w_, h_ = 1080 / z, 1920 / z   # zoom about y 500: the title moves down, clear of the plate
            img = img.resize((1080, 1920), Image.LANCZOS, box=(540 - w_ / 2, cy - cy / z, 540 + w_ / 2, cy - cy / z + h_))
            from PIL import ImageEnhance; img = ImageEnhance.Brightness(img).enhance(0.58)   # the end card is its own shot: the cover dimmed under the plate (a clear cut)
        elif BOOK_SHOT[0] <= t < BOOK_SHOT[1]:   # v11 (fresh-eyes v10 nit 2): the cover close-up was 6.9 s nearly still
            if t < PUNCH:                    # a slow push toward the cover, then a hard punch-in cut to the title on "and I wrote the book"
                u = (t - BOOK_SHOT[0]) / (PUNCH - BOOK_SHOT[0]); z = 1.0 + 0.10 * u; cy = 900
            elif t < TITLE_CUT:              # the title, close
                u = (t - PUNCH) / (TITLE_CUT - PUNCH); z = 1.30 + 0.05 * u; cy = 800
            else:                            # v12: cut back to the whole cover (author name in frame) on "The Infinite Domino Effect."
                u = (t - TITLE_CUT) / (BOOK_SHOT[1] - TITLE_CUT); z = 1.02 + 0.10 * (1 - (1 - u) ** 1.5); cy = 960
            w_, h_ = 1080 / z, 1920 / z
            img = img.resize((1080, 1920), Image.LANCZOS, box=(540 - w_ / 2, cy - cy / z, 540 + w_ / 2, cy - cy / z + h_))
            kind += '+push'
        if LAND_PUSH[0] <= t < LAND_PUSH[1]:   # v12b (fresh-eyes v12 nit 1): push in on the house as it drops and lands
            u = (t - LAND_PUSH[0]) / (LAND_PUSH[1] - LAND_PUSH[0]); z = 1.0 + 0.32 * (1 - (1 - u) ** 2)
            cx, cy = 790, 900; w_, h_ = 1080 / z, 1920 / z
            l_ = min(max(cx - cx / z, 0), 1080 - w_); t_ = min(max(cy - cy / z, 0), 1920 - h_)
            img = img.resize((1080, 1920), Image.LANCZOS, box=(l_, t_, l_ + w_, t_ + h_)); kind += '+landpush'
        if JOLT[0] <= t < JOLT[1]:           # v10: the punch line's impact in the picture: the house hits the floor
            u = t - JOLT[0]; amp = math.exp(-u * 11)   # off the table edge and the camera jolts (decaying shake + a zoom kick)
            dy = 26 * amp * math.cos(2 * math.pi * 13 * u); dx = 10 * amp * math.sin(2 * math.pi * 9 * u)
            z = 1 + 0.05 * amp; w_, h_ = 1080 / z, 1920 / z
            img = img.resize((1080, 1920), Image.LANCZOS, box=((1080 - w_) / 2 + dx, (1920 - h_) / 2 + dy, (1080 + w_) / 2 + dx, (1920 + h_) / 2 + dy))
            kind += '+jolt'
        img = nb_blur(img, t).convert('RGBA')
        caption(img, t); ai_early(img, t); endcard(img, t)
        enc.stdin.write(img.convert('RGB').tobytes())
        log.append((k, round(t, 3), round(o, 3), os.path.basename(path), kind))
    enc.stdin.close(); enc.wait()
    for _ in range(4):          # v8c: the true peak is measured on the AAC file itself; trim the audio until it is under the ceiling
        I_, TP_ = loud(out)
        print(f'final file: I {I_:.1f} LUFS, TP {TP_:.1f} dBTP')
        if TP_ <= CEIL_TP - 0.3: break
        tmp = out + '.tmp.mp4'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out, '-i', W + '/master.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                        '-af', f'volume={CEIL_TP - 0.5 - TP_:.2f}dB', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-movflags', '+faststart', tmp], check=True)
        os.replace(tmp, out)
    json.dump(log, open(W + '/framelog.json', 'w'))
    print('frames', nframes, 'full-rate frames used', sum(1 for l in log if l[4].startswith('full')))

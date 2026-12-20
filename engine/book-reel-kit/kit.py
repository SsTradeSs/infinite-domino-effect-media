"""Book reel kit (DEV-36): start every Infinite Domino Effect reel here, so each one is wired the same way
the first time. Adapted from RYC's reel kit (DEV-35, ryc-store content/system/story3d/kit) for the book:
the Domino House scene, the money-content guardrails, Sam's cloned voice, the disclaimer plate.

    python kit.py new KEY --title "Open Immediately" --chapter "Ch 3" [--idea 4]
        makes the episode's Engine folder (facts.md, direction-card.md, screen-text.md, post-copy.md,
        fresh-eyes.json) in $IDE_WORK/KEY/engine (default /mnt/project-files/videos/wave4/KEY/engine: kept
        out of the public repo) and adds a stub episode to tools/domino-house/episodes.json.
    python kit.py build KEY
        episodes.json is the ONE source: writes the story table on the direction card and the narration
        into screen-text.md.
    python kit.py lint KEY
        the script-level gates (no video yet): story covers every word, hook, approved quotes only,
        no advice words, every number in the facts file, disclaimer line (AI-voice line in the post copy only, never on screen), direction card filled.
    python kit.py master MIX.wav OUT.wav
        the loudness preset (loudness.json): -14 LUFS integrated, true peak <= -1.0 dBTP.
    python kit.py gates KEY --video final.mp4
        lint + video checks: loudness on the final file, ghosting in the first 1.5 s, dim shots, static
        holds, disclaimer plate + AI plate on screen, end card under 4 s, contact sheet and opening strip,
        prerequisites (copy check, fresh-eyes 4+ with Sam's four areas). Writes GATES.md: one block for DEV-8.
    python kit.py check-video final.mp4
        only the video checks (for any reel, e.g. pilot 1 v4 vs v5).
    python kit.py lessons [--file LESSONS.md]
        every LESSONS.md line that applies to book reels.

Exit codes: 0 = pass / ready, 1 = something failed or is missing. Nothing here posts, publishes or spends.
"""
import argparse, datetime, json, os, re, subprocess, sys

KIT = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(KIT))
HOUSE = os.path.join(REPO, 'tools', 'domino-house')
EPISODES = os.path.join(HOUSE, 'episodes.json')
WORK = os.environ.get('IDE_WORK') or ('/mnt/project-files/videos/wave4' if os.path.isdir('/mnt/project-files/videos/wave4')
                                      else os.path.join(KIT, 'work'))
BOOK = os.environ.get('IDE_BOOK', '/mnt/project-files/book')
LESSONS_DEFAULT = [r'C:\Users\sam\Engine\lessons\LESSONS.md', os.path.join(KIT, 'LESSONS_BOOK.md')]
LOUD = json.load(open(os.path.join(KIT, 'loudness.json'), encoding='utf-8'))
sys.path.insert(0, KIT)
import plates  # noqa: E402

FPS = 30
GHOST_WINDOW = 1.5          # Hub send-back, Dec 17: blended frames in the first 1.5 s
GHOST_MOTION, GHOST_RATIO = 1.5, 0.30
DIM_FAIL, DIM_REL = 80.0, 0.75   # shot mean luma (0-255) under 80 fails; under 75% of the median shot is a LOOK
FROZEN, BARELY, HOLD_MAX = 0.10, 0.25, 1.5
END_MAX = 4.0               # RULEBOOK 4: end card under 4 s, with motion
ADVICE = [r'\byou should\b', r'\byou need to\b', r'\byou must\b', r'\byou have to\b', r'\binvest in\b', r'\bguarantee',
          r'#1\b', r'\bthe best way\b', r'\balways pay\b', r'\bnever pay\b', r'\bget out of debt fast\b',
          r'(?<!not )\bfinancial advice\b', r'\brisk[- ]free\b']
DISCLAIM = re.compile(r'education,? not financial advice', re.I)
AI_LINE = re.compile(r'AI (clone|version) of (my|the author.?s)( own)? voice', re.I)


def jload(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def jdump(p, d):
    with open(p, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(d, f, indent=2, ensure_ascii=False)
        f.write('\n')


def read(p):
    return open(p, encoding='utf-8').read() if os.path.exists(p) else ''


def paths(key):
    d = os.path.join(WORK, key, 'engine')
    return dict(dir=d, facts=os.path.join(d, 'facts.md'), card=os.path.join(d, 'direction-card.md'),
                screen=os.path.join(d, 'screen-text.md'), post=os.path.join(d, 'post-copy.md'),
                review=os.path.join(d, 'fresh-eyes.json'), copy=os.path.join(d, 'copy-check-output.md'),
                gates=os.path.join(d, 'GATES.md'))


def episodes():
    return jload(EPISODES)


# ---------------------------------------------------------------- new / build
def cmd_new(a):
    p = paths(a.key)
    if os.path.exists(p['card']) and not a.force:
        sys.exit(f'{p["card"]} exists (use --force to overwrite the kit files)')
    os.makedirs(p['dir'], exist_ok=True)
    today = datetime.date.today().isoformat()
    fill = lambda t: t.replace('<key>', a.key).replace('<title>', a.title).replace('<today>', today)
    for name, dst in (('facts.md', 'facts'), ('direction-card.md', 'card'), ('screen-text.md', 'screen'), ('post-copy.md', 'post')):
        open(p[dst], 'w', encoding='utf-8', newline='\n').write(fill(read(os.path.join(KIT, 'templates', name))))
    rv = jload(os.path.join(KIT, 'templates', 'fresh_eyes.json')); rv['episode'] = a.key
    jdump(p['review'], rv)
    E = episodes()
    if a.key not in E:
        E[a.key] = {'title': a.title, 'chapter': a.chapter, 'idea': a.idea, 'length': 0.0,
                    'say': 'Replace with the voiced script, word for word (voice it FIRST with nat/cont.py, then time the story to it).',
                    'note': f'Started from the book reel kit {today}.', 'beats': {}, 'story': []}
        jdump(EPISODES, E)
        print(f'added stub episode "{a.key}" to {os.path.relpath(EPISODES, REPO)}')
    print('made', *(p[k] for k in ('facts', 'card', 'screen', 'post', 'review')), sep='\n  ')
    print('\nOrder (RULEBOOK 2): facts -> direction card (Sam OK) -> script + copy check -> voice (lineqc) -> story list'
          ' -> storycheck -> render via gpuq -> compose with plates.py + kit.py master -> kit.py gates -> fresh-eyes -> Hub')


def story_table(ep):
    rows = ['| At (s) | Narration | What happens on screen | Action |', '|---|---|---|---|']
    for e in sorted(ep.get('story', []), key=lambda e: e['at']):
        rows.append(f'| {e["at"]:.2f} | "{e.get("say", "")}" | {e.get("what", "").replace("|", "/")} | {e.get("do", "")} |')
    return '\n'.join(rows)


def cmd_build(a):
    p, ep = paths(a.key), episodes().get(a.key)
    if not ep:
        sys.exit(f'no episode {a.key} in episodes.json')
    t = read(p['card'])
    if t:
        t = re.sub(r'(<!-- story:start -->\n).*?(\n<!-- story:end -->)', lambda m: m.group(1) + story_table(ep) + m.group(2), t, flags=re.S)
        open(p['card'], 'w', encoding='utf-8', newline='\n').write(t)
    s = read(p['screen'])
    if s:
        s = re.sub(r'(## Narration \(= word captions\), as spoken\n).*?(\n\n## )', lambda m: m.group(1) + ep['say'] + m.group(2), s, flags=re.S)
        open(p['screen'], 'w', encoding='utf-8', newline='\n').write(s)
    print(f'built {a.key}: {len(ep.get("story", []))} story developments on the direction card; narration copied to screen-text.md')


# ---------------------------------------------------------------- lint (script level, no video)
def norm_q(s):
    return ' '.join(s.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"').split()).strip(' .').lower()


def approved_quotes():
    t = read(os.path.join(BOOK, 'theme-map.md'))
    part = t.split('## Approved quotes', 1)[-1]
    return [norm_q(q) for q in re.findall(r'^- "(.+?)" \(', part, re.M)]


def quoted(text):
    return [m.group(1) or m.group(2) for m in re.finditer(r'“([^”]{12,})”|"([^"\n]{12,})"', text)]


def numbers(text):
    return sorted(set(re.findall(r'\$\s?\d[\d,]*(?:\.\d+)?k?|\d[\d,]*(?:\.\d+)?%', text)))


def body(md):
    """Post copy between the --- rules (what is posted), else the whole file."""
    parts = md.split('\n---\n')
    return parts[1] if len(parts) >= 3 else md


def lint(key):
    R, p = [], paths(key)
    add = lambda r, n, d: R.append((r, n, d))
    ep = episodes().get(key)
    if not ep:
        add('FAIL', 'episode', f'{key} not in tools/domino-house/episodes.json (run kit.py new)')
        return R
    say = ep.get('say', '')
    if 'Replace with' in say or not say.strip():
        add('FAIL', 'script', 'episodes.json "say" still holds starter text')
    # 1. 3D storytelling: every narration word covered by an on-screen development (Sam, Dec 16)
    r = subprocess.run([sys.executable, os.path.join(HOUSE, 'storycheck.py'), key], capture_output=True, text=True)
    out = (r.stdout + r.stderr).strip().splitlines()
    add('PASS' if r.returncode == 0 else 'FAIL', '3D storytelling (storycheck)', out[-1] if out else 'no output')
    # 2. hook: frame 1 moves and opens on the conflict, never a bare date or place (LESSONS Dec 17)
    story = sorted(ep.get('story', []), key=lambda e: e['at'])
    first = re.split(r'(?<=[.!?])\s', say.strip())[0] if say else ''
    bare = bool(re.fullmatch(r"\s*(\d{4}|[A-Z][\w']+)[.!]?\s*", first))
    ok = bool(story) and story[0]['at'] <= 0.05 and not bare
    add('PASS' if ok else 'FAIL', 'hook', f'opens at 0 s on "{first[:60]}"' if ok else
        'first story development must be at 0 s and the first line must not be a bare date or place')
    # 3. book quotes: approved list only, word for word (Sam, Dec 16)
    texts = {'narration': say, 'screen text': read(p['screen']), 'post copy': body(read(p['post']))}
    appr = approved_quotes()
    if not appr:
        add('MISSING', 'approved quotes', f'no approved list found at {BOOK}/theme-map.md')
    else:
        bad = [q for k, t in texts.items() for q in quoted(t) if '<' not in q and norm_q(q) not in appr
               and not any(norm_q(q) in a for a in appr)]
        add('FAIL' if bad else 'PASS', 'approved quotes only', ('not on the approved list (word for word): ' + ' / '.join(bad[:4]))
            if bad else f'{sum(len(quoted(t)) for t in texts.values())} quoted line(s), all on the approved list')
    # 4. education, not advice
    hits = [f'{k}: "{m.group(0)}"' for k, t in texts.items() for rx in ADVICE for m in re.finditer(rx, t, re.I)]
    add('FAIL' if hits else 'PASS', 'no advice words', ('advice/promise words: ' + ', '.join(hits[:8])) if hits else 'no "you should", "#1", guarantees')
    # 5. every number has a source in facts.md
    facts = read(p['facts'])
    nums = sorted(set(n for t in texts.values() for n in numbers(t)))
    missing = [n for n in nums if n.replace(' ', '') not in facts.replace(' ', '')]
    add('FAIL' if missing else 'PASS', 'numbers in the facts file', f'not in facts.md: {missing}' if missing
        else f'{len(nums)} number(s), all in facts.md')
    # 6. facts file filled, with dates
    placeholders = len(re.findall(r'<[a-z][^>]{2,}>', facts))
    dated = re.search(r'\d{4}-\d{2}-\d{2}|(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* \d{1,2}, \d{4}', facts)
    add('PASS' if facts and not placeholders and dated else 'MISSING', 'facts file',
        f'{p["facts"]}: filled and dated' if facts and not placeholders and dated
        else f'{p["facts"]}: {"missing" if not facts else str(placeholders) + " placeholder(s) left" if placeholders else "no date checked"}')
    # 7. money guardrails in the post copy
    post = body(read(p['post']))
    probs = [n for n, rx in (('"Education, not financial advice"', DISCLAIM), ('AI-voice line', AI_LINE)) if not rx.search(post)]
    add('FAIL' if probs else 'PASS', 'post copy guardrails', f'post copy lacks {", ".join(probs)}' if probs else 'not-advice line + AI-voice line present')
    # 8. direction card filled, Adopt/Adapt/Improve with a number, Sam OK
    card = read(p['card'])
    ph = len(re.findall(r'<[a-z][^>]{2,}>', card))
    aai = all(re.search(rf'^- \**{w}', card, re.M) for w in ('Adopt', 'Adapt', 'Improve'))
    imp = re.search(r'^- \**Improve.*\d', card, re.M)
    sam = re.search(r'Sam OK(?!: needs Sam)|Sam OK.d', card)
    st = 'PASS' if card and not ph and aai and imp and sam else ('FAIL' if card and ph else 'MISSING')
    add(st, 'direction card', f'{p["card"]}: ' + ('filled, Adopt/Adapt/Improve with a number, Sam OK' if st == 'PASS' else
        '; '.join(x for x, bad in ((f'{ph} placeholder(s) left', ph), ('Adopt/Adapt/Improve lines missing', not aai),
                                    ('Improve has no number', not imp), ("Sam's OK not recorded", not sam), ('missing', not card)) if bad)))
    return R


def cmd_lint(a):
    R = lint(a.key)
    show(R)
    return 0 if all(r in ('PASS', 'LOOK') for r, _, _ in R) else 1


# ---------------------------------------------------------------- loudness preset
def loud(path):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-map', '0:a:0', '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    if 'Summary:' not in r:
        return None, None
    tail = r[r.rindex('Summary:'):]
    return (float(re.search(r'I:\s+(-?[\d.]+) LUFS', tail).group(1)),
            float(re.search(r'Peak:\s+(-?[\d.]+) dBFS', tail).group(1)))


def master(mix, out):
    """Gain to -14 LUFS, then a 4x-oversampled limiter so the TRUE peak stays under -1.0 dBTP. Level only."""
    target, ceil = LOUD['integrated_lufs'], LOUD['true_peak_max_dbtp']
    lim = 10 ** (LOUD['limiter_ceiling_dbtp'] / 20)
    gain, I, TP = 0.0, None, None
    for _ in range(6):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mix, '-af',
                        f'volume={gain:.2f}dB,aresample={LOUD["oversample_hz"]},alimiter=limit={lim:.4f}:attack=1:release=50:level=disabled,'
                        f'aresample={LOUD["sample_rate"]}', '-c:a', 'pcm_f32le', out], check=True)
        I, TP = loud(out)
        if abs(I - target) <= LOUD['master_tolerance'] and TP <= ceil:
            break
        gain += target - I
    return I, TP, gain


def cmd_master(a):
    I, TP, g = master(a.mix, a.out)
    print(f'master: {I:.1f} LUFS, true peak {TP:.1f} dBTP (gain {g:+.1f} dB) -> {a.out}')
    print('Re-measure the final MP4 with kit.py check-video: AAC can add peak.')
    return 0 if TP <= LOUD['true_peak_max_dbtp'] else 1


# ---------------------------------------------------------------- video checks
def gray(video, w=90, h=160, t=None):
    import numpy as np
    cmd = ['ffmpeg', '-v', 'error'] + (['-t', str(t)] if t else []) + ['-i', video, '-vf', f'scale={w}:{h},format=gray', '-f', 'rawvideo', '-']
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.float32)


def ghosts(fr, lo=0, hi=None):
    """A blended (ghosted) frame sits halfway between its neighbours while the picture moves:
    |f - (prev+next)/2| is small next to |next - prev|. Real renders score about 0.5; minterpolate blends 0.1-0.25."""
    import numpy as np
    out = []
    hi = len(fr) - 1 if hi is None else min(hi, len(fr) - 1)
    for k in range(max(1, lo), hi):
        p, c, n = fr[k - 1], fr[k], fr[k + 1]
        mot = float(np.abs(n - p).mean())
        if mot >= GHOST_MOTION:
            r = float(np.abs(c - (p + n) / 2).mean()) / mot
            if r <= GHOST_RATIO:
                out.append((round(k / FPS, 3), round(r, 2)))
    return out


def video_checks(video, outdir):
    import numpy as np
    R = []
    add = lambda r, n, d: R.append((r, n, d))
    os.makedirs(outdir, exist_ok=True)
    # 1. loudness on the final file
    I, TP = loud(video)
    if I is None:
        add('FAIL', 'loudness', 'no audio stream measured')
    else:
        ok = abs(I - LOUD['integrated_lufs']) <= LOUD['integrated_tolerance'] and TP <= LOUD['true_peak_max_dbtp']
        add('PASS' if ok else 'FAIL', 'loudness (-14 LUFS, TP <= -1.0 dBTP)', f'{I:.1f} LUFS integrated, true peak {TP:.1f} dBTP'
            + ('' if ok else ' (master with kit.py master)'))
    # 2. ghosting in the opening (180x320 is enough to see a double image)
    fo = gray(video, 180, 320, t=GHOST_WINDOW + 0.2)
    g = ghosts(fo, 0, int(GHOST_WINDOW * FPS) + 1)
    add('FAIL' if g else 'PASS', f'ghosting, first {GHOST_WINDOW} s', (f'{len(g)} blended frame(s) at (s, ratio): {g[:8]}; use frames rendered '
        'at full rate there, never minterpolate the opening') if g else f'0 blended frames in 0-{GHOST_WINDOW} s')
    fr = gray(video)
    gl = ghosts(fr, int(GHOST_WINDOW * FPS) + 1)
    if gl:
        add('LOOK', 'ghosting, rest of the video', f'{len(gl)} possible blended frame(s) after {GHOST_WINDOW} s, first at {gl[0][0]} s: '
            'look at them (never minterpolate across cuts or fast moves)')
    # 3. dim shots: split at cuts, mean luma per shot
    d = np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2))
    cuts = [0] + [i + 1 for i, x in enumerate(d) if x > 20] + [len(fr)]
    shots = [(a, b, float(fr[a:b].mean())) for a, b in zip(cuts, cuts[1:]) if b - a >= 6]
    med = float(np.median([m for _, _, m in shots])) if shots else 0
    dim = [(round(a / FPS, 2), round(b / FPS, 2), round(m)) for a, b, m in shots if m < DIM_FAIL]
    rel = [(round(a / FPS, 2), round(b / FPS, 2), round(m)) for a, b, m in shots if DIM_FAIL <= m < DIM_REL * med]
    add('FAIL' if dim else 'PASS', 'dim shots', (f'shot(s) under {DIM_FAIL:.0f}/255 mean (start, end, luma): {dim}; light or grade the shot '
        'per source frame') if dim else f'{len(shots)} shots, darkest {min(m for _, _, m in shots):.0f}/255 (median {med:.0f})')
    if rel:
        add('LOOK', 'darker than the rest', f'under {int(DIM_REL * 100)}% of the median shot: {rel}')
    # 4. static holds (Sam's reel bar: none over 1.5 s); captions (rows 100-120 of 160) don't count as motion
    m = np.ones(fr.shape[1], bool); m[100:120] = False
    dm = np.abs(np.diff(fr[:, m], axis=0)).mean(axis=(1, 2))
    def runs(th):
        out, k0 = [], None
        for i, s in enumerate(list(dm < th) + [False]):
            if s and k0 is None:
                k0 = i
            elif not s and k0 is not None:
                if (i - k0) / FPS > HOLD_MAX:
                    out.append((round(k0 / FPS, 2), round((i - k0) / FPS, 2)))
                k0 = None
        return out
    frozen, barely = runs(FROZEN), runs(BARELY)
    add('FAIL' if frozen else 'PASS', 'static holds', f'frozen over {HOLD_MAX} s at (start, length): {frozen}' if frozen else 'no frozen hold over 1.5 s')
    if barely:
        add('LOOK', 'barely moving', f'slow creep only (start, length): {barely}; Sam\'s bar wants an effect on every beat')
    # 5. disclaimer plate + AI plate on screen at the end, and end card length
    full = gray(video, 1080 // 4, 1920 // 4)
    box = tuple(int(v) for v in os.environ['KIT_PLATE_BOX'].split(',')) if os.environ.get('KIT_PLATE_BOX') else plates.PLATE_BOX
    x0, y0, x1, y1 = (v // 4 for v in box)   # KIT_PLATE_BOX=x0,y0,x1,y1 for a piece with its own (e.g. compact) plate
    ay0, ay1 = (v // 4 for v in plates.AI_Y)
    plate = full[:, y0 + 3:y1 - 3, x0 + 3:x1 - 3]
    pm, ps = plate.mean(axis=(1, 2)), plate.std(axis=(1, 2))
    on = (pm < 70) & (ps > 25)          # dark plate with text on it
    k = len(on)
    while k > 0 and on[k - 1]:
        k -= 1
    tail = (len(on) - k) / FPS
    ai = full[-1, ay0 + 2:ay1 - 2, 85:185]
    around = full[-1, ay0 - 22:ay0 - 4, 85:185]          # the picture just above the AI plate
    ai_ok = (ai.mean() < 110 and ai.mean() < around.mean() - 30 and ai.std() > 20) or (ai.mean() < 60 and ai.std() > 20)
    add('PASS' if tail >= 1.0 else 'FAIL', 'disclaimer plate', f'dark plate with text for the last {tail:.2f} s (plates.PLATE_BOX)' if tail >= 1.0
        else 'no dark disclaimer plate at the end: compose with plates.end_plate')
    # Sam, Dec 20: "none of the videos should display that at all" -> the AI-voice line must NOT be on screen
    # (the disclosure lives in the post copy, checked above, and the platforms' AI labels)
    add('FAIL' if ai_ok else 'PASS', 'no AI-voice line on screen', 'an AI-voice plate shows at y 1282-1338: Sam does not want it in any IDE video' if ai_ok else 'no AI-voice line on screen (Sam, Dec 20); disclosure is in the post copy')
    if tail >= 1.0:
        add('PASS' if tail <= END_MAX else 'FAIL', 'end card length', f'{tail:.2f} s (under {END_MAX:.0f} s)')
    # 6. sheets to look at
    sheet, strip = os.path.join(outdir, 'contact_sheet.jpg'), os.path.join(outdir, 'opening_strip.jpg')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', video, '-vf', 'fps=2,scale=135:-1,tile=10x6', '-frames:v', '1', sheet])
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-t', '1.5', '-i', video, '-vf', 'scale=216:-1,tile=9x5', '-frames:v', '1', strip])
    add('LOOK', 'contact sheet', f'{sheet}: one frame every 0.5 s; labels readable at phone size, nothing outside y 270-1370')
    add('LOOK', 'opening strip', f'{strip}: every frame of 0-1.5 s, no double images')
    return R


def cmd_check_video(a):
    R = video_checks(a.video, a.out or os.path.splitext(a.video)[0] + '_kit')
    show(R)
    return 0 if all(r in ('PASS', 'LOOK') for r, _, _ in R) else 1


# ---------------------------------------------------------------- lessons
def lessons_file(f=None):
    for c in ([f] if f else LESSONS_DEFAULT):
        if c and os.path.exists(c):
            return c
    return None


def book_lessons(f=None):
    src = lessons_file(f)
    out = []
    if src:
        for l in open(src, encoding='utf-8'):
            x = [s.strip() for s in l.split('|')]
            if len(x) >= 7 and re.match(r'\d{4}-\d{2}-\d{2}', x[0]) and (
                    (x[1] in ('Infinite Domino Effect', 'ALL') and x[4] in ('reel', 'copy', 'ALL')) or (x[4] == 'reel')):
                out.append(l.strip())
    return src, out


def cmd_lessons(a):
    src, ls = book_lessons(a.file)
    if not src:
        sys.exit('no LESSONS.md found')
    print(f'{len(ls)} lessons for book reels from {src}:')
    print('\n'.join(ls))


# ---------------------------------------------------------------- gates
def show(R):
    w = max(len(n) for _, n, _ in R)
    for r, n, d in R:
        print(f'{r:7} {n:<{w}}  {d}')


def cmd_gates(a):
    p = paths(a.key)
    R = lint(a.key)
    if a.video:
        if not os.path.exists(a.video):
            sys.exit(f'no video at {a.video}')
        R += video_checks(a.video, p['dir'])
    else:
        R.append(('MISSING', 'video checks', 'pass --video final.mp4 once composed'))
    R.append(('PASS' if os.path.exists(p['copy']) else 'MISSING', 'copy check output',
              p['copy'] if os.path.exists(p['copy']) else f'a separate Claude writes {p["copy"]} (WD copy-check.md rules)'))
    if os.path.exists(p['review']):
        rv = jload(p['review'])
        sc = list(rv.get('scores', {}).values())
        fa = [rv.get('four_areas', {}).get(k) for k in ('visual_impact', 'effort', 'efficiency', 'creativity')]
        for name, vals in (('fresh-eyes areas', sc), ("Sam's four areas", fa)):
            if not vals or any(not isinstance(v, (int, float)) for v in vals):
                R.append(('MISSING', name, 'a separate Claude fills fresh-eyes.json after watching the video'))
            else:
                avg = sum(vals) / len(vals)
                ok = min(vals) >= 4 and avg >= 4.5
                R.append(('PASS' if ok else 'FAIL', name, f'{vals}, average {avg:.2f} (each 4+, average 4.5+)'))
    else:
        R.append(('MISSING', 'fresh-eyes', f'{p["review"]} missing'))
    src, ls = book_lessons(a.lessons)
    newest = (ls[-1].split('|')[0].strip() + ' ' + ls[-1].split('|')[5].strip()[:70]) if ls else 'none found'
    ready = all(r in ('PASS', 'LOOK') for r, _, _ in R)
    now = datetime.datetime.now().strftime('%Y-%m-%d %H:%M')
    block = [f'**Book reel kit gates: {a.key}** ({now}, video {os.path.basename(a.video) if a.video else "none"})', '',
             '| # | Gate | Result | Detail |', '|---|---|---|---|']
    block += [f'| {i} | {n} | {r} | {str(d).replace("|", "/")[:260]} |' for i, (r, n, d) in enumerate(R, 1)]
    block += ['', f'Lessons read: {len(ls)} (from {src or "-"}); newest: {newest}',
              'Hand checks still owed: labels readable at phone size; captions clear of props; the narration is Sam\'s cloned voice '
              '(lineqc report attached); numbers re-checked on post day; this episode has its own look.', '',
              '**READY FOR HUB REVIEW**' if ready else '**NOT READY**: fix every FAIL, supply every MISSING, then run again.']
    text = '\n'.join(block)
    os.makedirs(p['dir'], exist_ok=True)
    open(p['gates'], 'w', encoding='utf-8', newline='\n').write(text + '\n')
    print(text)
    print(f'\nwrote {p["gates"]}')
    return 0 if ready else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest='cmd', required=True)
    n = sp.add_parser('new'); n.add_argument('key'); n.add_argument('--title', required=True); n.add_argument('--chapter', required=True)
    n.add_argument('--idea', type=int); n.add_argument('--force', action='store_true')
    b = sp.add_parser('build'); b.add_argument('key')
    li = sp.add_parser('lint'); li.add_argument('key')
    m = sp.add_parser('master'); m.add_argument('mix'); m.add_argument('out')
    g = sp.add_parser('gates'); g.add_argument('key'); g.add_argument('--video'); g.add_argument('--lessons')
    c = sp.add_parser('check-video'); c.add_argument('video'); c.add_argument('--out')
    l = sp.add_parser('lessons'); l.add_argument('--file')
    a = ap.parse_args()
    return {'new': cmd_new, 'build': cmd_build, 'lint': cmd_lint, 'master': cmd_master, 'gates': cmd_gates,
            'check-video': cmd_check_video, 'lessons': cmd_lessons}[a.cmd](a) or 0


if __name__ == '__main__':
    sys.exit(main())

"""Time one continuous Higgsfield take against a Reel spec (layer 3, reel.py).

    python3 voices/align.py specs_reel <key> raw.mp3 [dj]

1. Polishes the whole take (voice_polish.py, DJ chain) -> voices/takes/<key>.wav (24 kHz mono).
2. Transcribes it with word timestamps (faster-whisper) and aligns the words to each beat's `say`.
3. Writes voices/takes/<key>.json: beats [{start, end}] (seconds into the take) + words for captions.
Prints each beat's transcript so a missing or garbled word is visible.
"""
import difflib, importlib, json, os, re, sys, tempfile
import numpy as np, soundfile as sf, librosa
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE); sys.path.insert(0, ROOT)
from voice_polish import polish

def norm(w):
    w = re.sub(r"[^a-z0-9']", '', w.lower().replace('’', "'"))
    return 'because' if w in ("'cause", 'cause', "cause'") else w

def words(s):
    return [norm(w) for w in re.split(r"[\s\-—]+", s) if norm(w)]

def main(specs_name, key, raw, voice='dj'):
    beats = importlib.import_module(specs_name).V[key][1]
    out = os.path.join(HERE, 'takes'); os.makedirs(out, exist_ok=True)
    wav = os.path.join(out, key + '.wav')
    with tempfile.TemporaryDirectory() as tmp:
        pol = os.path.join(tmp, 'pol.wav'); polish(voice, raw, pol)
        y, sr = librosa.load(pol, sr=24000, mono=True)
    nz = np.where(np.abs(y) > 0.01)[0]; y = y[max(0, nz[0] - 240):nz[-1] + 4800]
    sf.write(wav, y, 24000)
    from faster_whisper import WhisperModel
    m = WhisperModel('base.en', device='cpu', compute_type='int8')
    segs, _ = m.transcribe(librosa.resample(y, orig_sr=24000, target_sr=16000).astype(np.float32), word_timestamps=True)
    hyp = [(norm(w.word), w.start, w.end, w.word.strip()) for s in segs for w in s.words if norm(w.word)]
    ref, owner = [], []
    for i, b in enumerate(beats):
        ws = words(b['say']); ref += ws; owner += [i] * len(ws)
    sm = difflib.SequenceMatcher(a=ref, b=[h[0] for h in hyp], autojunk=False)
    first, last = {}, {}
    for a, bb, n in sm.get_matching_blocks():
        for k in range(n):
            i = owner[a + k]; t0, t1 = hyp[bb + k][1], hyp[bb + k][2]
            first[i] = min(first.get(i, 1e9), t0); last[i] = max(last.get(i, 0), t1)
    # beats whisper missed entirely: interpolate between neighbours
    N = len(beats)
    for i in range(N):
        if i not in first:
            prv = max([j for j in first if j < i] or [-1]); nxt = min([j for j in first if j > i] or [N])
            t_a = last[prv] if prv >= 0 else 0.0; t_b = first[nxt] if nxt < N else len(y) / 24000
            frac = (i - prv) / (nxt - prv); first[i] = t_a + (t_b - t_a) * frac - 0.05; last[i] = first[i] + 0.4
            print(f'  ! beat {i} not heard, interpolated at {first[i]:.2f}s')
    res = []
    for i in range(N):
        res.append(dict(start=round(first[i], 3), end=round(max(last[i], first[i] + 0.2), 3)))
    for i in range(1, N):   # keep beats in order
        res[i]['start'] = max(res[i]['start'], res[i - 1]['start'] + 0.25)
    wl, chunk, cnt = [], 0, 0
    for h in hyp:
        wl.append(dict(w=h[3], start=round(h[1], 3), end=round(h[2], 3), chunk=chunk)); cnt += 1
        if cnt >= 4 or h[3].endswith(('.', ',', '?', '!')): chunk += 1; cnt = 0
    json.dump(dict(beats=res, words=wl), open(os.path.join(out, key + '.json'), 'w'), indent=0)
    for i in range(N):
        e = res[i + 1]['start'] if i + 1 < N else 1e9
        heard = ' '.join(h[0] for h in hyp if res[i]['start'] - 0.05 <= h[1] < e - 0.05)
        print(f'b{i:<2} {res[i]["start"]:6.2f}s {beats[i]["type"]:9} | {heard}')
    print(f'take {len(y) / 24000:.1f}s -> {wav}')

if __name__ == '__main__':
    a = sys.argv[1:]
    main(a[0].replace('.py', ''), a[1], a[2], a[3] if len(a) > 3 else 'dj')

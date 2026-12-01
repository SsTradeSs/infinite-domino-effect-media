"""Turn one Higgsfield narration take into per-scene voice clips for the engine.

    python3 voices/make_lines.py specs_reality <key> <dj|narrator> raw.mp3

1. Polishes the whole take (voice_polish.py).
2. Transcribes it with word timestamps (faster-whisper) and aligns the words to each
   scene's `say` text, so the take is cut exactly between scenes.
3. Writes voices/lines/<key>/vo<i>.wav (24 kHz mono) — NoirVideo.voice() uses these
   instead of Kokoro. Prints each clip's transcript so a missing or garbled word is visible.
"""
import difflib, importlib, os, re, sys, tempfile
import numpy as np, soundfile as sf, librosa
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE); sys.path.insert(0, ROOT)
from voice_polish import polish

NUM = {'0': 'zero', '1': 'one', '2': 'two', '3': 'three', '4': 'four', '5': 'five', '6': 'six', '7': 'seven', '8': 'eight', '9': 'nine'}

def norm(w):
    w = w.lower().replace('’', "'")
    return re.sub(r"[^a-z0-9']", '', w)

def words(s):
    return [norm(w) for w in re.split(r"[\s\-—]+", s) if norm(w)]

def main(specs_name, key, voice, raw, semitones=None):
    specs = importlib.import_module(specs_name)
    scenes = specs.V[key][1]
    out_dir = os.path.join(HERE, 'lines', key); os.makedirs(out_dir, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        pol = os.path.join(tmp, 'pol.wav')
        polish(voice, raw, pol, **({'semitones': semitones} if semitones is not None else {}))
        y, sr = librosa.load(pol, sr=24000, mono=True)
    from faster_whisper import WhisperModel
    m = WhisperModel('base.en', device='cpu', compute_type='int8')
    y16 = librosa.resample(y, orig_sr=24000, target_sr=16000)
    segs, _ = m.transcribe(y16.astype(np.float32), word_timestamps=True)
    hyp = [(norm(w.word), w.start, w.end) for s in segs for w in s.words if norm(w.word)]
    # script words with the scene each belongs to
    ref, owner = [], []
    for i, s in enumerate(scenes):
        ws = words(s['say']); ref += ws; owner += [i] * len(ws)
    sm = difflib.SequenceMatcher(a=ref, b=[h[0] for h in hyp], autojunk=False)
    first, last = {}, {}
    for a, b, n in sm.get_matching_blocks():
        for k in range(n):
            i = owner[a + k]; t0, t1 = hyp[b + k][1], hyp[b + k][2]
            first.setdefault(i, t0); first[i] = min(first[i], t0); last[i] = max(last.get(i, 0), t1)
    missing = [i for i in range(len(scenes)) if i not in first]
    if missing:
        raise SystemExit(f'could not find scenes {missing} in the take — check the transcript')
    cuts = [0.0]
    for i in range(len(scenes) - 1):
        cuts.append((last[i] + first[i + 1]) / 2)
    cuts.append(len(y) / sr)
    for i in range(len(scenes)):
        seg = y[int(cuts[i] * sr):int(cuts[i + 1] * sr)]
        nz = np.where(np.abs(seg) > 0.01)[0]
        seg = seg[max(0, nz[0] - 240):nz[-1] + 2400] if len(nz) else seg
        sf.write(os.path.join(out_dir, f'vo{i}.wav'), seg, sr)
        heard = ' '.join(h[0] for h in hyp if cuts[i] <= h[1] < cuts[i + 1])
        print(f'vo{i} {len(seg) / sr:5.1f}s | {heard}')

if __name__ == '__main__':
    a = sys.argv[1:]
    main(a[0].replace('.py', ''), a[1], a[2], a[3], float(a[4]) if len(a) > 4 else None)

"""Sam's cloned narration voice (Chatterbox, MIT), with quality control.

usage: python samvoice.py lines.json OUTDIR
  lines.json: {"vo0": "Same dinner. Same date. ...", "outro": "..."}
Writes OUTDIR/<name>.wav (24 kHz mono, polished) and OUTDIR/report.txt.

How it avoids rushed or glitchy lines:
  1. Each line is split into sentences/clauses (. ? ! :) and each piece is generated on its own.
  2. Calm settings: exaggeration 0.45, cfg_weight 0.3, temperature 0.7 (slower, steadier delivery).
  3. Every piece gets several takes, and each take is checked:
     - Whisper reads it back: missing words or extra words (babble) fail it
     - pace: words per second against Sam's natural pace (~2.9 w/s for narration)
     - glitches: digital clipping, clicks (isolated spikes), long dead air inside the piece
     - voice match against Sam's sample (speaker embedding)
     The best take is kept; if no take passes, more are made (up to MAX_TAKES).
  4. Each take is trimmed to Whisper's first/last word (no cut-off starts, no trailing noise), with short fades.
  5. Pieces are joined with natural pauses (longer after a question), then the whole line is polished:
     high-pass, de-click, light de-ess, gentle compression, loudness -16 LUFS / -1.5 dBTP.
     If the whole line is still faster than MAX_RATE it is gently slowed (rubberband, pitch kept).
  6. The finished line is read back by Whisper once more and reported.
"""
import sys, os, re, json, subprocess, tempfile
import numpy as np, soundfile as sf, librosa, torch
from chatterbox.tts import ChatterboxTTS
from faster_whisper import WhisperModel

HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.environ.get('SAM_REF', os.path.join(HERE, 'ref_intro.wav'))      # first 10 s of Sam's sample
FULL = os.environ.get('SAM_FULL', os.path.join(HERE, 'sam.wav'))          # whole sample, for voice match
EX, CFG, TEMP = 0.45, 0.3, 0.7
TAKES, MAX_TAKES = 3, 7
TARGET_RATE, MAX_RATE = 2.9, 3.2                                          # words per second
PAUSE = {'.': 0.38, '?': 0.45, '!': 0.4, ':': 0.3, ';': 0.3}
LEAD, TAIL = 0.06, 0.25

NUMW = set(("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
            "seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand "
            "million percent dollars dollar and a point oh").split())


def words(s):
    return re.sub(r"[^a-z0-9 ]", " ", s.lower().replace('-', ' ').replace("'s ", "s ").replace("'", "")).split()


def content(ws):  # words that do not depend on how numbers are written
    return [w for w in ws if w not in NUMW and not re.search(r'\d', w)]


MIN_WORDS, MAX_WORDS = 7, 16


def split(text):
    """Sentences, merged so no piece is very short (short pieces come out garbled) or very long (rushed)."""
    sents = [p.strip() for p in re.findall(r'[^.?!]+[.?!]*', text) if p.strip()]
    out = []
    for s in sents:
        if out and (len(words(out[-1])) < MIN_WORDS or len(words(s)) < 4) and len(words(out[-1] + ' ' + s)) <= MAX_WORDS:
            out[-1] += ' ' + s
        else:
            out.append(s)
    if len(out) > 1 and len(words(out[-1])) < 4:
        out[-2] += ' ' + out.pop()
    return out


def stretch_pauses(w, ws, sr):
    """Open up the pause after each sentence or clause end that Whisper heard, to PAUSE (only ever longer)."""
    cuts = []
    for a, b in zip(ws, ws[1:]):
        p = a.word.strip()[-1:]
        want = PAUSE.get(p, 0.12 if p == ',' else 0)
        gap = b.start - a.end
        if want > gap:
            cuts.append((int(((a.end + b.start) / 2) * sr), int((want - max(gap, 0)) * sr)))
    out, last = [], 0
    for at, n in cuts:
        out += [w[last:at], np.zeros(n, np.float32)]; last = at
    out.append(w[last:])
    return np.concatenate(out)


class Voice:
    def __init__(self):
        torch.manual_seed(int(os.environ.get("SEED", 1)))
        self.m = ChatterboxTTS.from_pretrained(device='cpu')
        self.sr = self.m.sr
        self.asr = WhisperModel('small.en', device='cpu', compute_type='int8')
        full, _ = librosa.load(FULL, sr=16000)
        e = self.m.ve.embeds_from_wavs([full], sample_rate=16000); self.ref = e / np.linalg.norm(e)
        self.m.prepare_conditionals(REF, exaggeration=EX)

    def sim(self, w):
        e = self.m.ve.embeds_from_wavs([librosa.resample(w, orig_sr=self.sr, target_sr=16000)], sample_rate=16000)
        return float((e / np.linalg.norm(e)) @ self.ref.T)

    def read(self, w):
        segs, _ = self.asr.transcribe(librosa.resample(w, orig_sr=self.sr, target_sr=16000), beam_size=5,
                                      word_timestamps=True, condition_on_previous_text=False)
        return [x for s in segs for x in (s.words or [])]

    def glitches(self, w):
        sr = self.sr; issues = []
        if np.max(np.abs(w)) > 0.99: issues.append('clipping')
        # clicks: a sample-to-sample jump far above the local level
        d = np.abs(np.diff(w)); env = np.convolve(np.abs(w), np.ones(240) / 240, 'same')[1:] + 1e-4
        if np.sum(d > 0.25 + 8 * env) > 0: issues.append('click')
        # dead air inside the piece
        fr = int(0.02 * sr); db = 20 * np.log10(np.array([np.sqrt(np.mean(w[i:i + fr] ** 2)) + 1e-9 for i in range(0, len(w) - fr, fr)]))
        quiet = db < -42; run = best = 0
        for q in quiet: run = run + 1 if q else 0; best = max(best, run)
        if best * 0.02 > 0.55: issues.append(f'gap {best * 0.02:.1f}s')
        return issues

    def take(self, text):
        w = self.m.generate(text, exaggeration=EX, cfg_weight=CFG, temperature=TEMP).squeeze(0).numpy()
        ws = self.read(w)
        if not ws: return None
        a, b = int(max(0, ws[0].start - LEAD) * self.sr), int(min(len(w) / self.sr, ws[-1].end + 0.12) * self.sr)
        w = w[a:b].copy(); f = int(0.01 * self.sr)
        w[:f] *= np.linspace(0, 1, f); w[-f:] *= np.linspace(1, 0, f)
        want, got = content(words(text)), content(words(' '.join(x.word for x in ws)))
        missing = [x for x in want if x not in got]; extra = [x for x in got if x not in want]
        rate = len(words(text)) / max(len(w) / self.sr, 0.1)
        gl = self.glitches(w); s = self.sim(w)
        off = a / self.sr
        for x in ws: x.start -= off; x.end -= off
        hard = bool(missing or extra or 'clipping' in gl or 'click' in gl)
        score = s - 0.25 * abs(rate - TARGET_RATE) - 0.1 * len(gl) - (1 if hard else 0)
        return dict(ws=ws, w=w, score=score, hard=hard, rate=rate, sim=s, gl=gl, missing=missing, extra=extra,
                    heard=' '.join(x.word.strip() for x in ws))

    def piece(self, text, log):
        best, n = None, 0
        while n < MAX_TAKES and (n < TAKES or best is None or best['hard']):
            t = self.take(text); n += 1
            if t is None: continue
            log.append(f"  take {n}: rate {t['rate']:.2f} sim {t['sim']:.3f} {'FAIL ' if t['hard'] else ''}"
                       f"{t['gl'] or ''} missing={t['missing']} extra={t['extra']} | {t['heard']}")
            if best is None or t['score'] > best['score']: best = t
            if not t['hard'] and not t['gl'] and abs(t['rate'] - TARGET_RATE) < 0.35 and t['sim'] > 0.88:
                best = t; break   # good enough: early accept saves time
        log.append(f"  -> kept rate {best['rate']:.2f} sim {best['sim']:.3f}{'  (STILL FLAGGED)' if best['hard'] else ''}")
        return stretch_pauses(best['w'], best['ws'], self.sr)

    def line(self, text, out, log):
        log.append(f"LINE {os.path.basename(out)}: {text}")
        parts = split(text); sr = self.sr; chunks = [np.zeros(int(LEAD * sr))]
        for i, p in enumerate(parts):
            log.append(f" piece: {p}")
            chunks.append(self.piece(p, log))
            if i < len(parts) - 1: chunks.append(np.zeros(int(PAUSE.get(p[-1], 0.25) * sr)))
        chunks.append(np.zeros(int(TAIL * sr)))
        raw = np.concatenate(chunks).astype(np.float32)
        rate = len(words(text)) / (len(raw) / sr - LEAD - TAIL)
        tmp = tempfile.mktemp(suffix='.wav'); sf.write(tmp, raw, sr)
        tempo = f'rubberband=tempo={MAX_RATE / rate:.3f},' if rate > MAX_RATE else ''
        af = (f"{tempo}highpass=f=75,adeclick=w=55:o=75,deesser=i=0.25,"
              "acompressor=threshold=-22dB:ratio=2.5:attack=8:release=120:makeup=2,"
              "loudnorm=I=-16:TP=-1.5:LRA=9")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', af, '-ar', '24000', '-ac', '1', out], check=True)
        os.remove(tmp)
        w, _ = librosa.load(out, sr=self.sr)
        heard = ' '.join(x.word.strip() for x in self.read(w))
        log.append(f" FINAL {len(w) / sr:.2f}s, {len(words(text)) / (len(w) / sr - LEAD - TAIL):.2f} w/s"
                   f"{' (slowed)' if tempo else ''} | heard: {heard}\n")
        print(log[-1], flush=True)


if __name__ == '__main__':
    lines, outdir = json.load(open(sys.argv[1])), sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    v, log = Voice(), []
    for name, text in lines.items():
        os.makedirs(os.path.dirname(os.path.join(outdir, f'{name}.wav')), exist_ok=True)
        if os.path.exists(os.path.join(outdir, f'{name}.wav')): continue   # resume
        v.line(text, os.path.join(outdir, f'{name}.wav'), log)
        open(os.path.join(outdir, 'report.txt'), 'w').write('\n'.join(log))

# prints the time (s) in vo0.wav just after the first question ends (or the whole line if none)
import sys, librosa
from faster_whisper import WhisperModel
w, _ = librosa.load(sys.argv[1], sr=16000)
ws = [x for s in WhisperModel('small.en', device='cpu', compute_type='int8').transcribe(w, word_timestamps=True)[0] for x in s.words]
q = next((x for x in ws if x.word.strip().endswith('?')), None)
print(round(q.end + 0.22, 2) if q else round(len(w) / 16000, 2))

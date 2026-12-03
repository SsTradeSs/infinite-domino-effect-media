import json, os, re, sys, difflib, tempfile
HERE=os.path.dirname(os.path.abspath(__file__)); V=os.path.dirname(HERE)
sys.path.insert(0,V)
import numpy as np, soundfile as sf, librosa
from voice_polish import polish
from faster_whisper import WhisperModel
scripts=json.load(open(HERE+'/scripts.json'))
norm=lambda w: re.sub(r"[^a-z0-9']","",w.lower().replace('’',"'"))
m=WhisperModel('base.en',device='cpu',compute_type='int8')
res={}
for i in range(1,11):
    raw=f'{HERE}/raw_{i}.mp3'
    with tempfile.TemporaryDirectory() as t:
        p=t+'/p.wav'; polish('dj',raw,p); y,sr=librosa.load(p,sr=24000,mono=True)
    nz=np.where(np.abs(y)>0.01)[0]; y=y[max(0,nz[0]-240):nz[-1]+4800]
    segs,_=m.transcribe(librosa.resample(y,orig_sr=24000,target_sr=16000).astype(np.float32),word_timestamps=True)
    hyp=[(norm(w.word),w.start,w.end,w.word.strip()) for s in segs for w in s.words if norm(w.word)]
    text=' '.join(h[0] for h in hyp)
    best=max(scripts,key=lambda k:difflib.SequenceMatcher(None,text,' '.join(norm(x) for x in scripts[k].split())).ratio())
    r=difflib.SequenceMatcher(None,text,' '.join(norm(x) for x in scripts[best].split())).ratio()
    sf.write(f'{V}/takes/{best}.wav',y,24000)
    json.dump(dict(dur=len(y)/24000,words=[dict(w=h[3],s=round(h[1],3),e=round(h[2],3)) for h in hyp]),open(f'{V}/takes/{best}.json','w'))
    print(i,best,round(r,3),round(len(y)/24000,1),len(hyp),'/',len(scripts[best].split()))

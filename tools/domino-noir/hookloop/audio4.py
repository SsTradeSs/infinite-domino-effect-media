import numpy as np, json, wave
SR=48000; DUR=5.0; n=int(SR*DUR); t=np.arange(n)/SR; out=np.zeros(n)
rng=np.random.default_rng(7)
def add(sig,start,gain=1.0):
    i=int(start*SR); j=min(n,i+len(sig)); 
    if i<n: out[i:j]+=sig[:j-i]*gain
def click(pitch=1.0):
    L=int(0.05*SR); tt=np.arange(L)/SR
    noise=rng.normal(0,1,L); noise=np.diff(np.concatenate([[0],noise]))  # brighten
    tone=np.sin(2*np.pi*(2400*pitch)*tt)*0.6+np.sin(2*np.pi*(1150*pitch)*tt)*0.5
    return (noise*0.5+tone)*np.exp(-tt*120)
# clicks: AI part (accelerating) + drawn part
ai=[]; x=0.1; gap=0.1
while x<1.35: ai.append(x); x+=gap; gap=max(0.04,gap*0.85)
clicks=ai+json.load(open('fr4/clicks.json'))
for c in clicks: add(click(rng.uniform(0.85,1.2)),c,rng.uniform(0.18,0.28))
# low pulse, accelerating heartbeat toward hit
HIT=3.6
def thump(f0=55,d=0.35):
    L=int(d*SR); tt=np.arange(L)/SR; f=f0*(1+1.5*np.exp(-tt*30))
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*9)
b=0.05; per=0.4
while b<HIT-0.25: add(thump(),b,0.55); b+=per; per=max(0.16,per*0.84)
# rising drone (saw-ish via harmonics) 1.0 -> HIT
seg=(t>=0.1)&(t<HIT-0.12); u=np.clip((t-0.1)/(HIT-0.12-0.1),0,1)
f=55*2**(u*1.0); ph=2*np.pi*np.cumsum(f)/SR
saw=sum(np.sin(k*ph)/k for k in range(1,7))
out+=saw*seg*(u**1.6)*0.22
# noise riser
nz=rng.normal(0,1,n); k=np.ones(12)/12; nz=nz-np.convolve(nz,k,mode='same')
out+=nz*((t>=1.6)&(t<HIT-0.12))*np.clip((t-1.6)/(HIT-0.12-1.6),0,1)**2.5*0.25
# HIT: sub boom + crash + chord
L=int(2.5*SR); tt=np.arange(L)/SR
boom=np.sin(2*np.pi*np.cumsum(38*(1+2*np.exp(-tt*18)))/SR)*np.exp(-tt*2.2)
crash=rng.normal(0,1,L); crash=crash-np.convolve(crash,np.ones(6)/6,mode='same'); crash*=np.exp(-tt*3.0)
add(boom,HIT,1.0); add(crash,HIT,0.35)
Lc=int((DUR-HIT)*SR); tc=np.arange(Lc)/SR
chord=sum(np.sin(2*np.pi*fr*tc)*w for fr,w in [(110,0.5),(164.8,0.35),(220,0.3),(261.6,0.22),(329.6,0.15)])
chord*=np.minimum(1,tc/0.02)*np.exp(-tc*0.8)
add(chord,HIT,0.35)
# title slam at 9.6: smaller boom + bell
T2=3.6; add(thump(70,0.6),T2,0.8)
Lb=int(2.5*SR); tb=np.arange(Lb)/SR
bell=(np.sin(2*np.pi*880*tb)+0.5*np.sin(2*np.pi*1318.5*tb)+0.3*np.sin(2*np.pi*2217*tb))*np.exp(-tb*2.5)
add(bell,T2,0.12)
# simple reverb
ir_len=int(0.9*SR); ir=rng.normal(0,1,ir_len)*np.exp(-np.arange(ir_len)/SR*5)
wet=np.convolve(out,ir)[:n]; wet/=np.abs(wet).max()+1e-9
mix=out/ (np.abs(out).max()+1e-9) + wet*0.18
mix*=np.minimum(1,(DUR-t)/0.3)
mix=np.tanh(mix*1.3); mix/=np.abs(mix).max(); mix*=0.89
d=(mix*32767).astype(np.int16)
with wave.open('music4.wav','wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes())
print('ok',len(clicks))

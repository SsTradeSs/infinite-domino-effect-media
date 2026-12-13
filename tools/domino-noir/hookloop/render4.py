import math, sys, os, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
OUT=sys.argv[1]; CH=sys.argv[2] if len(sys.argv)>2 else "CHAPTER 3"; TITLE=sys.argv[3] if len(sys.argv)>3 else "The Minimum Payment Trap"
W,H,S,FPS=1080,1920,2,60
T0,T_RISE,T_LAND,T_HIT,T_TITLE,T_END=1.3,2.75,3.55,3.6,99,5.0
PAPER=(222,204,184); CHAR=(30,28,27); RUST=(196,96,48); IVORY=(244,236,220)
SERIF="/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"; SERIF_R="/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
a=430; ts=np.linspace(0,2*np.pi,40000); den=1+np.sin(ts)**2
X=a*np.cos(ts)/den; Y=a*np.sin(ts)*np.cos(ts)/den
cum=np.concatenate([[0],np.cumsum(np.hypot(np.diff(X),np.diff(Y)))])
SP=27; DW,DL,DT=20,34,6
doms=[]; cd=False
for s in np.arange(0,cum[-1]-SP*0.8,SP):
    i=np.searchsorted(cum,s); x,y=X[i],Y[i]; j=min(i+8,len(X)-1)
    tx,ty=X[j]-x,Y[j]-y; n=math.hypot(tx,ty); tx,ty=tx/n,ty/n
    if math.hypot(x,y)<SP*0.9:
        if cd: continue
        cd=True; doms.append((0.,0.,tx,ty,True)); continue
    doms.append((x,y,tx,ty,False))
N=len(doms); F0=6
def T(i): return -1 if i<F0 else T0+(T_LAND-0.15-T0)*((i-F0)/(N-1-F0))**0.82
FALL=0.12
def front_idx(t):
    if t<=T0: return F0
    u=min(1,(t-T0)/(T_LAND-0.15-T0)); return F0+(N-1-F0)*u**(1/0.82)
def interp(fi):
    k=int(fi); k1=min(k+1,N-1); w=fi-k
    x=doms[k][0]*(1-w)+doms[k1][0]*w; y=doms[k][1]*(1-w)+doms[k1][1]*w
    ws=range(max(0,k-3),min(N,k+4)); tx=sum(doms[q][2] for q in ws); ty=sum(doms[q][3] for q in ws)
    return x,y,math.atan2(ty,tx)
def ease(u): u=max(0.,min(1.,u)); return u*u*(3-2*u)
# camera pre-pass
frames=int(round((T_END-T0)*FPS)); times=[T0+f/FPS for f in range(frames)]
raw=[]
for t in times:
    x,y,phi=interp(front_idx(min(t,T_RISE))); raw.append((x,y,phi))
phis=np.unwrap([r[2] for r in raw]); 
k=16; phis_s=np.convolve(np.pad(phis,(k,k),mode='edge'),np.ones(2*k+1)/(2*k+1),mode='valid')
cams=[]
for n,t in enumerate(times):
    x,y,_=raw[n]; phi=phis_s[n]
    th=-math.pi/2-phi                      # rotate heading to screen-up
    back=32; cx,cy=x-math.cos(phi)*back,y-math.sin(phi)*back
    z=6.8+(5.6-6.8)*ease((t-T0)/0.8)
    cams.append([cx,cy,th,z])
# rise: blend to vertical bird's-eye
th_r=cams[int((T_RISE-T0)*FPS)][2]; th_final=round(th_r/(2*math.pi))*2*math.pi
for n,t in enumerate(times):
    u=ease((t-T_RISE)/(T_LAND-T_RISE))
    if u>0:
        c=cams[int((T_RISE-T0)*FPS)] if t>T_RISE else cams[n]
        cams[n]=[c[0]*(1-u),c[1]*(1-u),c[2]*(1-u)+th_final*u,math.exp(math.log(c[3])*(1-u)+math.log(1.08)*u)]
    if t>=T_HIT: cams[n][3]*=1+0.05*math.exp(-(t-T_HIT)*6)
def face(rust=False):
    fw,fl=200,340; im=Image.new("RGBA",(fw,fl),(RUST if rust else IVORY)+(255,)); dr=ImageDraw.Draw(im)
    pc=(250,235,220) if rust else CHAR
    dr.rounded_rectangle([0,0,fw-1,fl-1],radius=22,outline=(205,190,165) if not rust else (150,70,35),width=5)
    dr.line([24,fl//2,fw-24,fl//2],fill=pc,width=7)
    for (u,v) in [(0.28,0.12),(0.72,0.38),(0.5,0.25),(0.28,0.62),(0.72,0.62),(0.28,0.88),(0.72,0.88),(0.5,0.75)]:
        r=15; dr.ellipse([u*fw-r,v*fl-r,u*fw+r,v*fl+r],fill=pc)
    return im
FACE=face(); FACE_R=face(True)
rng=np.random.default_rng(3); g=rng.normal(0,1,(H,W))
g=np.array(Image.fromarray(((g*20)+128).clip(0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2)),float)-128
yy,xx=np.mgrid[0:H,0:W]; vig=1-0.16*(((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)
base=np.stack([np.full((H,W),c,float) for c in PAPER],-1)*vig[...,None]+g[...,None]*0.5
PAPER_IM=Image.fromarray(base.clip(0,255).astype('uint8')).convert("RGBA")
def title_layer(tt):
    layer=Image.new("RGBA",(W,H),(0,0,0,0)); ld=ImageDraw.Draw(layer)
    fch=ImageFont.truetype(SERIF,50); ftl=ImageFont.truetype(SERIF,112); fft=ImageFont.truetype(SERIF_R,34)
    words=TITLE.split(); lines=[]; cur=""
    for w_ in words:
        tst=(cur+" "+w_).strip()
        if ld.textlength(tst,font=ftl)>900 and cur: lines.append(cur); cur=w_
        else: cur=tst
    lines.append(cur); y0=560-len(lines)*64
    tw=ld.textlength(CH,font=fch); ld.text(((W-tw)/2,y0-120),CH,font=fch,fill=RUST)
    for k_,l in enumerate(lines):
        tw=ld.textlength(l,font=ftl); ld.text(((W-tw)/2,y0+k_*128),l,font=ftl,fill=CHAR)
    rw=int(260*ease(tt/0.35)); yb=y0+len(lines)*128+44; ld.rectangle([W/2-rw/2,yb,W/2+rw/2,yb+7],fill=RUST)
    al=ease((tt-0.3)/0.4); ft="THE INFINITE DOMINO EFFECT  ·  SAMUEL SPERA"
    tw=ld.textlength(ft,font=fft); ld.text(((W-tw)/2,1600),ft,font=fft,fill=CHAR+(int(210*al),))
    sc=1+0.14*math.exp(-tt*14)
    if sc>1.001:
        l2=layer.resize((int(W*sc),int(H*sc)),Image.BICUBIC); ox,oy=(l2.width-W)//2,(l2.height-H)//2
        layer=l2.crop((ox,oy,ox+W,oy+H))
    a_=min(1,tt/0.08); layer.putalpha(layer.getchannel('A').point(lambda v:int(v*a_)))
    return layer
os.makedirs(OUT,exist_ok=True)
LX,LY=1.0,0.32
for n,t in enumerate(times):
    if t>=T_TITLE: title_card(t-T_TITLE).convert("RGB").save(f"{OUT}/f{n:04d}.png"); continue
    camx,camy,th,z=cams[n]; c_,s_=math.cos(th),math.sin(th)
    def P(x,y):
        dx,dy=x-camx,y-camy; rx,ry=dx*c_-dy*s_,dx*s_+dy*c_
        return (rx*z*S+W*S/2, ry*z*S+H*S*0.55)
    big=Image.new("RGBA",(W*S,H*S),(0,0,0,0)); sh=Image.new("L",(W*S,H*S),0); sd=ImageDraw.Draw(sh)
    items=[]
    for i,(x,y,tx,ty,rust) in enumerate(doms):
        Ti=T(i); p=1.0 if Ti<0 else (ease((t-Ti)/FALL) if t>=Ti else 0.)
        L=DT+(DL-DT)*math.sin(p*math.pi/2); hgt=DL*math.cos(p*math.pi/2)+DT*0.8
        bx,by=x-tx*DT/2,y-ty*DT/2; cx,cy=bx+tx*L/2,by+ty*L/2
        items.append((p,i,cx,cy,tx,ty,L,hgt,rust))
    for (p,i,cx,cy,tx,ty,L,hgt,rust) in items:
        sx,sy=P(cx,cy)
        if not(-400<sx<W*S+400 and -400<sy<H*S+400): continue
        nx,ny=-ty,tx
        pts=[(cx+tx*L/2+nx*DW/2,cy+ty*L/2+ny*DW/2),(cx+tx*L/2-nx*DW/2,cy+ty*L/2-ny*DW/2),(cx-tx*L/2-nx*DW/2,cy-ty*L/2-ny*DW/2),(cx-tx*L/2+nx*DW/2,cy-ty*L/2+ny*DW/2)]
        sp=[P(*q) for q in pts]; off=hgt*0.9*z*S
        allp=sp+[(px+LX*off,py+LY*off) for px,py in sp]
        hp=sorted(set(allp))
        def cr(o,a_,b): return (a_[0]-o[0])*(b[1]-o[1])-(a_[1]-o[1])*(b[0]-o[0])
        lo=[];up=[]
        for q in hp:
            while len(lo)>=2 and cr(lo[-2],lo[-1],q)<=0: lo.pop()
            lo.append(q)
        for q in reversed(hp):
            while len(up)>=2 and cr(up[-2],up[-1],q)<=0: up.pop()
            up.append(q)
        sd.polygon(lo[:-1]+up[:-1],fill=120)
    for (p,i,cx,cy,tx,ty,L,hgt,rust) in sorted(items,key=lambda it:it[0]):
        sx,sy=P(cx,cy)
        if not(-400<sx<W*S+400 and -400<sy<H*S+400): continue
        wpx=max(2,int(DW*z*S)); lpx=max(2,int(L*z*S))
        im=(FACE_R if rust else FACE).resize((wpx,lpx),Image.BILINEAR)
        shade=(1-p)*0.5
        if shade>0: im=Image.blend(im,Image.new("RGBA",im.size,((225,214,195) if not rust else RUST)+(255,)),shade)
        if rust and t>=T_HIT:
            gl=math.exp(-(t-T_HIT)*3); im=Image.blend(im,Image.new("RGBA",im.size,(255,170,110,255)),0.5*gl)
        ang=math.degrees(math.atan2(ty,tx)+th)-90
        im=im.rotate(-ang,expand=True,resample=Image.BICUBIC)
        x0,y0=int(sx-im.width/2),int(sy-im.height/2)
        if x0>W*S or y0>H*S or x0+im.width<0 or y0+im.height<0: continue
        big.alpha_composite(im,(max(0,x0),max(0,y0)),(max(0,-x0),max(0,-y0)))
    sh=sh.filter(ImageFilter.GaussianBlur(3*S)).resize((W,H))
    fr=PAPER_IM.copy(); shadow=Image.new("RGBA",(W,H),(110,80,55,255)); shadow.putalpha(sh.point(lambda v:int(v*0.8)))
    fr.alpha_composite(shadow); fr.alpha_composite(big.resize((W,H),Image.LANCZOS))
    if t>=T_HIT: fr.alpha_composite(title_layer(t-T_HIT))
    fr.convert("RGB").save(f"{OUT}/f{n:04d}.png")
import json; json.dump([T(i)+FALL*0.8 for i in range(N) if T(i)>0],open(OUT+"/clicks.json","w"))
print("N",N,"frames",frames)

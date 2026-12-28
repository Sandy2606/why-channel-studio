# Copy Raju soundtrack: every rhythm is paper; Raju = bassoon + machine; you = nylon guitar / kalimba. python3 film/sound.py te yt [end]
import json,re,base64,functools,subprocess,sys,numpy as np,soundfile as sf
from scipy.signal import fftconvolve,butter,sosfiltfilt
LG,PLAT=sys.argv[1:3];SR=44100;SFX='../../sfx/';rng=np.random.default_rng(3)
sys.path[:0]=['film','../../pipeline/style_v2'];import cuts;A,SHOTS,J=cuts.load(LG);Q=J['p'];DUR=float(sys.argv[3]) if len(sys.argv)>3 else J['dur'];N=int(DUR*SR)
def load(p,af=None):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p]+(['-af',af] if af else [])+['-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
F=lambda x,n,f,t:sosfiltfilt(butter(n,f,t,fs=SR,output='sos'),x)
V,W_,U=np.zeros((N,2)),np.zeros((N,2)),np.zeros((N,2))
def pan(x,p):a=(p+1)*np.pi/4;return np.stack([x*np.cos(a),x*np.sin(a)],1)
def put(b,x,t,g=1.,p=0.):
    if x.ndim==1:x=pan(x,p)
    i=int(t*SR);j=max(0,-i);i=max(0,i);n=min(len(x)-j,N-i)
    if n>0:b[i:i+n]+=x[j:j+n]*g
def fade(x,a=.004,b=.05):x=x.copy();n,m=max(1,min(int(a*SR),len(x)//3)),max(1,min(int(b*SR),len(x)//2));x[:n]*=np.linspace(0,1,n);x[-m:]*=np.linspace(1,0,m);return x
def nz(x,r=.1):w=882;e=np.sqrt((x[:len(x)//w*w].reshape(-1,w)**2).mean(1));return x*r/np.sort(e)[-max(2,len(e)//5):].mean()
# paper: single hits cut out of real recordings
def hits(x,thr=.2,gap=.12,ln=.22):
    w=441;e=np.sqrt((x[:len(x)//w*w].reshape(-1,w)**2).mean(1));g=int(gap*100);on=[i for i in range(2,len(e)-4) if e[i]>e.max()*thr and e[i]==e[max(0,i-g):i+g].max()];return [nz(fade(x[max(0,i*w-1100):i*w+int(ln*SR)],.004,.08)) for i in on]
NT=load('film/sfx_note.mp3','highpass=f=140');SN=hits(NT);CB=load(SFX+'cardboard_puppet_foley.mp3','highpass=f=90');TP=hits(CB,.12,.09,.16);CP=load('film/sfx_copier.mp3','highpass=f=60')
print('note snaps',len(SN),'card taps',len(TP))
slide=nz(load(SFX+'paper_slide.wav'));drop=nz(load(SFX+'paper_drop.wav'));stamp=nz(load(SFX+'stamp.wav'));quill=load(SFX+'quill_writing.mp3','highpass=f=200');hum=load(SFX+'machine_hum.wav','lowpass=f=900')
snap=lambda t,k=0,g=1.,p=0:put(W_,SN[k%len(SN)],t-.025,g,p)
tap=lambda t,k=0,g=1.,p=0:put(W_,TP[k%len(TP)],t-.02,g,p)
def rub(t,d,g=.5,p=0,a=.6):x=NT[int(a*SR):int((a+d)*SR)];put(W_,nz(fade(x,.04,.12)),t,g,p)
def buzz(a,b,g=.006):                                            # old bulb: 100 Hz mains hum with a little fizz
    n=int((b-a)*SR);t=np.arange(n)/SR;x=sum(np.sin(2*np.pi*100*k*t+k)/k**1.2 for k in(1,2,3,5,7));x=x*(1+.15*np.sin(2*np.pi*1.7*t))+.35*F(rng.normal(0,1,n),2,[2500,7000],'bandpass');put(W_,fade(x*g,.15,.12),a)
# sampled instruments
@functools.lru_cache(None)
def bank(i):return dict(re.findall(r'"([A-G]b?\d)": "data:audio/mp3;base64,([^"]+)"',open(f'/tmp/sf/{i}.js').read()))
@functools.lru_cache(None)
def note(i,n):
    r=subprocess.run(['ffmpeg','-v','error','-i','-','-ac','1','-ar',str(SR),'-f','f32le','-'],input=base64.b64decode(bank(i)[n]),capture_output=True).stdout;x=np.frombuffer(r,np.float32).astype(float);a=np.where(abs(x)>abs(x).max()*.04)[0][0];return x[max(0,a-60):]/abs(x).max()
def pl(i,n,t,g=.2,p=0,d=1.4):
    for z in n.split():put(U,fade(note(i,z)[:int(d*SR)],.002,min(.25,d*.4)),t,g,p)
GT,KA,PZ,BN,MB,CE,WB,TI='acoustic_guitar_nylon','kalimba','pizzicato_strings','bassoon','marimba','celesta','woodblock','timpani'
vo=load(f'film/voice_{LG}.wav')[:N];V[:len(vo)]=vo[:,None]
C2,CZ,CD,CO,CR=(A[k] for k in('C2','CZ','CD','CO','CR'))
# ---------- shop
buzz(0,CZ+.2);night=np.tile(load(SFX+'amb/rooftop_evening_city.mp3','afftdn=nr=18:nf=-40,highpass=f=150'),12)
def amb(a,b,g=.007,o=2,f=.12):put(W_,fade(nz(night[int(o*SR):int((o+b-a)*SR)],g),f,f),a)
amb(0,CZ,.007);snap(.12,0,.9,.1);rub(.32,.5,.5);snap(.82,2,.7)
rub(1.18,.16,.8,0,1.2);rub(1.50,.10,.7,0,1.4);snap(1.76,3,1.);pl(PZ,'E4',1.20,.13);pl(PZ,'Gb4',1.50,.13);pl(PZ,'Bb3 E3',1.76,.22)      # sniff, sniff, recoil
rub(A['lift']-.12,.45,.6);put(W_,slide,A['lift']-.15,.4);snap(A['lift']+.36,1,1.1);pl(CE,'E6',A['lift']+.38,.10)
snap(C2+.16,3,.6);snap(A['tL']+.10,1,1.15,-.5);snap(A['tR']+.16,4,1.15,.5);rub(A['tL']-.05,.4,.55,-.3);rub(A['tR']-.02,.4,.5,.3)
snap(A['tR']+.75,2,.9);tap(A['lq']-.05,1,.4,-.4);tap(A['rq'],3,.4,.4);rub(A['tell']-.1,.3,.4);tap(A['tellW']+.02,0,.6)
bt=.36;wk=['E3','B3','G3','B3','D3','A3','G3','B2']                                                                  # the walking figure, a little quicker than the preview
def walk(a,b,g=.20,beat=.22,ins=GT,sh=0,w=None,bt=bt):
    i=0;t=a;w=w or wk
    while t<b-.1:
        pl(ins,w[(i+sh)%len(w)],t,g*(1 if i%2==0 else .7),-.15 if i%2 else .15,.9)
        if beat:tap(t,5+i%5,beat*(1 if i%2 else .6),.25 if i%2 else -.25)
        i+=1;t=a+i*bt
pl(GT,'E2 E3 B3 G4',.04,.22);walk(.40,1.1);walk(2.12,A['lift']-.15)
for i,n in enumerate(('E4','G4','A4','B4','D5')):pl(GT,n,A['lift']+.02+i*.07,.17)
pl(KA,'E5 B5',A['lift']+.38,.2);pl(GT,'D3 A3',A['tL']+.10,.22,-.5);pl(GT,'E3 B3',A['tR']+.16,.22,.5)
r_=A['rem'];pl(TI,'E2',r_-.08,.24);pl(GT,'E3 B3 E4 G4',r_-.08,.20,0,2.2);pl(KA,'B4',r_+.7,.12);pl(KA,'E5',r_+1.05,.12)
pl(PZ,'E3',A['lq']-.02,.24,-.6,.6);pl(PZ,'Bb3',A['rq']-.02,.24,.6,.6);pl(GT,'E3 B3 D4 Gb4 B4',A['tellW'],.2,0,1.6);pl(KA,'B5',A['tellW']+.06,.16)
# ---------- into the lines of the note, the bank draws itself
q=quill[int(.4*SR):int(2.4*SR)];put(W_,nz(fade(q,.1,.4)),CZ+.05,.55);put(W_,nz(load(SFX+'woosh_air.wav')),CZ-.35,.18)
for i,n in enumerate(('E4','G4','A4','B4','D5','E5','G5','A5','B5')):pl(KA,n,CZ+.12+i*.11,.10+.008*i,-.8+.2*i)
bw=A['BW'];pl(GT,'E2 B2 E3 G3 B3 E4',bw-.05,.22,0,2.2);pl(KA,'E5 G5 B5',bw-.02,.13);pl(TI,'E2',bw-.05,.26);tap(bw-.05,0,1.);amb(bw,CD+.1,.007,14)
# ---------- your desk: you = guitar, each idea adds a note
dr=A['draw'];put(W_,slide,CD,.6);snap(CD+.3,2,.8);tap(CD+.33,1,.9);walk(A['nocopy']+.02,dr-.2,.17,.2);rub(dr-.55,.3,.3,.4)
d0,d1=dr-.05,A['drawE']+.2;q=quill[int(4.0*SR):int((4.0+d1-d0)*SR)];put(W_,nz(fade(q,.02,.08)),d0,.85,.3)
for i,n in enumerate(('E4','G4','B4','D5')):pl(GT,n,d0+.08+i*(d1-d0)/4,.18,.3)
st=A['num']+.13;be=A['beaut'];put(W_,stamp,st-.02,1.6);tap(st,0,1.2);pl(TI,'E2',st,.3);pl(GT,'E3 B3 E4',st,.2);tap(A['num']+.45,3,.5,.4)
pl(KA,'E5 G5 B5 E6',be-.03,.17);pl(GT,'G3 B3 D4 G4',be-.03,.2);snap(be-.03,1,.9);tap(be+.14,2,.6)
# ---------- Raju: the music stops, his machine hums
flash=lambda t,g:put(W_,fade(nz(CP[int(.25*SR):int(.85*SR)],.1),.05,.25),t,g)
mach=np.tile(nz(hum[int(1*SR):],.012),4)
def room(a,b,g=1.):amb(a,b,.009,30);put(W_,fade(mach[:int((b-a)*SR)],.1,.12),a,g)
def sly(t,g=.22,d=.21,up=0):                                                                                          # Raju's tune: sly steps on the bassoon
    for i,(n,l) in enumerate((('E2',.17),('G2',.17),('Bb2',.17),('A2',.35))):pl(BN,n,t+i*d,g,.2,l+.05);tap(t+i*d,6,.3,.3)
def gloat(t,g=.17):[pl(BN,n,t+i*.12,g,.2,.13 if i<4 else .5) for i,n in enumerate(('E3','D3','Bb2','A2','E2'))]
nm=A['name'];w=A['rj'];room(CO,A['which']-.08);flash(A['but']+.08,.75);flash(A['fl2']-.08,.6);pl(PZ,'E2',CO+.02,.26,0,.8);pl(BN,'E3',A['but']+.3,.10,.2,.25);sly(nm-.04)
for i in range(4):tap(CR+.02+i*.055,2+i,.55,-.6+.4*i)
flash(w-.1,1.1);tap(w+.1,0,1.);pl(BN,'E2 B2',w+.06,.2,0,.9);pl(TI,'E2',w+.06,.34);pl(PZ,'E2 E3 Bb3',w+.06,.28,0,1.);gloat(w+.5)
sc=A['sees'];flash(sc+.1,.9);flash(sc+.45,.8);cp=A['copied'];put(W_,nz(fade(CP[int(1.0*SR):int(2.2*SR)],.05,.2)),cp-.05,.5)
for i,n in enumerate(('E2','G2','E2','Bb2','A2','E2')):pl(BN,n,sc+.05+i*.24,.15,.2,.18);tap(sc+.05+i*.24,6+i,.25)
for k,p in((cp+.45,-.4),(A['two']+.45,.4)):put(W_,slide,k-.3,.55,p);snap(k,2,1.,p);pl(PZ,'E3 B3',k,.2,p,.5)
# two notes, the shell game
wh=A['which'];amb(wh-.08,A['hide']-.1,.007,14)
for i in range(3):rub(wh-.05+.34*i,.26,.6,(-.5,.5,-.4)[i],.7+.3*i);snap(wh+.24+.34*i,i+1,.8,(-.4,.4,0)[i]);pl(PZ,('E4','G4','Bb4')[i],wh+.24+.34*i,.18,(-.4,.4,0)[i],.4)
ca=A['cant'];pl(PZ,'E5',ca-.05,.16,-.4,.4);pl(PZ,'Gb5',ca+.08,.16,.4,.4);pl(BN,'E2',ca+.55,.13,0,.5)
vi=A['vis']
for i in range(6):snap(vi+.02+.10*i,i,.6+.05*i,-.5+.2*i);pl(PZ,('E3','G3','A3','Bb3','B3','D4')[i],vi+.02+.10*i,.13,-.5+.2*i,.3)
flash(vi+.62,1.);mk=A['mari'];pl(TI,'E2',mk-.03,.22);tap(mk-.04,0,.8);hd=A['hide'];pl(KA,'B4',hd+.02,.12);pl(KA,'E5',hd+.30,.14);pl(KA,'Gb5',hd+.62,.15);pl(GT,'E3 B3',hd+.02,.13,0,1.8)
# ---------- inside the paper: hush, one held string, grains moving
i0,ins=A['inside0'],A['inside'];pad=lambda n,t,d,g:pl('string_ensemble_1' if __import__('os').path.exists('/tmp/sf/string_ensemble_1.js') else BN,n,t,g,0,d)
walk(i0,ins-.15,.13,0,KA,0,['E4','B4','G4','D5']);rb=load(SFX+'broom_sweep.wav');put(W_,fade(nz(rb[:int(.9*SR)]),.1,.3),ins-.05,.35);rub(ins,.7,.45,0,1.2);pl(TI,'E2',ins-.05,.28);pl(GT,'E2 B2 E3 G3',ins-.05,.2,0,2.)
for i,n in enumerate(('B4','A4','G4','E4')):pl(KA,n,ins+.1+i*.12,.10)
snap(A['noink']+.02,3,.6);pl(PZ,'E3',A['noink'],.16,0,.5);tk,tn=A['thick'],A['thin']
pl(GT,'E2 B2 E3',tk+.35,.22,.4,1.6);tap(tk+.36,0,.7,.4);pl(KA,'E5 B5',tn+.32,.16,-.4,1.4);tap(tn+.32,4,.35,-.4);pl(GT,'G3 B3 D4',tn+.32,.13,0,1.6)
# ---------- lift it to the light: silence, then the chord
lo,up,rv=A['look'],A['up'],A['reveal'];put(W_,slide,lo-.08,.55);snap(lo+.18,2,.9);snap(lo+.5,1,.6,-.4);snap(A['blank']+.2,4,.6,.4);buzz(lo-.1,rv-.03,.007);pl(PZ,'B3',lo+.1,.13,0,.5);pl(PZ,'A3',A['blank']+.05,.13,0,.5)
rub(up,.5,.5);snap(up+.38,1,.7)
put(W_,nz(load(SFX+'swoosh_slow.wav')),rv-.5,.16);pl(TI,'E2',rv-.02,.34)
for i,n in enumerate(('E2','B2','E3','Ab3','B3','E4','Ab4','B4')):pl(GT,n,rv-.02+i*.022,.21,-.4+.11*i,3.2)                                # E major: the first open chord of the film
for i,n in enumerate(('E5','Ab5','B5','E6')):pl(KA,n,rv+.05+i*.10,.17,-.5+.33*i,2.2)
pl(CE,'E6 B6',rv+.45,.07,0,2.);mo,le,wm=A['more'],A['less'],A['wmk']
for x in(mo+.45,mo+1.15):pl(KA,'E5 Ab5 B5',x,.13,.2,1.2);pl(GT,'E4 B4',x,.10,0,1.)
for x in(le+.15,le+.8):pl(GT,'E2 B2',x,.18,-.2,.9);tap(x,0,.35)
pl(GT,'E3 B3 E4 Ab4',wm+.02,.2,0,1.4);pl(KA,'E5 E6',wm+.32,.15);snap(wm+.0,2,.6)
# ---------- Raju answers
gv,fd,he,so,rn,wn_=(A[k] for k in('giveup','fdraw','here','shop','rnd','win'));room(gv-.12,he-.1);pl(PZ,'E2 Bb2',gv-.1,.24,0,.8);pl(BN,'Bb2',gv+.2,.13,0,.25);pl(BN,'A2',gv+.55,.13,0,.25);pl(BN,'E3',gv+1.1,.17,0,.4);tap(gv+1.1,3,.5)
q=quill[int(6*SR):int(7.5*SR)];put(W_,nz(fade(q,.04,.1)),fd+.02,.75,-.2)
for i,n in enumerate(('E2','G2','A2','Bb2','B2','D3','E3')):pl(BN,n,fd+.05+i*.2,.13,-.2,.16);tap(fd+.05+i*.2,6+i,.22)
buzz(he-.1,rn-.1);amb(he-.1,rn-.1);rub(he,.3,.5);snap(he+.3,1,.8);pl(PZ,'E4 G4',he+.1,.15,0,.4);pl(PZ,'A4',so+.05,.15,0,.4);pl(PZ,'G4',so+.32,.15,0,.4);pl(PZ,'E4',so+.6,.16,0,.5);tap(so+.6,2,.35)
room(rn-.1,A['now']-.12);t0=wn_-.12
for i,(n,o) in enumerate((('E2',0),('G2',.14),('Bb2',.28),('B2',.42),('E3',.56))):pl(BN,n,t0+o,.21,.1,.16 if i<4 else .7);tap(t0+o,i,.5,-.3+.15*i)
pl(TI,'E2',t0+.56,.32);pl(PZ,'E2 E3 B3',t0+.56,.24,0,.8);flash(t0+.5,.9);pl(TI,'E2',rn-.05,.18)
# ---------- the phone
nw,tr,ph,pt,fr,tu,no=(A[k] for k in('now','tri','photo','ptilt','friend','turn','no'));room(nw-.12,A['thats']-.08,.7);walk(nw,ph-.1,.14,.18,PZ,0,['E3','G3','A3','B3'])
rub(tr-.05,.3,.45);tap(tr+.25,2,.6);sx=A['photoE']-.18;put(W_,nz(load(SFX+'camera_shutter.wav')),sx-.03,.95);pl(CE,'E6',sx,.09);pl(PZ,'E3',ph+.05,.14,0,.4);pl(PZ,'G3',ph+.45,.14,0,.4)
rub(pt,.35,.45,-.3);rub(pt+.45,.4,.5,.4);pl(MB,'E4',pt+.05,.16,-.4,.5);pl(MB,'B3',pt+.5,.16,.4,.5);pl(MB,'E4',fr+.05,.13,0,.5)
rub(tu-.05,.3,.4);pl(BN,'E3',tu,.13,-.3,.22);pl(BN,'Gb3',tu+.4,.13,.3,.35);tap(tu+.02,5,.4,-.3);tap(tu+.42,5,.4,.3);pl(MB,'E3 E4',no-.02,.24,0,.7);tap(no-.03,0,.8)
th=A['thats'];amb(th-.08,A['dark']-.05,.005,45);put(W_,slide,th-.06,.5);pl(PZ,'E2 B2',th,.18,0,.8);walk(th+.36,A['notnote']-.1,.12,.15,PZ,2);pl(PZ,'D3',A['notnote'],.15,0,.6);pn=A['pnote'];put(W_,nz(load(SFX+'polaroid.wav'))[:int(.8*SR)],pn-.06,.55);snap(pn,1,1.);pl(GT,'E3 B3 E4',pn,.2,0,1.2);tap(pn,0,.8)
# ---------- the thread: green and blue are two notes
tq=A['thr'];walk(tq,A['greenS']-.15,.16,.2);q=NT[int(.5*SR):int(1.3*SR)];put(W_,nz(fade(q,.05,.1)),tq+.3,.35)
g_,b_=A['green'],A['blue'];rub(A['greenS'],.35,.5,-.3);snap(g_+.05,2,.7,-.3);pl(KA,'G4 B4',g_,.19,-.4,1.2);pl(GT,'G3 D4',g_,.16,-.3,1.2);rub(A['blueS'],.4,.5,.3);snap(b_+.12,4,.7,.3);pl(KA,'D5 Gb5 B5',b_+.02,.2,.4,1.6);pl(CE,'B5 Gb6',b_+.06,.09,.4,1.4);pl(GT,'B2 Gb3 B3',b_+.02,.18,.3,1.4)
rq_,an,sl=A['rnote'],A['any'],A['still'];put(W_,slide,rq_-.05,.45);pl(BN,'E2',rq_+.05,.15,0,.3);pl(BN,'Bb2',rq_+.5,.13,0,.3)
for i in range(3):rub(an-.05+.32*i,.26,.4,(-.4,.4,0)[i]);pl(KA,'G4',an+.05+.32*i,.10,(-.4,.4,0)[i],.4)
pl(MB,'G3',sl,.24,0,.5);tap(sl,0,.8);pl(BN,'E3',sl+.48,.15,0,.22);pl(BN,'Eb3',sl+.70,.15,0,.22);pl(BN,'D3',sl+.92,.16,0,.6)
wq=A['won'];pl(GT,'G3 B3 D4 G4',wq,.2,0,1.5);pl(KA,'G5 B5 D6',wq+.05,.14);walk(wq+.36,A['dark']-.25,.15,.2,GT,0,['G3','D4','B3','D4'])
# ---------- power cut: everything stops on one switch
dk=A['dark'];put(W_,TP[0],dk-.04,1.4);pl(TI,'E2',dk-.02,.32);la=A['lady'];amb(la-.2,A['lines']-.1,.007,60,.4);put(W_,nz(load(SFX+'footsteps_soft_indoor.wav'))[:int(.7*SR)],la-.1,.10)
for i,n in enumerate(('E3','B3','E4')):pl(GT,n,la+.1+i*.42,.13,0,2.2)
rub(la+.2,.3,.35);kn=A['knowA'];pl(GT,'G3',kn,.13,0,1.8);pl(GT,'D4',kn+.5,.12,0,1.8);rub(kn,.35,.35,-.3);pl(KA,'B4',kn+1.0,.10,0,1.6)
# ---------- five lines, five notes going up
li=A['lines'];amb(li-.1,A['finger']-.1,.004,75);pl(GT,'E2 B2 E3',li,.18,0,2.);q=NT[int(.4*SR):int(1.*SR)]
for k in range(3):tap(li+.6+.25*k,k+1,.4,-.3)
for i,(n,m) in enumerate((('E4','E3'),('Gb4','B2'),('G4','E3'),('B4','G3'),('E5','E3'))):
    x=A[f'n{i+1}'];rub(x-.22,.16,.55,-.4,.6+.1*i);tap(x-.02,0,.9,-.3);pl(KA,n,x-.01,.23,-.3+.1*i,1.4);pl(GT,m,x-.01,.17,0,1.)
f5=A['five'];pl(GT,'E3 G3 B3 E4',f5+.45,.18,0,1.6);tap(f5+.02,2,.5);pl(KA,'G5',f5+.02,.12);pl(KA,'B5 E6',f5+.98,.15)
# ---------- the first quiet smile, the button
fg=A['finger'];se=A['see'];amb(fg-.1,se-.1,.007,60)
for i,n in enumerate(('E3','B3','E4','Ab4','B4','E5','B4','Ab4')):pl(GT,n,fg+i*.34,.17 if fg+i*.34<se-.1 else .0001,.1*(-1)**i,1.8)
pl(KA,'E5 Ab5',fg+.02,.13);pl(KA,'B5',fg+.7,.12);import cta_card as CTA
for n,t,g in CTA.events(fg+.35,PLAT):put(W_,nz(load(SFX+n+'.wav')),t,g*(.32 if n=='ui_bell' else .42 if n!='woosh_air' else .5))
# ---------- now you see it: the walking figure comes back whole
nl,te_,fo,wo,l1,l2,l3=(A[k] for k in('notlook','test','fooled','wont','lifts','bends','feels'));buzz(se-.1,fo-.1);amb(se-.1,fo-.1);walk(se,te_-.15,.17,.22);tap(te_,0,1.);snap(te_+.05,1,.8);pl(GT,'E2 B2 E3 G3 B3 E4',te_-.02,.21,0,1.6);pl(KA,'B5 E6',te_+.05,.14);pl(TI,'E2',te_-.02,.26)
room(fo-.1,wo-.08,.6);[pl(BN,n,fo+o,.11,0,.2) for n,o in(('E2',0),('G2',.2),('Bb2',.4),('A2',.6))]
buzz(wo-.08,A['clook']-.12);amb(wo-.08,A['clook']-.12);walk(wo,l1-.15,.16,.22)
rub(l1-.1,.35,.55);snap(l1+.25,1,1.);pl(GT,'E3 B3 E4',l1,.19,0,1.);pl(KA,'E5 B5',l1+.25,.17);snap(l2+.05,1,1.,-.5);snap(l2+.42,4,1.,.5);pl(GT,'G3 D4 G4',l2,.19,0,1.);pl(KA,'G5 D6',l2+.25,.17);rub(l3,.5,.7,.4,1.);pl(GT,'B3 Gb4 B4',l3,.19,0,1.);pl(KA,'B5 Gb6' if 0 else 'B5 E6',l3+.3,.18)
for x in(l1,l2,l3):put(W_,TP[3],x+.14,.5);tap(x+.36,4,.35)
# ---------- the machine that can only copy looks
ck,do,mk_=A['clook'],A['does'],A['mark'];room(ck-.12,do+.3);flash(ck,.8);flash(ck+.35,.7);sly(ck+.05,.17,.24)
for x,p in((ck+.45,-.4),(ck+.85,.4)):snap(x,2,.9,p);put(W_,slide,x-.25,.4,p)
de=mk_-.12-do;n=int((de+.1)*SR);x=np.cumsum(np.linspace(1,.12,n))/1.;h=mach[np.minimum(x.astype(int),len(mach)-1)]*np.linspace(3.2,.6,n);put(W_,fade(h,.02,.1),do)                                 # hum winds down
for i,o in enumerate((.05,.21,.37,.51)):flash(do+o,.5-.09*i);tap(do+o,i,.8-.12*i)
g_l=note(BN,'E3')[:int(1.2*SR)];n=int(1.0*SR);x=np.cumsum(np.linspace(1,.45,n));put(U,fade(np.interp(x,np.arange(len(g_l)),g_l),.01,.3),do+.1,.17);put(W_,drop,min(mk_-.35,do+1.),.7)
pl(PZ,'B3',mk_-.05,.16,0,.4);tap(mk_+.25,0,1.3);pl(TI,'E2',mk_+.25,.38);pl(GT,'E2 B2 E3 Ab3 B3 E4',mk_+.25,.24,0,1.6);pl(KA,'E5 B5 E6',mk_+.27,.17)
# ---------- it was never a game
gm,t3,nu,cn=A['game'],A['three'],A['nums'],A['cnt'];amb(gm-.12,nu-.1,.005,45);put(W_,slide,gm-.1,.5);pl(GT,'E3 G3 B3',gm,.17,0,2.);pl(TI,'E2',gm,.2);d=(A['threeE']-t3+.75)/3
for i,(k,g) in enumerate((('E5','E3 B3'),('G5','G3 D4'),('B5','B2 Gb3'))):pl(KA,k,t3+.02+i*d,.17,-.4+.4*i,1.4);pl(GT,g,t3+.02+i*d,.17,0,1.4);tap(t3+.05+i*d,i,.45,-.4+.4*i)
amb(nu-.1,A['so']-.1,.007,14);snap(nu,2,.9);pl(PZ,'E2',nu,.2,0,.8);z=nu+.6;i=0
while z<cn+.35:                                                                                                       # the pile grows faster and faster
    snap(z,i,.35+.02*i,rng.uniform(-.6,.6));tap(z,i,.25,rng.uniform(-.6,.6));z+=max(.055,.34*.90**i);i+=1
for i,n in enumerate(('E2','G2','A2','B2','D3')):pl(PZ,n,nu+.6+(cn-nu-.6)*i/5,.15,0,.6)
pl(TI,'E2',cn+.33,.36);pl(GT,'E2 B2 E3 G3',cn+.33,.21,0,1.8);put(W_,drop,cn+.3,.8);put(W_,nz(load(SFX+'ui_pop.wav')),cn+.55,.22)
# ---------- the note he lifted; hand it over again (last chord leads back into the first)
s_,me,re_,fk,co,do2,tn_,ag=(A[k] for k in('so','memo','real','fake','comm','dont','then','again'));buzz(s_-.1,DUR);amb(s_-.1,DUR,.007,2);rub(s_,.4,.5);snap(s_+.35,1,.8);pl(KA,'E5 B5',s_+.35,.15);walk(me,re_-.2,.15,.2)
pl(PZ,'E3',re_-.02,.24,-.6,.6);tap(re_-.05,1,.45,-.4);pl(PZ,'Bb3',fk-.02,.24,.6,.6);tap(fk-.02,3,.45,.4);pl(GT,'E3 B3 D4 Gb4',co,.18,0,1.2);put(W_,nz(load(SFX+'ui_pop.wav')),co,.25);tap(do2,0,.5);pl(GT,'A3',do2,.15);pl(GT,'G3',do2+.36,.15)
rub(tn_,.35,.5);pl(GT,'D3',tn_,.17);pl(GT,'B2',ag+.02,.17);pl(GT,'Gb3',ag+.36,.15);pl(GT,'B3',DUR-.18,.14,0,.18);snap(DUR-.14,0,.6)
# ---------- balance
ev=np.sqrt(np.maximum(0,F(np.pad(vo,(0,max(0,N-len(vo))))[:N]**2,1,4,'lowpass')));k=np.clip(ev/.07,0,1)
ir=rng.normal(0,1,(int(.7*SR),2))*np.exp(-np.arange(int(.7*SR))/SR*8)[:,None];ir=np.stack([F(ir[:,c],2,4200,'lowpass') for c in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));U+=.15*np.stack([fftconvolve(U[:,c],ir[:,c])[:N] for c in(0,1)],1)
W_*=1.12*(1-.40*k)[:,None];U*=(.76*(1-.40*k))[:,None];gn=np.ones(N)
for p in Q:
    if p[2]>DUR:break
    m=slice(int(p[1]*SR),int(p[2]*SR));dd=10*np.log10((V[m]**2).mean()/((W_+U)[m]**2).mean())
    if dd<11:gn[int((p[1]-.05)*SR):int((p[2]+.05)*SR)]=10**(-min(11,11-dd)/20)
wn=np.hanning(int(.12*SR));gn=fftconvolve(np.pad(gn,len(wn),'edge'),wn/wn.sum(),'same')[len(wn):-len(wn)];W_*=gn[:,None];U*=gn[:,None]
fo=np.ones(N);f=int(.05*SR);fo[-f:]=np.linspace(1,0,f);M=(V+W_+U)*fo[:,None]
r=lambda b,m:round(20*np.log10(np.sqrt((b[m]**2).mean())+1e-9),1);m=ev>.05;print('under speech dB: voice',r(V,m),'world',r(W_,m),'score',r(U,m),'| gaps: world',r(W_,~m),'score',r(U,~m))
for i,p in enumerate(Q):
    if p[2]>DUR:break
    a=slice(int(p[1]*SR),int(p[2]*SR));d=r(V,a)-r(W_+U,a)
    if d<7:print('tight',i,round(d,1),p[3])
sf.write(f'/tmp/raju/mix_{LG}_{PLAT}.wav',M/max(1,abs(M).max()/.95),SR)

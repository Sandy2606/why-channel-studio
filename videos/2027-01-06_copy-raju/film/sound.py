# Copy Raju soundtrack: every rhythm is paper; Raju = bassoon + machine; you = nylon guitar / kalimba. python3 film/sound.py te yt [end]
import json,re,base64,functools,subprocess,sys,numpy as np,soundfile as sf
from scipy.signal import fftconvolve,butter,sosfiltfilt
LG,PLAT=sys.argv[1:3];SR=44100;SFX='../../sfx/';rng=np.random.default_rng(3)
J=json.load(open(f'film/time_{LG}.json'));Q=J['p'];S=lambda k:Q[k][1];E=lambda k:Q[k][2];WD=lambda k,i:J['w'][k][i][1];DUR=float(sys.argv[3]) if len(sys.argv)>3 else J['dur'];N=int(DUR*SR)
def load(p,af=None):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p]+(['-af',af] if af else [])+['-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
F=lambda x,n,f,t:sosfiltfilt(butter(n,f,t,fs=SR,output='sos'),x)
V,W_,U=np.zeros((N,2)),np.zeros((N,2)),np.zeros((N,2))
def pan(x,p):a=(p+1)*np.pi/4;return np.stack([x*np.cos(a),x*np.sin(a)],1)
def put(b,x,t,g=1.,p=0.):
    if x.ndim==1:x=pan(x,p)
    i=int(t*SR);j=max(0,-i);i=max(0,i);n=min(len(x)-j,N-i)
    if n>0:b[i:i+n]+=x[j:j+n]*g
def fade(x,a=.004,b=.05):x=x.copy();n,m=max(1,int(a*SR)),max(1,int(b*SR));x[:n]*=np.linspace(0,1,n);x[-m:]*=np.linspace(1,0,m);return x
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
C2,CZ,CD,CO,CR=S(3)-.38,E(6)+.22,S(9)-.28,S(13)-.22,WD(14,2)-.12
# ---------- shop
buzz(0,CZ+.2);night=np.tile(load(SFX+'amb/rooftop_evening_city.mp3','afftdn=nr=18:nf=-40,highpass=f=150'),6);nb=night[:int(CZ*SR)];put(W_,fade(nz(nb,.007),.05,.4),0)
snap(.12,0,.9,.1);rub(.32,.5,.5);snap(.82,2,.7);rub(S(1)-.05,.4,.35,-.2)
rub(S(2)-.05,.45,.6);put(W_,slide,S(2)-.1,.4);snap(S(2)+.42,1,1.1);pl(CE,'E6',S(2)+.45,.10)
snap(C2+.16,3,.6);snap(S(3)+.10,1,1.15,-.5);snap(WD(3,1)+.16,4,1.15,.5);rub(S(3)-.05,.55,.55,-.3);rub(WD(3,1)-.02,.5,.5,.3)
snap(E(3)+.2,2,1.);tap(S(5)-.05,1,.4,-.4);tap(WD(5,2),3,.4,.4);rub(S(6)-.1,.4,.4);tap(WD(6,2)+.02,0,.6)
# score: a curious walking figure in E minor pentatonic, plucked; the beat under it is card taps
bt=.42;wk=['E3','B3','G3','B3','D3','A3','G3','B2']
def walk(a,b,g=.20,beat=.22,ins=GT,sh=0):
    i=0;t=a
    while t<b-.1:
        pl(ins,wk[(i+sh)%8],t,g*(1 if i%2==0 else .7),-.15 if i%2 else .15,.9)
        if beat:tap(t,5+i%5,beat*(1 if i%2 else .6),.25 if i%2 else -.25)
        i+=1;t=a+i*bt
pl(GT,'E2 E3 B3 G4',.04,.22);walk(.46,S(2)-.2)
for i,n in enumerate(('E4','G4','A4','B4','D5')):pl(GT,n,S(2)+.02+i*.085,.17)
pl(KA,'E5 B5',S(2)+.45,.2)
pl(GT,'D3 A3',S(3)+.10,.22,-.5);pl(GT,'E3 B3',WD(3,1)+.16,.22,.5)
pl(TI,'E2',S(4)-.08,.24);pl(GT,'E3 B3 E4 G4',S(4)-.08,.20,0,2.2);pl(KA,'B4',S(4)+.8,.12);pl(KA,'E5',S(4)+1.2,.12)
pl(PZ,'E3',S(5)-.02,.24,-.6,.6);pl(PZ,'Bb3',WD(5,2)-.02,.24,.6,.6)
walk(S(6)-.05,WD(6,2)-.1,.14,0);pl(GT,'E3 B3 D4 Gb4 B4',WD(6,2),.2,0,1.6);pl(KA,'B5',WD(6,2)+.06,.16)
# ---------- into the lines of the note, the bank draws itself
q=quill[int(.4*SR):int(2.7*SR)];put(W_,nz(fade(q,.1,.4)),CZ+.05,.55);put(W_,nz(load(SFX+'woosh_air.wav')),CZ-.35,.18)
gl=['E4','G4','A4','B4','D5','E5','G5','A5','B5']
for i,n in enumerate(gl):pl(KA,n,CZ+.12+i*.12,.10+.008*i,-.8+.2*i)
bw=WD(8,3);pl(GT,'E2 B2 E3 G3 B3 E4',bw-.05,.22,0,2.2);pl(KA,'E5 G5 B5',bw-.02,.13);pl(TI,'E2',bw-.05,.26);tap(bw-.05,0,1.)
put(W_,fade(nz(night[int(14*SR):int((14+CD-bw)*SR)],.007),.2,.1),bw)
# ---------- your desk: you = guitar, each idea adds a note
put(W_,slide,CD,.6);snap(CD+.3,2,.8);tap(CD+.33,1,.9);tap(S(9)+.36,4,.5,-.4);walk(S(9)+.02,S(10)-.3,.17,.2,GT,0);rub(S(10)-.55,.3,.3,.4)
d0,d1=S(10)-.05,E(10)+.25;q=quill[int(4.0*SR):int((4.0+d1-d0)*SR)];put(W_,nz(fade(q,.02,.08)),d0,.85,.3)
for i,n in enumerate(('E4','G4','B4','D5')):pl(GT,n,d0+.08+i*(d1-d0)/4,.18,.3)
st=S(11)+.13;put(W_,stamp,st-.02,1.6);tap(st,0,1.2);pl(TI,'E2',st,.3);pl(GT,'E3 B3 E4',st,.2);tap(S(11)+.5,3,.5,.4)
pl(KA,'E5 G5 B5 E6',S(12)-.03,.17);pl(GT,'G3 B3 D4 G4',S(12)-.03,.2);snap(S(12)-.03,1,.9);tap(S(12)+.14,2,.6)
# ---------- across the street: the music stops, his machine hums
flash=lambda t,g:put(W_,fade(nz(CP[int(.25*SR):int(.85*SR)],.1),.05,.25),t,g)
put(W_,fade(nz(night[int(4*SR):int((4+DUR-CO)*SR)],.010),.1,.05),CO);flash(S(13)+.08,.75);flash(WD(14,1)-.08,.6)
put(W_,fade(nz(hum[int(1*SR):int((1+DUR-CO)*SR)],.012),.5,.05),CO)
pl(PZ,'E2',CO+.02,.26,0,.8);pl(BN,'E3',S(13)+.3,.10,.2,.25)
th=[('E2',0,.17),('G2',.21,.17),('Bb2',.42,.17),('A2',.63,.35)]                                                     # Raju's tune: four sly steps on the bassoon
for n,o,d in th:pl(BN,n,S(14)-.04+o,.22,.2,d+.05);tap(S(14)-.04+o,6,.3,.3)
for i in range(4):tap(CR+.02+i*.055,2+i,.55,-.6+.4*i)                                                            # fingers on the lid
w=WD(14,3);flash(w-.1,1.1);tap(w+.1,0,1.);pl(BN,'E2 B2',w+.06,.2,0,.9);pl(TI,'E2',w+.06,.34);pl(PZ,'E2 E3 Bb3',w+.06,.28,0,1.)
for i,n in enumerate(('E3','D3','Bb2','A2','E2')):pl(BN,n,w+.52+i*.12,.17,.2,.13 if i<4 else .5)
# ---------- balance
ev=np.sqrt(np.maximum(0,F(np.pad(vo,(0,max(0,N-len(vo))))[:N]**2,1,4,'lowpass')));k=np.clip(ev/.07,0,1)
ir=rng.normal(0,1,(int(.7*SR),2))*np.exp(-np.arange(int(.7*SR))/SR*8)[:,None];ir=np.stack([F(ir[:,c],2,4200,'lowpass') for c in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));U+=.15*np.stack([fftconvolve(U[:,c],ir[:,c])[:N] for c in(0,1)],1)
W_*=(1-.40*k)[:,None];U*=(.62*(1-.40*k))[:,None];gn=np.ones(N)
for p in Q:
    if p[2]>DUR:break
    m=slice(int(p[1]*SR),int(p[2]*SR));dd=10*np.log10((V[m]**2).mean()/((W_+U)[m]**2).mean())
    if dd<8:gn[m]=10**(-min(6,8-dd)/20)
wn=np.hanning(int(.12*SR));gn=fftconvolve(np.pad(gn,len(wn),'edge'),wn/wn.sum(),'same')[len(wn):-len(wn)];W_*=gn[:,None];U*=gn[:,None]
fo=np.ones(N);f=int(.12*SR);fo[-f:]=np.linspace(1,0,f);M=(V+W_+U)*fo[:,None]
r=lambda b,m:round(20*np.log10(np.sqrt((b[m]**2).mean())+1e-9),1);m=ev>.05;print('under speech dB: voice',r(V,m),'world',r(W_,m),'score',r(U,m),'| gaps: world',r(W_,~m),'score',r(U,~m))
for i,p in enumerate(Q):
    if p[2]>DUR:break
    a=slice(int(p[1]*SR),int(p[2]*SR));d=r(V,a)-r(W_+U,a)
    if d<7:print('tight',i,round(d,1),p[3])
sf.write(f'/tmp/raju/mix_{LG}_{PLAT}.wav',M/max(1,abs(M).max()/.95),SR)

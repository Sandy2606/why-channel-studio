# sound-only cut: narration in the centre, story sounds placed round the listener. python3 mix.py te|en
import sys,types,subprocess,json,numpy as np,soundfile as sf
sys.modules['sounddevice']=types.ModuleType('sounddevice')
import slab
from scipy.signal import fftconvolve,butter,sosfiltfilt
SR=44100;l=sys.argv[1]
def load(p,af=None):
    c=['ffmpeg','-v','error','-i',p]+(['-af',af] if af else[])+['-ac','1','-ar',str(SR),'-f','f32le','-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).astype(float)
sos=lambda x,n,f,t:sosfiltfilt(butter(n,f,t,fs=SR,output='sos'),x)
h=slab.HRTF.kemar();v=np.array(h.sources.vertical_polar,float)
D={int(round(v[i][0]))%360:h.data[i].data for i in range(len(v)) if abs(v[i][1])<.1}   # 90 = left, 180 = behind, 270 = right
def hr(a):
    a%=360;lo=int(a//5*5);w=(a-lo)/5;return D[lo%360]*(1-w)+D[(lo+5)%360]*w
def spat(x,a0,a1=None,room=1.):
    a1=a0 if a1 is None else a1;N=len(x);out=np.zeros((N+SR//4,2));B=4;w=N//B
    for b in range(B+1):
        y0=x*np.clip(1-abs(np.arange(N)-b*w)/w,0,1);f=hr(a0+(a1-a0)*b/B)
        for c in(0,1):y=fftconvolve(y0,f[:,c]);out[:len(y),c]+=y
    for da,dl,g in[(70,.011,.10),(-95,.017,.08),(165,.024,.06),(35,.037,.045),(-60,.053,.03),(120,.074,.02)]:
        f=hr(a0+da);i=int(dl*SR)
        for c in(0,1):y=fftconvolve(x*g*room,f[:,c]);out[i:i+len(y),c]+=y
    return out
# ---- sources
sr=load('edit/steps_raw.mp3')
hi=sos(sr,2,2500,'high');sr=sr+1.3*hi                      # open up the grit so the outer-ear cue is audible
on=[1.52,2.38,3.98,5.33,6.69,8.05,9.53,10.8,12.0]
n=441;env=np.sqrt((sr[:len(sr)//n*n].reshape(-1,n)**2).mean(1));ons=[];k=0
while k<len(env)-1:
    if env[k]>.22*env.max():ons.append(k*.01-.02);k+=70
    else:k+=1
S=[]
for t in ons:
    a=max(0,int(t*SR));s=sr[a:a+int(.6*SR)].copy()
    if len(s)<.5*SR:continue
    s*=np.minimum(1,np.linspace(5,0,len(s)));S.append(s/abs(s).max())
print('steps found',len(S),[round(x,2) for x in ons])
kn=load('edit/knock_raw.mp3')[int(2.77*SR):int(3.25*SR)].copy();kn*=np.minimum(1,np.linspace(6,0,len(kn)));kn/=abs(kn).max()
tap=sos(kn,2,1500,'low');tap/=abs(tap).max()
# ---- events: each returns stereo
def tl(dur):return np.zeros((int(dur*SR),2))
def add(o,y,t,g=1.):
    i=int(t*SR);m=min(len(y),len(o)-i);o[i:i+m]+=y[:m]*g
rng=np.random.default_rng(3)
def walk(a0=70,a1=205,n=7,gap=.6,g0=.45,g1=.85,stop=True):
    o=tl(n*gap+(1.2 if stop else .3));A=np.linspace(a0,a1,n+1)
    for k in range(n):add(o,spat(S[k%len(S)],A[k],A[k+1]),.1+k*gap+rng.uniform(-.02,.02),(g0+(g1-g0)*k/(n-1))*(1 if k%2 else .93))
    if stop:add(o,spat(S[(n+1)%len(S)],a1),.1+n*gap+.08,g1*1.05)
    return o
def itd(ms):
    o=tl(2.1);d=int(abs(ms)/1000*SR+.5)
    for t in(.35,1.1):
        i=int(t*SR);o[i+(d if ms<0 else 0):,0][:len(tap)]+=tap*.42;o[i+(d if ms>0 else 0):,1][:len(tap)]+=tap*.42
    return o
def flat_open():
    o=tl(2.3);m=np.stack([sos(S[1],2,[500,3500],'band')]*2,1)
    add(o,m,.1,.5);add(o,m,.55,.5);add(o,spat(S[2],80,100),1.1,.7);add(o,spat(S[3],250,265),1.65,.8);return o
def frontback():
    o=tl(2.2);add(o,spat(S[4],0),.2,.75);add(o,spat(S[4],180),1.2,.95);return o
def ring():
    o=tl(1.9);b=S[5][:int(.09*SR)]*np.linspace(1,0,int(.09*SR))
    for k in range(16):add(o,spat(b,90+k*22.5,room=.4),.1+k*.1,1.1)
    return o
def knocks():
    o=tl(4.6)
    for t,a in((.5,55),(1.8,305),(3.1,232)):
        for j in(0,.24):add(o,spat(kn+.6*sos(kn,2,1200,'high'),a),t+j,.9)
    return o
EV={1:walk(),4:flat_open(),5:itd(0),6:itd(.66),9:walk(150,185,2,.62,.7,.9,False),11:tl(1.7),12:frontback(),16:ring(),18:tl(.9),19:knocks(),20:tl(.35)}
# ---- voice
L=json.load(open('edit/lines.json'))[l];tempo=1.10 if l=='te' else 1.08;raw={k:load(f'voice/raw_{l}{k}.mp3') for k in(1,2)}
def squeeze(x,mx=.24,keep=.17):
    w=int(.01*SR);e=np.sqrt((x[:len(x)//w*w].reshape(-1,w)**2).mean(1));q=e<max(e)*.02;out=[];i=0
    while i<len(e):
        j=i
        while j<len(e) and q[j]==q[i]:j+=1
        seg=x[i*w:j*w]
        if q[i] and (j-i)*.01>mx:
            a=int(keep/2*SR);f=min(220,a);p,r=seg[:a].copy(),seg[-a:].copy();p[-f:]*=np.linspace(1,0,f);r[:f]*=np.linspace(0,1,f);seg=np.concatenate([p,r])
        out.append(seg);i=j
    return np.concatenate(out)
T=[];parts=[];t=.12
for i,(hh,a,b) in enumerate(L):
    y=squeeze(raw[hh][int(a*SR):int(b*SR)]);f=int(.008*SR);y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f)
    sf.write('/tmp/x.wav',y,SR);y=load('/tmp/x.wav',f'atempo={tempo},highpass=f=70');T.append([i+1,t,t+len(y)/SR]);parts.append((t,y,None));t+=len(y)/SR
    if i+1 in EV:t+=.12;parts.append((t,None,EV[i+1]));t+=len(EV[i+1])/SR
    else:t+=.26
N=int((t+.1)*SR);V=np.zeros((N,2));E=np.zeros((N+SR,2))
for s,y,e in parts:
    i=int(s*SR)
    if y is not None:V[i:i+len(y)]+=y[:,None]
    else:E[i:i+len(e)]+=e
E=E[:N];V*=.11/np.sqrt((V[abs(V).max(1)>.01]**2).mean());E*=.62
tone=sos(np.random.default_rng(1).standard_normal((N,2)).T,2,[80,700],'band').T*.0016
x=V+E+tone;x=np.where(abs(x)>.8,np.sign(x)*(.8+.18*np.tanh((abs(x)-.8)/.18)),x)
sf.write(f'/tmp/mix_{l}.wav',x,SR);json.dump({'lines':T,'events':[[k,p[0],p[0]+len(p[2])/SR] for k,p in zip(sorted(EV),[q for q in parts if q[2] is not None])],'dur':N/SR},open(f'edit/timing_{l}.json','w'))
print(l,'duration',round(N/SR,1));w=json.load(open(f'edit/timing_{l}.json'))['events']
for k,a,b in w:
    s=x[int(a*SR):int(b*SR)];r=20*np.log10(np.sqrt((s**2).mean(0))+1e-9);print('event after line',k,round(a,1),'L/R dB',r.round(1),'peak',abs(s).max().round(2))

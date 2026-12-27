# "Behind You": continuous night world under the narration. python3 world.py te
import sys,types,subprocess,json,re,numpy as np,soundfile as sf
sys.modules['sounddevice']=types.ModuleType('sounddevice')
import slab
from scipy.signal import fftconvolve,butter,sosfiltfilt
SR=44100;l='te';rng=np.random.default_rng(5);SFX='../../sfx/'
def load(p,af=None):
    c=['ffmpeg','-v','error','-i',p]+(['-af',af] if af else[])+['-ac','1','-ar',str(SR),'-f','f32le','-']
    return np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.float32).astype(float)
F=lambda x,n,f,t:sosfiltfilt(butter(n,f,t,fs=SR,output='sos'),x)
rms=lambda x:np.sqrt((x**2).mean())
h=slab.HRTF.kemar();v=np.array(h.sources.vertical_polar,float)
D={int(round(v[i][0]))%360:h.data[i].data for i in range(len(v)) if abs(v[i][1])<.1}   # 90 left, 180 behind, 270 right
# diffuse-field equalisation: divide out what all 710 directions share (ear canal, test speaker); same filter on both ears, so timing is untouched
def _eq():
    n=4096;M=np.mean([abs(np.fft.rfft(d.data,n,axis=0))**2 for d in h.data],0).mean(1);f=np.fft.rfftfreq(n,1/SR);S=np.array([M[(f>=q/1.12)&(f<=q*1.12+12)].mean() for q in f])
    ref=S[(f>300)&(f<3000)].mean();g=np.sqrt(ref/S);g=np.clip(g,10**(-16/20),10**(12/20));g[f<120]=g[f>=120][0];g[f>14000]=g[f<=14000][-1]
    lm=np.log(np.concatenate([g,g[-2:0:-1]]));c=np.fft.ifft(lm).real;w=np.zeros(n);w[0]=1;w[1:n//2]=2;w[n//2]=1;mp=np.fft.ifft(np.exp(np.fft.fft(c*w))).real[:1024];mp*=np.hanning(2048)[1024:];return mp
_q=_eq();_all=[np.stack([fftconvolve(d.data[:,c],_q)[:1400] for c in(0,1)],1) for d in h.data];_k=np.sqrt(2/np.mean([(y**2).sum() for y in _all]));_all=[y*_k for y in _all]
D={int(round(v[i][0]))%360:_all[i] for i in range(len(v)) if abs(v[i][1])<.1}
def elev(e):
    i=min(range(len(v)),key=lambda i:(abs(((v[i][0]+180)%360)-180)+abs(v[i][1]-e)));print('elevation used',v[i][:2]);return _all[i]
def hr(a):
    a%=360;lo=int(a//5*5);w=(a-lo)/5;return D[lo%360]*(1-w)+D[(lo+5)%360]*w
def spat(x,a0,a1=None,room=1.,f0=None):
    a1=a0 if a1 is None else a1;N=len(x);o=np.zeros((N+SR//4,2));B=4 if a0!=a1 else 1;w=N//B
    for b in range(B+1):
        y0=x*(np.clip(1-abs(np.arange(N)-b*w)/w,0,1));f=f0 if f0 is not None else hr(a0+(a1-a0)*b/B)
        for c in(0,1):y=fftconvolve(y0,f[:,c]);o[:len(y),c]+=y
    for da,dl,g in[(70,.011,.12),(-95,.017,.1),(165,.024,.08),(35,.037,.06),(-60,.053,.045),(120,.074,.035),(10,.103,.025)]:
        f=hr(a0+da);i=int(dl*SR)
        for c in(0,1):y=fftconvolve(x*g*room,f[:,c]);o[i:i+len(y),c]+=y
    return o
# ---------- narration cut into phrases
W=json.load(open('voice/words.json'));L=json.load(open('edit/lines.json'))[l]
T=[x.split('\t')[1] for x in open(f'script_{l}_final.txt').read().strip().split('\n')]
CUT={3:['స్పీకర్లు.'],4:['ఉంటాయి.'],7:['వెళ్లిపోయింది!','పంపాం.'],8:['పిలిస్తే...','తాకుతుంది.','చేరుతుంది.'],10:['చేరుతుంది.','చేరుతుంది!'],12:['లేవు!','మారుస్తాయి.','మారుస్తాయి.'],13:['కుదరట్లేదా?','మార్చేశారు.','అంతే!'],15:['కొట్టించామో?'],16:['కొలిచారు.'],18:['శబ్దాలే.','నిలబెట్టింది...'],20:['చేయండి.','వినాలా?']}
raw={k:load(f'voice/raw_{l}{k}.mp3') for k in(1,2)}
def quiet(x,a,b):                                            # quietest point between two times
    w=220;s=x[int(a*SR):int(b*SR)];e=[rms(s[i:i+w]) for i in range(0,max(1,len(s)-w),w//2)];return a+(int(np.argmin(e))*w/2+w/2)/SR
P={}
for hh in(1,2):
    w=[x for x in W[f'{l}{hh}'] if x['type']=='word' and not re.fullmatch(r'\[?[a-z ]+\]?',x['text'].strip())];q=0
    for i in range((hh-1)*10,hh*10):
        n=len(T[i].replace('1998లో','a b c d').replace('710','a b c').split());ws=w[q:q+n];q+=n;a,e=L[i][1],L[i][2];part=1;k=0
        for c in CUT.get(i+1,[]):
            while ws[k]['text']!=c:k+=1
            m=quiet(raw[hh],ws[k]['end']-.05,ws[k+1]['start']+.05);P[(i+1,part)]=(hh,a,m);a=m;part+=1;k+=1
        P[(i+1,part)]=(hh,a,e)
st=load('edit/amb/story_te.mp3')
def squeeze(x,mx=.30,keep=.22):
    w=int(.01*SR);e=np.sqrt((x[:len(x)//w*w].reshape(-1,w)**2).mean(1));q=e<max(e)*.02;o=[];i=0
    on=np.where(~q)[0];e=e[on[0]:on[-1]+4];q=q[on[0]:on[-1]+4];x=x[on[0]*w:(on[-1]+4)*w]
    while i<len(e):
        j=i
        while j<len(e) and q[j]==q[i]:j+=1
        s=x[i*w:j*w]
        if q[i] and (j-i)*.01>mx:
            a=int(keep/2*SR);f=220;p,r=s[:a].copy(),s[-a:].copy();p[-f:]*=np.linspace(1,0,f);r[:f]*=np.linspace(0,1,f);s=np.concatenate([p,r])
        o.append(s);i=j
    return np.concatenate(o)
def voice(x,tempo=1.07,g=1.):
    y=squeeze(x);f=int(.008*SR);y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f);sf.write('/tmp/x.wav',y,SR);return load('/tmp/x.wav',f'atempo={tempo},highpass=f=70')*g
VC={k:voice(raw[a[0]][int(a[1]*SR):int(a[2]*SR)]) for k,a in P.items()}
VC['a']=voice(st[:int(4.72*SR)],1.);VC['b']=voice(st[int(4.72*SR):int(8.4*SR)],1.);VC['c']=voice(st[int(8.4*SR):int(10.66*SR)],1.)
ref=np.median([rms(y[abs(y)>.02]) for y in VC.values()])
for k in'abc':VC[k]=VC[k]*ref/rms(VC[k][abs(VC[k])>.02])
# ---------- order, with the pause after each phrase
S=[((1,1),.45),('a',2.1),((2,1),.5),((3,1),.75),((3,2),.45),((4,1),.2),((4,2),1.0),((5,1),1.75),((6,1),1.75),((7,1),.3),((7,2),.7),((7,3),.45),((8,1),1.25),((8,2),.45),((8,3),.3),((8,4),.5),((9,1),1.0),('b',1.7),
 ((10,1),.95),((10,2),1.05),((10,3),.7),((11,1),1.7),((12,1),.25),((12,2),.75),((12,3),.85),((12,4),.6),((13,1),.3),((13,2),.45),((13,3),.35),((13,4),.7),((14,1),.7),('c',3.3),((15,1),.4),((15,2),1.5),((16,1),.3),((16,2),.5),((17,1),.6),((18,1),.8),((18,2),.55),((18,3),1.6),((19,1),4.3),((20,1),.3),((20,2),.25),((20,3),.30)]
t=.25;A={};Z={};V=[]
for k,g in S:A[k]=t;Z[k]=t+len(VC[k])/SR;V.append((t,VC[k]));t=Z[k]+g
TOT=t;N=int(TOT*SR);print('duration',round(TOT,1))
# ---------- sources
sr=load('edit/steps_raw.mp3');sr=sr+1.5*F(sr,2,2500,'high');ST=[]
for a in(.37,1.10,2.35,3.05,4.32,5.59,6.88,8.13,9.41,10.67):
    s=sr[int((a-.0)*SR):int((a+.6)*SR)].copy();s*=np.minimum(1,np.linspace(5,0,len(s)));ST.append(s/abs(s).max())
kn=load('edit/knock_raw.mp3')[int(2.77*SR):int(3.25*SR)].copy();kn*=np.minimum(1,np.linspace(6,0,len(kn)));kn/=abs(kn).max();tap=F(kn,2,1500,'low');tap/=abs(tap).max()
br=F(load('edit/amb/breath.mp3'),2,[220,5200],'band');br/=rms(br)
def breath(g=1.):                                            # in, then a longer out
    n=int(2.7*SR);u=np.arange(n)/SR;e=np.where(u<1.05,.55*np.sin(np.pi*np.clip(u/1.05,0,1))**1.6,0)+np.where(u>1.2,np.sin(np.pi*np.clip((u-1.2)/1.5,0,1)**.6)**1.5,0)
    a=rng.integers(int(.5*SR),len(br)-n-SR);s=br[a:a+n];lo=F(s,2,[220,1900],'band')*1.25;m=u>1.1;return np.where(m,lo,s*.8)*e*.055*g
ck=load('edit/amb/clock.mp3');ck=F(ck,2,350,'high');w=int(.01*SR);e=np.sqrt((ck[:len(ck)//w*w].reshape(-1,w)**2).mean(1));i0=int(np.argmax(e))*w;tick=ck[max(0,i0-300):i0+int(.16*SR)].copy();tick*=np.linspace(1,0,len(tick))**1.3;tick/=abs(tick).max()
crk=load('edit/amb/creak.mp3');crk=crk[int(.25*SR):int(4.1*SR)];crk*=np.minimum(1,np.minimum(np.linspace(0,12,len(crk)),np.linspace(5,0,len(crk))));crk/=abs(crk).max()
wh=st[int(10.72*SR):int(12.05*SR)];sf.write('/tmp/x.wav',wh,SR);wh=load('/tmp/x.wav','asetrate=39000,aresample=44100,atempo=1.0');wh/=abs(wh).max()
hb=load('edit/amb/heart.mp3');hb/=abs(hb).max()
def loop(x,n,xf=1.):
    f=int(xf*SR);o=np.zeros(n+len(x));i=0;env=np.ones(len(x));env[:f]=np.sin(np.linspace(0,np.pi/2,f));env[-f:]=np.cos(np.linspace(0,np.pi/2,f))
    while i<n:o[i:i+len(x)]+=x*env;i+=len(x)-f
    return o[:n]
def curve(pts):                                              # (time,value) points
    u=np.arange(N)/SR;p=sorted(pts);return np.interp(u,[a for a,_ in p],[b for _,b in p])
X=np.zeros((N+4*SR,2))                                       # story sounds
def put(y,t,g=1.):
    i=int(t*SR);m=min(len(y),len(X)-i)
    if i<N:X[i:i+m]+=y[:m]*g
def steps(t,a0,a1,n,gap=.6,g0=.4,g1=.4):
    for k in range(n):
        q=k/max(1,n-1);put(spat(ST[(k*3+n)%10],a0+(a1-a0)*q,a0+(a1-a0)*min(1,q+1/n)),t+k*gap+rng.uniform(-.02,.02),(g0+(g1-g0)*q)*(1 if k%2 else .92))
def itd(t,ms,g=.5):
    y=np.zeros((len(tap)+200,2));d=int(ms/1000*SR+.5);y[:len(tap),0]+=tap;y[d:d+len(tap),1]+=tap;put(y,t,g)
# ---------- the scene
put(spat(crk,125,150),.9,.30)                                                    # the door, behind on the left
steps(A['a']+1.5,95,205,int((Z['a']+1.5-A['a']-1.5)/.6)+1,g0=.30,g1=.85)         # he walks in while the scene is set
put(spat(breath(),190),Z['a']+1.4,.8);put(spat(breath(),190),Z[(2,1)]-1.6,1.)
steps(A[(3,2)]+.25,140,215,6,g0=.45,g1=.6)                                       # "those footsteps"
steps(A[(4,1)]+.9,150,190,5,g0=.7,g1=.7);steps(A[(4,2)]+.3,70,290,7,.52,.6,.7)   # flat, then all round
itd(Z[(5,1)]+.35,0);itd(Z[(5,1)]+1.05,0);itd(Z[(6,1)]+.35,.66);itd(Z[(6,1)]+1.05,.66)
itd(Z[(7,2)]+.12,.66,.42);itd(A[(7,3)]+1.35,.66,.30)
put(spat(wh,92),Z[(8,1)]+.02,.27)                                                # the call from the left
put(spat(wh,92),A[(8,2)]+.9,.045);steps(A[(8,3)]+.2,95,120,4,.6,.35,.45)
steps(Z[(9,1)]-.25,165,185,2,.62,.8,.95)
put(spat(breath(),182),A['b']+.6,1.2);put(spat(breath(),182),Z['b']-.6,1.9);steps(Z['b']+1.15,190,190,1,g0=.55)
put(spat(kn,0),Z[(10,1)]+.22,1.5);put(spat(kn,180),Z[(10,2)]+.22,1.9);put(spat(breath(),180),A[(10,3)]+.4,1.2)
steps(Z[(12,2)]+.12,0,0,1,g0=.75);steps(Z[(12,3)]+.12,180,180,1,g0=1.)
up,dn=elev(60),elev(-40)
ta=F(rng.standard_normal(int(.09*SR)),2,[900,14000],'band')*np.linspace(1,0,int(.09*SR))**2;ta/=abs(ta).max()
for k in range(3):put(spat(ta,0,f0=up,room=.3),A[(13,4)]+.45+k*.2,.32);put(spat(ta,0,f0=dn,room=.3),A[(13,4)]+2.1+k*.2,.32)
for k in range(3):put(spat(ta,0,f0=up,room=.3),A[(14,1)]+2.0+k*.2,.30)
n=int((Z['c']+2.9-A['c']-.5)/.5);gs=np.linspace(.28,.72,n)                      # he comes closer
for k in range(n):put(spat(ST[(k*3+1)%10],182+k*22/n),A['c']+.5+k*.5+rng.uniform(-.015,.015),gs[k])
put(spat(breath(),215),Z['c']+.55,2.2)
CUT1=A[(15,1)]-.42                                                               # the world is switched off
flat=[]
for k in range(3):flat.append((Z[(15,2)]+.1+k*.42,ST[k*2]))
b=ST[5][:int(.07*SR)]*np.linspace(1,0,int(.07*SR));u=A[(16,1)]+.4;k=0
while u<Z[(16,2)]-1.4:put(spat(b,90+k*15,room=.4),u,.42);u+=.115;k+=1            # the measured ring
steps(A[(16,2)]+1.0,140,215,4,.5,.45,.6);steps(A[(17,1)]+.5,180,180,2,.65,.5,.5)
put(spat(breath(),180),A[(18,2)]-.1,1.7);steps(A[(18,2)]+.3,178,184,3,.55,.6,.9)
CUT2=A[(18,3)]-.10
for q,a in((.55,55),(1.8,305),(3.05,232)):
    for j in(0,.24):put(spat(kn+.6*F(kn,2,1200,'high'),a),Z[(19,1)]+q+j,1.15)
put(spat(crk,125,150),A[(20,3)]-2.0,.30)
# ---------- beds
rl=load(SFX+[f for f in('rain_light_loop.wav','rain_light_loop.mp3','amb/rain_light_loop.mp3') if __import__('os').path.exists(SFX+f)][0]);rl=F(rl,2,[250,7000],'band');rl/=rms(rl);R=np.zeros((N,2))
for k,a in enumerate((40,130,230,320)):
    x=loop(np.roll(rl,int(k*len(rl)/4.3)),N);f=hr(a)
    for c in(0,1):R[:,c]+=fftconvolve(x,f[:,c])[:N]
R=np.stack([.6*F(R[:,c],1,1500,'low')+.4*R[:,c] for c in(0,1)],1);R/=rms(R);th=F(load('edit/amb/rain.mp3'),2,260,'low')[int(13.6*SR):int(19.5*SR)];th*=np.minimum(1,np.minimum(np.linspace(0,6,len(th)),np.linspace(4,0,len(th))));th/=abs(th).max()
dr=load('edit/amb/drone.mp3');dr=dr+F(dr,2,[180,900],'band')*1.8;dr/=rms(dr);d1=loop(dr,N,3.);d2=np.roll(d1,int(.017*SR));DR=np.stack([d1,d2],1)
clk=np.zeros((N+SR,2));u=.6
while u<TOT-.3:
    y=spat(tick,60,room=1.4);i=int(u*SR);m=min(len(y),len(clk)-i);clk[i:i+m]+=y[:m];u+=1.
q=lambda a,b,val,f=.35:[(a,None),(a+f,val),(b-f,val),(b,None)]
def auto(base,spans):
    c=np.full(N,float(base));u=np.arange(N)/SR
    for a,b,val,f in spans:
        m=np.clip(np.minimum((u-a)/f,(b-u)/f),0,1);c=c*(1-m)+val*m
    return c
tests=(Z[(5,1)]-.7,Z[(6,1)]+1.75);lab=(A[(13,2)]-.2,A[(14,1)]+1.);dead1=(CUT1,A[(16,1)]+.1);dead2=(CUT2,Z[(18,3)]+1.35)
rain=auto(.0205,[(*tests,.005,.6),(Z[(11,1)]-1.2,Z[(11,1)]+1.6,.008,.4),(*lab,.004,1.2),(Z[(14,1)],CUT1,.027,1.),(*dead1,0,.012),(A[(16,1)],Z[(16,2)],.006,1.),(*dead2,0,.012),(Z[(19,1)]-.3,Z[(19,1)]+4.2,.010,.5)])
dron=auto(.018,[(*tests,.0,.8),(A['b'],Z[(10,3)],.026,1.5),(Z[(11,1)]-1.2,Z[(11,1)]+1.6,.006,.4),(*lab,.010,1.),(A[(14,1)]+1.5,CUT1,.045,3.),(*dead1,0,.012),(A[(16,1)],Z[(16,2)],.012,1.),(A[(18,1)],CUT2,.028,1.5),(*dead2,0,.012),(Z[(19,1)]-.3,Z[(19,1)]+4.2,.004,.5)])
clkg=auto(.10,[(*tests,.05,.5),(*lab,.03,1.),(*dead1,0,.012),(*dead2,0,.012),(Z[(19,1)]-.3,Z[(19,1)]+4.2,.03,.5)])
X=X[:N];X=np.where(abs(X)>.55,np.sign(X)*(.55+.25*np.tanh((abs(X)-.55)/.25)),X);gate=np.ones(N)
for a,b_ in((CUT1,Z[(15,2)]),(CUT2,Z[(18,3)]+1.2)):
    i,j=int(a*SR),int(b_*SR);f=int(.012*SR);gate[i:j]=0;gate[i-f:i]=np.linspace(1,0,f)
E=X*.60*gate[:,None]
for tt,s in flat:
    i=int(tt*SR);y=F(s,2,[500,3300],'band')*.33;m=min(len(y),N-i);E[i:i+m]+=y[:m,None]
H=np.zeros((N,2))
for a,b_,g in((Z[(11,1)]-.6,Z[(11,1)]+1.7,.33),(A['c']-1.,CUT1,.42)):
    i,j=int(a*SR),int(b_*SR);y=np.tile(hb,2)[:j-i]*np.linspace(.5,1,j-i)*g;H[i:j]+=y[:,None]
TH=np.zeros((N+8*SR,2))
for a,g in((A['a']+2.0,.16),(A[(9,1)]+.3,.12),(A[(14,1)]+1.2,.17),(A[(17,1)]-.2,.08),(A[(20,1)],.13)):
    i=int(a*SR);TH[i:i+len(th)]+=spat(th,30,room=0)[:len(th)]*g
world=R*rain[:,None]+DR*dron[:,None]+clk[:N]*clkg[:,None]+E+H+TH[:N]*(gate[:,None])
# the world shrinks to two tiny speakers, then opens again
nar=auto(0,[(Z[(3,1)]-1.75,A[(3,2)]+.15,1,.10),(A[(4,1)]+.2,A[(4,2)]+.1,1,.12),(Z[(18,1)]-1.45,A[(18,2)]-.05,1,.10)])
mono=F(world.mean(1),2,[480,3400],'band')*1.5
world=world*(1-nar[:,None])+mono[:,None]*nar[:,None]
vo=np.zeros(N)
for t0,y in V:i=int(t0*SR);vo[i:i+len(y)]+=y
vo*=.115/rms(vo[abs(vo)>.01])
world*=1.4;env=np.sqrt(fftconvolve(vo**2,np.ones(int(.12*SR))/int(.12*SR),'same').clip(0));duck=1-.26*np.clip(env/.08,0,1)
x=vo[:,None]+world*duck[:,None];x=np.where(abs(x)>.8,np.sign(x)*(.8+.18*np.tanh((abs(x)-.8)/.18)),x)
sf.write(f'/tmp/world_{l}.wav',x,SR);sf.write('/tmp/world_only.wav',world*duck[:,None],SR)
txt={'a':'అర్ధరాత్రి. బయట వర్షం. ఇంట్లో... మీరు ఒక్కరే.','b':'వింటున్నారా? అతను... ఇంకా అక్కడే ఉన్నాడు.','c':'ఇప్పుడు... మీ దగ్గరికి వస్తున్నాడు.'}
for i in range(1,21):
    rest=T[i-1].split();part=1
    for c in CUT.get(i,[]):j=rest.index(c);txt[(i,part)]=' '.join(rest[:j+1]);rest=rest[j+1:];part+=1
    txt[(i,part)]=' '.join(rest)
json.dump({'phr':[[str(k),A[k],Z[k],txt[k]] for k,_ in S],'dur':TOT,'cuts':[CUT1,CUT2]},open('edit/world_timing_te.json','w'))
def db(y):return round(20*np.log10(rms(y)+1e-9),1)
W2=world*duck[:,None]
for k,g in S:
    a,b_=int(A[k]*SR),int(Z[k]*SR);c=int((Z[k]+g)*SR);s=W2[b_:c];print(k,round(A[k],1),'voice',db(vo[a:b_]),'world under',db(W2[a:b_]),'| pause',round(g,2),'L/R',db(s[:,0]),db(s[:,1]),'pk',abs(s).max().round(2))
from scipy.signal import welch
def bands(n,y):
    y=y[int(50*SR):int(54*SR)];y=y.mean(1) if y.ndim>1 else y;f,p=welch(y,SR,nperseg=4096);print('LAYER',n,'level',db(y),[round(10*np.log10(p[(f>=a)&(f<b)].sum()/p.sum()+1e-9),1) for a,b in((60,200),(200,800),(800,1700),(1700,4200),(4200,9000))])
bands('rain',R*rain[:,None]*1.4);bands('drone',DR*dron[:,None]*1.4);bands('clock',clk[:N]*clkg[:,None]*1.4);bands('events',E*1.4)

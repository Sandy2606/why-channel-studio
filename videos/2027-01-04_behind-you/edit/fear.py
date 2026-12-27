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
VC['a']=np.concatenate([voice(st[:int(1.28*SR)],1.),np.zeros(int(.35*SR)),voice(st[int(2.62*SR):int(4.72*SR)],1.)]);VC['b']=voice(st[int(4.72*SR):int(8.4*SR)],1.);VC['c']=voice(st[int(8.4*SR):int(10.66*SR)],1.)
ref=np.median([rms(y[abs(y)>.02]) for y in VC.values()])
for k in'abc':VC[k]=VC[k]*ref/rms(VC[k][abs(VC[k])>.02])
# ---------- order: fear first, then the question, then two clues
S=[((1,1),.7),('a',2.6),((2,1),1.0),('b',2.3),('c',3.0),((3,1),.55),((3,2),.9),((5,1),1.55),((6,1),1.55),((7,1),.25),((7,2),.35),((7,3),.45),((9,1),.45),((10,1),.75),((10,2),.8),((10,3),.45),((11,1),1.2),((12,1),.2),((12,2),.7),((12,3),.7),((12,4),.6),((15,1),.35),((15,2),.6),((17,1),.6),((18,1),.5),((18,2),.5),((18,3),1.2),((19,1),4.1),((20,1),.25),((20,2),.2),((20,3),.3)]
t=.15;A={};Z={};V=[]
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
    a=rng.integers(int(.5*SR),len(br)-n-SR);s=br[a:a+n];lo=F(s,2,[220,1900],'band')*1.25;m=u>1.1;return np.where(m,lo,s*.8)*e*.045*g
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
put(spat(crk,125,150),Z[(1,1)]-.1,.34)
steps(A['a']+1.3,100,190,int((Z['a']+1.9-A['a']-1.3)/.62)+1,.62,.32,.95)
put(spat(breath(),190),Z[(2,1)]-.2,1.1)
put(spat(breath(),182),Z['b']-.15,1.9);steps(Z['b']+1.6,185,188,1,g0=.6)
n=int((Z['c']+2.0-A['c']-.3)/.48);gs=np.linspace(.34,.80,n)
for k in range(n):put(spat(ST[(k*3+1)%10],180+k*28/n),A['c']+.3+k*.48+rng.uniform(-.015,.015),gs[k]*(.42 if A['c']+.3+k*.48<Z['c']-.1 else 1.))
put(spat(breath(),225),Z['c']+.35,2.5)
CUT1=A[(3,1)]-.55
steps(A[(3,2)]+.25,150,205,5,.6,.40,.5)
itd(Z[(5,1)]+.25,0,.6);itd(Z[(5,1)]+.9,0,.6);itd(Z[(6,1)]+.25,.66,.6);itd(Z[(6,1)]+.9,.66,.6)
itd(Z[(7,2)]-.05,.66,.34);itd(A[(7,3)]+1.0,.66,.20);itd(A[(7,3)]+1.55,.66,.14)   # the same knock, still on the left
steps(A[(10,3)]+.5,180,180,1,g0=.34);steps(A[(10,3)]+1.9,176,176,1,g0=.40)            # he shifts his weight
steps(A[(12,4)]+.9,184,184,1,g0=.36);steps(A[(17,1)]+2.6,180,186,2,.62,.34,.40)
steps(Z[(9,1)]-.35,180,180,1,g0=.8)
put(spat(kn,0),Z[(10,1)]+.18,1.5);put(spat(kn,180),Z[(10,2)]+.18,1.9)
steps(Z[(12,2)]+.1,0,0,1,g0=.8);steps(Z[(12,3)]+.1,180,180,1,g0=1.)
steps(A[(15,2)]+.6,150,205,5,.55,.45,.55)
put(spat(breath(),182),A[(18,2)]-.3,1.6);steps(A[(18,2)]+.3,180,184,3,.55,.6,.9)
CUT2=A[(18,3)]-.10
for q,a in((.5,55),(1.7,305),(2.9,232)):
    for j in(0,.24):put(spat(kn+.6*F(kn,2,1200,'high'),a),Z[(19,1)]+q+j,1.15)
put(spat(crk,125,150),Z[(20,3)]-1.9,.28)
# ---------- beds: a drone only where there is danger; no rain, no hiss, silence behind the explanations
dr=load('edit/amb/drone.mp3');dr=dr+F(dr,2,[180,900],'band')*1.8;dr/=rms(dr);d1=loop(dr,N,3.);DR=np.stack([d1,np.roll(d1,int(.017*SR))],1)
def auto(base,spans):
    c=np.full(N,float(base));u=np.arange(N)/SR
    for a,b,val,f in spans:
        m=np.clip(np.minimum((u-a)/f,(b-u)/f),0,1);c=c*(1-m)+val*m
    return c
dron=auto(0,[(-.6,Z['b']+.5,.020,.6),(A['b'],CUT1,.030,2.),(Z['c']-.3,CUT1,.050,.9),(CUT1,A[(3,2)],0,.012),(A[(7,1)],Z[(7,3)]+.4,.009,1.2),(A[(11,1)]-.3,Z[(17,1)]+.5,.009,1.5),(A[(3,2)],Z[(3,2)]+.9,.014,.8),(A[(9,1)],Z[(10,3)]+.4,.013,1.5),(A[(18,1)],CUT2,.026,2.),(CUT2,TOT,0,.012),(A[(20,1)],TOT+2,.020,1.2)])
X=X[:N];X=np.where(abs(X)>.55,np.sign(X)*(.55+.25*np.tanh((abs(X)-.55)/.25)),X);gate=np.ones(N)
for a,b_ in((CUT1,A[(3,2)]),(CUT2,Z[(18,3)]+1.1)):
    i,j=int(a*SR),int(b_*SR);f=int(.012*SR);gate[i:j]=0;gate[i-f:i]=np.linspace(1,0,f)
H=np.zeros((N,2));i,j=int((Z['b']-.2)*SR),int(CUT1*SR);H[i:j]+=(np.tile(hb,3)[:j-i]*np.linspace(.30,.9,j-i)*.42)[:,None]
world=(DR*dron[:,None]+X*.62*gate[:,None]+H*gate[:,None])*1.4
vo=np.zeros(N)
for t0,y in V:i=int(t0*SR);vo[i:i+len(y)]+=y
vo*=.115/rms(vo[abs(vo)>.01]);env=np.sqrt(fftconvolve(vo**2,np.ones(int(.12*SR))/int(.12*SR),'same').clip(0));W2=world*(1-.30*np.clip(env/.08,0,1))[:,None]
x=vo[:,None]+W2;x=np.where(abs(x)>.8,np.sign(x)*(.8+.18*np.tanh((abs(x)-.8)/.18)),x);sf.write('/tmp/world_te.wav',x,SR)
txt={'a':'అర్ధరాత్రి. ఇంట్లో... మీరు ఒక్కరే.','b':'వింటున్నారా? అతను... ఇంకా అక్కడే ఉన్నాడు.','c':'ఇప్పుడు... మీ దగ్గరికి వస్తున్నాడు.'}
for i in range(1,21):
    rest=T[i-1].split();part=1
    for c in CUT.get(i,[]):j=rest.index(c);txt[(i,part)]=' '.join(rest[:j+1]);rest=rest[j+1:];part+=1
    txt[(i,part)]=' '.join(rest)
json.dump({'phr':[[str(k),A[k],Z[k],txt[k]] for k,_ in S],'dur':TOT},open('edit/fear_timing_te.json','w'),ensure_ascii=False)
def db(y):return round(20*np.log10(rms(y)+1e-9),1)
for k,g in S:
    a,b_=int(A[k]*SR),int(Z[k]*SR);s=W2[b_:int((Z[k]+g)*SR)];print(k,round(A[k],1),'voice',db(vo[a:b_]),'under',db(W2[a:b_]),'pause L/R',db(s[:,0]),db(s[:,1]),'pk',abs(s).max().round(2))

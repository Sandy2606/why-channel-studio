# v2: full-length natural steps + scuff, moving source, high-frequency detail so the outer-ear cue exists
import sys,types,subprocess,numpy as np,soundfile as sf
sys.modules['sounddevice']=types.ModuleType('sounddevice')
import slab
from scipy.signal import fftconvolve,butter,sosfiltfilt,welch
SR=44100;R='/home/claude/why-channel-studio/'
def load(p):
    b=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(b,np.float32).astype(float)
rng=np.random.default_rng(7)
h=slab.HRTF.kemar();v=np.array(h.sources.vertical_polar,float)
D={int(round(v[i][0]))%360:h.data[i].data for i in range(len(v)) if abs(v[i][1])<.1}
def hr(a):
    a%=360;lo=int(a//5*5);w=(a-lo)/5;return D[lo%360]*(1-w)+D[(lo+5)%360]*w
bp=lambda x,a,b:sosfiltfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def grain(dur,dens,a,b,shape):
    n=int(dur*SR);t=np.arange(n)/n
    y=bp(rng.standard_normal(n)*(.35+(rng.random(n)<dens)*rng.random(n)*9),a,b);return y/abs(y).max()*shape(t)
src=load(R+'sfx/amb/footsteps_stone.mp3')
on=[.50,1.63,2.82,3.98,5.19,6.41,7.60,8.77,9.94,11.07]
def step(k,g):
    s=src[int((on[k%10]-.02)*SR):int((on[k%10]+.42)*SR)].copy();s/=abs(s).max()
    s-=.55*sosfiltfilt(butter(2,170,'low',fs=SR,output='sos'),s)                 # less wooden thump
    n=int(.62*SR);y=np.zeros(n);y[:len(s)]+=s*np.minimum(1,np.linspace(6,0,len(s)))*.75
    def add(x,t,a):i=int(t*SR);m=min(len(x),n-i);y[i:i+m]+=x[:m]*a
    add(grain(.05,.02,1800,13000,lambda t:np.exp(-7*t)),.018,.34*rng.uniform(.8,1.2))                       # heel on grit
    add(grain(.09,.012,1500,11000,lambda t:np.exp(-5*t)),.018+rng.uniform(.10,.14),.22*rng.uniform(.8,1.2)) # toe
    add(grain(rng.uniform(.16,.24),.004,2200,14000,lambda t:np.sin(np.pi*t)**1.5),.26,.075*rng.uniform(.6,1.3)) # sole scuff
    add(grain(.3,.0,900,6000,lambda t:np.sin(np.pi*t)**2),.2,.018)                                         # cloth
    return y*g
def put(out,x,t,a0,a1,room=1.):
    # moving source: 4 crossfaded blocks along the arc
    N=len(x);B=4;w=N//B
    for b in range(B+1):
        c=b*w;env=np.clip(1-abs(np.arange(N)-c)/w,0,1);f=hr(a0+(a1-a0)*b/B)
        for ch in(0,1):
            y=fftconvolve(x*env,f[:,ch]);i=int(t*SR);out[i:i+len(y),ch]+=y
    for da,dl,gg in[(70,.011,.10),(-95,.017,.08),(165,.024,.06),(35,.037,.045),(-60,.053,.03),(120,.074,.02)]:
        f=hr(a0+da);y0=x*gg*room
        for ch in(0,1):
            y=fftconvolve(y0,f[:,ch]);i=int((t+dl)*SR);out[i:i+len(y),ch]+=y
T=16;out=np.zeros((T*SR+2*SR,2));t=2.5;A=np.linspace(70,205,12)
for k in range(12):
    a1=A[min(k+1,11)];put(out,step(k,(.42+.05*k)*(1 if k%2 else .9)),t,A[k],a1);t+=.63+rng.uniform(-.03,.03)
put(out,step(3,.9),t+.15,200,200)
out+=bp(rng.standard_normal(len(out)),60,900)[:,None]*.0012
out=np.tanh(out[:T*SR]/abs(out).max()*1.05);out*=.8/abs(out).max();sf.write('v2.wav',out,SR)
f,P=welch(np.concatenate([step(k,1) for k in range(10)]),SR,nperseg=4096);P/=P.sum()
print('bands',[round(float(P[(f>=a)&(f<b)].sum()),3) for a,b in((0,200),(200,1000),(1000,4000),(4000,8000),(8000,22050))])
o,_=sf.read('/tmp/s/t.wav')
def hf(x):f,P=welch(x.mean(1),SR,nperseg=4096);return 10*np.log10(P[f>4000].sum()/P.sum())
print('energy >4k rel total dB: old',hf(o[3*SR:12*SR]).round(1),'new',hf(out[2*SR:11*SR]).round(1))

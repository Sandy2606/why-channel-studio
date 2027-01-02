# python3 film/sound.py te out.wav t1      voice + real recordings; the crowd is outside, the room is quiet inside
import sys,json,subprocess,numpy as np,soundfile as sf
l,OUT,T1=sys.argv[1],sys.argv[2],float(sys.argv[3]);SR=48000;R='/home/claude/why-channel-studio/';A=json.load(open(f'film/anchors_{l}.json'));n=int(T1*SR);r=np.random.default_rng(3)
def rd(f,a=0,d=None,af='anull'):
    c=['ffmpeg','-v','error','-ss',str(a)]+(['-t',str(d)] if d else [])+['-i',f,'-af',af,'-ac','2','-ar',str(SR),'-f','f32le','-'];return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).astype(float).copy()
mix=np.zeros((n,2))
def add(x,t,g=1.,pan=0.,fi=.005,fo=.03):
    x=x.copy();a,b=int(fi*SR),int(fo*SR);x[:a]*=np.linspace(0,1,a)[:,None];x[-b:]*=np.linspace(1,0,b)[:,None];x*=g*np.array([min(1,1-pan),min(1,1+pan)]);i=int(t*SR);k=max(0,-i);i=max(0,i);m=min(len(x)-k,n-i)
    if m>0:mix[i:i+m]+=x[k:k+m]
rms=lambda x:x/max(1e-6,np.sqrt((x[abs(x)>.004]**2).mean()))
db=lambda v:10**(v/20)
s=R+'sfx/';crowd=rms(rd(s+'amb_crowd.mp3'))
add(crowd[int(1.3*SR):int((1.3+A['loss']+.01)*SR)],0,db(-21),fo=.02)                                   # roar, cut dead on the loss
add(rd(s+'sub_knock.wav'),A['loss'],.55)
add(crowd[int(2*SR):int((2+A['chair']-A['both'])*SR)],A['both']-.03,db(-29),fo=.12)
add(rd(s+'footsteps_soft_indoor.wav',0,1.1),A['chair'],.30,fo=.3)
add(rd(s+'paper_slide.wav'),A['deed']-.02,.60);add(rd(s+'stamp.wav'),A['stamp']-.02,.75)
add(crowd[int(4*SR):int((4+A['same']-A['rel'])*SR)],A['rel'],db(-18),fo=.05)
pd=rd(s+'paper_drop.wav');pk=int(np.abs(pd).max(1).argmax());pd=pd[max(0,pk-int(.02*SR)):pk+int(.30*SR)]
for k in range(20):add(pd,A['drop']+(.24+k*.052)*15/A['rate']+r.uniform(0,.02),.55*r.uniform(.7,1.1),r.uniform(-.5,.5),.001,.12)   # twenty stacks land
K=rd(s+'door_knock_low.mp3');e=np.abs(K).max(1);on=[];i=0
while i<len(e):
    if e[i]>.35*e.max():on.append(i);i+=int(.17*SR)
    else:i+=1
for j,t in enumerate(A['KN']):o=on[j%len(on)];add(K[max(0,o-200):o+int(.5*SR)],t,1.9/e.max()*(.85+.08*j),0,.002,.15)
V=rd(f'film/voice_{l}.wav',0,T1);N=min(len(V),n);env=np.convolve(np.abs(V[:N]).max(1),np.ones(4800)/4800,'same');duck=1-.45*np.clip(env/.05,0,1)
bed=rms(rd(R+'music/the_last_threshold.m4a',0,T1+2))[:n];g=np.zeros(n);a,b=int(A['chair']*SR),int((A['kn']-.05)*SR);g[a:b]=1;f=int(1.2*SR);g[a:a+f]*=np.linspace(0,1,f);g[b-int(.05*SR):b]*=np.linspace(1,0,int(.05*SR));m=min(len(bed),n);mix[:m]+=bed[:m]*g[:m,None]*db(-37)
mix[:N]*=(1-.35*np.clip(env/.05,0,1))[:,None];mix[:N]+=V[:N];sf.write('/tmp/m.wav',mix,SR)
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/m.wav','-af','loudnorm=I=-14:TP=-2:LRA=14,alimiter=limit=0.77:level=disabled','-ar','48000',OUT],check=True)

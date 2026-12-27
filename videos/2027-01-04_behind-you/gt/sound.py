# Paper-forest soundtrack: every element of the picture has its own sound. python3 sound.py
# leopard = padded paws on dry leaves + low plucked strings | ears = card snap + rising marimba | sound wave = celesta run | trouble = growl, tremolo
import re,json,base64,subprocess,functools,os
src=open('../edit/world.py').read().split('# ---------- narration')[0].replace("SFX='../../sfx/'","SFX='../../../sfx/'");exec(src)
P=json.load(open('time.json'));DUR=P['dur'];P=P['p'];S=lambda k:P[k][1];E=lambda k:P[k][2];N=int(DUR*SR)
s1,s2,s3=E(8)-.55,S(16)+.75,E(40)+.35;CUTS=[S(18)-.32,S(28)-.22,S(32)-.28,S(38)-.22]
V,W_,U=np.zeros((N,2)),np.zeros((N,2)),np.zeros((N,2))      # voice, world, score
vo=load('voice.wav')[:N];V[:len(vo)]+=vo[:,None]
def put(b,x,t,g=1.):
    if x.ndim==1:x=np.stack([x,x],1)*.75
    i=int(t*SR);j=max(0,-i);i=max(0,i);n=min(len(x)-j,N-i)
    if n>0:b[i:i+n]+=x[j:j+n]*g
def pan(x,p):a=(p+1)*np.pi/4;return np.stack([x*np.cos(a),x*np.sin(a)],1)
def fade(x,a=.004,b=.05):x=x.copy();n,m=int(a*SR),int(b*SR);x[:n]*=np.linspace(0,1,n);x[-m:]*=np.linspace(1,0,m);return x
def nz(x,r=.1):w=882;e=np.sqrt((x[:len(x)//w*w].reshape(-1,w)**2).mean(1));return x*r/np.sort(e)[-max(2,len(e)//5):].mean()
# ---------- world
pw=load(SFX+'leopard_paws_leaves.mp3','highpass=f=70');w=441;e=np.sqrt((pw[:len(pw)//w*w].reshape(-1,w)**2).mean(1));e=np.convolve(e,np.ones(5)/5,'same')
on=[i for i in range(3,len(e)-30) if e[i]>max(e)*.22 and e[i]==max(e[max(0,i-28):i+28])];PW=[nz(fade(y*np.exp(-np.clip(np.arange(len(y))/SR-.09,0,None)*13),.012,.05)) for y in [pw[max(0,i*w-3000):i*w+8500] for i in on]];print('paw steps',len(PW),[round(i/100,2) for i in on])
tt=np.arange(int(.14*SR))/SR;thud=np.sin(2*np.pi*(62*tt+9*np.exp(-tt*40)))*np.exp(-tt*32)*.22      # the weight of a big soft paw under the leaves
q=[0]
def paw(t,az,g=1.,b=None):
    x=PW[(q[0]*4)%len(PW)].copy();q[0]+=1;x[2600:2600+len(thud)]+=thud;put(W_ if b is None else b,spat(x,az,room=.5),t-.065,g)
cb=load(SFX+'cardboard_puppet_foley.mp3','highpass=f=90');e2=np.sqrt((cb[:len(cb)//w*w].reshape(-1,w)**2).mean(1));o2=[i for i in range(3,len(e2)-12) if e2[i]==max(e2[max(0,i-9):i+9]) and e2[i]>max(e2)*.12]
CB=sorted([(e2[i]/np.median(e2[i:i+12]),i) for i in o2],reverse=True);TAP=[nz(fade(cb[max(0,i*w-900):i*w+6500],.003,.06)) for _,i in CB];print('card taps',len(TAP))
rus=nz(cb[int(3.7*SR):int(4.1*SR)])
grow=nz(load(SFX+'leopard_growl_close.mp3'));call=nz(load(SFX+'leopard_sawing_call.mp3','afftdn=nr=20')[int(1.95*SR):int(3.*SR)])
put(W_,spat(fade(grow[int(.6*SR):int(1.75*SR)],.05,.35),150),.05,.75)                                  # frame one: it is already there
for i,t in enumerate(np.arange(1.95,5.75,.374)):paw(t,-70-22*i,.62)                                    # walks past behind him, right to left
for t,g in((S(9)+.1,1.3),(S(11)+.1,.85),(S(11)+.45,.85)):paw(t,0,g)
for i,t in enumerate(np.arange(S(18)-.1,E(18)-.05,.314)):paw(t,25+11*i,.5+.07*i)
paw(S(19)+.1,90,1.5);paw(S(22)+.35,90,1.3);put(W_,spat(fade(call,.05,.3),90),S(27)-.05,.55)
for i,t in enumerate(np.arange(S(30)-.05,S(31)+.1,.374)):paw(t,95+18*i,.75)
put(W_,spat(fade(grow[int(.6*SR):int(2.0*SR)],.08,.4),180),S(31)+.2,.95)
paw(S(33)-.1,180,1.5);paw(S(34)+.15,0,1.3);paw(S(36)+.05,0,1.);paw(S(37)+.05,180,1.3)
tap=lambda t,k,g,p=0:put(W_,pan(TAP[k%len(TAP)],p),t-.02,g)
for t,p in((s1,.35),(s2,-.35),(s3,0)):tap(t,0,1.5,p);tap(t+.05,2,.7,p)                                 # ear clicks on
for t in(S(5)-.35,S(7)+.1,S(15)+.1,S(40)-.1,s1+.2,s2+.2,s3+.2):put(W_,rus,t,.4)                        # the hand
for i,t in enumerate((.7,1.5,2.2,S(12),S(13)-.1,S(13)+.35,S(14),S(14)+.6,S(24)+.12,S(30)+.3)):tap(t,3+i,.33)   # paper eyes and head
ps=nz(load(SFX+'paper_slide.wav'))
for t in CUTS:put(W_,ps,t-.28,.55)
put(W_,spat(nz(load(SFX+'woosh_air.wav')),0),CUTS[0]-.4,.18)
def lowp(b,a,c,f):                                                                                     # the world closes, then opens when he gets an ear
    y=np.stack([F(b[:,k],2,f,'lowpass') for k in(0,1)],1);t=np.arange(N)/SR;k=np.clip((t-a)/.5,0,1)*(1-1/(1+np.exp(-(t-c)*60)));b[:]=b*(1-k[:,None])+y*k[:,None]*.9
night=load(SFX+'amb/forest_night_quiet.mp3','afftdn=nr=24:nf=-38,highpass=f=180');x=int(1.5*SR);lp=np.concatenate([night[:-x],night[-x:]*np.linspace(1,0,x)+night[:x]*np.linspace(0,1,x)]);night=np.tile(np.concatenate([lp,night[x:]]),5)[:N]
t=np.arange(N)/SR;env=np.interp(t,[0,CUTS[0]-.2,CUTS[0]+.2,CUTS[1]-.2,CUTS[1]+.2,CUTS[2]-.2,CUTS[2]+.2,CUTS[3]-.2,CUTS[3]+.2,DUR],[1,1,.25,.25,1,1,.25,.25,1,1])
W_+=np.stack([night,np.roll(night,4000)],1)*(nz(night,.0075)/np.where(night==0,1,night)*env)[:,None]
lowp(W_,S(5)-.2,s1-.01,300)
# ---------- score: sampled instruments (FluidR3 GM), placed on the picture
NM='C Db D Eb E F Gb G Ab A Bb B'.split()
@functools.lru_cache(None)
def bank(i):return dict(re.findall(r'"([A-G]b?\d)": "data:audio/mp3;base64,([^"]+)"',open(f'/tmp/sf/{i}.js').read()))
@functools.lru_cache(None)
def note(i,n):
    d=base64.b64decode(bank(i)[n]);r=subprocess.run(['ffmpeg','-v','error','-i','-','-ac','1','-ar',str(SR),'-f','f32le','-'],input=d,capture_output=True).stdout;x=np.frombuffer(r,np.float32).astype(float);a=np.where(abs(x)>abs(x).max()*.04)[0][0];return x[max(0,a-60):]/abs(x).max()
def pl(i,n,t,g=.2,p=0,d=1.4):
    for z in n.split():x=note(i,z);put(U,pan(fade(x[:int(d*SR)],.002,min(.25,d*.4)),p),t,g)
PZ,MB,CE,BN,CL,TR,TI='pizzicato_strings','marimba','celesta','bassoon','clarinet','tremolo_strings','timpani'
walk=['D3','A2','Bb2','A2','D3','F3','E3','Db3']
def prowl(t0,n,dt,g=.3,p=0):
    for i in range(n):pl(PZ,walk[i%8],t0+i*dt,g*(1 if i%2==0 else .75),p,.8)
pl(PZ,'D2 D3',.03,.34);pl(TR,'D3 A3',.02,.05,0,1.6)
prowl(1.95,10,.374,.27)                                                    # leopard theme, one pluck per paw
pl(TI,'D2',S(5),.35);pl(PZ,'D3 A3 F4',S(5),.24)                            # "you!"
for i,n in enumerate(("D3","E3","F3","G3","A3")):pl(PZ,n,S(7)+.1+i*(s1-S(7)-.1)/5,.16)
pl(MB,'D4 A4',s1,.30,.3);pl(CE,'D6',s1+.09,.14,.4)                         # ear one: an open fifth, unfinished
for a,b in((S(9)+.52,'A4'),(S(11)+.52,'A4'),(S(11)+.87,'A4')):pl(MB,b,a,.17)
for i,(a,b,p) in enumerate(((S(13)-.05,'Bb4',-.6),(S(13)+.2,'E5',.6),(S(14)+.1,'Db5',-.6),(S(14)+.4,'G5',.6))):pl(PZ,b,a,.17,p,.6)
for i,n in enumerate(('A3','G3','F3','E3','D3')):pl(PZ,n,S(15)+.1+i*(s2-S(15)-.1)/5,.16)
pl(MB,'D4 F4 A4 D5',s2,.24,-.2);pl(CE,'F6 A6',s2+.09,.10,-.3)              # ear two completes the chord
pl(MB,'A4',S(17)+.1,.2,-.9,.7);pl(MB,'D5',S(17)+.75,.2,.9,.7)
prowl(S(18)-.1,6,.314,.24,-.4)
tl,tr=S(19)+1.15,S(21)+.75
pl(CE,'D5',tl,.30,-1);pl(MB,'D4',tl,.2,-1)
run=['E5','F5','G5','A5','Bb5','Db6']
for i,n in enumerate(run):pl(CE,n,tl+(i+1)*(tr-tl)/7,.085,-1+2*(i+1)/7,.7)   # the sound bending round the head
pl(CE,'D6',tr,.26,1);pl(MB,'D5',tr,.18,1)
a0=S(22)+.35;pl(CE,'D5',a0+.35,.26,-1);pl(CE,'D6',a0+1.25,.24,1)
for i,n in enumerate(('A3','Db4','E4','G4')):pl(PZ,n,S(24)+.15+i*.33,.15,0,.7)
for i,n in enumerate(('D4','F4','A4','D5','F5')):pl(MB,n,S(25)+.2+i*.11,.14,.4-.35*i)
pl(PZ,'D3 D4 A4',S(27)+.02,.26,-.6);pl(TI,'D2',S(27)+.02,.22,-.4)
for i,(n,m) in enumerate((('D3','Gb4 A4'),('A2','G4 B4'),('D3','A4 D5'),('A2','Gb4 A4'),('D3','D5 Gb5'))):   # relief: the only major-key moment
    k=S(28)+.05+i*.44;pl(PZ,n,k,.24,0,.6);pl(MB,m,k+.22,.10,.2,.6)
prowl(S(30)-.05,5,.374,.25,-.2)
pl(TR,'D3 Ab3 D4',S(31)-.05,.13,0,1.5);pl(TI,'D2',S(31)+.55,.32);pl(BN,'D2 Ab2',S(31)+.55,.14,0,.9)
for t in(S(33)+.7,S(34)+1.1):pl(CE,'D5',t,.26,-1);pl(CE,'D5',t,.26,1);pl(MB,'D4',t,.2)                       # both ears together: one note, no difference
for t,z in((S(36),('D4','Ab4')),(S(37),('D4','Ab3'))):
    pl(CL,z[0],t+.02,.10,0,.22);pl(CL,z[1],t+.22,.12,0,.45)
for i,n in enumerate(('D3','F3','Ab3','B3','D4','F4','Ab4')):pl(PZ,n,S(40)-.1+i*(s3-S(40)+.1)/7,.18)
pl(MB,'D4 Ab4',s3,.24);pl(BN,'Db3',s3+.35,.26,0,.28);pl(BN,'C3',s3+.68,.28,0,.75);pl(PZ,'D2 D3',s3+1.3,.3)     # the silly third ear
ir=np.random.default_rng(2).normal(0,1,(int(.9*SR),2))*np.exp(-np.arange(int(.9*SR))/SR*6)[:,None];ir=np.stack([F(ir[:,k],2,3800,'lowpass') for k in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
U+=.16*np.stack([fftconvolve(U[:,k],ir[:,k])[:N] for k in(0,1)],1)
# ---------- balance: everything steps back under the voice
ev=np.sqrt(np.maximum(0,F(np.pad(vo,(0,N-len(vo)))**2,1,4,'lowpass')));k=np.clip(ev/.07,0,1)
W_*=(1-.42*k)[:,None];U*=(.62*(1-.38*k))[:,None]
fo=np.ones(N);f=int(.3*SR);fo[-f:]=np.linspace(1,0,f);M=(V+W_+U)*fo[:,None]
r=lambda b,m:round(20*np.log10(np.sqrt((b[m]**2).mean())+1e-9),1);m=ev>.05;print('under speech dB: voice',r(V,m),'world',r(W_,m),'score',r(U,m),'| gaps: world',r(W_,~m),'score',r(U,~m))
for i,p in enumerate(P):
    a=slice(int(p[1]*SR),int(p[2]*SR));d=r(V,a)-r(W_+U,a)
    if d<9:print('tight',i,round(d,1),p[3])
sf.write('/tmp/mix.wav',M/max(1,abs(M).max()/.95),SR);sf.write('/tmp/bed.wav',np.clip(W_+U,-1,1),SR)

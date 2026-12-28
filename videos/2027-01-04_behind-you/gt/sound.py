# Paper-forest soundtrack: every element of the picture has its own sound. python3 sound.py
# leopard = padded paws on dry leaves + low plucked strings | ears = card snap + rising marimba | sound wave = celesta run | trouble = growl, tremolo
import re,json,base64,subprocess,functools,os,sys
LG,PLAT=sys.argv[1:3]
src=open('../edit/world.py').read().split('# ---------- narration')[0].replace("SFX='../../sfx/'","SFX='../../../sfx/'");exec(src)
P=J=json.load(open(f'time_{LG}.json'));DUR=P['dur'];QA,QB,_=P['q'];P=P['p'];ARR=QB+.5;S=lambda k:P[k][1];E=lambda k:P[k][2];N=int(DUR*SR)
s1,s2,s3=E(8)-.55,S(16)+.75,E(40)+.35;CUTS=[S(18)-.32,S(28)-.22,S(32)-.28,S(38)-.22,S(43)-.22,S(49)-.2,S(51)-.3,S(54)-.25,S(61)-.25,S(64)-.3];LOOP=E(76)+.3;SN=[S(69)+.25,S(69)+.85,E(70)+.38,E(74)+.1]
V,W_,U=np.zeros((N,2)),np.zeros((N,2)),np.zeros((N,2))      # voice, world, score
vo=load(f'voice_{LG}.wav')[:N];_v=np.zeros(N);_v[S(17)*0==0 and slice(0,len(vo))]=vo;V[:]=_v[:,None]
w17=J['w'][17];m17=w17[next(i for i,x in enumerate(w17) if x[0].endswith(','))+1][1]-.05;tv=np.arange(N)/SR;on17=(tv>S(17)-.08)&(tv<E(17)+.12);lf=np.clip((tv-(m17-.02))/.04,0,1);V[on17,0]*=1.3*(1-lf[on17]);V[on17,1]*=1.3*lf[on17]      # "one here" from the left, "one there" from the right
def put(b,x,t,g=1.):
    if x.ndim==1:x=np.stack([x,x],1)*.75
    i=int(t*SR);j=max(0,-i);i=max(0,i);n=min(len(x)-j,N-i)
    if n>0:b[i:i+n]+=x[j:j+n]*g
def pan(x,p):a=(p+1)*np.pi/4;return np.stack([x*np.cos(a),x*np.sin(a)],1)
ss=lambda k:np.clip(k,0,1)**2*(3-2*np.clip(k,0,1))
def side(x,t,f):                                        # f(time) = where it is: -1 only the left channel, +1 only the right; moves smoothly inside the sound
    p=np.clip(f(t+np.arange(len(x))/SR),-1,1);p=np.where(p<-.93,-1,np.where(p>.93,1,p));p=np.convolve(np.pad(p,(300,300),'edge'),np.ones(601)/601,'valid');a=(p+1)*np.pi/4;o=np.stack([x*np.cos(a),x*np.sin(a)],1);o[p<=-.9999,1]=0;o[p>=.9999,0]=0;return o
L_=lambda t:-np.ones_like(t);R_=lambda t:np.ones_like(t)
f_pass=lambda t:(1330-1750*np.clip((t-1.9)/3.9,0,1)-540)/480                      # follows the paper leopard on screen
f_left=lambda t:-ss((t-(S(18)-.3))/(.55*(E(18)-S(18))))
f_in=lambda t:-1+ss((t-S(30)-.35)/1.1)
f_arc=lambda t:-np.cos(np.pi*ss((t-tl)/(tr-tl)))
def fade(x,a=.004,b=.05):x=x.copy();n,m=int(a*SR),int(b*SR);x[:n]*=np.linspace(0,1,n);x[-m:]*=np.linspace(1,0,m);return x
def nz(x,r=.1):w=882;e=np.sqrt((x[:len(x)//w*w].reshape(-1,w)**2).mean(1));return x*r/np.sort(e)[-max(2,len(e)//5):].mean()
# ---------- world
pw=load(SFX+'leopard_paws_leaves.mp3','highpass=f=70');w=441;e=np.sqrt((pw[:len(pw)//w*w].reshape(-1,w)**2).mean(1));e=np.convolve(e,np.ones(5)/5,'same')
on=[i for i in range(3,len(e)-30) if e[i]>max(e)*.22 and e[i]==max(e[max(0,i-28):i+28])];PW=[nz(fade(y*np.exp(-np.clip(np.arange(len(y))/SR-.09,0,None)*13),.012,.05)) for y in [pw[max(0,i*w-3000):i*w+8500] for i in on]];print('paw steps',len(PW),[round(i/100,2) for i in on])
tt=np.arange(int(.14*SR))/SR;thud=np.sin(2*np.pi*(62*tt+9*np.exp(-tt*40)))*np.exp(-tt*32)*.22      # the weight of a big soft paw under the leaves
q=[0]
def paw(t,az,g=1.,b=None):                              # az: a direction, or a movement across left and right
    x=PW[(q[0]*4)%len(PW)].copy();q[0]+=1;x[2600:2600+len(thud)]+=thud;put(W_ if b is None else b,side(x*1.25,t-.065,az) if callable(az) else spat(x,az,room=.5),t-.065,g)
cb=load(SFX+'cardboard_puppet_foley.mp3','highpass=f=90');e2=np.sqrt((cb[:len(cb)//w*w].reshape(-1,w)**2).mean(1));o2=[i for i in range(3,len(e2)-12) if e2[i]==max(e2[max(0,i-9):i+9]) and e2[i]>max(e2)*.12]
CB=sorted([(e2[i]/np.median(e2[i:i+12]),i) for i in o2],reverse=True);TAP=[nz(fade(cb[max(0,i*w-900):i*w+6500],.003,.06)) for _,i in CB];print('card taps',len(TAP))
rus=nz(cb[int(3.7*SR):int(4.1*SR)])
grow=nz(load(SFX+'leopard_growl_close.mp3'));call=nz(load(SFX+'leopard_sawing_call.mp3','afftdn=nr=20')[int(1.95*SR):int(3.*SR)])
put(W_,spat(fade(grow[int(.6*SR):int(1.75*SR)],.05,.35),150),.05,.75)                                  # frame one: it is already there
for i,t in enumerate(np.arange(1.95,5.75,.374)):paw(t,f_pass,.75)                                    # walks past behind him, right to left
for t,g in((S(9)+.1,1.3),(S(11)+.1,.9),(S(11)+.45,.9)):paw(t,R_,g)
for i,t in enumerate(np.arange(S(18)-.1,E(18)-.05,.314)):paw(t,f_left,.6+.08*i)
paw(S(19)+.1,L_,1.7);paw(S(22)+.35,L_,1.4);put(W_,side(fade(call,.05,.3),S(27)-.05,L_),S(27)-.05,.7)
for i,t in enumerate(np.arange(S(30)-.05,S(31)+.1,.374)):paw(t,f_in,.85)
put(W_,spat(fade(grow[int(.6*SR):int(2.0*SR)],.08,.4),180),S(31)+.2,.95)
paw(S(33)-.1,180,1.5);paw(S(34)+.15,0,1.3);paw(S(36)+.05,0,1.);paw(S(37)+.05,180,1.3)
tap=lambda t,k,g,p=0:put(W_,pan(TAP[k%len(TAP)],p),t-.02,g)
for t,p in((s1,1),(s2,-1),(s3,0)):tap(t,0,1.5,p);tap(t+.05,2,.7,p)                                 # ear clicks on
for t,p in((S(5)-.35,1),(S(5)+.5,1),(S(7)+.1,1),(s1+.2,1),(S(15)+.1,-1),(s2+.2,-1),(S(40)-.1,0),(s3+.2,0)):put(W_,pan(rus,p),t,.45)                        # the hand
for i,(t,p) in enumerate(((.7,0),(1.5,0),(S(24)+.12,0),(S(30)+.3,0),(S(13)-.05,-1),(S(13)+.2,1),(S(14)+.1,-1),(S(14)+.4,1))):tap(t,3+i,.33 if p==0 else .6,p)   # paper eyes and head
ps=nz(load(SFX+'paper_slide.wav'))
for t in CUTS:put(W_,ps,t-.28,.55)
put(W_,spat(nz(load(SFX+'woosh_air.wav')),0),CUTS[0]-.4,.18)
def lowp(b,a,c,f):                                                                                     # the world closes, then opens when he gets an ear
    y=np.stack([F(b[:,k],2,f,'lowpass') for k in(0,1)],1);t=np.arange(N)/SR;k=np.clip((t-a)/.5,0,1)*(1-1/(1+np.exp(-(t-c)*60)));b[:]=b*(1-k[:,None])+y*k[:,None]*.9
night=load(SFX+'amb/forest_night_quiet.mp3','afftdn=nr=24:nf=-38,highpass=f=180');x=int(1.5*SR);lp=np.concatenate([night[:-x],night[-x:]*np.linspace(1,0,x)+night[:x]*np.linspace(0,1,x)]);night=np.tile(np.concatenate([lp,night[x:]]),5)[:N]
t=np.arange(N)/SR;env=np.interp(t,sum([[x-.2,x+.2] for x in CUTS],[0])+[DUR],[1,1,0,0,1,1,.2,.2,1,1,.15,.15,.15,.15,1,1,1,1,0,0,.8,.8])
W_+=np.stack([night,np.roll(night,4000)],1)*(nz(night,.0075)/np.where(night==0,1,night)*env)[:,None]
lowp(W_,S(6)-.15,s1-.01,300)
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
def prowl(t0,n,dt,g=.3,p=lambda t:0*t):
    for i in range(n):(lambda x,tt_:put(U,side(fade(x[:int(.8*SR)],.002,.25),tt_,p),tt_,g*(1 if i%2==0 else .75)))(note(PZ,walk[i%8]),t0+i*dt)
pl(PZ,'D2 D3',.03,.34);pl(TR,'D3 A3',.02,.05,0,1.6)
prowl(1.95,10,.374,.27,f_pass)                                                    # leopard theme, one pluck per paw
pl(TI,'D2',S(5),.35);pl(PZ,'D3 A3 F4',S(5),.24)                            # "you!"
for i,n in enumerate(("D3","E3","F3","G3","A3")):pl(PZ,n,S(7)+.1+i*(s1-S(7)-.1)/5,.16)
pl(MB,'D4 A4',s1,.30,1);pl(CE,'D6',s1+.09,.16,1)                         # ear one: an open fifth, unfinished
for a,b in((S(9)+.52,'A4'),(S(11)+.52,'A4'),(S(11)+.87,'A4')):pl(MB,b,a,.2,1)
for i,(a,b,p) in enumerate(((S(13)-.05,'Bb4',-1),(S(13)+.2,'E5',1),(S(14)+.1,'Db5',-1),(S(14)+.4,'G5',1))):pl(PZ,b,a,.27,p,.7);pl(MB,b,a,.14,p,.7)
for i,n in enumerate(('A3','G3','F3','E3','D3')):pl(PZ,n,S(15)+.1+i*(s2-S(15)-.1)/5,.16)
pl(MB,'D4 F4 A4 D5',s2,.26,-1);pl(CE,'F6 A6',s2+.09,.12,-1)              # ear two completes the chord
pl(MB,'A4',S(17)+.1,.3,-1,.7);pl(MB,'D5',S(17)+.75,.3,1,.7)
prowl(S(18)-.1,6,.314,.26,f_left)
tl,tr=S(19)+1.15,S(21)+.75
pl(CE,'D5',tl,.42,-1);pl(MB,'D4',tl,.3,-1)
run=['E5','F5','G5','A5','Bb5','Db6']
n_=int((tr-tl+.25)*SR);ta=np.arange(n_)/SR;kk=np.clip(ta/(tr-tl),0,1);fq=587.33*2**ss(kk);ph=2*np.pi*np.cumsum(fq*(1+.004*np.sin(2*np.pi*5.5*ta)))/SR
gl=(np.sin(ph)+.35*np.sin(2*ph)+.12*np.sin(3*ph))*np.clip(ta/.12,0,1)*np.clip((tr-tl+.2-ta)/.2,0,1);put(U,side(gl,tl,f_arc),tl,.10)      # one unbroken tone travels round the head, ear to ear
for i,n in enumerate(run):
    t1=tl+(i+1)*(tr-tl)/7;x=fade(note(CE,n)[:int(.9*SR)],.002,.3);put(U,side(x,t1,f_arc),t1,.12)   # the sound bending round the head
pl(CE,'D6',tr,.40,1);pl(MB,'D5',tr,.28,1)
a0=S(22)+.35;pl(CE,'D5',a0+.35,.38,-1);pl(MB,'D4',a0+.35,.24,-1);pl(CE,'D6',a0+1.25,.38,1);pl(MB,'D5',a0+1.25,.24,1)
for i,n in enumerate(('A3','Db4','E4','G4')):pl(PZ,n,S(24)+.15+i*.33,.15,0,.7)
for i,n in enumerate(('D4','F4','A4','D5','F5')):pl(MB,n,S(25)+.2+i*.11,.16,0-.25*i)
pl(PZ,'D3 D4 A4',S(27)+.02,.34,-1);pl(TI,'D2',S(27)+.02,.26,-1)
for i,(n,m) in enumerate((('D3','Gb4 A4'),('A2','G4 B4'),('D3','A4 D5'),('A2','Gb4 A4'),('D3','D5 Gb5'))):   # relief: the only major-key moment
    k=S(28)+.05+i*.44;pl(PZ,n,k,.24,0,.6);pl(MB,m,k+.22,.10,.2,.6)
prowl(S(30)-.05,5,.374,.25,f_in)
pl(TR,'D3 Ab3 D4',S(31)-.05,.13,0,1.5);pl(TI,'D2',S(31)+.55,.32);pl(BN,'D2 Ab2',S(31)+.55,.14,0,.9)
for t in(S(33)+.7,S(34)+1.1):pl(CE,'D5',t,.26,-1);pl(CE,'D5',t,.26,1);pl(MB,'D4',t,.2)                       # both ears together: one note, no difference
for t,z in((S(36),('D4','Ab4')),(S(37),('D4','Ab3'))):
    pl(CL,z[0],t+.02,.10,0,.22);pl(CL,z[1],t+.22,.12,0,.45)
for i,n in enumerate(('D3','F3','Ab3','B3','D4','F4','Ab4')):pl(PZ,n,S(40)-.1+i*(s3-S(40)+.1)/7,.18)
pl(MB,'D4 Ab4',s3,.24);pl(BN,'Db3',s3+.35,.26,0,.28);pl(BN,'C3',s3+.68,.28,0,.75);pl(PZ,'D2 D3',s3+1.3,.3)     # the silly third ear
ir=np.random.default_rng(2).normal(0,1,(int(.9*SR),2))*np.exp(-np.arange(int(.9*SR))/SR*6)[:,None];ir=np.stack([F(ir[:,k],2,3800,'lowpass') for k in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
U+=.16*np.stack([fftconvolve(U[:,k],ir[:,k])[:N] for k in(0,1)],1)
# the Why? mark: hook lands, amber dot drops in, then hook flies to the right ear and the dot leaves to the right
U_=len(P);tap(QA-.1,0,1.1);pl(MB,'A3 A4',QA-.1,.24);pl(CE,'D5',QA+.24,.2);pl(MB,'D5',QA+.24,.2);tap(QA+.24,4,.6)
go=lambda t:ss((t-QB)/.45)
put(W_,side(ps,QB-.12,go),QB-.12,.5);put(W_,side(nz(load(SFX+'woosh_air.wav')),QB-.45,go),QB-.45,.22)
for i,n in enumerate(('A4','D5','E5','A5')):x=fade(note(CE,n)[:int(.7*SR)],.002,.3);put(U,side(x,QB+i*.11,go),QB+i*.11,.14)
tap(ARR,1,1.1,1);pl(MB,'D5',ARR,.22,1)
# ---------- second half
def put_s(b,x,t,az,g,**k):put(b,spat(x,az,**k),t,g)
UP=elev(60);wd=S(41)+.04
put(W_,rus,S(41)-.2,.4);tap(wd,0,1.3);put(W_,side(ps,wd,lambda t:ss((t-wd)/.5)),wd,.5)                    # third ear flicked away
for i,n in enumerate(('Ab4','F4','D4','B3')):pl(PZ,n,wd+i*.07,.2,.3*i,.5)
pl(MB,'D5',S(42)+.02,.24,-1);pl(MB,'D5',S(42)+.2,.24,1)                                                   # the ears he already has
f0=S(43)+.02
for i,n in enumerate(('D4','F4','A4','D5')):pl(MB,n,f0+i*.26+.08,.26,0);pl(PZ,n,f0+i*.26+.08,.14,0,.6);tap(f0+i*.26+.02,i+1,1.);put(W_,rus,f0+i*.26-.05,.45)
h1,h2=S(45)-.05,S(47)-.05                                                                               # same note, two directions, two different colours
nt=fade(note(CE,'D5')[:int(1.1*SR)],.002,.3)+.6*fade(note(MB,'D5')[:int(1.1*SR)],.002,.3)
put_s(U,nt,S(44)+.15,0,.16);put_s(U,nt,h1,0,.42);pl(CE,'A5',h1+.02,.12)
dk_=F(nt,2,1100,'lowpass')*1.5;put_s(U,nt,S(46)+.1,180,.16);put_s(U,dk_,h2,180,.5)
pl(PZ,'D3 A3 D4',S(48)+.02,.24);put(W_,spat(fade(call,.05,.3),180),S(50)-.03,.75);pl(PZ,'D3 D4 A4',S(50)+.02,.3);pl(TI,'D2',S(50)+.02,.26)
for i in range(3):paw(S(51)+.02+i*.374,180,.9-.2*i)
prowl(S(51)+.02,3,.374,.22)                                                                            # ...and it stops. nothing but the night
for i in range(5):put(W_,spat(TAP[(3+i)%len(TAP)],0,room=.3,f0=UP),S(53)+.2+i*.13,.16)
pl(CL,'D4',S(53)+.02,.10,0,.22);pl(CL,'Ab4',S(53)+.24,.12,0,.45)
for i,n in enumerate(('D3','F3','A3','D4','F4','A4','D5')):pl(PZ,n,S(54)-.12+i*.085,.22,0,.6)
put(W_,ps,S(54)-.15,.4)
for i,t_ in enumerate(np.arange(S(56)-.12,S(56)+.75,.13)):put(W_,spat(F(PW[(i*3)%len(PW)],2,900,'highpass'),[-25,30,0][i%3],room=.4,f0=UP),t_,.62-.05*i)      # leaves moving above
d0=S(57)+.75
for i,n in enumerate(('D6','A5','F5','D5','A4')):put(U,spat(fade(note(CE,n)[:int(.8*SR)],.002,.3),0,f0=UP if i<3 else None),d0+i*.17,.17)
pl(MB,'D4 A4',d0+.82,.24);pl(MB,'D4 F4 A4 D5',S(58)+.03,.16)
put(W_,spat(fade(grow[int(.6*SR):int(2.0*SR)],.08,.4),0,f0=UP),S(59)+.05,.95);pl(TR,'D3 Ab3 D4',S(59)-.02,.13,0,1.2)
rn=S(60)+.02;f_run=lambda t:-ss((t-rn)/.75)
for i,n in enumerate(('D4','Eb4','E4','F4','Gb4','G4','Ab4','A4','Bb4','B4')):put(U,side(fade(note(PZ,n)[:int(.5*SR)],.002,.15),rn+i*.075,f_run),rn+i*.075,.24)
for i in range(6):put(W_,side(PW[(i*2)%len(PW)],rn+i*.14,f_run),rn+i*.14,.8);tap(rn+i*.14,i,.5,-min(1,i*.22))
put(W_,side(nz(load(SFX+'woosh_air.wav')),rn-.3,f_run),rn-.3,.3)
pl(BN,'Ab2',S(60)+.62,.2,0,.2);pl(BN,'D3',S(60)+.86,.22,0,.4)                                              # the chiruta, puzzled
c0=S(61)-.08;pl(TI,'D2',c0,.34)
for i,n in enumerate(('D4','Gb4','A4','D5','Gb5')):pl(MB,n,c0+i*.055,.26,-.6+.3*i);pl(CE,n.replace('4','6').replace('5','6') if i<3 else n,c0+.05+i*.055,.10,.6-.3*i)
for i in range(7):tap(S(61)+.1+i*.11,5+i,.35,[-1,.6,-.3,1,0,-.7,.4][i])
for i,n in enumerate(('D3 A3','A3 Gb4')):tap(S(62)-.02+i*.45,1+i,.8);pl(PZ,n,S(62)+i*.45,.24)
t1=S(63)-.12
for i,n in enumerate(('A4','B4','Db5')):pl(CE,n,t1+i*.12,.14)
x1=E(63)-.5;pl(MB,'A3 D4 Gb4 A4 D5',x1,.24);pl(CE,'D6 Gb6',x1+.03,.13);pl(TI,'D2',x1,.36);pl(PZ,'D3 D4',x1,.3);tap(x1,0,1.2)      # "?" becomes "!": the opening phrase resolves
put(W_,rus,S(64)+.1,.4)
for i,(n,p) in enumerate((('A4',-1),('D5',1),('Gb5',-1),('A5',1))):pl(CE,n,S(65)+.05+i*.3,.13,p)
pl(CE,'D5',S(66)+.2,.2,-1);pl(CE,'D5',S(66)+.55,.2,1);pl(MB,'D4',S(66)+.2,.16)
sn=load(SFX+'finger_snap.mp3','highpass=f=120');ip=int(np.argmax(abs(sn)));sn=fade(sn[max(0,ip-900):ip+9000],.004,.08);sn=sn/abs(sn).max()*.62
for t_,p,g in((SN[0],-1,.8),(SN[1],1,.8),(SN[2],-1,1.),(SN[3],1,.75)):put(W_,pan(sn,p),t_-900/SR,g)
pl(PZ,'D3 A3',S(71)+.05,.24,-1);tap(S(71)+.1,2,.7,-1)
for i,n in enumerate(('D4','E4','Gb4','G4','A4','B4','Db5','D5','E5','Gb5')):
    if i not in(2,6):pl(MB,n,S(72)+i*.13,.12,-1+2*i/9,.6)
tap(S(73),1,.8);pl(CE,'D6 A5',S(73)+.05,.13);pl(MB,'D4 A4',S(73)+.05,.18)
paw(S(75)+.5,L_,1.2);pl(PZ,'D3',S(75)+.5,.24,-1);paw(S(75)+.9,180,1.1)
pl(PZ,'D2 D3',S(76)+.05,.3);pl(TR,'D3 Ab3',S(76)+.02,.08,0,1.3)
import importlib.util as iu
_s=iu.spec_from_file_location('cta','../../../pipeline/style_v2/cta_card.py');_c=iu.module_from_spec(_s);_s.loader.exec_module(_c)
for nm,t_,g in _c.events(S(64)-.2,PLAT):
    fp=next((SFX+nm+x for x in('','.wav','.mp3') if os.path.isfile(SFX+nm+x)),None);print('cta',nm,round(t_,2),g,bool(fp))
    if fp:put(W_,nz(load(fp))[:int(1.2*SR)],t_,.22)
# ---------- balance: everything steps back under the voice
ev=np.sqrt(np.maximum(0,F(np.pad(vo,(0,N-len(vo)))**2,1,4,'lowpass')));k=np.clip(ev/.07,0,1)
W_*=(1-.42*k)[:,None];U*=(.62*(1-.38*k))[:,None]
gn=np.ones(N)                                           # keep every phrase at least 7 dB clear of the effects and music
for p in P:
    m=slice(int(p[1]*SR),int(p[2]*SR));dd=10*np.log10((V[m]**2).mean()/((W_+U)[m]**2).mean())
    if dd<7:gn[m]=10**(-min(5,7-dd)/20)
wn=np.hanning(int(.12*SR));gn=fftconvolve(np.pad(gn,len(wn),'edge'),wn/wn.sum(),'same')[len(wn):-len(wn)];W_*=gn[:,None];U*=gn[:,None]
fo=np.ones(N);f=int(.06*SR);fo[-f:]=np.linspace(1,0,f);M=(V+W_+U)*fo[:,None]
r=lambda b,m:round(20*np.log10(np.sqrt((b[m]**2).mean())+1e-9),1);m=ev>.05;print('under speech dB: voice',r(V,m),'world',r(W_,m),'score',r(U,m),'| gaps: world',r(W_,~m),'score',r(U,~m))
for i,p in enumerate(P):
    a=slice(int(p[1]*SR),int(p[2]*SR));d=r(V,a)-r(W_+U,a)
    if d<6:print('tight',i,round(d,1),p[3])
sf.write(f'/tmp/mix_{LG}_{PLAT}.wav',M/max(1,abs(M).max()/.95),SR);sf.write(f'/tmp/bed_{LG}_{PLAT}.wav',np.clip(W_+U,-1,1),SR)

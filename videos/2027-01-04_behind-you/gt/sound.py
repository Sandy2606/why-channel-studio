import re,json
src=open('../edit/world.py').read().split('# ---------- narration')[0].replace("SFX='../../sfx/'","SFX='../../../sfx/'");exec(src)
P=json.load(open('time.json'));DUR=P['dur'];P=P['p'];S=lambda k:P[k][1];E=lambda k:P[k][2];N=int(DUR*SR);M=np.zeros((N,2));A=np.zeros((N,2))
s1,s2,s3=E(8)-.55,S(16)+.75,E(40)+.35
vo=load('voice.wav');vo=vo[:N];M[:len(vo)]+=vo[:,None]
def put(x,t,g,b=None):
    b=M if b is None else b
    if x.ndim==1:x=np.stack([x,x],1)*.75
    i=int(t*SR);j=max(0,-i);i=max(0,i);n=min(len(x)-j,N-i)
    if n>0:b[i:i+n]+=x[j:j+n]*g
nz=lambda x,r=.1:x*r/rms(x[abs(x)>abs(x).max()*.05])
st=load(SFX+'footsteps_leather_stone.mp3','highpass=f=60');w=441;e=np.sqrt((st[:len(st)//w*w].reshape(-1,w)**2).mean(1))
on=[i for i in range(2,len(e)-40) if e[i]>max(e)*.28 and e[i]==max(e[max(0,i-22):i+22])];print('steps',len(on))
ST=[nz(st[max(0,i*w-1500):i*w+13000]*np.concatenate([np.linspace(0,1,300),np.ones(9700+4500-0-300),np.linspace(1,0,300)])[:len(st[max(0,i*w-1500):i*w+13000])],.1) for i in on]
soft=lambda x:F(x,2,2600,'lowpass')                      # a paw, not a shoe heel
k=[0]
def step(t,az,g=1.,mu=False):
    x=soft(ST[k[0]%len(ST)]);k[0]+=1
    if mu:x=F(x,2,380,'lowpass')*1.6
    put(spat(x,az),t-.034,g)
for i,t in enumerate(np.arange(2.0,5.7,.62)):step(t,[-60,-100,-150,180,150,100][i%6],.55,True)     # no ears yet: muffled
for t in(S(9)+.1,S(11)+.1,S(11)+.45):step(t,0,1.5)
for i,t in enumerate(np.arange(S(18),E(18),.42)):step(t,30+15*i,.6+.1*i)
for i in range(3):step(S(19)+.1+i*.16,90,1.5*(1,.5,.3)[i])
step(S(22)+.35,90,.9);step(S(27)+.0,90,1.)
for i,t in enumerate(np.arange(S(30),E(31),.5)):step(t,110+20*min(i,4)-0,.75)
step(S(33)-.1,180,1.5);step(S(34)+.15,0,1.5);step(S(36)+.05,0,.6);step(S(37)+.05,180,.9)
def one(f,g,t,at=0,r=.1):put(nz(load(SFX+f),r),t-at,g)
hit=lambda f:np.argmax(abs(load(SFX+f)))/SR
for t in(s1,s2,s3):one('paper_drop.wav',1.,t,hit('paper_drop.wav'));one('ui_pop.wav',.45,t,hit('ui_pop.wav'))
for t in(S(5)-.4,S(7)+.05,S(15)+.1,S(40)-.1):one('paper_slide.wav',.35,t)
for t in(S(18)-.32,S(28)-.22,S(32)-.28,S(38)-.22):one('paper_slide.wav',.6,t-.25)
one('woosh_deep.wav',.35,S(6)-.1,.9);one('woosh_air.wav',.3,S(20)-.1,.3);one('boom_impact.wav',.8,S(31)+.25,hit('boom_impact.wav'))
br=nz(load(SFX+'amb/night_breath.mp3'));put(br[:int(4.2*SR)],1.4,.16);put(br[:int(2.6*SR)],S(6)-.1,.3);put(br[:int(3*SR)],S(31)+.2,.2)
one('amb/night_creak.mp3',.16,.3);one('amb/night_creak.mp3',.2,S(39)-.5)
h=nz(load(SFX+'amb/night_heart.mp3'));put(h[:int(3.2*SR)],S(5)-.6,.35);put(h[:int(3*SR)],E(40)+.2-.6,.4)
# low night bed: closed in before the first ear, opens at the snap; ducks under the voice
d=nz(load(SFX+'amb/night_drone.mp3'),.1);x=int(2*SR);lp=np.concatenate([d[:-x],d[-x:]*np.linspace(1,0,x)+d[:x]*np.linspace(0,1,x)]);d=np.tile(np.concatenate([lp,d[x:]]),2)[:N]
mu=F(d,2,170,'lowpass')*1.3;g=1/(1+np.exp(-(np.arange(N)/SR-s1)*14));bed=mu*(1-g)+d*g
ev=np.sqrt(np.maximum(0,F(np.pad(vo,(0,N-len(vo)))**2,1,4,'lowpass')));duck=1-.4*np.clip(ev/.08,0,1);fo=np.ones(N);f=int(.5*SR);fo[-f:]=np.linspace(1,0,f);fo[:4000]=np.linspace(0,1,4000)
M+=np.stack([bed,np.roll(bed,900)],1)*(.17*duck*fo)[:,None];M*=np.minimum(1,np.arange(N)[::-1]/6000)[:,None]
sf.write('/tmp/mix.wav',M/max(1,abs(M).max()/.95),SR)

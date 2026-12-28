# The real Rs 500 soundtrack: real places and paper first, a calm guitar, bass and strings under them. python3 film/sound.py te yt
import json,re,base64,functools,subprocess,sys,numpy as np,soundfile as sf
from scipy.signal import fftconvolve,butter,sosfiltfilt
LG,PLAT=sys.argv[1:3];SR=44100;SFX='../../sfx/';rng=np.random.default_rng(3)
sys.path[:0]=['film','../../pipeline/style_v2'];import anchors;A,J=anchors.load(LG);Q=J['p'];DUR=float(sys.argv[3]) if len(sys.argv)>3 else A['end'];N=int(DUR*SR)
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
NT=load('film/sfx_note.mp3','highpass=f=140');SN=hits(NT);CB=load(SFX+'cardboard_puppet_foley.mp3','highpass=f=90');TP=hits(CB,.12,.09,.16);CP=None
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

ST_,BS,VB='string_ensemble_1','acoustic_bass','vibraphone';a=A
bz=load(SFX+'amb/bazaar.mp3','highpass=f=120');rm=load(SFX+'amb/lab_room_tone.mp3','highpass=f=60')
def bed(src,t0,t1,g,o=0,f=.25):x=np.tile(src,1+int(((t1-t0+o)*SR)/len(src)));put(W_,fade(nz(x[int(o*SR):int((o+t1-t0)*SR)],g),f,f),t0)
def st(n,t,d,g=.05):                                               # a soft held string chord
    for z in n.split():x=note(ST_,z);x=np.tile(x[:int(1.6*SR)],1) if len(x)<d*SR else x;L=min(len(x),int(d*SR));put(U,fade(x[:L],min(.7,d*.3),min(.9,d*.4)),t,g,{0:-.3,1:.3}[len(z)%2])
CH={'D':('D2','D3 A3 Gb4 A4'),'Bm':('B1','B2 Gb3 D4 Gb4'),'G':('G2','G3 B3 D4 G4'),'A':('A2','A2 E3 Db4 E4'),'Em':('E2','E3 G3 B3 E4'),'F#m':('Gb2','Gb3 A3 Db4 Gb4')}
def flow(t0,t1,prog,bt=.46,g=.15,bass=.16):                       # slow picked guitar: four notes a chord, bass on the first
    i=0;t=t0
    while t<t1-.25:
        c=CH[prog[(i//4)%len(prog)]];n=c[1].split()[(0,2,1,3)[i%4]];pl(GT,n,t,g*(1 if i%4==0 else .74),(-.2,.15,-.05,.25)[i%4],1.7)
        if i%4==0 and bass:pl(BS,c[0],t,bass,0,1.5)
        i+=1;t=t0+i*bt
# 1 the note, three gestures: paper only, one low string
bed(rm,0,a['no'],.006);bed(bz,0,a['no']-.05,.007,3);snap(.10,0,1.);rub(.18,.5,.55);snap(.95,2,.7);tap(1.1,2,.3)
buzz(a['light']-.05,a['tilt']-.05,.007);put(W_,slide,a['light']-.1,.5);snap(a['light']+.5,1,.8);pl(KA,'A4 D5',a['light']+.45,.12)
snap(a['tilt'],3,1.);snap(a['tilt']+.42,4,.9,.3);pl(KA,'Gb5',a['tilt']+.1,.12);rub(a['edge']-.05,.7,.75,.3,1.);pl(KA,'A5',a['edge']+.1,.11)
pl(BS,'B1',a['why']-.03,.24,0,2.2);st('B2 Gb3 D4',a['why']-.03,a['no']-a['why'],.05);pl(GT,'B3',a['trust']+.2,.10);pl(GT,'D4',a['trust']+.7,.10)
# 2 the real case: the street, then a pulse
tap(a['no']-.02,0,1.);bed(bz,a['real']-.1,a['date']-.05,.016,12);pl(BS,'E2',a['date']-.05,.26,0,2.4);put(W_,nz(load(SFX+'map_unfold.wav'))[:int(1.2*SR)],a['date']-.08,.4)
put(W_,nz(load(SFX+'swoosh_slow.wav')),a['place']-.2,.10);put(W_,nz(load(SFX+'pin_push.wav')),a['place']+.32,.6);pl(GT,'E3 B3',a['place']+.35,.18,0,2.);st('E3 G3 B3',a['date'],a['shop']-a['date']+.4,.045)
bed(bz,a['shop']-.1,a['susp']-.05,.020,26);t=a['shop'];i=0
while t<a['seized']-.1:pl(BS,('E2','E2','G2','A2')[i//4%4],t,.15 if i%4==0 else .07,0,.5);tap(t,5+i%4,.18 if i%2 else .10);i+=1;t=a['shop']+i*.46
rub(a['pay'],.4,.6);snap(a['pay']+.35,1,1.);snap(a['pay']+.75,2,.7)
st('E3 G3 Bb3' if 0 else 'E3 G3 B3',a['susp'],a['seized']-a['susp'],.05);rub(a['susp']+.4,.5,.5);snap(a['susp']+1.0,3,.6);pl(PZ,'B3',a['susp']+1.5,.12);pl(PZ,'Bb3',a['susp']+1.95,.12)
put(W_,drop,a['police']+.1,.75);put(W_,slide,a['police']-.15,.5)
n=a['n495'];z=n;i=0
while z<n+1.0:snap(z,i,.28+.02*i,rng.uniform(-.5,.5));z+=max(.05,.16*.86**i);i+=1
put(W_,nz(load(SFX+'marker.wav'))[:int(.5*SR)],n+.05,.35);tap(n+1.05,0,1.2);pl(TI,'E2',n+1.05,.30,0,2.);pl(BS,'E2',n+1.05,.26,0,2.)
# 3 the loss: almost nothing, then the stamp
bed(rm,a['ifnot']-.1,a['three'],.007);bed(bz,a['ifnot']-.1,a['bank']-.05,.008,40);pl(GT,'E3',a['ifnot'],.13,0,2.);pl(GT,'B3',a['ifnot']+.5,.11,0,2.);pl(GT,'G3',a['loss'],.13,0,2.);pl(GT,'D4',a['loss']+.5,.10,0,2.);st('E3 B3',a['ifnot'],a['bank']-a['ifnot']+1,.04)
put(W_,slide,a['bank']-.05,.5);sx=a['stamp'];put(W_,stamp,sx-.02,2.);tap(sx,0,1.3);pl(TI,'E2',sx,.36,0,1.8);pl(BS,'C2',a['noteX'],.2,0,1.6);tap(a['noteX']+.12,3,.6,-.3);tap(a['cashX']+.12,3,.6,.3);pl(BS,'B1',a['cashX'],.22,0,2.)
# 4 let's check yours: the music opens
bed(rm,a['three'],a['one'],.005);k=(a['threeE']-a['three'])/3
for j,(s_,c) in enumerate(((1,'D4'),(3,'Gb4'),(4,'A4'))):snap(a['three']+j*k,s_,.8);pl(GT,c,a['three']+j*k,.15)
flow(a['got']-.1,a['one']-.2,['D','G'],.46,.15);rub(a['take'],.5,.7);snap(a['take']+.45,0,1.)
for j in range(4):put(W_,nz(load(SFX+'tick.wav'),.05),a['one']-.3-.42*(4-j),.32)
# 5 light
o1,li,gd=a['one'],a['lift'],a['gandhi'];buzz(li,a['cotton']-.1,.006);put(W_,slide,li-.05,.5);snap(li+.5,1,.8);pl(GT,'D3 A3',o1,.17,0,2.);pl(GT,'A3 E4',li+.2,.14,0,2.);pl(GT,'G3 D4',a['blank'],.14,0,2.)
for j,m in enumerate(('D2','A2','D3','Gb3','A3','D4','Gb4','A4')):pl(GT,m,gd-.05+j*.03,.17,-.4+.11*j,3.4)
st('D3 A3 Gb4',gd-.35,4.6,.075);pl(BS,'D2',gd-.05,.26,0,3.);[pl(KA,m,gd+.15+j*.16,.13,-.3+.2*j,2.) for j,m in enumerate(('D5','Gb5','A5'))];pl(VB,'D5',gd+.6,.08,0,2.5)
# 6 cotton, pulp, thickness
co,pu,th,ps=a['cotton'],a['pulp'],a['thin'],a['pass_'];flow(co-.05,th-.1,['G','D'],.46,.13);bed(load(SFX+'amb/village.mp3','highpass=f=200'),co-.1,pu-.1,.008,4);wt=load(SFX+'water_bubbles.wav');put(W_,fade(nz(wt[:int((th-pu)*SR)],.03),.15,.3),pu-.05,.8);rub(pu+.5,.5,.4)
pl(BS,'B1',th,.2,0,2.4);st('B2 Gb3 D4',th,ps-th+.5,.05);pl(GT,'D4',th+.3,.13);pl(GT,'B2',a['thick']+.05,.17,0,1.8);rub(th,.9,.4)
buzz(ps,a['two'],.005);st('G3 B3 D4',ps,a['pic']-ps+.3,.06);pl(BS,'G2',ps,.2,0,2.4)
for j,m in enumerate(('G4','B4','D5','G5')):pl(KA,m,ps+.15+j*.13,.12,0,1.8)
for j,m in enumerate(('D3','A3','D4','Gb4')):pl(GT,m,a['pic']+j*.04,.17,0,2.2)
# 7 the thread: green is one chord, blue the next
tw,gr,ti,bl=a['two'],a['green'],a['tiltn'],a['blue'];flow(tw,ti-.1,['Em','G'],.46,.13);snap(a['thread']+.1,2,.6);pl(VB,'E5 B5',gr+.1,.10,0,2.)
rub(ti+.3,1.,.45);st('E3 A3 B3',ti,bl-ti+.1,.05)
for j,m in enumerate(('A3','B3','Db4','E4','Gb4')):pl(GT,m,bl-1.0+j*.18,.11)
snap(bl,1,.9);pl(BS,'A2',bl-.02,.24,0,2.4);pl(VB,'A4 Db5 E5',bl,.11,0,2.6);pl(KA,'A5',bl+.12,.13);pl(GT,'A2 E3 Db4 E4',bl,.17,0,2.4);put(W_,nz(load(SFX+'ui_pop.wav')),bl+.25,.18)
put(W_,slide,a['copy']-.05,.5);pl(BS,'D2',a['copy'],.17,0,2.);tap(a['nochg'],0,.8);pl(PZ,'D3 A3',a['nochg'],.18,0,.8);pl(PZ,'D3',a['nochg']+.5,.12)
# 8 eyes closed: only the finger on paper
ey=a['eyes'];pl(GT,'G3 D4',a['three3'],.15,0,1.6);pl(TI,'D2' if 0 else 'E2',ey+.3,.10,0,2.);bed(rm,ey,a['five'],.004);rub(a['finger']+.1,1.0,.75,0,.9)
for x,m,p in((a['g1']+.05,'D4',-.3),(a['g1']+.40,'E4',-.15),(a['g2']+.08,'Gb4',0),(a['g3']+.05,'A4',.15),(a['g3']+.38,'D5',.3)):tap(x,0,1.0,p);rub(x-.03,.12,.7,p,.8);pl(KA,m,x,.20,p,1.6)
pl(GT,'D3 A3',a['all5'],.15,0,1.6);st('D3 A3',a['all5'],1.6,.05);fv=a['five'];snap(fv-.05,1,1.);pl(BS,'D2',fv,.27,0,2.6);pl(GT,'D3 A3 D4 Gb4 A4',fv,.21,0,2.8);pl(KA,'D5 Gb5 A5',fv+.03,.15);st('D3 Gb3 A3 D4',fv,a['only']-fv,.07)
flow(a['blind']+.1,a['only']-.2,['G','D'],.46,.12);import cta_card as CTA
for n_,t,g in CTA.events(a['blind']+.15,PLAT):put(W_,nz(load(SFX+n_+'.wav')),t,g*(.32 if n_=='ui_bell' else .42 if n_!='woosh_air' else .5))
# 9 one check is not enough
on,no,ah,pa=a['only'],a['noo'],a['ahm'],a['paper'];pl(GT,'E3 B3',on,.16,0,1.8);tap(no,0,1.);pl(BS,'E2',no,.25,0,2.);put(W_,slide,ah-.15,.5);put(W_,drop,ah+.1,.75);t=ah;i=0
while t<a['thats']-.15:pl(BS,('E2','G2','A2','B1')[i//4%4],t,.15 if i%4==0 else .07,0,.5);tap(t,5+i%4,.16 if i%2 else .09);i+=1;t=ah+i*.46
put(W_,nz(load(SFX+'marker.wav'))[:int(.5*SR)],ah+.7,.3);pl(PZ,'B3',pa+.1,.14);pl(PZ,'Bb3',pa+.55,.14);st('E3 G3 B3',ah,a['thats']-ah,.045)
k=(a['stat']-a['thats'])/3
for j,(s_,c) in enumerate(((1,'D3 A3 D4'),(3,'A3 E4'),(4,'B3 Gb4 A4'))):x=a['thats']+j*k;snap(x,s_,.9);tap(x+.2,3,.4);pl(GT,c,x,.17,0,1.6)
# 10 the count
s0,lk=a['stat'],a['lakh'];z=s0+.5;i=0;pl(BS,'B1',s0,.22,0,2.6);st('B2 D3 Gb3',s0,a['so']-s0,.055)
while z<lk+.5:snap(z,i,.22+.008*i,rng.uniform(-.6,.6));z+=max(.055,.32*.93**i);i+=1
tap(lk+.6,0,1.2);pl(TI,'E2',lk+.6,.28,0,2.);pl(BS,'E2',lk+.6,.24,0,2.)
# 11 the answer
so,nd,pt=a['so'],a['notd'],a['prot'];flow(so,nd-.1,['G','A'],.46,.14);buzz(so,nd-.1,.005);bed(bz,nd-.1,a['pass3'],.010,60)
pl(BS,'B1',nd,.2,0,2.);pl(GT,'B2 Gb3 D4',nd,.16,0,2.);pl(BS,'G2',pt-.35,.2,0,1.6);pl(GT,'G3 B3 D4',pt-.35,.14,0,1.6);pl(BS,'D2',pt+.6,.25,0,3.)
for j,m in enumerate(('D3','A3','D4','Gb4','A4')):pl(GT,m,pt+.6+j*.05,.18,0,3.)
st('D3 A3 Gb4',nd+.2,a['pass3']-nd+.5,.07);pl(KA,'Gb5 A5',pt+.9,.11,0,2.)
# 12 back to your hand; the last chord waits for the first paper snap
p3=a['pass3'];bed(rm,p3,DUR,.006);flow(p3,a['unsure']-.1,['D','G','Em','A'],.46,.14);k=(a['pass3E']-p3)/3;[tap(p3+j*k+.2,3,.45) for j in range(3)];put(W_,nz(load(SFX+'ui_pop.wav')),a['comm'],.2);put(W_,nz(load(SFX+'ui_pop.wav')),a['share'],.2)
bed(bz,a['unsure'],DUR,.007,3-(DUR-a['unsure']) if 3>DUR-a['unsure'] else 0,.3);pl(GT,'G3 D4',a['unsure'],.15,0,1.8);pl(BS,'G2',a['unsure'],.17,0,1.8);buzz(a['again'],DUR,.006);rub(a['again'],.5,.5);snap(a['again']+.4,1,.8);pl(GT,'A2 E3 A3',a['again'],.16,0,2.);pl(KA,'A4 D5',a['again']+.5,.12,0,1.6)
# ---------- balance
ev=np.sqrt(np.maximum(0,F(np.pad(vo,(0,max(0,N-len(vo))))[:N]**2,1,4,'lowpass')));k=np.clip(ev/.07,0,1)
ir=rng.normal(0,1,(int(.7*SR),2))*np.exp(-np.arange(int(.7*SR))/SR*8)[:,None];ir=np.stack([F(ir[:,c],2,4200,'lowpass') for c in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));U+=.15*np.stack([fftconvolve(U[:,c],ir[:,c])[:N] for c in(0,1)],1)
W_*=1.75*(1-.40*k)[:,None];U*=(1.45*(1-.40*k))[:,None];gn=np.ones(N)
for p in Q:
    if p[2]>DUR:break
    m=slice(int(p[1]*SR),int(p[2]*SR));dd=10*np.log10((V[m]**2).mean()/((W_+U)[m]**2).mean())
    if dd<12:gn[int((p[1]-.05)*SR):int((p[2]+.05)*SR)]=10**(-min(12,12-dd)/20)
wn=np.hanning(int(.12*SR));gn=fftconvolve(np.pad(gn,len(wn),'edge'),wn/wn.sum(),'same')[len(wn):-len(wn)];W_*=gn[:,None];U*=gn[:,None]
fo=np.ones(N);f=int(.05*SR);fo[-f:]=np.linspace(1,0,f);M=(V+W_+U)*fo[:,None]
r=lambda b,m:round(20*np.log10(np.sqrt((b[m]**2).mean())+1e-9),1);m=ev>.05;print('under speech dB: voice',r(V,m),'world',r(W_,m),'score',r(U,m),'| gaps: world',r(W_,~m),'score',r(U,~m))
for i,p in enumerate(Q):
    if p[2]>DUR:break
    a=slice(int(p[1]*SR),int(p[2]*SR));d=r(V,a)-r(W_+U,a)
    if d<7:print('tight',i,round(d,1),p[3])
sf.write(f'/tmp/raju/mix_{LG}_{PLAT}.wav',M/max(1,abs(M).max()/.95),SR)

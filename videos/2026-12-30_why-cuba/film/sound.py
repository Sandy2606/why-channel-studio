# python3 film/sound.py te|en yt|ig -> /tmp/cuba/mix_<l>_<p>.wav    Narration, the podium microphone, real recordings, quiet strings. No war music.
import sys,json,re,base64,subprocess,functools,numpy as np,soundfile as sf
l,plat=sys.argv[1:3];SR=44100;X='../../sfx/';sys.path[:0]=['../../pipeline/style_v2'];J=json.load(open(f'film/time_{l}.json'));M=json.load(open(f'/tmp/cuba/marks_{l}.json'));a,z=M['a'],M['z'];END,BS=M['END'],M['BS'];N=int(END*SR);o=np.zeros(N);b=np.zeros(N);m_=np.zeros(N);S=lambda k:J['p'][k][1];E=lambda k:J['p'][k][2]
def wd(k,te,en):n=te if l=='te' else en;return next((t for w,t in M['w'][k] if n in w),a[k])
@functools.lru_cache(None)
def raw(p,af,ss,d):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',p]+(['-t',str(d)] if d else [])+(['-af',af] if af else [])+['-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
load=lambda p,af=None,ss=0,d=None:raw(p,af,ss,d).copy()
def fade(x,i,j):x=x.copy();n=max(1,min(len(x),int(i*SR)));q=max(1,min(len(x),int(j*SR)));x[:n]*=np.linspace(0,1,n);x[-q:]*=np.linspace(1,0,q);return x
def put(B,x,t,g):
    i=int(t*SR);x=x[max(0,-i):];i=max(0,i);n=min(len(x),N-i)
    if n>0:B[i:i+n]+=x[:n]*g
act=lambda x:np.sqrt((x[abs(x)>.01]**2).mean())
v,_=sf.read(f'film/voice_{l}.wav');n=min(N,len(v));o[:n]+=v[:n];rv=act(v);C='/home/claude/in_clips/00-source-section-56-20-to-57-40-1080p-original-stream.mp4'
A0,A1=16.45,20.99;cs=E(2)+.33;lead=cs-(S(2)-.10);c=load(C,'highpass=f=85',A0-lead,A1-A0+lead);g=rv/act(c[int(lead*SR):]);env=np.ones(len(c));k=int((lead-.12)*SR);env[:k]=.10;env[k:int(lead*SR)]=np.linspace(.10,1,int(lead*SR)-k);put(o,fade(c*env,.05,.03),cs-lead,g)
c=load(C,'highpass=f=85',62.08,66.95-62.08);put(o,fade(c,.05,.08),BS,rv/act(c))
q0=S(3)-.12;d=S(4)-.1-q0;put(b,fade(load(C,'highpass=f=85',42.95,d),.12,.25),q0,g*.085)
rt=load(X+'amb/lab_room_tone.mp3',None,1,6);put(b,fade(np.tile(rt,2)[:int(.6*SR)],.05,.2),cs+A1-A0-.1,.5);put(b,fade(np.tile(rt,2)[:int((a['gov']-a['reason'])*SR)],.1,.2),a['reason']-.12,.5)
def bed(f,t0,t1,rms,af=None,i=.3,j=.4,ss=0):
    x=load(X+f,af,ss);n=int((t1-t0)*SR);x=np.tile(x,1+n//len(x))[:n];put(b,fade(x*rms/np.sqrt((x**2).mean()),i,j),t0,1.)
def hit(f,t,g,d=1.6,af=None,th=.25):
    x=load(X+f,af);x=x/abs(x).max();i=np.where(abs(x)>th)[0][0];put(b,fade(x[max(0,i-900):][:int(d*SR)],.003,min(.4,d*.4)),t-900/SR,g)
W2='highpass=f=120,lowpass=f=3200'
# opening
bed('harbour_waves.wav',0,S(2)-.05,.02,'highpass=f=70',.05);bed('harbour_waves.wav',S(4)-.1,a['ship']-.1,.013,'highpass=f=70');bed('wind_ambience.wav',.1,2.1,.017,W2,.7,.9);bed('wind_ambience.wav',S(1)-.1,S(1)+1.0,.014,W2,.4,.5)
hit('sub_knock.wav',1.85,.24);hit('camera_shutter.wav',S(5)-.02,.13);hit('camera_shutter.wav',S(5)+.42,.13)
# map, harbour, 1898
n0=wd('map','నూట','hundred')
for i in range(8):hit('tick.wav',n0-.3+1.2*(i/8)**.8,.045,.3)
if l=='te':hit('map_unfold.wav',a['hyd']-.08,.10,1.0);hit('pin_push.wav',a['hyd']+1.15,.12,.6)
else:bed('city_bridge_air.mp3',a['hyd'],z['hyd']+.1,.012,'highpass=f=100')
bed('wind_ambience.wav',a['here']-.1,a['here']+1.2,.016,W2,.5,.5);hit('sub_knock.wav',a['here']+1.05,.20)
y0=a['y98']-.35 if l=='te' else M['a']['nf']+.5;hit('ticker_run.wav',y0+.1,.06,max(.6,wd('y98','ఎనిమిది','ninety')-y0-.05),th=.1)
bed('harbour_waves.wav',a['ship']-.12,a['spain']-.1,.016,'highpass=f=70,lowpass=f=5000');bed('ship_creak.mp3',a['ship'],a['how']-.15,.016,None,.3,.2);q_=wd('ship','పేలింది','blows');hit('boom_distant.wav',q_,.20,max(.7,a['how']-.04-q_))
hit('pin_push.wav',wd('spain','అమెరికా','America')+.65,.10,.6)
# enemies
hit('camera_shutter.wav',a['cas']-.08,.13);bed('amb_crowd.mp3',a['cas'],a['seize']-.05,.011,'highpass=f=150,lowpass=f=4000')
for i in range(3):hit('stamp.wav',a['seize']-.1+.85+.32*i,.17,.8)
hit('pin_push.wav',a['sov']+1.25,.12,.6);bed('harbour_waves.wav',a['bop']-.1,a['photo']-.15,.014,'highpass=f=70')
hit('marker.wav',wd('bop','విఫలమైంది','failed'),.10,.6)
for i in range(3):hit('tick.wav',wd('bop','మూడు','three')-.2+.17*i,.07,.3)
hit('page_turn.wav',a['later'],.07,.9)
# the photograph: an aircraft high up, then nothing at all
bed('amb_apron_jet.wav',a['fear']+.2,a['see']-.05,.013,'lowpass=f=700,highpass=f=60',.8,.5);hit('camera_shutter.wav',a['photo']-.08,.15);hit('tick.wav',a['trail']-.03,.10,.3);hit('sub_knock.wav',wd('base','స్థావరం','base')-.05,.20)
bed('heartbeat_slow.wav',a['edge'],z['edge']-.2,.018,'lowpass=f=300')
bed('wind_ambience.wav',a['y15']-.1,a['press']-.2,.011,W2)
for i in range(3):hit('pin_push.wav',wd('oil','ట్యాంకర్లని','stopping')+.12*i,.12,.6)
bed('harbour_waves.wav',a['press'],z['oil'],.010,'highpass=f=70');hit('blower_spin_down.wav',wd('oil','చమురు','cut')-.3,.07,2.0,'lowpass=f=2500',.1);hit('sub_knock.wav',a['bombs']+(.62 if l=='en' else .75),.17)
# the two photographs
hit('camera_shutter.wav',a['gov']-.08,.13);hit('paper_drop.wav',a['ask']-.05,.12,.8)
for k in('q1','q2','q3'):hit('paper_slide.wav',a[k]-.1,.09,.7)
for k,te,en in(('a1',None,None),('b1',None,None),('a2','చేరగలదు','could'),('ex','చెప్పలేమంటున్నారు',"can't"),('none','కనిపించదు','show')):hit('tick.wav',(wd(k,te,en) if te else a[k])-.03,.09,.3)
hit('paper_slide.wav',a['cu']-.1,.08,.7)
for t in(a['un']+.05,a['un']+2.0,a['ind']-.05,wd('ind','ఇండియా','India')):hit('pin_push.wav',t,.10,.6)
for t in(a['no'],a['oil2']+.1,wd('crz','షేర్లు','shares')):hit('key_press.wav',t,.12,.4)
bed('harbour_waves.wav',a['win']-.1,a['why']-.1,.015,'highpass=f=70')
for k in('r1','w1','ns'):hit('paper_slide.wav',a[k]-.08,.09,.7)
hit('sub_knock.wav',a['ns2']-.03,.20);hit('door_knock_low.mp3',wd('cut','తెంచుకుంది','ties')+.02,.22,.5);bed('amb/night_clock.mp3',a['few']-.3,BS-.02,.014,None,.2,.15)
hit('camera_shutter.wav',a['fin']-.08,.12);hit('camera_shutter.wav',a['fin']+.14,.12);bed('harbour_waves.wav',a['loop']-.2,END,.020,'highpass=f=70',.4,.02);bed('wind_ambience.wav',a['loop']+.4,END,.016,W2,.9,.05)
import cta_card as CTA
for n_,t,g_ in CTA.events(M['CTA0'],plat):
    if n_!='woosh_air':x=load(X+n_+'.wav');put(b,x/abs(x).max(),t,g_*(.10 if n_=='ui_bell' else .16))
# strings: long, low and few; they stop where the film should be quiet
bank=lambda i:dict(re.findall(r'"([A-G]b?\d)": "data:audio/mp3;base64,([^"]+)"',open(f'/home/claude/geo/sf/{i}.js').read()));B={i:bank(i) for i in('cello','contrabass','string_ensemble_1')}
@functools.lru_cache(None)
def smp(i,n):x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','-','-ac','1','-ar',str(SR),'-f','f32le','-'],input=base64.b64decode(B[i][n]),capture_output=True).stdout,np.float32).astype(float);return x/abs(x).max()
def note(i,n,t,g,d,at=.3):x=smp(i,n);d=min(d,len(x)/SR);put(m_,fade(x[:int(d*SR)],at,min(1.,d*.5)),t,g)
T=S(4)-.12;note('contrabass','D2',T,.045,3.2);note('cello','D3',T+.02,.032,3.2);note('string_ensemble_1','A3',T+.5,.02,3.);note('contrabass','D2',S(5)+.35,.036,2.4);note('cello','F3',S(5)+.4,.03,2.4)
def pad(t0,t1,seq,g=1.):
    n=max(1,round((t1-t0)/2.7));h=(t1-t0)/n
    for i in range(n):
        r_,c_,s_=seq[i%len(seq)];t=t0+i*h;note('contrabass',r_,t,.029*g,h+.7);note('cello',c_,t+.02,.022*g,h+.7);note('string_ensemble_1',s_,t+.05,.015*g,h+.9,.7)
DM=[('D2','A2','F3'),('Bb1','F2','D3'),('G1','D3','Bb3'),('A1','E3','A3')];WM=[('F2','C3','A3'),('Bb1','F3','D4'),('C2','G3','E4')]
pad(a['map']-.1,a['here']+.3,DM[:2],.8);pad(a['spain'],a['bop'],DM);pad(a['bop'],a['photo']-.3,[DM[0],DM[2]],1.05);pad(a['edge'],a['y15']-.1,[DM[2],DM[3]],1.1);pad(a['y15'],a['press']-.2,WM[:2],1.);pad(a['press'],a['now']-.2,DM,1.05)
pad(a['gov'],a['q3']-.2,[DM[0],DM[1]],.75);pad(a['cu'],a['mk']-.2,DM,.9)
for i in range(int((a['why']-.3-a['mk'])/.62)):note('contrabass',('F2','F2','C2','D2')[i//4%4],a['mk']+i*.62,.030,.42,.01)
pad(a['why'],a['ns']-.1,[DM[0],DM[1]],.9);pad(a['ns']+.1,a['cut']+2.2,[DM[2],DM[3]],1.);pad(a['fin'],END-.8,[DM[0],DM[1],DM[2]],.9)
m=o+b+m_;f=int(.03*SR);m[-f:]*=np.linspace(1,0,f);sf.write(f'/tmp/cuba/mix_{l}_{plat}.wav',m/max(1,abs(m).max()/.98),SR)
r=lambda x,i,j:20*np.log10(np.sqrt((x[int(i*SR):int(j*SR)]**2).mean())+1e-9);R=[(k,round(r(o,p[1],p[2])-r(b+m_,p[1],p[2]),1)) for k,p in enumerate(J['p'])];print(l,plat,'voice over bed, lowest:',sorted(R,key=lambda q:q[1])[:8],'median',np.median([q[1] for q in R]),'clip B',round(r(o,BS+.1,BS+4.6)-r(o,S(3),E(3)),1))

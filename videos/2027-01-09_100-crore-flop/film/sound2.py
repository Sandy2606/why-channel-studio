# python3 film/sound2.py te yt out.wav      sound for the version 2 look: the crowd is the money. It is loud while the picture is full, and thins as the picture is cut.
import sys,json,subprocess,numpy as np,soundfile as sf
l,PLAT,OUT=sys.argv[1:4];SR=48000;R='/home/claude/why-channel-studio/';sys.path[:0]=[R+'pipeline/style_v2'];import cta_card as CTA
A=json.load(open(f'film/anchors2_{l}.json'));T1=round(A['END']*30)/30;n=int(T1*SR);r=np.random.default_rng(3);s=R+'sfx/'
def rd(f,a=0,d=None,af='anull'):
    c=['ffmpeg','-v','error','-ss',str(a)]+(['-t',str(d)] if d else [])+['-i',f,'-af',af,'-ac','2','-ar',str(SR),'-f','f32le','-'];x=np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).astype(float).copy();assert len(x),f;return x
mix=np.zeros((n,2));db=lambda v:10**(v/20);rms=lambda x:x/max(1e-6,np.sqrt((x[abs(x)>.004]**2).mean()));pk=lambda x:x/max(1e-6,abs(x).max())
def add(x,t,g=1.,pan=0.,fi=.005,fo=.05):
    x=x.copy();a,b=min(len(x),int(fi*SR)),min(len(x),int(fo*SR));x[:a]*=np.linspace(0,1,a)[:,None];x[-b:]*=np.linspace(1,0,b)[:,None];x*=g*np.array([min(1,1-pan),min(1,1+pan)]);i=int(t*SR);k=max(0,-i);i=max(0,i);m=min(len(x)-k,n-i)
    if m>0:mix[i:i+m]+=x[k:k+m]
def loop(x,a,b,g0,g1=None,src=0.,fi=.05,fo=.08):              # a stretch of a recording, its level moving from g0 to g1 dB
    m=int((b-a)*SR);y=x[(np.arange(m)+int(src*SR))%len(x)]*db(np.linspace(g0,g1 if g1 is not None else g0,m))[:,None];add(y,a,1.,0,fi,fo)
f=lambda n_,*k,**q:pk(rd(s+n_,*k,**q))
crowd=rms(rd(s+'amb_crowd.mp3'));dr=rms(rd(s+'amb_drums.mp3'));drm=rms(rd(s+'amb_drums.mp3',af='lowpass=f=260,lowpass=f=260'));a=A;K=a['K']
def cut(t,d,g=1.):add(f('woosh_deep.wav'),t-.10,.34*g,.35*d);add(f('paper_slide.wav'),t,.30*g,.5*d);add(f('sub_knock.wav'),t+.02,.50*g)
# hook: a roar, cut dead by the loss
loop(crowd,0,a['loss'],-17,-15,1.3,.001,.02);add(f('impact_big.wav',0,1.6),a['loss']-.02,.55,fo=.9);loop(crowd,a['loss'],a['chair'],-33,-31,6)
add(f('woosh_deep.wav'),a['chair'],.30,fo=.3);loop(crowd,a['chair'],a['l3'],-30,-38,9);add(f('footsteps_soft_indoor.wav',0,1.0),a['chair']+.7,.22,fo=.4)
add(f('woosh_air.wav'),a['l3']+.35,.22,fo=.3);add(f('city_bridge_air.mp3',2,6.5),a['l3']+.9,.06,fi=.5,fo=.6);add(f('marker.wav',0,.5),a['paid']-.05,.30,fo=.15);add(f('sub_knock.wav'),a['paid']-.02,.45)
loop(crowd,a['rel'],a['rise'],-25,-27,3);loop(crowd,a['rise'],a['hund']+.25,-30,-17,8,.2,.4);loop(crowd,a['hund']+.2,a['tab'],-19,-26,16,.3,.06);add(f('sub_knock.wav'),a['p30'],.35)
add(f('paper_slide.wav'),a['tab'],.30)
kd=rd(s+'door_knock_low.mp3');e=np.abs(kd).max(1);on=[];i=0
while i<len(e):
    if e[i]>.35*e.max():on.append(i);i+=int(.17*SR)
    else:i+=1
for j,t in enumerate(K):o=on[j%len(on)];add(kd[max(0,o-200):o+int(.5*SR)],t,.92/e.max()*(.86+.07*(j%3)),0,.002,.15)
loop(crowd,a['gst'],a['tick']-.05,-29,-31,4);add(f('paper_slide.wav'),a['tick']-.05,.34);add(f('tick.wav'),a['pct'],.25);loop(crowd,a['out']+.3,a['g15'],-36,-25,11,.3);cut(a['g15'],1);loop(crowd,a['g15'],K[3],-29,-30,2)
loop(crowd,a['th'],a['dep']+.95,-37,-36,7);loop(crowd,a['dep']+.95,a['t27'],-29,-28,5);cut(a['t27'],-1,1.1);loop(crowd,a['t27'],a['cnt'],-34,-36,9)
# the silent count: a slow heart and five ticks, nothing else
hb=f('heartbeat_slow.wav',0,a['l9']-a['cnt']+.1);add(hb,a['cnt']+.1,.42,fo=.3)
c0,c1=a['c0'],a['l9']-.1
for j in range(5):add(f('tick.wav'),c0+j*(c1-c0)/5,.26+.03*j)
loop(crowd,a['l9'],K[6],-35,-36,12);add(f('sub_knock.wav'),a['n58'],.45);add(f('impact_big.wav',0,1.4),a['n70']-.02,.42,fo=.8)
# third door: drums through the wood, then the door opens
loop(drm,K[7],a['open'],-33,-24,2,.2,.05);o=a['open']-.05;loop(dr,o,a['l12'],-17,-19,2+o-K[7],.12,.05);loop(crowd,o,a['l12'],-23,-21,4,.2,.05);add(f('woosh_air.wav'),o,.30)
add(f('paper_drop.wav'),a['pay']+.1,.30);add(f('sub_knock.wav'),a['one'],.30);add(f('sub_knock.wav'),a['lose'],.45);add(f('impact_big.wav',0,1.3),a['risk'],.34,fo=.8)
add(f('impact_trailer.wav',0,2.2),a['war']-.04,.34,fo=1.1);add(f('woosh_deep.wav'),a['l13'],.22)
b=a['ive'];add(f('woosh_air.wav'),b,.20);add(f('woosh_air.wav'),b+.75,.26);add(f('sub_knock.wav'),b+1.3,.4)
loop(crowd,a['l15'],a['i15']-1.,-24,-27,3,.05,.6);add(f('marker.wav',0,.5),a['i15']-.1,.28,fo=.15);loop(crowd,a['i45']-.15,a['l16'],-26,-16,8,.1,.05);add(f('sub_knock.wav'),a['i45']+.1,.45)
add(f('sub_knock.wav'),a['a1'],.45);loop(crowd,a['a2']-.05,a['diff'],-20,-26,13,.05,.2);add(f('impact_big.wav',0,1.4),a['price']-.02,.38,fo=.8)
loop(crowd,a['l17'],a['l18'],-26,-30,6);add(f('ui_pop.wav'),a['l18']+.05,.30);loop(crowd,a['END']-.95,a['END'],-34,-17,0.35,.1,.001)
ev=CTA.events(a['l15']+.05,PLAT)
for x in ev:add(f(x[0]+'.wav') ,x[1],.8*(x[2] if len(x)>2 else .3))
V=rd(f'film/voice_{l}.wav',0,T1);N=min(len(V),n);env=np.convolve(np.abs(V[:N]).max(1),np.ones(4800)/4800,'same');q=np.ones(n);q[:N]=1-.40*np.clip(env/.05,0,1)
bed=rms(rd(R+'music/the_last_threshold.m4a',0,T1+2));g=np.zeros(n)
for x,y,v in((a['chair'],K[0],-35),(a['tick'],K[3],-36),(a['th'],a['cnt'],-35),(a['l9'],K[6],-35),(a['l12'],a['iv'],-34),(a['iv'],a['ive'],-42),(a['ive'],a['l15'],-35),(a['i15']-1,a['l18'],-35)):
    i,j=int(x*SR),int(y*SR);m=j-i;w=np.ones(m);p=min(m//3,int(.6*SR));w[:p]=np.linspace(0,1,p);w[-int(.06*SR):]=np.linspace(1,0,int(.06*SR));g[i:j]=np.maximum(g[i:j],w*db(v))
m=min(len(bed),n);mix[:m]+=bed[:m]*g[:m,None];mix*=q[:,None];mix[:N]+=V[:N];tmp=f'/tmp/m_{l}{PLAT}.wav';sf.write(tmp,mix,SR)
subprocess.run(['ffmpeg','-v','error','-y','-i',tmp,'-af','loudnorm=I=-14:TP=-2:LRA=14,alimiter=limit=0.77:level=disabled','-ar','48000',OUT],check=True)
v=V[:N];w=mix[:N]-v;act=env>.05;print('voice over everything else, dB:',round(20*np.log10(np.sqrt((v[act]**2).mean())/np.sqrt((w[act]**2).mean())),1))

# python3 film/sound3.py te|en yt|ig out.wav     FINAL sound. Everything quiet and low until the small print; then the 43 comes apart.
import sys,json,subprocess,numpy as np,soundfile as sf
l,PLAT,OUT=sys.argv[1:4];SR=48000;R='/home/claude/why-channel-studio/';sys.path[:0]=[R+'pipeline/style_v2'];import cta_card as CTA
A=a=json.load(open(f'film/anchors3_{l}.json'));T1=round(A['END']*30)/30;n=int(round(T1*SR));r=np.random.default_rng(3);s=R+'sfx/';CL='/home/claude/clips/'
def rd(f,a=0,d=None,af='anull'):
    c=['ffmpeg','-v','error','-ss',str(a)]+(['-t',str(d)] if d else [])+['-i',f,'-vn','-af',af,'-ac','2','-ar',str(SR),'-f','f32le','-'];x=np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).astype(float).copy();assert len(x),f;return x
mix=np.zeros((n,2));HOT=np.zeros((n,2));db=lambda v:10**(v/20);rms=lambda x:x/max(1e-6,np.sqrt((x[abs(x)>.004]**2).mean()));pk=lambda x:x/max(1e-6,abs(x).max())
def add(x,t,g=1.,pan=0.,fi=.004,fo=.05):
    x=x.copy();p,q=min(len(x),int(fi*SR)),min(len(x),int(fo*SR));x[:p]*=np.linspace(0,1,p)[:,None];x[-q:]*=np.linspace(1,0,q)[:,None];x*=g*np.array([min(1,1-pan),min(1,1+pan)]);i=int(t*SR);k=max(0,-i);i=max(0,i);m=min(len(x)-k,n-i)
    if m>0:mix[i:i+m]+=x[k:k+m]
f=lambda n_,*k,**q:pk(rd(s+n_,*k,**q))
def film(fl,src,t0,t1,g,fi=.25,fo=.4,af='lowpass=f=5200'):add(rms(rd(CL+fl,src,t1-t0,af)),t0,db(g),0,fi,fo)
crowd=rms(rd(s+'amb_crowd.mp3'))
def cr(t0,t1,g0,g1,src=0.,fi=.05,fo=.1):m=int((t1-t0)*SR);y=crowd[(np.arange(m)+int(src*SR))%len(crowd)]*db(np.linspace(g0,g1,m))[:,None];add(y,t0,1.,0,fi,fo)
W2,RS,MS,IR='03-war-2-telugu-trailer.mp4','new/01-the-raja-saab-trailer.mp4','new/02-mana-shankara-vara-prasad-garu-trailer.mp4','new/03-irumudi-trailer.mp4'
fall=lambda t:(add(f('swoosh_slow.wav'),t-.02,.20),add(f('coins_clink.wav',0,1.1),t+.42,.17,.35,fo=.5))
def hit(name,t,g,d=2.,fo=1.,af='anull'):                          # a landmark: its loudest point falls exactly on t, and the voice does not push it down
    global mix
    x=rms(rd(s+name,0,d+1,af));p=int(np.argmax(np.abs(x).max(1)));keep=mix;mix=HOT;add(x[:int((p/SR+d)*SR)],t-p/SR,db(g),0,.002,fo);mix=keep
# two numbers
add(f('sub_knock.wav'),a['n35'],.34);add(f('woosh_deep.wav'),a['but']-.12,.30);hit('impact_big.wav',a['n43']-.03,-17,1.3,1.0);add(f('tick.wav'),a['s3'],.22);add(f('woosh_air.wav'),a['tick']-.05,.26);add(f('paper_drop.wav'),a['tick']+.32,.34);add(f('woosh_tunnel.wav',0,1.3),a['s4']-.5,.22,fo=.5)
# the meter
film(W2,91.0,a['s4'],a['s5'],-29);add(f('ticker_run.wav',0,a['n64']+.25-a['s4']-.9),a['s4']+.9,.13,fo=.1);add(f('sub_knock.wav'),a['n64']+.25,.34);add(f('tag_print.wav',0,.5),a['gst'],.20,fo=.2);fall(a['n10']-.12);add(f('tick.wav'),a['net'],.25);add(f('tag_print.wav',0,.5),a['the'],.20,fo=.2);fall(a['the']+.5);add(f('sub_knock.wav'),a['share'],.42);film(W2,76,a['s6'],a['s7'],-32)
# THE REVEAL
add(f('woosh_deep.wav'),a['s7']-.05,.36);add(f('sub_knock.wav'),a['s7']+.42,.46)
add(f('heartbeat_slow.wav',0,a['inc']-a['small']+.2),a['small'],.34,fo=.15);add(f('paper_slide.wav'),a['small']-.35,.44);add(f('swoosh_slow.wav'),a['small']+.25,.22)
q=f('riser.wav');d=min(len(q)/SR,a['inc']-a['small']-.1);add(q[-int(d*SR):],a['inc']-d,.13,fi=.3,fo=.02)
add(f('marker.wav',0,.6),a['inc'],.46,fo=.15);add(f('sub_knock.wav'),a['incg'],.5);hit('impact_trailer.wav',a['incg']+.47,-15,2.2,1.6);hit('boom_impact.wav',a['incg']+.47,-17,1.6,1.2)
add(f('woosh_air.wav'),a['incg']+.45,.22);add(f('water_bubbles.wav',0,.5,af='highpass=f=500'),a['pct'],.07,fo=.3);add(f('sub_knock.wav'),a['pct'],.30)
q=f('riser_synth.wav');d=min(len(q)/SR,a['n36']-a['out']-.05);add(q[-int(d*SR):],a['n36']-d+.02,.17,fi=.2,fo=.02)
t0=a['n36']-.62;k=0;x=0.                                         # the count down: clicks that slow as it lands
while x<.72:add(f('tick.wav'),t0+x,.20+.012*k,(-1)**k*.15);x+=.034+.0052*k;k+=1
add(f('sparkle_soft.wav'),t0+.05,.24,.2);add(f('wind_ambience.wav',1,1.3),t0,.16,.3,fi=.2,fo=.8)
hit('impact_big.wav',a['n36']+.12,-11.5,1.9,1.5);hit('boom_impact.wav',a['n36']+.12,-17,1.8,1.4);add(f('bell_ring.wav',0,2.2,af='lowpass=f=3500'),a['n36']+.10,.15,fo=1.6);add(f('sub_knock.wav'),a['n36']+.10,.60)
add(f('ui_pop.wav'),a['so']+.25,.22);add(f('swoosh_slow.wav'),a['so']+.3,.18);hit('pin_push.wav',a['rng']+.03,-19,.5,.2);add(f('jar_set_down.wav'),a['rng'],.38);add(f('sparkle_soft.wav'),a['rng']+.05,.20)
# the gap, the producer
add(f('marker.wav',0,.4),a['n68']-.08,.28,fo=.1);add(f('sub_knock.wav'),a['n68'],.36);add(f('coin_win.wav',0,.8),a['n18']+.3,.13,fo=.4);hit('impact_big.wav',a['gap']-.08,-21,1.3,1.0);film(W2,147.5,a['s9'],a['ret'],-34);fall(a['ret']+.45);add(f('sub_knock.wav'),a['n50'],.34);add(f('ui_pop.wav'),a['inc2'],.28);add(f('tick.wav'),a['pro'],.34)
# your turn
add(f('woosh_deep.wav'),a['s10'],.26);add(f('woosh_tunnel.wav',0,1.3),a['film']-.05,.24,fo=.5);hit('impact_big.wav',a['film'],-20,1.3,1.0);film(RS,124.6,a['film'],a['hit']+.1,-26);add(f('ticker_run.wav',0,a['g123']+.6-a['film']-.8),a['film']+.8,.12,fo=.1);add(f('ui_pop.wav'),a['hit']-.03,.40,-.2);add(f('ui_pop.wav'),a['flop']-.03,.40,.2)
sl=a['flop']+.35;e=a['s11']-.05;add(f('heartbeat.wav',0,e-sl),sl,.42,fo=.1)
for i in range(4):add(f('tick.wav'),sl+i*(e-sl)/4,.24+.05*i)
add(f('woosh_air.wav'),a['s11'],.20);fall(a['s11']+.30);fall(a['sh70']-.05);add(f('marker.wav',0,.4),a['b126']-.05,.26,fo=.1);hit('impact_big.wav',a['b126']+.42,-16,1.3,1.0);add(f('stamp.wav'),a['b126']+.45,.48);film(RS,176,a['s11'],a['s12'],-33)
# the festival winner
add(f('woosh_tunnel.wav',0,1.3),a['s12']-.05,.24,fo=.5);film(MS,123.0,a['s12'],a['sh127'],-28)
for x in CTA.events(a['card0'],PLAT):add(f(x[0]+'.wav'),x[1],.55*(x[2] if len(x)>2 else .3))
add(f('marker.wav',0,.4),a['n100']-.3,.24,fo=.1);d=a['n127']+.55-a['sh127'];add(f('ticker_run.wav',0,d),a['sh127'],.13,fo=.1);film(MS,145.2,a['sh127'],a['s13']+.1,-21,.1,.4);cr(a['sh127'],a['s13']+.3,-30,-22,8,.3,.5);add(f('stamp.wav'),a['n127']+.55,.42);add(f('sub_knock.wav'),a['n127']+.55,.44)
# the surprise
hit('impact_trailer.wav',a['s13']+.10,-20,1.6,1.1);film(IR,145.5,a['s13'],a['sh110'],-27);add(f('pin_push.wav'),a['n15']-.05,.40);d=a['n110']+.55-a['sh110'];q=f('riser.wav');add(q[-int(min(d,len(q)/SR)*SR):],a['sh110']+d-min(d,len(q)/SR),.14,fi=.1,fo=.02);film(IR,153.0,a['sh110']-.05,a['s14'],-18,.15,.45);cr(a['sh110'],a['s14']+.35,-27,-15,2,.2,.7);hit('impact_big.wav',a['n110']+.5,-17,1.3,1.0)
for i in range(7):add(f('coin_prize.wav',0,.5) if i==6 else f('tick.wav'),a['x7']-.05+i*.085,.16 if i==6 else .34+.03*i,0,fo=.2)
add(f('firework_whistle_echo.wav',0,1.6),a['x7']+.55,.10,.2,fo=.9)
# four films, the friend, the loop
for i in range(4):add(f('paper_slide.wav',0,.3),a['s14']+.10+i*.13,.22,(-1)**i*.2,fo=.15);add(f('sub_knock.wav'),a['s14']+.12+i*.13,.16)
add(f('sub_knock.wav'),a['isit'],.40);add(f('ui_pop.wav'),a['post']-.35,.34);add(f('woosh_air.wav'),a['vid']-.06,.24);add(f('ui_pop.wav'),a['vid'],.30)
for q in('q1','q2'):add(f('phone_typing.wav',0,.35),a[q]-.36,.12,fo=.1);add(f('ui_pop.wav'),a[q],.40)
q=f('woosh_tunnel.wav',0,1.4);add(q,a['END']-1.0,.26,fo=.12)
# voice, music, balance
V=rd(f'film/voice3_{l}.wav',0,T1);N=min(len(V),n);env=np.convolve(np.abs(V[:N]).max(1),np.ones(4800)/4800,'same');q=np.ones(n);q[:N]=1-.42*np.clip(env/.05,0,1)
bed=rms(rd(R+'music/the_last_threshold.m4a',0,T1+2));g=np.zeros(n)
for x,y,v in((a['iv']-.2,a['small'],-33),(a['rng'],a['hit'],-33),(a['s11'],a['s13'],-34),(a['s13'],a['END']-.3,-32)):
    i,j=int(x*SR),int(y*SR);m=j-i;w=np.ones(m);p=int(.7*SR);w[:p]=np.linspace(0,1,p);w[-int(.25*SR):]=np.linspace(1,0,int(.25*SR));g[i:j]=np.maximum(g[i:j],w*db(v))
m=min(len(bed),n);mix[:m]+=bed[:m]*g[:m,None];mix*=q[:,None];v=V[:N].copy();w=mix[:N].copy();act=env>.05;print('voice over the rest (dB):',round(20*np.log10(np.sqrt((v[act]**2).mean())/np.sqrt((w[act]**2).mean())),1))
mix+=HOT;mix[:N]+=V[:N];tmp=f'/tmp/m3_{l}{PLAT}.wav';sf.write(tmp,mix,SR);import re                                                        # one steady gain and a soft ceiling, so the big hits stay big
lv=lambda fl:float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-i',fl,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1]);G=-14-lv(tmp)
for _ in range(3):subprocess.run(['ffmpeg','-v','error','-y','-i',tmp,'-af',f'volume={G}dB,alimiter=limit=0.77:attack=3:release=60:level=disabled','-ar','48000',OUT],check=True);G+=-14-lv(OUT)

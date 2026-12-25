import numpy as np,subprocess,json,sys,soundfile as sf
sys.argv=['x','no'];sys.path.insert(0,'/home/claude/leak')
from leak import S,E,END,CH,GAP,LG
R='/home/claude/why-channel-studio/';SR=48000;n=int(END*SR)
def ld(p,ch=2):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,ch).copy()
db=lambda x:10**(x/20);v=[ld(f'raw_{LG}.mp3',1)[:,0],ld(f'raw_{LG}2.mp3',1)[:,0]]
ref=[np.sqrt((x[np.abs(x)>.02]**2).mean()) for x in v];v[1]*=ref[0]/ref[1];vo=np.zeros(n+SR,np.float32)
for i,(k,a,b) in enumerate(CH):
    pv=CH[i-1] if i and CH[i-1][0]==k else None;nx=CH[i+1] if i+1<len(CH) and CH[i+1][0]==k else None;a0=max(0,a-.05,pv[2]+.02 if pv else 0);b0=min(b+.10,nx[1]-.03 if nx else b+.10)
    j0=j1=False
    if LG=='en':     # phrases said in one breath stay one breath
        j0=bool(pv) and i-1 not in GAP and a-pv[2]<.12;j1=bool(nx) and i not in GAP and nx[1]-b<.12
        if j0:a0=(pv[2]+a)/2
        if j1:b0=(b+nx[1])/2
    c=v[k][int(a0*SR):int(b0*SR)].copy();f=int(.008*SR)
    if not j0:c[:f]*=np.linspace(0,1,f)
    if not j1:c[-3*f:]*=np.linspace(1,0,3*f)
    p=int((S[i]-(a-a0))*SR);p0=max(0,p);c=c[p0-p:];vo[p0:p0+len(c)]+=c
sf.write('j.wav',vo[:n],SR);subprocess.run("ffmpeg -v error -y -i j.wav -af highpass=f=70,deesser=i=0.3,equalizer=f=250:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=2.3:attack=8:release=120:makeup=2,loudnorm=I=-15.5:TP=-2:LRA=9 -ar 48000 -ac 1 voice_LG.wav".replace('voice_LG','voice_'+LG).split(),check=True)
V=ld(f'voice_{LG}.wav',1)[:n,0];V=np.pad(V,(0,n-len(V)));cat=json.load(open(R+'sfx/catalog.json'));fx=np.zeros((n+10*SR,2),np.float32)
def hit(name,t,g,ln=None,at=None):
    x=ld(R+'sfx/'+cat[name]['file']);m=np.abs(x).max(1);k=int(np.argmax(np.convolve(m,np.ones(240)/240,'same')));th=m[max(0,k-5760):k+1];w=np.where(th>.35*m[k])[0];k=max(0,k-5760)+(w[0] if len(w) else 0)
    if at is not None:k=int(at*SR)
    pre=min(k,int(.03*SR)) if at is None else k;x=x[k-pre:]
    if ln:x=x[:int(ln*SR)];f=min(len(x)//2,int(.25*ln*SR));x[-f:]*=np.linspace(1,0,f)[:,None]**1.5
    x*=db(g)/(np.abs(x).max()+1e-9);p=int(t*SR)-pre
    if p<0:x=x[-p:];p=0
    fx[p:p+len(x)]+=x[:len(fx)-p]
def bed(name,a,b,g,f=.4,ss=0):
    x=ld(R+'sfx/'+cat[name]['file'])[int(ss*SR):];m=int((b-a)*SR);x=np.tile(x,(m//len(x)+1,1))[:m];q=int(f*SR);x[:q]*=np.linspace(0,1,q)[:,None];x[-q:]*=np.linspace(1,0,q)[:,None];x*=db(g)/np.sqrt((x**2).mean());p=int(max(0,a)*SR);fx[p:p+len(x)]+=x
B=lambda i:S[i]-.06
bed('amb_court',0,B(3),-46);bed('amb_crowd',B(3),B(7),-30,.08);hit('camera_shutter',S[3]+1.55,-14)
bed('amb_court',B(7),B(10),-46);hit('ui_pop',S[7],-18)
hit('swoosh_slow',S[11],-22,2.2);hit('stamp',S[12]+1.35,-13)
hit('swoosh_slow',B(13)+.2,-22,1.6);D13=B(14)-.05-B(13);hit('metal_transform',B(13)+D13*.60,-18,.8);hit('vault_open',B(13)+D13*.77,-9,1.0);hit('sub_knock',B(13)+D13*.77,-10)
hit('mouse_click',B(14),-16);bed('machine_hum',B(14),B(15),-38,.1)
hit('coin_flutter',B(17)+(B(19)-B(17))*.28,-20,.8);hit('vault_open',B(17)+(B(19)-B(17))*.46,-11,1.2);hit('sparkle_soft',B(17)+(B(19)-B(17))*.54,-28,1.6)
for q in(0,.18,.36,.54):hit('key_press',B(19)+.62+q*.8,-13)
hit('ticker_run',B(20)+.05,-15);hit('sub_knock',S[21]+.1,-9)
hit('mouse_click',B(22)+.1,-14);hit('woosh_deep',B(22)+.1,-24,1.6);bed('amb_court',B(22),B(28),-42)
hit('sub_knock',S[26],-9);hit('camera_shutter',S[27]+.55,-13);hit('stamp',S[29]+.72,-8);hit('scribble',S[32]+.1,-15,.8)
for k in range(5):hit('tick',S[35]+.40+k*.62,-20)
hit('sparkle_soft',S[36]+.1,-27,1.6);hit('riser',E[39]+1.0,-19,at=2.53);hit('woosh_air',E[39]+.95,-15);hit('sub_knock',E[39]+1.7,-7)
hit('camera_shutter',B(40),-16);hit('paper_slide',B(42),-20)
bits=S[47]+1.0
for i in range(12):hit('tick',bits+i*.06,-20)
hit('sub_knock',S[48]+.5,-9);hit('ui_pop',E[49]-.3,-24);bed('amb_oldcity_traffic',B(50),B(53),-38,.15)
hit('woosh_air',S[53]+1.0,-18);hit('sub_knock',S[53]+1.7,-9)
for i in range(6):hit('paper_slide',S[58]+.45+i*.14,-24,.25)
for i in range(3):hit('paper_drop',B(59)+.1+i*.1,-20)
for q in(.35,1.25,2.15):hit('heartbeat',E[59]+q,-11)
hit('marker',S[61]+.05,-14,.6);hit('marker',S[64]+.05,-14,.6);hit('impact_big',S[66]+.02,-7,1.8,);hit('ui_click',S[66],-14,.3)
hit('ticker_run',B(69),-13);hit('ticker_run',B(69)+.6,-13);hit('boom_distant',S[69]+1.0,-13,2.0)
for i,q in enumerate((.10,.42,.74)):hit('stamp',S[71]+q*(E[72]-S[71]),-15)
bed('amb_court',B(73),B(79),-42);hit('woosh_deep',B(73)+.2,-22,2)
hit('sub_knock',S[81]+.25,-6);hit('boom_distant',S[81]+.25,-12,1.6);hit('ui_pop',S[84],-20);bed('amb_court',B(82),END,-46)
# the sound with the real mark in it: nothing else may play over it
d=ld('marks/demo.wav',1)[:,0];p=int((E[46]+.12)*SR);DM=np.zeros(n+4*SR);DM[p:p+len(d)]+=d*db(-9)/np.abs(d).max()
mu=ld(R+'music/before_the_world_wakes.mp3');mu=np.tile(mu,(3,1))[int(6*SR):int(6*SR)+n];mu*=db(-32)/np.sqrt((mu**2).mean());T=np.arange(n)/SR;g=np.ones(n)
for a,b,l in((S[14]-.1,S[15],.4),(B(26),B(28),.0),(E[39]-.1,E[39]+1.6,.2),(B(44),S[50],.0),(E[59],S[60],.1),(B(68),B(69)+.2,.0),(E[80],S[82],.0),(E[90]-.3,END,.3)):
    k=np.clip(np.minimum((T-a)/.15+1,(b-T)/.5+1),0,1);g*=1-(1-l)*k
rms=np.sqrt(np.convolve(V**2,np.ones(4800)/4800,'same'));mu*=(g*(1-.45*np.clip(rms/.05,0,1)))[:,None]
X=V[:,None]*np.ones((1,2))+fx[:n]+mu+DM[:n,None];sf.write('mix.wav',X/2,SR,subtype='FLOAT')
j=subprocess.run('ffmpeg -hide_banner -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null -'.split(),capture_output=True,text=True).stderr;q=json.loads(j[j.rindex('{'):])
subprocess.run(['ffmpeg','-v','error','-y','-i','mix.wav','-af',f"volume={-14-float(q['input_i'])}dB,alimiter=limit=0.80:level=false:attack=3:release=60",'-ar','48000',f'mix_{LG}.wav'],check=True)
o=subprocess.run('ffmpeg -hide_banner -i mix_LG.wav -af ebur128=peak=true -f null -'.replace('mix_LG','mix_'+LG).split(),capture_output=True,text=True).stderr;print([l.strip() for l in o.splitlines()[-12:] if 'I:' in l or 'Peak:' in l],'raise',q['input_i'])
# can the number still be read out of the finished mix, after the export codec?
import marks_sound as ms
for lab,cmd in(('mix',f'mix_{LG}.wav'),('aac','chk.m4a')):
    if lab=='aac':subprocess.run('ffmpeg -v error -y -i mix_LG.wav -c:a aac -b:a 256k chk.m4a'.replace('mix_LG','mix_'+LG).split(),check=True)
    y=ld(cmd,1)[:,0][p-200:p+len(d)+400];r=ms.read(y);print(lab,'reads',r[0],'weakest',round(float(np.abs(r[1]).min()),1))

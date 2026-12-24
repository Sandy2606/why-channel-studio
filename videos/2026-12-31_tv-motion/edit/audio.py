import numpy as np,subprocess,sys
sys.argv=['x','no']
from film import S,E,END,CH,R
SR=48000;n=int(END*SR)
def ld(p,ch=2):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,ch).copy()
db=lambda x:10**(x/20)
v0=ld('voice/raw_te.mp3',1)[:,0];vo=np.zeros(n+SR,np.float32)
for i,(a,b) in enumerate(CH):
    a0=max(0,a-.05,(CH[i-1][1]+.02) if i else 0);b0=min(b+.10,(CH[i+1][0]-.03) if i+1<len(CH) else b+.1);c=v0[int(a0*SR):int(b0*SR)].copy();f=int(.008*SR);c[:f]*=np.linspace(0,1,f);c[-3*f:]*=np.linspace(1,0,3*f);p=int((S[i]-(a-a0))*SR);p0=max(0,p);c=c[p0-p:];vo[p0:p0+len(c)]+=c
import soundfile as sf
sf.write('voice/j.wav',vo[:n],SR);subprocess.run("ffmpeg -v error -y -i voice/j.wav -af highpass=f=70,deesser=i=0.3,equalizer=f=250:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=2.3:attack=8:release=120:makeup=2,loudnorm=I=-15.5:TP=-2:LRA=9 -ar 48000 -ac 1 voice/voice_te.wav".split(),check=True)
V=ld('voice/voice_te.wav',1)[:n,0];V=np.pad(V,(0,n-len(V)))
import json
cat=json.load(open(R+'sfx/catalog.json'));fx=np.zeros((n+10*SR,2),np.float32);LOG=[]
def hit(name,t,g,ln=None,at=None,pk=True,lp=None):     # loudest point (or its true start) lands on t; g = peak dBFS
    x=ld(R+'sfx/'+cat[name]['file']);m=np.abs(x).max(1);k=int(np.argmax(np.convolve(m,np.ones(240)/240,'same')))if pk else 0
    if pk:
        th=m[max(0,k-int(.12*SR)):k+1];w=np.where(th>.35*m[k])[0];k=max(0,k-int(.12*SR))+(w[0] if len(w) else 0)
    if at is not None:k=int(at*SR)
    pre=min(k,int(.03*SR)) if at is None else k;x=x[k-pre:];
    if ln:x=x[:int(ln*SR)];f=min(len(x)//2,int(.25*ln*SR));x[-f:]*=np.linspace(1,0,f)[:,None]**1.5
    x*=db(g)/(np.abs(x).max()+1e-9);p=int(t*SR)-pre
    if p<0:x=x[-p:];p=0
    fx[p:p+len(x)]+=x[:len(fx)-p];LOG.append((round(t,2),name))
def dhan(t,T,g):
    for i,q in enumerate(T):hit('boom_impact',t+q,g+i*1.2,1.0 if i<2 else 1.9);hit('sub_knock',t+q,g-5);hit('woosh_air',t+q-.04,g-14,.4)
dhan(S[1]-.06,(0,.42,.84),-9)
hit('woosh_tunnel',S[3]+.6,-19,3);hit('ui_click',S[6]+.40,-10,.4)
hit('swoosh_slow',S[7]+.8,-19,2.6)
for i in range(24):hit('tick',S[8]-.1+.8*(1-(1-i/24)**(1/3)),-20)
hit('shutter',S[9]+.05,-15);hit('shutter',S[10]+.02,-15)
hit('ticker_run',S[13]+.25,-21);hit('ticker_run',S[13]+1.1,-21);hit('key_press',S[14]+.45,-15);hit('key_press',S[14]+1.05,-15)
for i in range(14):hit('paper_slide',S[15]+.35+i*.06,-30,.2)
hit('sub_knock',S[15]+1.36,-10);hit('sparkle_soft',S[15]+1.36,-27,1.6);hit('ticker_run',S[17]+.95,-16)
for q in(.25,1.05,1.85):hit('heartbeat',E[21]+q,-11)
hit('sub_knock',S[22],-7);hit('ui_pop',S[24]+.15,-22)
hit('mouse_click',S[25],-14);hit('woosh_deep',S[29]-.1,-22,1.8)
hit('key_press',S[33]-.08,-11);dhan(S[34]+1.35,(0,.42,.84),-14)
dhan(S[38]+.42,(0,.36,.72),-10);hit('ui_pop',E[38]+.75,-24)
hit('riser',S[42]-.08,-13,at=2.53);hit('impact_trailer',S[42]-.06,-5,2.0)
hit('shutter',S[43]-.08,-13);hit('shutter',S[44]-.05,-13);hit('boom_distant',S[44]+1.35,-10,2.2);hit('paper_slide',S[44]+1.4,-22)
hit('ui_click',S[45]+.18,-13,.4);hit('ui_click',S[47]+.7,-9,.4)
for q in(S[49],S[50],S[51],S[51]+.75):hit('key_press',q,-19)
hit('ui_pop',S[51]+1.0,-22);hit('ui_click',S[52]+.05,-15,.4);hit('ui_click',S[52]+1.3,-15,.4)
# music: low bed, out for every silence that matters
mu=ld(R+'music/the_quiet_meridian.mp3');r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);st=int(8*SR);mu=np.tile(mu,(3,1))[st:st+n];mu*=db(-33-r(mu))
T=np.arange(n)/SR;g=np.ones(n)
for a,b,l in((0,S[2],.0),(S[6]+.38,S[8],.0),(S[11],S[13],.35),(E[20],S[23],.12),(S[33]-.1,S[36],.0),(S[38]+.3,S[39]+.2,.2),(S[40],S[45],.0),(S[53]+.8,END,.35)):
    k=np.clip(np.minimum((T-a)/.12+1,(b-T)/.5+1),0,1);g*=1-(1-l)*k
rms=np.sqrt(np.convolve(V**2,np.ones(4800)/4800,'same'));dk=1-.45*np.clip(rms/.05,0,1);mu*=(g*dk)[:,None]
X=V[:,None]*np.ones((1,2))+fx[:n]+mu;sf.write('mix.wav',np.clip(X/1.6,-1,1),SR,subtype='FLOAT')
j=subprocess.run('ffmpeg -hide_banner -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null -'.split(),capture_output=True,text=True).stderr;d=json.loads(j[j.rindex('{'):])
subprocess.run(['ffmpeg','-v','error','-y','-i','mix.wav','-af',f"volume={-14-float(d['input_i'])}dB,alimiter=limit=0.80:level=false:attack=3:release=60",'-ar','48000','mix_te.wav'],check=True)
print(subprocess.run('ffmpeg -hide_banner -i mix_te.wav -af ebur128=peak=true -f null -'.split(),capture_output=True,text=True).stderr[-420:]);print(d['input_i'],round(20*np.log10(np.sqrt((V[V!=0]**2).mean())),1))

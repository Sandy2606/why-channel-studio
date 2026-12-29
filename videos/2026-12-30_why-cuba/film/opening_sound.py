# python3 film/opening_sound.py te|en -> /tmp/op_<l>.wav   Narration, the podium microphone, sea air, one low note. No war music.
import sys,json,re,base64,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfiltfilt
l=sys.argv[1];SR=44100;X='../../sfx/';J=json.load(open(f'film/time_{l}.json'));S=lambda k:J['p'][k][1];E=lambda k:J['p'][k][2];END=S(7)-.12;N=int(END*SR);o=np.zeros(N);b=np.zeros(N)
def load(p,af=None,ss=0,d=None):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',p]+(['-t',str(d)] if d else [])+(['-af',af] if af else [])+['-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
def fade(x,a,z):x=x.copy();n=max(1,int(a*SR));m=max(1,int(z*SR));x[:n]*=np.linspace(0,1,n);x[-m:]*=np.linspace(1,0,m);return x
def put(B,x,t,g):i=int(t*SR);n=min(len(x),N-i);B[i:i+n]+=x[:n]*g
act=lambda x:np.sqrt((x[abs(x)>.01]**2).mean())
v,_=sf.read(f'film/voice_{l}.wav');n=min(N,len(v));o[:n]+=v[:n];rv=act(v)
A0,A1=16.45,20.99;C='/home/claude/in_clips/00-source-section-56-20-to-57-40-1080p-original-stream.mp4';cs=E(2)+.33;lead=cs-(S(2)-.10)
c=load(C,'highpass=f=85',A0-lead,A1-A0+lead);q=c[int(lead*SR):];g=rv*1.0/act(q);env=np.ones(len(c));k=int((lead-.12)*SR);env[:k]=.10;env[k:int(lead*SR)]=np.linspace(.10,1,int(lead*SR)-k);put(o,fade(c*env,.05,.03),cs-lead,g)
q0=S(3)-.12;d=S(4)-.1-q0;put(b,fade(load(C,'highpass=f=85',42.95,d),.12,.25),q0,g*.085)      # his own voice, far under the narration
rt=load(X+'amb/lab_room_tone.mp3',None,1,6);put(b,fade(np.tile(rt,2)[:int(.6*SR)],.05,.2),cs+A1-A0-.1,.5)
sea=load(X+'harbour_waves.wav','highpass=f=70');sea=np.tile(sea,1+int(8*SR/len(sea)));sea*=.02/np.sqrt((sea**2).mean())
put(b,fade(sea[:int((S(2)-.05)*SR)],.05,.3),0,1.);put(b,fade(sea[:int((END-S(4)+.1)*SR)],.3,.4),S(4)-.1,.7)
w=load(X+'wind_ambience.wav','highpass=f=120,lowpass=f=3500');w=np.tile(w,1+int(6*SR/len(w)));w*=.03/np.sqrt((w[:5*SR]**2).mean());t=np.arange(int(2.1*SR))/SR;put(b,w[:len(t)]*np.sin(np.pi*np.clip(t/2.1,0,1))**2,0,.75);t=np.arange(int(1.1*SR))/SR;put(b,w[:len(t)]*np.sin(np.pi*t/1.1)**2,S(1)-.15,.6)
def hit(f,t,g):
    x=load(X+f);x=x/abs(x).max();i=np.where(abs(x)>.25)[0][0];put(b,fade(x[max(0,i-900):][:int(1.6*SR)],.003,.4),t-900/SR,g)
hit('sub_knock.wav',1.85,.24);hit('camera_shutter.wav',S(5)-.02,.13);hit('camera_shutter.wav',S(5)+.42,.13)
def bank(i):return dict(re.findall(r'"([A-G]b?\d)": "data:audio/mp3;base64,([^"]+)"',open(f'/home/claude/geo/sf/{i}.js').read()))
B={i:bank(i) for i in('cello','contrabass','string_ensemble_1')}
def note(i,n,t,g,d):
    r=subprocess.run(['ffmpeg','-v','error','-i','-','-ac','1','-ar',str(SR),'-f','f32le','-'],input=base64.b64decode(B[i][n]),capture_output=True).stdout;x=np.frombuffer(r,np.float32).astype(float);x=x/abs(x).max();d=min(d,len(x)/SR);put(b,fade(x[:int(d*SR)],.25,min(1.,d*.5)),t,g)
T=S(4)-.12
note('contrabass','D2',T,.045,3.2);note('cello','D3',T+.02,.032,3.2);note('string_ensemble_1','A3',T+.5,.02,3.);note('contrabass','D2',S(5)+.35,.036,2.4);note('cello','F3',S(5)+.4,.03,2.4)
m=o+b;m[-int(.12*SR):]*=np.linspace(1,0,int(.12*SR));sf.write(f'/tmp/op_{l}.wav',m/max(1,abs(m).max()/.98),SR)
r=lambda x,a,z:20*np.log10(np.sqrt((x[int(a*SR):int(z*SR)]**2).mean())+1e-9)
print(l,'voice/bed dB: map',round(r(o,.3,2.2)-r(b,.3,2.2),1),'podium',round(r(o,S(3),E(3))-r(b,S(3),E(3)),1),'title',round(r(o,S(4),E(4))-r(b,S(4),E(4)),1),'clip vs voice',round(r(o,cs+.1,cs+4.3)-r(o,S(3),E(3)),1))

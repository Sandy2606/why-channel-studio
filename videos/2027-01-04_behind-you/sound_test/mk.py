import sys,types,subprocess,numpy as np
sys.modules['sounddevice']=types.ModuleType('sounddevice')
import slab
from scipy.signal import fftconvolve,butter,sosfilt
import soundfile as sf
from PIL import Image,ImageDraw,ImageFont
SR=44100; R='/home/claude/why-channel-studio/'
def load(p):
    b=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(b,np.float32).astype(float)
h=slab.HRTF.kemar(); v=np.array(h.sources.vertical_polar,float)
D={int(round(v[i][0]))%360:h.data[i].data for i in range(len(v)) if abs(v[i][1])<.1}
def put(out,x,t,az,g=1.):
    i=int(t*SR)
    def add(sig,a,dl,gg):
        f=D[int(round(a/5)*5)%360]
        for c in (0,1):
            y=fftconvolve(sig,f[:,c])*gg; s=i+int(dl*SR); out[s:s+len(y),c]+=y
    add(x,az,0,g)
    lp=sosfilt(butter(2,4500,'low',fs=SR,output='sos'),x)      # light room
    for k,(da,dl,gg) in enumerate([(70,.013,.22),(-95,.019,.18),(160,.027,.14),(30,.041,.10),(-40,.057,.07),(120,.08,.05)]): add(lp,az+da,dl,g*gg)
fs=load(R+'sfx/amb/footsteps_stone.mp3')
st=[.50,1.63,2.82,3.98,5.19,6.41,7.60,8.77,9.94,11.07]
steps=[fs[int((a-.02)*SR):int((a+.28)*SR)].copy() for a in st]
for s in steps: s*=np.hanning(2*len(s))[len(s):]**.5; s/=abs(s).max()
T=39; out=np.zeros((T*SR+SR,2))
# A: walk from the left, round the back, to the right, then stops close behind the right shoulder
az=np.linspace(75,255,12)
for k,a in enumerate(az): put(out,steps[k%10],3+k*.62,a,.32+.028*k)
put(out,steps[3],11.3,215,.95)
# B: one click; only the arrival time changes
ck=load(R+'sfx/mouse_click.wav')[:int(.12*SR)]; ck/=abs(ck).max()
d=int(.00065*SR+.5)
for j,(l,r) in enumerate([(0,0),(0,d),(d,0)]):
    for k in range(3):
        i=int((15+j*3.4+k*.75)*SR)
        out[i+l:i+l+len(ck),0]+=ck*.9; out[i+r:i+r+len(ck),1]+=ck*.9
# C: where are they?
for t,a in((28.0,75),(29.6,290),(31.2,180)):
    put(out,steps[1],t,a,.8); put(out,steps[5],t+.28,a,.8)
out=out[:T*SR]; out*=.8/abs(out).max(); sf.write('t.wav',out,SR)
seg=lambda a,b:np.sqrt((out[int(a*SR):int(b*SR)]**2).mean(0))
print('B rms centre/left/right',seg(15,17.3),seg(18.4,20.7),seg(21.8,24.1)); print('delay ms',d/SR*1000)
print('A first/last',seg(3,4),seg(9,10)); print('C',seg(28,29),seg(29.6,30.6),seg(31.2,32.2))
F=lambda s,b='ArchivoBlack-Regular.ttf':ImageFont.truetype(R+'brand/fonts/'+b,s)
cards=[(0,2.7,'EARPHONES ON','both ears, left and right the correct way'),(2.7,12.6,'CLOSE YOUR EYES','just listen'),
(12.6,14.8,'TEST 2','one click, same loudness, every time'),(14.8,18.2,'BOTH EARS','at the same moment'),
(18.2,21.6,'RIGHT EAR LATER','by 0.00065 of a second. Nothing else changed'),(21.6,25,'LEFT EAR LATER','by the same amount'),
(25,27.8,'TEST 3','two steps, three places. Point to each one'),(27.8,33,'WHERE?','1 ... 2 ... 3'),(33,39,'LEFT, RIGHT, BEHIND','Did the third one sound behind you? Tell me honestly.')]
L=[]
for n,(a,b,t,s) in enumerate(cards):
    im=Image.new('RGB',(1080,1920),(10,10,10)); q=ImageDraw.Draw(im)
    q.text((540,170),'SOUND TEST ONLY · NOT THE VIDEO LOOK',font=F(30),fill=(150,146,138),anchor='mm')
    q.text((540,880),t,font=F(84),fill=(244,241,234),anchor='mm')
    q.text((540,1000),s,font=F(33),fill=(255,178,36),anchor='mm')
    assert q.textlength(t,font=F(84))<1040 and q.textlength(s,font=F(33))<1040,t
    im.save(f'c{n}.png'); L+=[f"file 'c{n}.png'",f'duration {b-a}']
L.append(L[-2]); open('l.txt','w').write('\n'.join(L))

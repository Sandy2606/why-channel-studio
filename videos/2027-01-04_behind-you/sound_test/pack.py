import numpy as np,soundfile as sf
from PIL import Image,ImageDraw,ImageFont
SR=44100;R='/home/claude/why-channel-studio/brand/fonts/ArchivoBlack-Regular.ttf'
o,_=sf.read('/tmp/s/t.wav');n,_=sf.read('v2.wav')
o=o[int(2.7*SR):int(12.6*SR)].copy();n=n[int(2.2*SR):int(13.2*SR)].copy()
r=lambda x:np.sqrt((x**2).mean());g=r(n)/r(o)
print('match gain',g); o*=g
z=lambda s:np.zeros((int(s*SR),2));x=np.vstack([z(3),o,z(3),n,z(1.5)]);x*=.8/abs(x).max();sf.write('p.wav',x,SR)
a=3+len(o)/SR;T=len(x)/SR
F=lambda s:ImageFont.truetype(R,s);L=[]
for i,(t0,t1,t,s) in enumerate([(0,3,'EARPHONES ON','both ears, then close your eyes'),(3,a,'1. OLD STEPS','the first test'),(a,a+3,'NOW THE NEW ONES','keep your eyes closed'),(a+3,T,'2. NEW STEPS','does he pass behind you?')]):
    im=Image.new('RGB',(1080,1920),(10,10,10));q=ImageDraw.Draw(im)
    for y,tx,f,c in((170,'SOUND TEST ONLY · NOT THE VIDEO LOOK',30,(150,146,138)),(880,t,80,(244,241,234)),(1000,s,36,(255,178,36))):
        assert q.textlength(tx,font=F(f))<1040;q.text((540,y),tx,font=F(f),fill=c,anchor='mm')
    im.save(f'c{i}.png');L+=[f"file 'c{i}.png'",f'duration {t1-t0}']
open('l.txt','w').write('\n'.join(L+[L[-2]]));open('T','w').write(str(T));print(T)

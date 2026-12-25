import cv2,numpy as np,subprocess
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920
s=cv2.imread('/home/claude/tv/fr/walk_4k/0060.jpg');g=cv2.resize(s[:,1100:1100+964],(W,H),interpolation=cv2.INTER_AREA)
m=Image.new('L',(W,H),0);d=ImageDraw.Draw(m)
for t,y,p in(('M472',640,330),('09:45',1010,300)):
    f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf',p);d.text(((W-f.getlength(t))/2,y),t,font=f,fill=255)
B=12;r=np.random.default_rng(1);pn=np.kron(r.integers(0,2,(H//B,W//B))*2-1,np.ones((B,B),int));M=np.array(m)>128
mk=np.clip(g.astype(int)+(pn*np.where(M,2,0))[...,None],0,255).astype(np.uint8);cv2.imwrite('m.png',mk)
subprocess.run('ffmpeg -v error -y -loop 1 -i m.png -t 2 -r 30 -c:v libx264 -crf 16 -preset fast -pix_fmt yuv420p e1.mp4'.split());subprocess.run('ffmpeg -v error -y -i e1.mp4 -c:v libx264 -crf 27 -preset fast -pix_fmt yuv420p e2.mp4'.split())
o=[]
for n in('e1','e2'):
    c=cv2.VideoCapture(n+'.mp4');A=[]
    while 1:
        k,f=c.read()
        if not k:break
        A.append(f.astype(np.float32))
    e=(np.mean(A,0)-g).mean(2);q=(e*pn).reshape(H//B,B,W//B,B).mean((1,3));sm=cv2.GaussianBlur(q.astype(np.float32),(0,0),1.1);on=cv2.resize(M.astype(np.uint8),(W//B,H//B),interpolation=cv2.INTER_AREA)>0
    print(n,'inside mark',q[on].mean().round(2),'outside',q[~on].mean().round(2),'blocks read right',((sm>.6)==on).mean().round(3))
    v=np.clip(sm/1.6*255,0,255).astype(np.uint8);o.append(cv2.resize(v,(405,720),interpolation=cv2.INTER_CUBIC))
cv2.imwrite('p.jpg',np.hstack([cv2.cvtColor(cv2.resize(mk,(405,720)),6)]+o))

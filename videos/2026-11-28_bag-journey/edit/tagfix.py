"""Replace the AI-generated bag tag with a code-rendered tag carrying the locked number (DIR-13 v2).
usage: tagfix.py src out t0 t1 xmin xmax [min_area]"""
import cv2, numpy as np, sys, subprocess, random
from PIL import Image, ImageDraw, ImageFont
NUM='0345812976'; ROUTE='DEL → DXB'
src,out,t0,t1,xmin,xmax=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6])
amin=int(sys.argv[7]) if len(sys.argv)>7 else 250
F='/home/claude/why-channel-studio/brand/fonts/'
random.seed(7); BARS=[random.choice([1,1,1,2,2,3]) for _ in range(46)]
def render_tag(w,h,paper):
    S=4; W,H=w*S,h*S
    im=Image.new('RGB',(W,H),tuple(int(c) for c in paper)); d=ImageDraw.Draw(im)
    # barcode
    bx0,bx1=int(W*0.12),int(W*0.88); by0,by1=int(H*0.08),int(H*0.52)
    tot=sum(BARS)+len(BARS); u=(bx1-bx0)/tot; x=bx0
    for i,b in enumerate(BARS):
        if i%2==0: d.rectangle([x,by0,x+b*u,by1],fill=(18,18,18))
        x+=(b+1)*u
    sz=max(8,int(H*0.075))
    while True:
        f1=ImageFont.truetype(F+'SpaceMono-Bold.ttf',sz); tw=d.textlength(NUM,font=f1)
        if tw<=W*0.84 or sz<=8: break
        sz-=2
    d.text(((W-tw)/2,H*0.545),NUM,font=f1,fill=(25,25,25))
    sz=max(8,int(H*0.11))
    while True:
        f2=ImageFont.truetype(F+'ArchivoBlack-Regular.ttf',sz); tw=d.textlength(ROUTE,font=f2)
        if tw<=W*0.78 or sz<=8: break
        sz-=2
    d.text(((W-tw)/2,H*0.68),ROUTE,font=f2,fill=(25,25,25))
    return np.array(im.resize((w,h),Image.LANCZOS))[:,:,::-1]
cap=cv2.VideoCapture(src); fps=cap.get(5); Wd=int(cap.get(3)); Hd=int(cap.get(4))
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{Wd}x{Hd}','-r',str(fps),'-i','-','-i',src,'-map','0:v','-map','1:a?','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p','-c:a','copy',out],stdin=subprocess.PIPE)
prev=None; n=0; hit=0
while True:
    ok,f=cap.read()
    if not ok: break
    t=n/fps; n+=1
    if t0<=t<=t1:
        hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV)
        m=((hsv[...,2]>150)&(hsv[...,1]<50)).astype(np.uint8)*255
        m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
        cnts,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE); best=None
        for c in cnts:
            x,y,w,h=cv2.boundingRect(c); a=cv2.contourArea(c); cx=x+w/2
            if a<amin or not(xmin<cx<xmax) or not(1.0<h/max(w,1)<3.2) or a<0.6*w*h: continue
            sc=a-(0 if prev is None else (abs(cx-prev[0])+abs(y+h/2-prev[1]))*40)
            if best is None or sc>best[0]: best=(sc,(x,y,w,h))
        if best:
            x,y,w,h=best[1]; prev=(x+w/2,y+h/2)
            pad=max(1,int(w*0.03)); x0,y0=max(0,x-pad),max(0,y-pad); x1,y1=min(Wd,x+w+pad),min(Hd,y+h+pad+int(h*0.10))
            reg=f[y0:y1,x0:x1]; paper=np.median(reg[reg.mean(2)>reg.mean()].reshape(-1,3),0) if reg.size else (230,230,230)
            tag=render_tag(x1-x0,y1-y0,paper)
            blur=max(1,int(w/120))*2+1; tag=cv2.GaussianBlur(tag,(blur,blur),0)
            noise=np.random.normal(0,2.2,tag.shape); tag=np.clip(tag+noise,0,255).astype(np.uint8)
            mask=np.ones(tag.shape[:2],np.float32); fe=max(1,pad)
            mask=cv2.GaussianBlur(np.pad(mask[fe:-fe,fe:-fe],fe),(2*fe+1,2*fe+1),0)[...,None] if tag.shape[0]>2*fe+2 and tag.shape[1]>2*fe+2 else mask[...,None]
            f[y0:y1,x0:x1]=(tag*mask+reg*(1-mask)).astype(np.uint8); hit+=1
    p.stdin.write(f.tobytes())
p.stdin.close(); p.wait(); print(out,'frames fixed',hit)

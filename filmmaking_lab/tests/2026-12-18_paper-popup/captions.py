"""Paper-strip captions over the clean render. Edit captions.json (a * marks an amber strip) and re-run; the 3D scene is never re-rendered.
usage: captions.py clean.mp4 out.mp4 en|te"""
import sys,json,math,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
src,out,lang=sys.argv[1:4];HERE=__file__.rsplit('/',1)[0] if '/' in __file__ else '.'
F=HERE+'/../../../';font={'en':F+'brand/fonts/ArchivoBlack-Regular.ttf','te':F+'pipeline/why_engine/engine/fonts/WhyTeluguBlack.ttf'}
SIZE=78;PAD=24;GAP=14;Y0=268;LH=136;rng=np.random.default_rng(7)
def strip(w):
    amber=w.endswith('*');w=w.rstrip('*');lat=lang=='en' or all(ord(c)<128 for c in w)
    f=ImageFont.truetype(font['en' if lat else 'te'],SIZE if lat else SIZE+4,layout_engine=ImageFont.Layout.RAQM)
    b=f.getbbox(w);W=int(b[2]-b[0]+2*PAD);H=116
    S=3;m=Image.new('L',(W*S+60,H*S+60));d=ImageDraw.Draw(m);n=max(5,W//26)
    top=[(30+W*S*i/n,30+rng.uniform(-2.2,2.2)*S) for i in range(n+1)];bot=[(30+W*S*i/n,30+H*S+rng.uniform(-2.2,2.2)*S) for i in range(n,-1,-1)]
    d.polygon(top+bot,fill=255);m=m.resize((W+20,H+20),Image.LANCZOS)
    base=np.array([255,178,36] if amber else [246,241,231],np.float32);h,wd=H+20,W+20
    g=rng.normal(0,1,(h,wd)).astype(np.float32);g=cv2.GaussianBlur(g,(0,0),1.1,sigmaY=.6)*7+cv2.GaussianBlur(g,(0,0),9)*60
    img=np.clip(base+g[...,None]*.55,0,255)
    img*=(1.02-.06*np.linspace(0,1,h))[:,None,None];a=np.array(m,np.float32)/255
    im=Image.fromarray(np.clip(img,0,255).astype(np.uint8));ImageDraw.Draw(im).text((10+PAD-b[0],10+H/2+(27 if lat else 24)),w,font=f,fill=(22,20,18),anchor='ls')
    edge=np.clip(a-np.roll(a,1,0),0,1)[...,None];arr=np.array(im,np.float32)+edge*18
    return np.dstack([arr,a*255]).astype(np.float32),W
blocks=[]
for c in json.load(open(HERE+'/captions.json'))[lang]:
    items=[];k=0
    for li,line in enumerate(c['lines']):
        st=[strip(w) for w in line];tw=sum(s[1] for s in st)+GAP*(len(st)-1);assert tw<960,(line,tw);x=540-tw/2
        for s,W in st:items.append((s,x+W/2,Y0+li*LH+58,rng.uniform(-1.6,1.6),c['in']+k*.11));x+=W+GAP;k+=1
    blocks.append((c['in'],c['out'],items))
def paste(fr,s,cx,cy,ang,flip,alpha):
    h,w=s.shape[:2];cs,sn=math.cos(math.radians(ang)),math.sin(math.radians(ang))
    # the strip turns about its top edge, like a glued tab being pressed down
    M=np.float32([[cs,-sn*flip,cx-cs*w/2+sn*flip*0],[sn,cs*flip,cy-h/2-sn*w/2]]);x0,y0=int(cx-w/2-40),int(cy-h/2-40);ww,hh=w+90,h+110
    x0=max(0,x0);ww=min(ww,1080-x0);M[0,2]-=x0;M[1,2]-=y0
    L=cv2.warpAffine(s,M,(ww,hh),flags=cv2.INTER_AREA if flip<.99 else cv2.INTER_LINEAR);a=L[...,3]/255*alpha
    sh=cv2.GaussianBlur(np.roll(np.roll(a,int(8+16*(1-flip)),0),7,1),(0,0),5+9*(1-flip))*.45
    r=fr[y0:y0+hh,x0:x0+ww].astype(np.float32);r*=(1-sh)[...,None];shade=.72+.28*flip;r=r*(1-a[...,None])+L[...,:3][...,::-1]*shade*a[...,None];fr[y0:y0+hh,x0:x0+ww]=np.clip(r,0,255)
def eb(u):u=min(1,max(0,u));return 1+2.2*(u-1)**3+1.2*(u-1)**2
cap=cv2.VideoCapture(src);p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf','15','-preset','medium','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-movflags','+faststart',out],stdin=subprocess.PIPE)
i=0
while 1:
    ok,f=cap.read()
    if not ok:break
    t=i/30
    for a,b,it in blocks:
        if a<=t<b:
            for s,x,y,ang,t0 in it:
                u=(t-t0)/.28
                if u<=0:continue
                fl=max(.06,min(1.06,eb(u)));q=(t-(b-.16))/.16
                if b<9.9 and q>0:fl*=max(.05,1-q*q)
                paste(f,s,x,y+3*math.sin(t*1.6+x),ang,fl,min(1,u*4))
    p.stdin.write(f.tobytes());i+=1
p.stdin.close();p.wait();print(i,'frames')

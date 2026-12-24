import cv2,numpy as np,subprocess
from PIL import Image,ImageDraw,ImageFont,ImageFilter
F='/home/claude/why-channel-studio/videos/2026-12-30_kailasa/edit/fonts/WhyTE-SemiBold.ttf'
def rd(p):
    c=cv2.VideoCapture(p);o=[]
    while 1:
        k,f=c.read()
        if not k:return o
        o.append(f)
A,B,C=rd('a24.mp4'),rd('b60.mp4'),rd('b120.mp4')
def full(f):  x=700;return cv2.resize(f[:,x:x+450],(1080,1920),interpolation=cv2.INTER_LANCZOS4)
def half(f):  x=520;return cv2.resize(f[4:796,x:x+905],(1080,945),interpolation=cv2.INTER_LANCZOS4)
def lab(items):
    im=Image.new('RGBA',(1080,1920));d=ImageDraw.Draw(im)
    for s,y,px,col in items:
        f=ImageFont.truetype(F,px,layout_engine=ImageFont.Layout.RAQM);w=f.getlength(s)
        sh=Image.new('RGBA',im.size);ImageDraw.Draw(sh).text(((1080-w)/2,y),s,font=f,fill=(0,0,0,235));im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)));im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(4)));ImageDraw.Draw(im).text(((1080-w)/2,y),s,font=f,fill=col)
    a=np.array(im);return a[...,2::-1].astype(np.float32),a[...,3:].astype(np.float32)/255
W,G=(244,238,226,255),(240,184,74,255)
L=[lab([('సినిమా',1390,84,G),('సెకనుకి 24 frames',1510,50,W)]),lab([('TV మార్చాక',1390,84,G),('సెకనుకి 60 frames',1510,50,W)]),lab([('సినిమా',800,60,G),('TV మార్చాక',1560,60,G)]),lab([('సినిమా · సగం వేగం',800,56,G),('TV మార్చాక · సగం వేగం',1560,56,G)])]
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 60 -i - -c:v libx264 -crf 16 -preset veryfast -pix_fmt yuv420p -movflags +faststart TV_test_60fps.mp4'.split(),stdin=subprocess.PIPE)
n=0
for i in range(int(14.5*60)):
    t=i/60
    if t<3.5: k=0;im=full(A[int(t*24+1e-6)])
    elif t<7: k=1;im=full(B[int(round((t-3.5)*60))])
    else:
        im=np.full((1920,1080,3),10,np.uint8);im[:]=(12,10,10)
        if t<10.5: k=2;q=t-7;a=A[int(q*24+1e-6)];b=B[int(round(q*60))]
        else: k=3;q=(t-10.5)/2+.6;a=A[int(q*24+1e-6)];b=C[int(round(q*120))]
        im[0:945]=half(a);im[975:1920]=half(b)
    c,al=L[k];im=(im*(1-al)+c*al).astype(np.uint8);p.stdin.write(im[...,::-1].tobytes())
p.stdin.close();p.wait()

"""Covers EN/TE: the phone copying the film, with the hidden mark glowing on the phone. No recognisable face."""
import sys,os;sys.argv=['x','no'];sys.path.insert(0,'/home/claude/leak');sys.path.insert(0,'/home/claude/tv')
import clipfx as C,film as F,cv2,numpy as np,glob
from PIL import Image,ImageDraw,ImageFont,ImageFilter
big=cv2.resize(F.f4('rope',4),(1280,571),interpolation=cv2.INTER_AREA);big=big[:, :]
ph=cv2.cvtColor(cv2.cvtColor(big,6),8);ph=(cv2.GaussianBlur(ph,(0,0),2)*.35).astype(np.uint8)
def T(im,s,y,px):
    f=ImageFont.truetype(F.FT['i'],px);p=Image.new('L',(1280,571));ImageDraw.Draw(p).text((640,y),s,font=f,fill=255,anchor='mm');a=np.array(p).astype(np.float32)/255;g=cv2.GaussianBlur(a,(0,0),16)*.7;a=np.maximum(a,g)[...,None];return (im*(1-a)+np.float32((60,176,255))*a).astype(np.uint8)
big=cv2.convertScaleAbs(cv2.GaussianBlur(big,(0,0),26),alpha=1.15,beta=8);big[...,2]=cv2.add(big[...,2],14)
ph=T(T(ph,'M472',190,230),'09:45',410,190);calls=[]
def fake(n,i):calls.append(1);return big if len(calls)%2 else ph
C.f4=fake;C.SL[2]=(1/24,4.95,4.95);C.run(2,True);im=cv2.imread('/tmp/f2_000.jpg');z=1.12;im=cv2.warpAffine(im,np.float32([[z,0,-30],[0,z,-40]]),(1080,1920),flags=cv2.INTER_CUBIC)
REPO='/home/claude/why-channel-studio';W,H=1080,1920
FONT={'archivo':f'{REPO}/brand/fonts/ArchivoBlack-Regular.ttf','mono':f'{REPO}/brand/fonts/SpaceMono-Bold.ttf','te':f'{REPO}/pipeline/why_engine/engine/fonts/WhyTeluguBlack.ttf'}
Fn=lambda n,s:ImageFont.truetype(FONT[n],s,layout_engine=ImageFont.Layout.RAQM);AM,CR,INK=(255,178,36),(244,241,234),(10,10,10)
def txt(im,s,xy,f,fill,sh=8):
    o=Image.new('RGBA',im.size);ImageDraw.Draw(o).text((xy[0],xy[1]+sh),s,font=f,fill=(0,0,0,235),anchor='mm',stroke_width=6,stroke_fill=(0,0,0,235));im.alpha_composite(o.filter(ImageFilter.GaussianBlur(9)));ImageDraw.Draw(im).text(xy,s,font=f,fill=fill,anchor='mm',stroke_width=3,stroke_fill=(0,0,0,200))
def fit(s,n,size,mw):
    while Fn(n,size).getlength(s)>mw:size-=3
    return Fn(n,size)
base=Image.fromarray(im[...,::-1]).convert('RGBA');v=Image.new('RGBA',(W,H));d=ImageDraw.Draw(v)
for y in range(H):d.line([(0,y),(W,y)],fill=(8,9,11,min(255,int(120*max(0,1-y/420)**1.3+250*max(0,min(1,(y-1080)/420))**1.1))))
base.alpha_composite(v)
L={'en':[('HOW DO THEY KNOW',CR),('WHICH THEATER?',AM)],'te':[('ఏ థియేటర్‌లో కాపీ తీశారో',CR),('ఎలా తెలుస్తుంది?',AM)]};S={'en':"SURIYA'S 24 · 2016",'te':'సూర్య 24 · 2016'}
for l in L:
    c=base.copy();d=ImageDraw.Draw(c);w=Fn('archivo',52);d.text((64,300),'WHY',font=w,fill=CR,anchor='lm',stroke_width=2,stroke_fill=(0,0,0,160));d.text((64+w.getlength('WHY'),300),'?',font=w,fill=AM,anchor='lm',stroke_width=2,stroke_fill=(0,0,0,160));y=1262
    for s,col in L[l]:
        b=col==AM;txt(c,s,(540,y),fit(s,'archivo' if l=='en' else 'te',(124 if b else 92) if l=='en' else (140 if b else 112),970),col);y+=145 if l=='en' else 165
    t=Fn('mono',40) if l=='en' else Fn('te',46);tw=t.getlength(S[l])+64;d=ImageDraw.Draw(c);d.rounded_rectangle([540-tw/2,y-22,540+tw/2,y+54],38,fill=AM);d.text((540,y+16),S[l],font=t,fill=INK,anchor='mm');c.convert('RGB').save(f'cover_FilmLeak_{l.upper()}.jpg',quality=93)

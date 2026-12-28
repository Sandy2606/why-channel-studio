import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
F=lambda z:ImageFont.truetype('/home/claude/why-channel-studio/brand/fonts/ArchivoBlack-Regular.ttf',z)
def load(n,bloom=0):
    a=cv2.imread(n).astype(np.float32)
    if bloom:
        b=np.clip(a-165,0,255);s=cv2.resize(b,None,fx=.25,fy=.25);s=cv2.GaussianBlur(s,(0,0),14)*.7+cv2.GaussianBlur(s,(0,0),45)*.6;a=255-(255-a)*(1-np.clip(cv2.resize(s,(a.shape[1],a.shape[0]))*bloom,0,255)/255);m=a.mean(2,keepdims=True);a=m+(a-m)*1.12
    return a.clip(0,255).astype(np.uint8)
def board(L,out,w=720):
    h=w*16//9;o=np.full((h+130,w*len(L)+20*(len(L)+1),3),16,np.uint8)
    for i,(a,_) in enumerate(L):x=20+i*(w+20);o[20:20+h,x:x+w]=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA)
    im=Image.fromarray(o[...,::-1].copy());d=ImageDraw.Draw(im)
    for i,(_,t) in enumerate(L):d.text((20+i*(w+20)+w//2,h+74),t,font=F(38),fill=(255,178,36) if t.startswith('2') else (244,241,234),anchor='mm')
    im.save(out,quality=92)
S=load('A_shop.png',.45);board([(load('current_shop.png'),'1  CURRENT PAPER-CUT'),(S,'2  3D PAPER WORLD'),(load('C_engraved.png'),'3  ENGRAVED LINES')],'CopyRaju_Style_Comparison.jpg')
board([(load('A_raju.png',.35),'RAJU'),(load('A_light.png',.55),'THE LIGHT'),(load('A_tilt.png',.1),'THE COLOUR TEST')],'CopyRaju_3D_Key_Moments.jpg')

"""Cover: the temple coming out of the mountain (half-carved picture), quiet premium type. python3 cover.py te|en"""
import sys,cv2,numpy as np,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
L=sys.argv[1];TE=L=='te';H_=os.path.dirname(os.path.abspath(__file__))+'/';R=H_+'../../../'
im=cv2.cvtColor(cv2.resize(cv2.imread('/home/claude/kw/img/f3400ad2-image.jpg'),(1080,1920),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB).astype(np.float32)
y=np.arange(1920)[:,None,None];im*=1-.86*np.clip((y-1120)/420,0,1)**1.2;im=np.clip(im*1.08,0,255).astype(np.uint8)
im=Image.fromarray(im).convert('RGBA');F=H_+'fonts/WhyTE-ExtraBold.ttf' if TE else '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
def t(s,yb,px,col,mx=950):
    f=ImageFont.truetype(F,px,layout_engine=ImageFont.Layout.RAQM)
    while f.getlength(s)>mx:px-=2;f=ImageFont.truetype(F,px,layout_engine=ImageFont.Layout.RAQM)
    x=(1080-f.getlength(s))/2;sh=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(sh).text((x,yb),s,font=f,fill=(0,0,0,210),anchor='ls');im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)));ImageDraw.Draw(im).text((x,yb),s,font=f,fill=col,anchor='ls')
W_,G=(244,238,226,255),(240,184,74,255)
if TE:t('ఈ గుడి ఒకప్పుడు',1380,120,W_);t('ఒక కొండ!',1580,200,G)
else:t('THIS TEMPLE WAS',1370,104,W_);t('A MOUNTAIN',1530,150,G)
a=Image.open(R+f"brand/avatars/{'why_telugu_profile_2160.png' if TE else 'why_profile_2160.png'}").convert('RGBA').resize((130,130),Image.LANCZOS);m=Image.new('L',(520,520),0);ImageDraw.Draw(m).ellipse((2,2,517,517),fill=255);im.paste(a,(64,270),m.resize((130,130),Image.LANCZOS))
im.convert('RGB').save(H_+f'../cover_Kailasa_{L.upper()}.jpg',quality=94)

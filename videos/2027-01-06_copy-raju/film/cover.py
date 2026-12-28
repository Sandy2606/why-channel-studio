# python3 film/cover.py te|en
import sys;LG=sys.argv[1];sys.argv=['x',LG,'yt','none']
sys.path.insert(0,'film');import comp as M
from comp import *
from PIL import ImageFilter
K=json.load(open('film/v1/time_te.json'));f=pick('shop2',K['w'][5][2][1]+.25)
a=view(src(f),1.0,.5,.0,0,-185);a=a.copy()
_yy=np.arange(H,dtype=np.float32)[:,None];d=1-.86*np.clip((_yy-1090)/250,0,1)**1.1;t=1-.45*np.clip(1-_yy/420,0,1);a=(a*(d*t)[...,None]).astype(np.uint8);glow(a,545,330,420,330,.16,(60,140,255))
a=cv2.addWeighted(a,1,GR[0][:H,:W],.34,-43.5);im=Image.fromarray(a[...,::-1].copy()).convert('RGBA');R='/home/claude/why-channel-studio/'
F=lambda n,z:ImageFont.truetype(R+{'a':'brand/fonts/ArchivoBlack-Regular.ttf','t':'pipeline/why_engine/engine/fonts/WhyTeluguBlack.ttf'}[n],z,layout_engine=ImageFont.Layout.RAQM)
def T(x,xy,n,z,col,anchor='mm'):
    f=F(n,z)
    while f.getlength(x)>960:z-=4;f=F(n,z)
    o=Image.new('RGBA',im.size);ImageDraw.Draw(o).text((xy[0],xy[1]+8),x,font=f,fill=(0,0,0,220),anchor=anchor,stroke_width=6,stroke_fill=(0,0,0,220));im.alpha_composite(o.filter(ImageFilter.GaussianBlur(9)));ImageDraw.Draw(im).text(xy,x,font=f,fill=col,anchor=anchor);return f.getlength(x)
CR_,AM=(244,241,234),(255,178,36);w=T('WHY',(60,300),'a',46,CR_,'lm');T('?',(60+w,300),'a',46,AM,'lm')
if LG=='te':T('మీ ₹500 నోటు' if 0 else 'అసలుదా?',(540,1385),'t',170,CR_);T('దొంగదా?',(540,1575),'t',190,AM)
else:T('REAL',(540,1385),'a',190,CR_);T('OR FAKE?',(540,1560),'a',178,AM)
im.convert('RGB').save(f'cover_CopyRaju_{LG.upper()}.jpg',quality=93)

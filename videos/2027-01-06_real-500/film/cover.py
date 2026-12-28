import sys;LG=sys.argv[1];sys.argv=['x',LG,'yt','none']
sys.path.insert(0,'film');from film import *
from PIL import ImageFilter
a=grade(crop(img('ph33813215.jpg'),.60,.60,1.22,0,-70),1.08,1.04,1.18,1.12);yy=np.arange(H,dtype=np.float32)[:,None];d=1-.90*np.clip((yy-1120)/300,0,1);t=1-.45*np.clip(1-yy/420,0,1);a=(a*(d*t)[...,None]).astype(np.uint8);glow(a,560,760,520,420,.16,(60,150,255))
im=Image.fromarray(a[...,::-1].copy()).convert('RGBA');F=lambda n,z:ImageFont.truetype(ROOT+{'a':'brand/fonts/ArchivoBlack-Regular.ttf','t':'pipeline/why_engine/engine/fonts/WhyTeluguBlack.ttf'}[n],z,layout_engine=ImageFont.Layout.RAQM)
def T(x,xy,n,z,col,anchor='mm'):
    f=F(n,z)
    while f.getlength(x)>960:z-=4;f=F(n,z)
    o=Image.new('RGBA',im.size);ImageDraw.Draw(o).text((xy[0],xy[1]+8),x,font=f,fill=(0,0,0,220),anchor=anchor,stroke_width=6,stroke_fill=(0,0,0,220));im.alpha_composite(o.filter(ImageFilter.GaussianBlur(9)));ImageDraw.Draw(im).text(xy,x,font=f,fill=col,anchor=anchor);return f.getlength(x)
CR,AM=(244,241,234),(255,178,36);w=T('WHY',(60,300),'a',46,CR,'lm');T('?',(60+w,300),'a',46,AM,'lm')
if LG=='te':T('మీ ₹500 నోటు',(540,1370),'t',150,CR);T('అసలుదేనా?',(540,1555),'t',190,AM)
else:T('IS YOUR ₹500',(540,1370),'a',150,CR);T('REAL?',(540,1545),'a',210,AM)
im.convert('RGB').save(f'cover_Real500_{LG.upper()}.jpg',quality=93)

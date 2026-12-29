# python3 film/cover.py te|en   The harbour from space, before the strike, and the question.
import sys;LG=sys.argv[1];sys.argv=['x',LG,'yt','none'];exec(open('film/film.py').read().split("if __name__=='__main__'")[0])
from PIL import ImageFilter
w=9.2e3;c=aim(w,560,720);o=cv2.convertScaleAbs(sat(*c,w),alpha=1.35);y_=np.arange(H,dtype=np.float32)[:,None];d=1-.86*np.clip((y_-930)/330,0,1);o=(o*(d*(1-.35*np.clip(1-y_/380,0,1)))[...,None]).astype(np.uint8)
def rg(q):
    for r_,al,lw in((70,.95,9),(130,.6,6),(200,.3,5)):q.set_source_rgba(1,.70,.14,al);q.set_line_width(lw);q.arc(560,720,r_,0,7);q.stroke()
    q.set_source_rgb(1,.70,.14);q.arc(560,720,20,0,7);q.fill()
paint(o,rg)
im=Image.fromarray(o[...,::-1].copy()).convert('RGBA');F=lambda n,z:ImageFont.truetype(ROOT+{'a':'brand/fonts/ArchivoBlack-Regular.ttf','t':'pipeline/why_engine/engine/fonts/WhyTeluguBlack.ttf'}[n],z,layout_engine=ImageFont.Layout.RAQM)
def T(x,xy,n,z,col,anchor='mm'):
    f=F(n,z)
    while f.getlength(x)>940:z-=4;f=F(n,z)
    q=Image.new('RGBA',im.size);ImageDraw.Draw(q).text((xy[0],xy[1]+8),x,font=f,fill=(0,0,0,220),anchor=anchor,stroke_width=6,stroke_fill=(0,0,0,220));im.alpha_composite(q.filter(ImageFilter.GaussianBlur(9)));ImageDraw.Draw(im).text(xy,x,font=f,fill=col,anchor=anchor);return f.getlength(x)
q=T('WHY',(60,300),'a',46,CR,'lm');T('?',(60+q,300),'a',46,AM,'lm')
if LG=='te':T('అమెరికా',(540,1130),'t',150,CR);T('క్యూబాపై ఎందుకు',(540,1310),'t',150,CR);T('దాడి చేసింది?',(540,1500),'t',170,AM)
else:T('WHY DID',(540,1130),'a',150,CR);T('AMERICA',(540,1300),'a',170,CR);T('ATTACK CUBA?',(540,1480),'a',150,AM)
im.convert('RGB').save(f'cover_WhyCuba_{LG.upper()}.jpg',quality=93)

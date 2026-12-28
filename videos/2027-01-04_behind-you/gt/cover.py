# covers: LG=te|en python3 cover.py   (run from gt/)
from film import *
import film
def cover():
    s,c=surf();FD[0]=0;woods(c,3,0,1.12);c.save();leoface(c,540,520,1.36,1.,.0);c.restore()
    man(c,540,905,.92,.1,(0,-.75),1,'fear',0,0)
    for q in(-1,1):ex,ey=540+q*196*.92,905+14;glow(c,ex,ey,170,GOLD,.45)
    c.save();c.translate(540,0);c.scale(-1,1);c.translate(-540,0);mark(c,540+206*.92,905+12,.60,1,0,(0,0),1,1.);c.restore();mark(c,540+206*.92,905+12,.60,1,0,(0,0),1,1.)
    g=cairo.LinearGradient(0,1080,0,1920);g.add_color_stop_rgba(0,.03,.05,.07,0);g.add_color_stop_rgba(.35,.03,.05,.07,.82);g.add_color_stop_rgba(1,.03,.05,.07,.96);c.set_source(g);c.paint()
    g=cairo.LinearGradient(0,0,0,420);g.add_color_stop_rgba(0,.03,.05,.07,.7);g.add_color_stop_rgba(1,.03,.05,.07,0);c.set_source(g);c.paint();s.flush()
    a=np.ndarray((H,W,4),np.uint8,s.get_data())[...,:3];a=cv2.addWeighted(a,1,GR3[:H,:W],.36,-46.1);im=Image.fromarray(a[...,::-1].copy()).convert('RGBA');R='/home/claude/why-channel-studio/'
    F=lambda n,z:ImageFont.truetype(R+{'a':'brand/fonts/ArchivoBlack-Regular.ttf','t':'pipeline/why_engine/engine/fonts/WhyTeluguBlack.ttf'}[n],z,layout_engine=ImageFont.Layout.RAQM)
    from PIL import ImageFilter
    def T(x,xy,n,z,col,anchor='mm'):
        f=F(n,z)
        while f.getlength(x)>960:z-=4;f=F(n,z)
        o=Image.new('RGBA',im.size);ImageDraw.Draw(o).text((xy[0],xy[1]+8),x,font=f,fill=(0,0,0,220),anchor=anchor,stroke_width=6,stroke_fill=(0,0,0,220));im.alpha_composite(o.filter(ImageFilter.GaussianBlur(9)));ImageDraw.Draw(im).text(xy,x,font=f,fill=col,anchor=anchor);return f.getlength(x)
    CR,AM=(244,241,234),(255,178,36);w=T('WHY',(60,268),'a',46,CR,'lm');T('?',(60+w,268),'a',46,AM,'lm')
    if LG=='te':T('మనకి రెండు చెవులే',(540,1350),'t',116,CR);T('ఎందుకు?',(540,1525),'t',168,AM)
    else:T('WHY ONLY',(540,1350),'a',118,CR);T('2 EARS?',(540,1510),'a',176,AM)
    im.convert('RGB').save(f'../cover_BehindYou_{LG.upper()}.jpg',quality=93)
cover()

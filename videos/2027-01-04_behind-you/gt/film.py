# "Behind You", GT-style paper-cut film (Telugu, lines 1-9). python3 film.py sheet t1,t2.. | python3 film.py part i n
import cairo,cv2,json,math,sys,subprocess,functools,numpy as np
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=1080,1920,24;PI=math.pi
import os;LG=os.environ.get('LG','te');PLAT=os.environ.get('PLAT','yt');J=json.load(open(f'time_{LG}.json'));P=J['p'];DUR=J['dur'];S=lambda k:P[k][1];E=lambda k:P[k][2]
clamp=lambda x,a=0.,b=1.:max(a,min(b,x));lerp=lambda a,b,k:a+(b-a)*k
def pr(t,a,b):return clamp((t-a)/(b-a))
def io(p):return p*p*(3-2*p)
def back(p):p-=1;return 1+2.7*p**3+1.7*p*p
C=lambda h:tuple(int(h[i:i+2],16)/255 for i in(0,2,4))
SKIN,SKIND,HAIR,RED,REDD=C('c98a5c'),C('a86c43'),C('1d1a22'),C('b5412f'),C('8f2f25');CREAM,GOLD=C('f4f1ea'),C('ffb224')
LEO,LEOD,SPOT=C('e0a040'),C('b87828'),C('4a2c18');EYE=C('d8ff6a')
def smooth(c,p,closed=True):
    n=len(p);c.new_path();c.move_to(*p[0])
    for i in range(n if closed else n-1):
        g=(lambda j:p[j%n]) if closed else (lambda j:p[max(0,min(n-1,j))]);a,b,d,e=g(i-1),g(i),g(i+1),g(i+2)
        c.curve_to(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,*d)
    if closed:c.close_path()
def cut(c,col,sh=1.,edge=.16):                       # one piece of paper: soft shadow, fill, lit edge
    q=c.copy_path()
    if sh:
        c.save();c.translate(5*sh,9*sh);c.set_line_join(cairo.LINE_JOIN_ROUND)
        for w,a in((26,.05),(15,.08),(6,.13)):c.new_path();c.append_path(q);c.set_source_rgba(0,.01,.03,a);c.set_line_width(w*sh);c.stroke_preserve();c.fill()
        c.restore()
    c.new_path();c.append_path(q);c.set_source_rgb(*col);c.fill_preserve()
    if edge:c.set_source_rgba(1,.95,.8,edge);c.set_line_width(2.2);c.stroke()
    c.new_path()
def ell(c,x,y,rx,ry,rot=0):
    c.new_path();c.save();c.translate(x,y);c.rotate(rot);c.scale(max(rx,.05),max(ry,.05));c.arc(0,0,1,0,2*PI);c.restore();c.close_path()
def dot(c,x,y,rx,ry,col,a=1,rot=0):ell(c,x,y,rx,ry,rot);c.set_source_rgba(*col,a);c.fill()
def line(c,pts,w,col,a=1):
    smooth(c,pts,False);c.set_line_cap(cairo.LINE_CAP_ROUND);c.set_line_width(w);c.set_source_rgba(*col,a);c.stroke()
def limb(c,pts,w,col,sh=.6):
    c.set_line_cap(cairo.LINE_CAP_ROUND);c.set_line_join(cairo.LINE_JOIN_ROUND)
    for d,ww,cc,a in((6*sh,w+8,(0,0,.02),.22),(0,w,col,1)):
        c.new_path();[c.line_to(x+d*.5,y+d) for x,y in pts];c.set_line_width(ww);c.set_source_rgba(*cc,a);c.stroke()
def glow(c,x,y,r,col,a):
    if a<=0:return
    g=cairo.RadialGradient(x,y,0,x,y,r);g.add_color_stop_rgba(0,*col,a);g.add_color_stop_rgba(.35,*col,a*.4);g.add_color_stop_rgba(1,*col,0)
    c.set_operator(cairo.OPERATOR_ADD);c.set_source(g);c.new_path();c.arc(x,y,r,0,2*PI);c.fill();c.set_operator(cairo.OPERATOR_OVER)
# ---------------------------------------------------------------- type (small, light)
@functools.lru_cache(256)
def label(s,px,col=(246,236,214),wt=600):
    f=ImageFont.truetype('/home/claude/why-channel-studio/fonts/NotoSansTelugu.ttf',px) if FT is None else ImageFont.truetype(FT,px)
    try:f.set_variation_by_axes([wt,100] if LG=='te' else [28,wt])
    except Exception:pass
    w=int(f.getlength(s))+60;h=int(px*2.1);m=Image.new('L',(w,h));ImageDraw.Draw(m).text((w//2,h//2),s,font=f,fill=255,anchor='mm')
    a=np.asarray(m,np.float32)/255;b=np.clip(cv2.GaussianBlur(a,(0,0),px*.14)*1.5,0,1)*.75;al=a+b*(1-a);o=np.zeros((h,w,4),np.uint8);
    for i in range(3):o[...,i]=col[2-i]*a
    o[...,3]=al*255;o=np.ascontiguousarray(o);return cairo.ImageSurface.create_for_data(o,cairo.FORMAT_ARGB32,w,h),w,h
_B='/home/claude/why-channel-studio/brand/fonts/';FT=_B+('NotoSansTelugu.ttf' if LG=='te' else 'library/English/Inter/Inter[opsz,wght].ttf')
EN={'ఎడమ':'LEFT','కుడి':'RIGHT','ఎడమ చెవి':'Left ear','కుడి చెవి':'Right ear','మొత్తం పట్టీ = సెకనులో వెయ్యో వంతు':'Whole bar = 1/1000 of a second','ఒకేసారి':'together','ముందు నుంచి':'from the front','వెనక నుంచి':'from behind','2 చెవులు':'2 ears','ఎడమ, కుడి':'left, right','మడతలు':'Folds','ముందు, వెనక, పైన':'front, behind, above','ఫ్రెండ్‌కి పంపండి':'Send this to a friend'}
def write(c,s,x,y,px=44,a=1,col=(246,236,214),sc=1):
    if a<=0:return
    if LG=='en':s=EN.get(s,s)
    im,w,h=label(s,px,col);c.save();c.translate(x,y);c.scale(sc,sc);c.set_source_surface(im,-w/2,-h/2);c.paint_with_alpha(a);c.restore()
# ---------------------------------------------------------------- night forest, drawn once
def surf(w=W,h=H):s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h);return s,cairo.Context(s)
def tree(c,x,y,h,w,r,col):
    j=lambda k:r.uniform(-k,k);L=[(x-w*.9,y),(x-w*.5,y-h*.12),(x-w*.42+j(6),y-h*.45),(x-w*.36+j(6),y-h)];R=[(x+w*.36,y-h),(x+w*.42+j(6),y-h*.45),(x+w*.5,y-h*.12),(x+w*.9,y)]
    smooth(c,L+R);cut(c,col,1.2,.10)
    for k in range(3):
        s=r.choice([-1,1]);by=y-h*r.uniform(.42,.85);l=w*r.uniform(1.4,2.6)
        smooth(c,[(x,by+w*.22),(x+s*l*.6,by-l*.28),(x+s*l,by-l*.75),(x+s*l*.55,by-l*.42),(x,by-w*.18)]);cut(c,col,.7,.08)
def bush(c,x,y,r0,r,col):
    n=11;smooth(c,[(x+math.cos(PI+PI*i/n)*r0*(1.25+(i%2)*.28),y+math.sin(PI+PI*i/n)*r0*(.7+(i%2)*.32)) for i in range(n+1)]+[(x+r0,y+90),(x-r0,y+90)]);cut(c,col,1.2,.10)
def forest():
    M=140;out=[]
    pal=['284a5e','1d3a4c','15303f','0f2330','0a1822'];r=np.random.default_rng(4)
    s,c=surf(W,H);g=cairo.LinearGradient(0,0,0,H);[g.add_color_stop_rgb(k,*C(h)) for k,h in((0,'17304a'),(.5,'35657a'),(1,'0d2230'))];c.set_source(g);c.paint()
    for q,cc in((230,'3f7283'),(185,'5d8f98')):ell(c,770,430,q,q);cut(c,C(cc),.5,.05)
    ell(c,770,430,140,140);cut(c,C('f3ead0'),.8,.3);out.append((s,0))
    ys=[1080,1180,1300,1500]
    for i in range(4):
        s,c=surf(W+2*M,H);xs=[[70,330,560,900,1190],[180,480,1040,1290],[60,1240,420],[40,1310]][i];w=[46,62,92,150][i]
        smooth(c,[(-60,H+60)]+[(x,ys[i]+r.uniform(-22,22)) for x in range(-60,W+2*M+120,150)]+[(W+2*M+60,H+60)]);cut(c,C(pal[i]),1.4,.12)
        for x in xs:tree(c,x+r.uniform(-20,20),ys[i]+40,ys[i]+80,w,r,C(pal[i]))
        for x in r.uniform(0,W+2*M,4):bush(c,x,ys[i]+30,60+i*22,r,C(pal[i]))
        out.append((s,(i+1)))
    return out,M
FOR,MM=forest()
def ground_top():                                     # top view: forest floor
    s,c=surf(1500,2300);g=cairo.RadialGradient(750,1000,60,750,1000,1300);g.add_color_stop_rgb(0,*C('2c5563'));g.add_color_stop_rgb(1,*C('0b1c28'));c.set_source(g);c.paint();r=np.random.default_rng(8)
    for k in range(120):
        x,y=r.uniform(0,1500),r.uniform(0,2300);a=r.uniform(0,6.3);l=r.uniform(14,30)
        smooth(c,[(x,y),(x+math.cos(a+.5)*l*.6,y+math.sin(a+.5)*l*.6),(x+math.cos(a)*l*1.3,y+math.sin(a)*l*1.3),(x+math.cos(a-.5)*l*.6,y+math.sin(a-.5)*l*.6)]);cut(c,C(['1b3f4c','234c58','173643'][k%3]),.25,.08)
    for x,y,q in((180,330,210),(1340,420,230),(120,1900,250),(1390,1850,240),(1470,1130,130),(20,1090,120)):
        for z,h in((1,'0f2a36'),(.7,'15384a'),(.4,'1c4657')):
            n=18;smooth(c,[(x+math.cos(2*PI*i/n+z)*q*z*(1+.16*(i%2)),y+math.sin(2*PI*i/n+z)*q*z*(1+.16*(i%2))) for i in range(n)]);cut(c,C(h),1.5*z,.12)
    return s
TOP=ground_top()
def woods(c,t,cx=0,z=1.,a=0,b=5,mid=None):
    for i in range(a,b):
        s,d=FOR[i];c.save();c.translate(W/2,900);k=1+(z-1)*(d/4+.25);c.scale(k,k);c.translate(-W/2-(MM if i else 0)-cx*d*.35+math.sin(t*.4+i)*2*d,-900)
        c.set_source_surface(s,0,0);c.paint();c.restore()
        if mid and mid[0]==i:mid[1]()
# ---------------------------------------------------------------- the ear
FD=[0.]                                               # how far the ears are folded (0 flat, 1 folded)
def folds(c,p,lit=0,sh=.12):                          # rim, inner ridge, bowl, front flap: p = progress of each, 0..1
    k=lambda u,v:tuple(lerp(a,b,lit*.7) for a,b in zip(u,v));LT=C('dba173')
    for i,(pts,col,h) in enumerate((([(-12,-50),(-6,-68),(18,-84),(56,-74),(70,-34),(60,6),(46,28),(38,24),(48,2),(55,-30),(44,-58),(20,-64),(4,-44)],k(LT,GOLD),(20,-60)),
        ([(6,-20),(22,-26),(31,-6),(24,20),(8,28),(-4,10)],k(C('7d4a2c'),GOLD),(12,2)),
        ([(28,-50),(42,-42),(46,-20),(40,10),(26,36),(12,42),(10,34),(24,26),(33,4),(34,-18),(26,-34),(12,-36),(14,-44)],k(LT,GOLD),(34,-10)),
        ([(-13,-12),(2,-9),(9,2),(4,14),(-12,18)],k(SKIN,GOLD),(-12,2)))):
        q=clamp(p*4-[0,2,1,3][i]) if not isinstance(p,(list,tuple)) else p[i]
        if q<=0:continue
        q=back(q);c.save();c.translate(*h);c.scale(max(.02,q),max(.02,min(1,.4+.6*q)));c.translate(-h[0],-h[1]);smooth(c,pts);cut(c,col,sh if i!=1 else 0,.35 if i!=1 else 0)
        if i==1:dot(c,3,4,8,10,C('2a1512'))
        c.restore()
def ear(c,x,y,s,side,lit=0,rot=0):                    # side: 1 = attached at its left edge (screen right ear)
    c.save();c.translate(x,y);c.rotate(rot);c.scale(side*s,s)
    if lit:glow(c,28,0,170,GOLD,lit*.8)
    smooth(c,[(-12,-58),(18,-84),(56,-74),(70,-34),(58,8),(38,34),(30,66),(6,78),(-12,52)]);cut(c,tuple(lerp(u,v,lit*.75) for u,v in zip(SKIN,GOLD)),.8,.35)
    
    if FD[0]>0:folds(c,FD[0],lit)
    else:smooth(c,[(2,-38),(22,-58),(44,-48),(48,-22),(34,8),(14,34),(2,28)]);cut(c,tuple(lerp(u,v,lit*.6) for u,v in zip(SKIND,GOLD)),0,.0)
    c.restore()
def slot(c,x,y,s,side,t,a):
    if a<=0:return
    c.save();c.translate(x,y);c.scale(side*s,s);k=.6+.4*math.sin(t*7);glow(c,28,0,150,GOLD,.4*a*k)
    smooth(c,[(-12,-58),(18,-84),(56,-74),(70,-34),(58,8),(38,34),(30,66),(6,78),(-12,52)]);c.set_dash([16,12],-t*40);c.set_line_width(6);c.set_line_cap(1);c.set_source_rgba(*GOLD,a*(.6+.4*k));c.stroke();c.set_dash([]);c.restore()
def hand(c,x,y,s=1.,side=1,rot=0,col=('8d5a3a','7a4c30','2f6f8f')):                    # the viewer's hand; pinch point at x,y, arm leaves to the lower right (side=1)
    c.save();c.translate(x,y);c.scale(side*s,s);c.rotate(rot);H1,H2=C(col[0]),C(col[1])
    limb(c,[(8,-10),(84,-62),(176,-20)],50,H2);limb(c,[(12,20),(104,-18),(196,30)],52,H1)
    smooth(c,[(120,-60),(220,-70),(300,20),(330,130),(270,200),(190,170),(120,90)]);cut(c,H1,1.2,.12)
    limb(c,[(210,170),(130,192),(74,146)],48,H1);limb(c,[(200,120),(126,128),(92,96)],46,H2,.3);limb(c,[(210,60),(130,62),(70,52)],48,H1,.4);limb(c,[(205,165),(104,160),(22,40)],50,H1,.5)
    c.save();c.translate(290,150);c.rotate(.75);c.rectangle(-10,-105,120,210);cut(c,CREAM,1.2,.3);c.rectangle(90,-125,900,250);cut(c,C(col[2]),1.4,.2);c.restore();c.restore()
# ---------------------------------------------------------------- the man, facing us
def man(c,x,y,s,t,look=(0,0),lid=1.,mood='fear',eL=None,eR=None,litL=0,litR=0,tilt=0,sL=0,sR=0):
    sk=1 if mood=='fear' else 0;x+=math.sin(t*47)*1.6*sk;br=math.sin(t*(5 if sk else 2.4))*5
    c.save();c.translate(x,y);c.scale(s,s)
    smooth(c,[(-430,2500),(-420,1400),(-372,700),(-318,420+br),(-250,318+br),(-110,262+br),(0,250+br),(110,262+br),(250,318+br),(318,420+br),(372,700),(420,1400),(430,2500)]);cut(c,RED,1.8,.22)
    smooth(c,[(-74,120),(-70,250),(0,320),(70,250),(74,120)]);cut(c,SKIND,.6,.05)
    for q in(-1,1):smooth(c,[(q*66,226+br),(q*128,250+br),(q*92,350+br),(0,322+br),(q*30,290+br)]);cut(c,REDD,.8,.25)
    c.rotate(tilt)
    for q,e,l,sl in((-1,eL,litL,sL),(1,eR,litR,sR)):
        slot(c,q*166,-14,1,q,t,sl)
        if e:ear(c,q*164,-14,1*e,q,l)
    smooth(c,[(-172,-120),(-178,0),(-150,110),(-88,184),(0,212),(88,184),(150,110),(178,0),(172,-120),(100,-215),(0,-235),(-100,-215)]);cut(c,SKIN,1.5,.25)
    smooth(c,[(-184,-60),(-206,-160),(-168,-262),(-60,-318),(60,-312),(172,-256),(206,-150),(184,-60),(160,-128),(110,-168),(30,-150),(-60,-176),(-140,-138)]);cut(c,HAIR,1.1,.25)
    smooth(c,[(-150,-240),(-60,-330),(70,-338),(120,-280),(20,-262)]);cut(c,C('2b2733'),.6,.2)
    up=-14 if sk else 4
    for q in(-1,1):
        ox,oy=q*76,-30;ry=46*max(.04,lid) if mood!='happy' else 15
        if mood=='happy':line(c,[(ox-42,oy+8),(ox,oy-22),(ox+42,oy+8)],11,HAIR)
        else:
            ell(c,ox,oy,49,ry);cut(c,C('fdf8ec'),.35,.0)
            if lid>.2:
                c.save();ell(c,ox,oy,49,ry);c.clip();dot(c,ox+look[0]*24,oy+look[1]*18,19 if sk else 23,19 if sk else 23,HAIR);dot(c,ox+look[0]*24-7,oy+look[1]*18-8,6,6,(1,1,1));c.restore()
            line(c,[(ox-50,oy-ry*.55),(ox,oy-ry-3),(ox+50,oy-ry*.55)],7,HAIR)
        line(c,[(ox-46,oy-76+up+(14 if q<0 else -14 if sk else 6)*1),(ox,oy-92+up),(ox+46,oy-76+up+(-14 if q<0 and sk else 14 if sk else 6))],17,HAIR)
    smooth(c,[(-16,-10),(-34,56),(0,72),(34,56),(16,-10)],False);c.set_source_rgba(*SKIND,.75);c.fill()
    smooth(c,[(-70,104),(-30,84),(0,92),(30,84),(70,104),(30,106),(0,102),(-30,106)]);cut(c,HAIR,.2,.1)
    if mood=='fear':ell(c,0,138,24,17+3*math.sin(t*20));c.set_source_rgb(*C('5a1f1c'));c.fill()
    elif mood=='happy':smooth(c,[(-52,122),(0,134),(52,122),(30,162),(0,172),(-30,162)]);cut(c,C('fdf8ec'),0,.0)
    else:line(c,[(-34,136),(0,130),(34,136)],9,C('5a1f1c'))
    if sk:
        k=(t*.45)%1;dot(c,140,-90+k*170,9,14,C('9fd8e8'),.9*(1-k))
    c.restore()
# ---------------------------------------------------------------- leopards
def eyes(c,x,y,s,a=1,t=0,d=78):
    bl=0 if (t*1.0)%3.1<.12 else 1
    for q in(-1,1):
        glow(c,x+q*d*s,y,120*s,EYE,.55*a*bl);dot(c,x+q*d*s,y,30*s,(21*bl+2)*s,EYE,a,q*.3);dot(c,x+q*d*s,y,6*s,19*s*bl,(.03,.06,.02),a)
def leoface(c,x,y,s,t,dark=0.,gape=0):
    m=lambda q:tuple(lerp(u,v,dark) for u,v in zip(q,C('0c1a22')));c.save();c.translate(x,y);c.scale(s,s)
    smooth(c,[(-430,1500),(-350,520),(-290,210),(-150,60),(150,60),(290,210),(350,520),(430,1500)]);cut(c,m(LEOD),1.6,.12)
    for q in(-1,1):
        smooth(c,[(q*96,-128),(q*150,-224),(q*224,-206),(q*218,-108),(q*160,-60)]);cut(c,m(LEOD),1,.2);dot(c,q*170,-148,30,34,m(SPOT))
    smooth(c,[(-196,-30),(-168,-124),(-80,-172),(80,-172),(168,-124),(196,-30),(168,78),(92,156),(0,182),(-92,156),(-168,78)]);cut(c,m(LEO),1.5,.25)
    for px,py,r in((-46,-128,15),(0,-108,13),(46,-128,15),(-96,-104,14),(96,-104,14),(-140,-52,15),(140,-52,15),(-150,8,14),(150,8,14),(-126,60,13),(126,60,13),(-22,-74,9),(22,-74,9),(-290,300,24),(-220,250,22),(220,250,22),(290,300,24),(-200,350,24),(200,350,24)):dot(c,px,py,r,r*.8,m(SPOT),1,px)
    smooth(c,[(-92,74),(-40,34),(40,34),(92,74),(64,140),(0,166),(-64,140)]);cut(c,m(C('f3dfb4')),.4,.2)
    smooth(c,[(-34,44),(34,44),(0,80)]);cut(c,m(C('2a1512')),0,.0);line(c,[(-44,112),(-20,120),(0,82),(20,120),(44,112)],7,m(C('2a1512')))
    c.restore();eyes(c,x,y-28*s,s,1,t)
def leoside(c,x,y,s,t,face=-1,dark=0.):               # prowling puppet, faces left when face=-1
    m=lambda q:tuple(lerp(u,v,dark) for u,v in zip(q,C('0b1a22')));c.save();c.translate(x,y);c.scale(-face*s,s);ph=t*4.2
    def leg(hx,hy,p,col,fr):
        u=(p%(2*PI))/(2*PI);fx=(50-u/.62*100) if u<.62 else (-50+(u-.62)/.38*100);fy=0 if u<.62 else -34*math.sin((u-.62)/.38*PI);fx=-fx
        kx=hx+fx*.35+(14 if fr else -24);limb(c,[(hx,hy),(kx,hy+74),(hx+fx,198+fy),(hx+fx-20,204+fy)],38,col,.5)
    b=math.sin(ph*2)*4
    leg(-150,60,ph+PI,m(LEOD),1);leg(170,56,ph,m(LEOD),0)
    line(c,[(230,-14+b),(320,40),(400,20+math.sin(t*2)*22),(450,-50+math.sin(t*2)*30)],27,m(LEO))
    smooth(c,[(-236,-28+b),(-160,-72+b),(-60,-52+b),(60,-44+b),(170,-66+b),(246,-26+b),(238,48+b),(150,74+b),(30,60+b),(-90,86+b),(-190,66+b)]);cut(c,m(LEO),1.1,.22)
    r=np.random.default_rng(3)
    for i in range(24):dot(c,-180+i%8*54+r.uniform(-9,9),-34+i//8*32+r.uniform(-7,7)+b,12,9,m(SPOT),1,r.uniform(0,3))
    leg(-176,56,ph,m(LEO),1);leg(196,52,ph+PI,m(LEO),0)
    hb=b*1.6+16;smooth(c,[(-214,-60+hb),(-240,-104+hb),(-262,-70+hb),(-318,-52+hb),(-372,-14+hb),(-366,20+hb),(-310,36+hb),(-240,44+hb),(-196,10+hb)]);cut(c,m(LEO),.8,.25)
    for px,py in((-262,-30),(-240,0),(-282,-44),(-226,-34)):dot(c,px,py+hb,8,7,m(SPOT))
    dot(c,-368,-6+hb,10,9,(.1,.05,.04));glow(c,-314,-18+hb,80,EYE,.6);dot(c,-314,-18+hb,14,10,EYE);dot(c,-317,-18+hb,4,9,(0,0,0));c.restore()
def leotop(c,x,y,s,ang,t,a=1.,walk=1):                # seen from above; ang = heading, 0 = up
    c.save();c.translate(x,y);c.rotate(ang);c.scale(s,s)
    if a<1:c.push_group()
    w=math.sin(t*5)*walk
    for q in(-1,1):
        limb(c,[(q*44,-86),(q*66,-124-q*26*w)],32,LEOD,.6);limb(c,[(q*44,96),(q*68,92+q*26*w)],34,LEOD,.6)
    line(c,[(0,130),(12*w,200),(-24*w,260),(20*w,318)],20,LEO)
    smooth(c,[(-46,-110),(0,-130),(46,-110),(52,-50),(40+4*w,10),(54,84),(30,140),(-30,140),(-54,84),(-40+4*w,10),(-52,-50)]);cut(c,LEO,1.2,.25)
    r=np.random.default_rng(6)
    for i in range(18):dot(c,(i%3-1)*28+r.uniform(-6,6),-90+i//3*40+r.uniform(-8,8),10,9,SPOT)
    for q in(-1,1):dot(c,q*38,-150,15,15,LEOD)
    smooth(c,[(-42,-150),(0,-138),(42,-150),(40,-190),(18,-226),(-18,-226),(-40,-190)]);cut(c,LEO,.8,.25);dot(c,0,-224,9,7,(.1,.05,.04))
    for q in(-1,1):dot(c,q*20,-196,7,8,EYE);glow(c,q*20,-196,50,EYE,.5)
    if a<1:c.pop_group_to_source();c.paint_with_alpha(a)
    c.restore()
def mantop(c,x,y,s,l=0,r=0,brain=0):
    c.save();c.translate(x,y);c.scale(s,s)
    smooth(c,[(-280,40),(-240,-24),(-90,-46),(90,-46),(240,-24),(280,40),(236,104),(90,118),(-90,118),(-236,104)]);cut(c,RED,1.5,.25)
    for q,li in((-1,l),(1,r)):
        if li:glow(c,q*150,0,190,GOLD,li)
        smooth(c,[(q*112,-26),(q*150,-38),(q*172,-14),(q*166,26),(q*140,36),(q*110,22)]);cut(c,tuple(lerp(u,v,li) for u,v in zip(SKIN,GOLD)),.8,.35)
    smooth(c,[(-24,-128),(0,-168),(24,-128)]);cut(c,SKIN,.6,.3);ell(c,0,0,122,142);cut(c,SKIN,1.2,.25);ell(c,0,14,120,128);cut(c,HAIR,.4,.25)
    if brain:
        c.save();c.scale(brain,brain);ell(c,0,12,98,108);cut(c,C('e79a92'),.5,.3)
        for q in(-1,1):
            for k in range(4):line(c,[(q*16,-60+k*42),(q*46,-74+k*42),(q*58,-46+k*42),(q*82,-52+k*40)],7,C('b8615e'),.8)
        line(c,[(0,-92),(0,116)],7,C('b8615e'));glow(c,0,10,230,C('ff9a80'),.35);c.restore()
    c.restore()
def ring(c,x,y,r,a,ang=None,sp=PI,w=9):
    if a<=0 or r<=0:return
    c.set_operator(cairo.OPERATOR_ADD)
    for k,al in((3.2,.10),(1.9,.16),(1,.9)):
        c.new_path();c.arc(x,y,r,*((0,2*PI) if ang is None else (ang-sp,ang+sp)));c.set_line_cap(1);c.set_line_width(w*k);c.set_source_rgba(1,.76,.28,a*al);c.stroke()
    c.set_operator(cairo.OPERATOR_OVER)
def floor(c,cx=0,cy=0,z=1.):
    c.save();c.translate(W/2,H/2);c.scale(z,z);c.translate(-750-cx,-1000-cy);c.set_source_surface(TOP);c.paint();c.restore()
def dark(c,x,y,r,a):
    g=cairo.RadialGradient(x,y,r*.35,x,y,r);g.add_color_stop_rgba(0,.01,.03,.05,0);g.add_color_stop_rgba(1,.01,.03,.05,a);c.set_source(g);c.paint()
def hook(c):                                           # the Why? mark, from brand/avatars/pfp.js
    c.new_path();c.move_to(100,200);c.line_to(100,175);c.curve_to(100,155,126.7,151.6,146,128.6);c.arc_negative(100,90,60,math.atan2(38.6,46),math.atan2(5.23,-59.77)-2*PI)
def mark(c,x,y,s,a=1,rot=0,dxy=(0,0),da=1,t=0,ds=1,ha=1):
    if a<=0 or s<=0:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.translate(-100,-164)
    if a<1:c.push_group()
    c.set_line_cap(1);c.set_line_join(1)
    if ha>0:
        c.push_group();hook(c);p=c.copy_path()
        for w,al,o in((86,.07,9),(74,.12,8),(64,.2,6)):c.save();c.translate(o*.6,o);c.new_path();c.append_path(p);c.set_line_width(w);c.set_source_rgba(0,.01,.03,al);c.stroke();c.restore()
        c.new_path();c.append_path(p);c.set_line_width(61.5);c.set_source_rgb(1,1,1);c.stroke_preserve();c.set_line_width(58);c.set_source_rgb(*CREAM);c.stroke();c.pop_group_to_source();c.paint_with_alpha(ha)
    X,Y=100+dxy[0]/s,290+dxy[1]/s
    if da>0:glow(c,X,Y,(150+12*math.sin(t*6))*ds,GOLD,.55*da);dot(c,X+3,Y+6,40*ds,40*ds,(0,.01,.03),.3*da);dot(c,X,Y,38*ds,38*ds,GOLD,da)
    if a<1:c.pop_group_to_source();c.paint_with_alpha(a)
    c.restore()
def q_mark(c,x,y,a,sc,t):mark(c,x,y+math.sin(t*4)*6,sc*.46,a,0,(0,0),1,t)
# ---------------------------------------------------------------- story
QA,QB,QW=J['q'];ARR=QB+.5
snap1=E(8)-.55;snap2=S(16)+.75;snap3=E(40)+.35
CUTS=[S(18)-.32,S(28)-.22,S(32)-.28,S(38)-.22,S(43)-.22,S(49)-.2,S(51)-.3,S(54)-.25,S(61)-.25,S(64)-.3]
LOOP=E(76)+.3; SN=[S(69)+.25,S(69)+.85,E(70)+.38,E(74)+.1]      # finger snaps: left, right, left (the test), right
def flash(t,t0,d=.5):return clamp(1-(t-t0)/d) if t>=t0 else 0
def look_at(t,keys):
    v=keys[0][1]
    for a,b in keys:
        if t>=a:k=io(pr(t,a,a+.16));v=(lerp(v[0],b[0],k),lerp(v[1],b[1],k))
    return v
def blink(t,T):return min([1]+[abs(t-x)/.07 for x in T])
def reach(t,t0,snap,side,tx,ty,rot=0,fr=(420,900)):      # hand brings the ear in, snaps it, leaves
    if t<t0 or t>snap+.7:return None
    if t<snap:k=io(pr(t,t0,snap));return tx+side*fr[0]*(1-k),ty+fr[1]*(1-k)-60*math.sin(k*PI)
    k=io(pr(t,snap+.12,snap+.7));return tx+side*fr[0]*1.4*k,ty+fr[1]*1.2*k
def frontA(c,t):
    z=1+.16*io(pr(t,0,5.6))+.05*pr(t,6,17)
    def lw():
        if 1.9<t<6.3:
            k=pr(t,1.9,5.8);leoside(c,lerp(1330,-420,k),1045,1.0,t,-1,.25)
    woods(c,t,0,z,0,5,(2,lw))
    # first frame already shows the danger behind him
    a=1-pr(t,1.35,1.7)
    if a>0:eyes(c,880,930,1.0*a+.01,a,t+.6,84)
    lk=look_at(t,[(0,(0,0)),(.7,(.9,-.1)),(1.5,(-.8,0)),(2.2,(1,0)),(3.0,(.5,.1)),(3.7,(0,0)),(4.3,(-.8,0)),(5.2,(0,.2)),(QA-.25,(0,-.9)),(QB,(.8,-.3)),(S(6)-.15,(0,0)),(S(10)-.1,(.2,-.4)),(S(13)-.1,(-1,-.3)),(S(13)+.15,(1,-.3)),(S(14)+.05,(-1,.5)),(S(14)+.35,(1,.5)),(S(14)+1.0,(0,0)),(S(15),(0,0)),(snap2,(-.7,0)),(S(17)+.0,(.9,0)),(S(17)+.65,(-.9,0))])
    e2=back(pr(t,snap1-.02,snap1+.18)) if t>=snap1 else 0;e1=back(pr(t,snap2-.02,snap2+.18)) if t>=snap2 else 0
    mood='fear' if t<snap1+.1 or S(12)<t<snap2 else 'calm'
    hits=[S(9)+.1,S(11)+.1,S(11)+.45];l2=max([flash(t,snap1)]+[flash(t,h+.42,.4) for h in hits]+[flash(t,S(17)+.75)]);l1=max(flash(t,snap2),flash(t,S(17)+.1))
    dk=io(pr(t,S(6)-.1,S(6)+.5))*(1-io(pr(t,S(7)-.1,S(7)+.3)))
    ms=1.05+.10*io(pr(t,0,5.6));mx,my=540,900
    if dk<.98:
        jump=-14*math.sin(PI*pr(t,snap1,snap1+.22))-14*math.sin(PI*pr(t,snap2,snap2+.22)) if t>8 else 0
        man(c,mx,my+jump,ms,t,lk,blink(t,[2.0,5.0,QA+1.2,S(12)-.2,S(16)]),mood,e1,e2,l1,l2,.05*lk[0] if t>11 else 0,io(pr(t,S(15),S(15)+.3))*(t<snap2) if t>S(15) else 0,max(io(pr(t,S(5)-.1,S(5)+.2))*(t<S(6))*(t<QA-.3 or t>ARR-.06),io(pr(t,S(7),S(7)+.3))*(t<snap1)))
        for h in hits:
            k=pr(t,h,h+.45);ring(c,1500,820,lerp(330,760,k),(1-pr(t,h+.4,h+.6))*pr(t,h,h+.08),PI,.42,12)
        # one ear: could be from anywhere
        for i,(gx,gy,t0) in enumerate(((180,700,S(13)-.05),(900,660,S(13)+.2),(170,1230,S(14)+.1),(910,1230,S(14)+.4))):
            a=pr(t,t0,t0+.15)*(1-pr(t,E(14)+.1,E(14)+.35))
            if a:q_mark(c,gx,gy,a,back(pr(t,t0,t0+.25)),t+i)
        if S(5)-.45<t<S(5)+.95:                          # "you": the viewer's own hand comes in
            k=back(pr(t,S(5)-.45,S(5)))-1.6*io(pr(t,S(5)+.5,S(5)+.95));ear(c,lerp(1000,800,k)-55,lerp(1700,1190,k)-20,1.1,1,.3);hand(c,lerp(1000,800,k),lerp(1700,1190,k),1.15,1,.05*math.sin(t*9))
        for t0,sn,sd in((S(7)-.05,snap1,1),(S(15)+.05,snap2,-1)):
            r=reach(t,t0,sn,sd,mx+sd*(164*ms),my-14*ms)
            if r:
                if t<sn:ear(c,r[0],r[1],ms,sd,.25)
                hand(c,r[0]+sd*62,r[1]+30,1.1,sd)
        for sn in(snap1,snap2):
            sd=1 if sn==snap1 else -1;k=pr(t,sn,sn+.5)
            if 0<k<1:ring(c,mx+sd*200*ms,my-14,40+190*k,(1-k),None,PI,8)
    if QA-.35<t<S(6)+.1:                                 # the Why? question: its hook IS the ear he is missing
        dm=io(pr(t,QA-.35,QA-.05))*(1-io(pr(t,QB,ARR)));c.set_source_rgba(*C('0a0a0a'),.66*dm);c.paint()
        k=io(pr(t,QB-.02,ARR));d=pr(t,QA-.32,QA+.02);ex,ey=mx+194*ms,my+18*ms;u=back(d)
        bx,by=lerp(540,ex,k)+150*math.sin(k*PI),lerp(lerp(-500,780,u),ey,k)-120*math.sin(k*PI)
        kd=io(pr(t,QB-.02,QB+.42));drop=back(pr(t,QA+.1,QA+.32)) if t>QA+.1 else 0
        mark(c,bx,by,lerp(2.35,.60*ms,k),1-pr(t,ARR,ARR+.14),.05*math.sin(t*2.2)*(1-k)-.9*math.sin(k*PI),(0,0),drop*(1-pr(t,QB-.02,QB+.02)),t,drop)
        if 0<kd<1:                                       # the amber dot leaves: it is the sound
            yy=780+126*2.35;px,py=lerp(540,1260,kd),yy-420*math.sin(kd*PI*.6);glow(c,px,py,260,GOLD,.6);dot(c,px,py,lerp(89,34,kd),lerp(89,34,kd),GOLD)
    if dk>0:
        c.set_source_rgba(.008,.02,.03,dk*.985);c.paint();b=blink(t,[S(6)+.75,S(6)+1.05])
        if dk>.7:
            for q in(-1,1):
                ox,oy=mx+q*76*ms,my-30*ms;ell(c,ox,oy,49*ms,max(2,46*ms*b));c.set_source_rgba(.99,.97,.92,(dk-.7)/.3);c.fill()
                if b>.3:dot(c,ox+math.sin(t*5)*18,oy,17,17,HAIR)
    dark(c,540,860,1250,.72)
def topview(c,t,part):
    X,Y,sc=(640,930,.86) if part==1 else (540,800,.9)
    if part==1:
        t0,tl,tr=S(19)+.1,S(19)+1.15,S(21)+.75;LX,LY=165,940
        zz=io(pr(t,S(22)-.1,S(22)+.45))*(1-io(pr(t,S(26)-.35,S(26))))
        c.save();c.translate(540,930);c.scale(1+.5*zz,1+.5*zz);c.translate(-540,-930+90*zz)
        floor(c,0,0,1.02)
        w=io(pr(t,S(18)-.3,E(18)-.05));lx,ly=lerp(420,LX,w),lerp(330,LY,w);ang=lerp(PI*1.15,PI*.5,io(pr(w,.55,1)))
        leotop(c,lx,ly,.8,ang,t,1,1-pr(w,.93,1));mouth=(LX+185,LY-8)
        for i in range(3):                                # wave front crossing to the left ear
            q=t-t0-i*.16;d=X-160*sc-mouth[0]+4
            if q>0:k=q/(tl-t0);ring(c,mouth[0],mouth[1],20+max(d,60)*k,(1-pr(k,1,1.35))*(1 if i==0 else .5),-.15,.7,9)
        hl=flash(t,tl,.9);hr=flash(t,tr,.9)
        if t>S(22):                                       # the race again, slowly
            a0=S(22)+.35;hl=max(hl,flash(t,a0+.35,1.4));hr=max(hr,flash(t,a0+1.25,1.4))
        br=back(pr(t,S(24)+.1,S(24)+.45))*(t<S(28)) if t>S(24)+.1 else 0
        mantop(c,X,Y,sc,hl,hr,br)
        k=pr(t,tl,tr)                                     # the same sound bending round the head
        if 0<k and t<S(22):
            arc=[(X+math.cos(PI-PI*u)*212*sc,Y-math.sin(PI*u)*205*sc) for u in np.linspace(0,io(k),30)]
            if k>.03:
                c.new_path();[c.line_to(*p) for p in arc];c.set_dash([4,22]);c.set_line_cap(1);c.set_line_width(10);c.set_source_rgba(*GOLD,.85);c.stroke();c.set_dash([])
                glow(c,*arc[-1],90,GOLD,.9);dot(c,*arc[-1],19,19,GOLD);dot(c,arc[-1][0]-5,arc[-1][1]-6,6,6,CREAM)
        c.restore()
        a=pr(t,S(19)-.1,S(19)+.2)*(1-pr(t,S(22)-.2,S(22)))
        write(c,'ఎడమ',X-165,Y+165,44,a);write(c,'కుడి',X+165,Y+165,44,a*pr(t,S(21),S(21)+.3))
        if S(22)<t<S(26)+.2:                              # how late: the strip is 1/1000 s
            a=back(pr(t,S(22)+.05,S(22)+.4))*(1-pr(t,S(26)-.1,S(26)+.2));y=1370;c.save();c.translate(540,y);c.scale(max(a,.01),max(a,.01));c.translate(-540,-y)
            c.new_path();x0,x1=200,880;c.rectangle(x0-50,y-96,x1-x0+100,216);cut(c,C('12303d'),1.4,.25);c.rectangle(x0,y-16,x1-x0,32);cut(c,C('2c5a68'),.2,.2)
            g=x0+(x1-x0)*.66*io(pr(t,S(22)+.7,S(22)+1.6));c.rectangle(x0,y-16,max(1,g-x0),32);cut(c,GOLD,0,.0);glow(c,g,y,80,GOLD,.8)
            for xx,on in((x0,t>S(22)+.7),(x0+(x1-x0)*.66,t>S(22)+1.6)):
                if on:dot(c,xx,y,22,22,CREAM)
            write(c,'ఎడమ చెవి',x0+60,y-58,34,1);write(c,'కుడి చెవి',x0+(x1-x0)*.66,y-58,34,pr(t,S(22)+1.5,S(22)+1.7));write(c,'మొత్తం పట్టీ = సెకనులో వెయ్యో వంతు',540,y+68,36,pr(t,S(23)+.1,S(23)+.4),(196,222,226));c.restore()
        if t>S(25):                                       # brain points left
            k=io(pr(t,S(26)-.05,S(26)+.3))
            if k:
                g=cairo.LinearGradient(X-140,0,60,0);g.add_color_stop_rgba(0,*GOLD,.10*k);g.add_color_stop_rgba(1,*GOLD,.55*k);c.set_operator(cairo.OPERATOR_ADD);c.set_source(g);c.new_path();c.move_to(X-150,Y);c.line_to(-60,Y-260);c.line_to(-60,Y+400);c.close_path();c.fill();c.set_operator(cairo.OPERATOR_OVER);leotop(c,LX,LY,.8+.08*math.sin(PI*pr(t,S(27),S(27)+.4)),ang,t,1,0)
        dark(c,480,950,1300,.6)
    else:
        floor(c,0,0,1.02);LY=1270;fr=S(34)
        leotop(c,X,LY-20*io(pr(t,CUTS[2],S(33))),.78,0,t,1 if t<fr or t>S(36) else .35,1-pr(t,S(32),S(32)+.5))
        gf=io(pr(t,fr,fr+.3))*(1 if t<S(37) else .35)
        if t>S(37):gf=lerp(1,.35,pr(t,S(37),S(37)+.15))
        if t>fr:leotop(c,X,330,.78,PI,t,max(.01,gf*.999),0)
        for t0,sy,d,up in((S(33)-.1,LY-215,-1,-PI/2),(fr+.15,540,1,PI/2)):
            for i in range(3):
                k=(t-t0-i*.16)/.8
                if k>0:ring(c,X,sy,30+(abs(sy-Y)+20)*k*1.0,(1-pr(k,1,1.4))*(1 if i==0 else .5),up,.75,9)
        h=max(flash(t,S(33)+.7,.9),flash(t,fr+.95,.9));mantop(c,X,Y,sc,h,h)
        for yy,t0 in((965,S(33)+.75),(965,fr+1.0)):
            a=pr(t,t0,t0+.12)*(1-pr(t,t0+.75,t0+.95));write(c,'ఒకేసారి',X-255,yy,42,a);write(c,'ఒకేసారి',X+255,yy,42,a)
        for yy,t0 in((555,S(36)),(955,S(37))):
            a=pr(t,t0,t0+.12)
            if a:q_mark(c,X+(0 if yy>900 else 0),yy+30,a,back(pr(t,t0,t0+.25))*1.1,t)
        dark(c,560,930,1300,.6)
def relief(c,t):
    r=io(pr(t,S(30)-.05,S(30)+1.5));z=1.12+.05*pr(t,CUTS[1],CUTS[2]);sc=1.1
    def lw():
        if t>S(30)-.2:k=io(pr(t,S(30)-.2,S(31)+.2));leoside(c,lerp(-380,560,k),1050,1.0,t,1,.25)
    if t<S(31)-.05:woods(c,t,0,z,0,5,(2,lw))
    else:woods(c,t,0,z)
    k=io(pr(t,S(31)-.1,E(31)-.1))
    if t>S(31)-.1:leoface(c,540,lerp(1150,470,k),1.25,t,lerp(.85,.12,k))
    mood='happy' if t<S(30)+.35 else 'calm' if t<S(31)+.5 else 'fear'
    man(c,540,lerp(900,985,k),lerp(sc,1.0,k),t,(0,0) if t<S(31)+.5 else (0,-.7),1,mood,1,1,0,0,.05*math.sin((t-S(28))*4) if mood=='happy' else 0)
    dark(c,540,860,1250,.7-.15*k)
def backhead(c,t):
    woods(c,t,60,1.15,0,4);s=1.25;X,Y=540,860;q=pr(t,snap3,snap3+.5);wob=.06*math.exp(-q*3)*math.sin(q*22) if t>snap3 else 0
    c.save();c.translate(X,Y);c.scale(s,s);c.rotate(wob)
    smooth(c,[(-430,2500),(-420,1400),(-372,700),(-318,420),(-250,318),(-110,262),(0,250),(110,262),(250,318),(318,420),(372,700),(420,1400),(430,2500)]);cut(c,RED,1.8,.22)
    smooth(c,[(-74,120),(-70,270),(0,290),(70,270),(74,120)]);cut(c,SKIND,.5,.05);smooth(c,[(-120,262),(0,226),(120,262),(100,318),(0,300),(-100,318)]);cut(c,REDD,.8,.25)
    gl=io(pr(t,S(42)-.05,S(42)+.2))*(.65+.35*math.sin(t*9));[ear(c,d*166,-10,1+.1*gl,d,gl) for d in(-1,1)]
    smooth(c,[(-184,-60),(-206,-160),(-168,-262),(-60,-318),(60,-312),(172,-256),(206,-150),(184,-20),(160,90),(96,168),(0,182),(-96,168),(-160,90),(-184,-20)]);cut(c,HAIR,1.5,.3)
    for k in range(-3,4):line(c,[(k*14,-250),(k*46,-90),(k*36,110)],5,C('3a3444'),.7)
    slot(c,-28,-20,1.15,1,t,io(pr(t,S(39)-.1,S(39)+.2))*(t<snap3))
    if t>=snap3:
        k=back(pr(t,snap3-.02,snap3+.2));u=max(0,t-S(41)-.06);ear(c,-28+620*u,-20-760*u+2300*u*u,1.15*k,1,flash(t,snap3,.8),9*u)
    c.restore();r=reach(t,S(40)-.15,snap3,1,X-35,Y-25,0,(520,900))
    if r:
        if t<snap3:ear(c,r[0],r[1],1.15*s,1,.25)
        hand(c,r[0]+90,r[1]+36,1.15)
    k=pr(t,snap3,snap3+.5)
    if 0<k<1:ring(c,X,Y-20,50+230*k,1-k,None,PI,8)
    if S(41)-.25<t<S(41)+.5:v=back(pr(t,S(41)-.25,S(41)+.04))-1.5*io(pr(t,S(41)+.12,S(41)+.5));hand(c,lerp(1200,600,v),lerp(1500,850,v),1.15,1,-.35*pr(t,S(41)+.02,S(41)+.1))
    a=pr(t,snap3+.45,snap3+.6)*(1-pr(t,S(41)-.1,S(41)+.05))
    if a:q_mark(c,890,560,a,back(pr(t,snap3+.45,snap3+.7))*1.3,t)
    dark(c,540,860,1250,.72)
def leaf(c,x,y,s,rot,col='3c7a58'):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);smooth(c,[(-30,0),(-10,-15),(18,-12),(34,0),(16,13),(-12,14)]);cut(c,C(col),.6,.3);c.move_to(-26,0);c.line_to(28,0);c.set_line_width(2);c.set_source_rgba(1,1,1,.25);c.stroke();c.restore()
def wave(c,x,y,w,h,f,p,col=GOLD):
    n=70;m=max(2,int(n*p));c.new_path();[c.line_to(x+w*i/n,y-h*f(i/n)) for i in range(m)];c.set_line_width(8);c.set_line_cap(1);c.set_line_join(1);c.set_source_rgb(*col);c.stroke()
WA=lambda u:math.sin(u*38)*(.35+.65*math.sin(u*PI))*(.75+.25*math.sin(u*9));WB=lambda u:math.sin(u*38)*math.sin(u*PI)*(.16+.55*abs(math.sin(u*7.5)))*.8
def along(p,k):
    L=[math.dist(p[i],p[i+1]) for i in range(len(p)-1)];d=k*sum(L)
    for i,l in enumerate(L):
        if d<=l:return lerp(p[i][0],p[i+1][0],d/l),lerp(p[i][1],p[i+1][1],d/l)
        d-=l
    return p[-1]
def closeup(c,t):                                      # the ear itself, seen from his side: front is on the left
    c.set_source_rgb(*C('8f5b3b'));c.paint();z=1+.05*pr(t,CUTS[4],CUTS[5]);c.save();c.translate(540,760);c.scale(z,z);c.translate(-540,-760)
    smooth(c,[(-200,-200),(1300,-200),(1300,2200),(860,2200),(900,1560),(830,1290),(880,900),(800,420),(520,240),(300,330),(250,620),(190,830),(120,640),(60,330),(-200,250)]);cut(c,HAIR,2.4,.2)
    for k in range(6):line(c,[(560+k*95,-40),(850+k*60,420),(960+k*45,1100)],5,C('3a3444'),.6)
    s=6.1;X,Y=372,760;f0=S(43)+.02;p=clamp((t-f0)/1.05)
    f1,f2=S(44)+.15,S(46)+.1;h1,h2=S(45)-.05,S(47)-.05;lit=max(flash(t,h1,.8),flash(t,h2,.8))*.45
    c.save();c.translate(X,Y);c.scale(s,s);smooth(c,[(-12,-58),(18,-84),(56,-74),(70,-34),(58,8),(38,34),(30,66),(6,78),(-12,52)]);cut(c,tuple(lerp(u,v,lit) for u,v in zip(SKIN,GOLD)),.55,.3);folds(c,p,lit,.22);c.restore()
    for i in range(4):                                 # crease lines glow just before each fold
        a=flash(t,f0+i*.26,.4)
        if a:glow(c,[640,600,560,370][i],[420,700,860,780][i],230,GOLD,.45*a)
    L=lambda x,y:(X+x*s,Y+y*s)
    A=[(-120,700),L(26,-8),L(38,-14),L(28,14),L(8,-14),L(3,4)];B=[(1250,640),L(66,-34),L(48,-78),L(10,-72),L(24,-30),L(20,10),L(3,4)]
    for P_,a0,a1 in((A,f1+.7,h1+.35),(B,f2,h2+.35)):
        if a0<t<a1+.15:
            k=pr(t,a0,a1);k=1-(1-k)**1.25
            if k<.45:[ring(c,P_[0][0],P_[0][1],max(5,math.dist(P_[0],along(P_,k))-i*55),.7*(1-i*.3),0 if P_ is A else PI,.35,9) for i in range(3)]
            for i in range(9):q=along(P_,max(0,k-i*.018));dot(c,*q,17-i*1.5,17-i*1.5,GOLD,.5-.05*i)
            q=along(P_,k);glow(c,*q,150,GOLD,.9);dot(c,*q,24,24,GOLD);dot(c,q[0]-6,q[1]-7,7,7,CREAM)
    c.restore()
    for x,h,fn,nm in((285,h1,WA,'ముందు నుంచి'),(795,h2,WB,'వెనక నుంచి')):
        a=pr(t,h-.05,h+.25)
        if a>0:
            u=back(a);c.save();c.translate(x,1360);c.scale(max(u,.01),max(u,.01));c.rectangle(-225,-105,450,210);cut(c,C('12303d'),1.4,.25);write(c,nm,0,-66,40);wave(c,-190,28,380,58,fn,pr(t,h+.1,h+.75));c.restore()
    dark(c,540,860,1350,.62)
def found(c,t):                                        # behind, not in front
    X,Y,sc=540,800,.9;floor(c,0,0,1.02+.05*pr(t,CUTS[5],CUTS[6]));k=io(pr(t,S(50)-.08,S(50)+.22))
    if k:
        g=cairo.LinearGradient(0,Y+100,0,1750);g.add_color_stop_rgba(0,*GOLD,.08*k);g.add_color_stop_rgba(1,*GOLD,.55*k);c.set_operator(cairo.OPERATOR_ADD);c.set_source(g);c.new_path();c.move_to(X,Y+90);c.line_to(X-330,2000);c.line_to(X+330,2000);c.close_path();c.fill();c.set_operator(cairo.OPERATOR_OVER)
    leotop(c,X,1270,.78+.1*math.sin(PI*pr(t,S(50),S(50)+.4)),0,t,1 if k else .35,0);mantop(c,X,Y,sc,.35+.3*math.sin(t*8),.35+.3*math.sin(t*8),1)
    for yy,a in((555,1-pr(t,S(49)+.05,S(49)+.3)),(955,1-pr(t,S(50)-.1,S(50)+.1))):
        if a>0:q_mark(c,X,yy+30,a,1.1,t)
    dark(c,540,930,1300,.6)
def search(c,t):
    z=1.12+.07*pr(t,CUTS[6],CUTS[7]);woods(c,t,0,z);k=io(pr(t,S(51)-.1,S(52)+.1))
    if k<1:leoface(c,540,lerp(470,1300,k),1.25,t,.12+.8*k)
    st=S(52)+.75;lk=look_at(t,[(0,(0,-.7)),(st,(-1,0)),(st+.55,(1,0)),(S(53)+.05,(-1,.1)),(S(53)+.5,(1,.1)),(S(53)+.95,(0,-1))])
    man(c,540,lerp(985,920,k),lerp(1.,1.12,k),t,lk,blink(t,[st+.42]),'fear',1,1,0,0,.07*lk[0])
    a=pr(t,S(53)-.05,S(53)+.1)
    if a:q_mark(c,890,600,a,back(pr(t,S(53)-.05,S(53)+.2))*1.3,t)
    u=(t-S(53)-.1)/.8
    if u>0:u=min(u,1);leaf(c,560+70*math.sin(u*7)*(1-u*.5),lerp(-60,585,u),1.5,2.2*math.sin(u*6)*(1-u))
    dark(c,540,860,1250,.8)
def treetop(c,t):
    up=io(pr(t,S(54)-.2,S(54)+.4));z=1.08+.08*io(pr(t,S(58),S(59)+.4));run=max(0,t-S(60)-.02);c.save();c.translate(540,900);c.scale(z,z);c.translate(-540,-900)
    c.save();c.translate(0,-520*(1-up)*.35);woods(c,t,20,1.1);c.restore();c.translate(0,-620*(1-up))
    lk=(0,-.95) if t>S(58) else look_at(t,[(0,(-.6,-.2)),(S(55),(.7,-.4)),(S(56),(-.5,-.6))]);fl=max(flash(t,S(57)+1.55,1.3),flash(t,S(58)+.05,.9))
    rx=-1500*run*run*1.6-260*run;mx=540+rx;my=1140-abs(math.sin(run*15))*46*(run>0)
    if mx>-420:man(c,mx,my,.74,t,(-1,-.1) if run else lk,1,'fear' if t>S(58)-.05 else 'calm',1,1,fl,fl,(.12 if run else 0))
    for i in range(7):                                 # dust and leaves behind him
        q=run-i*.05
        if 0<q<.9:leaf(c,470-i*95+80*q,1500-200*math.sin(q*3+i)+260*q*q,1.4,i+q*7,'2f6350')
    sw=math.sin(t*2.6)*4+18*flash(t,S(56),.5)*math.sin(t*34)
    smooth(c,[(1400,560+sw*.3),(900,600+sw),(420,612+sw),(60,585+sw),(-60,560+sw),(60,628+sw),(420,668+sw),(900,682+sw),(1400,720)]);cut(c,C('0f2a36'),2.2,.22)
    leoside(c,590,424+sw,.92,t*.35 if t<S(58) else S(58)*.35,-1,.0)
    r=np.random.default_rng(11)
    for i in range(20):x=r.uniform(-40,1120);leaf(c,x,628+sw+r.uniform(-34,60),r.uniform(1.6,2.6),r.uniform(0,6)+.1*math.sin(t*2+i)+.35*flash(t,S(56),.5)*math.sin(t*30+i),['2c6a55','235846','3c7a58'][i%3])
    for i in range(11):
        u=(t-S(56)+.12-i*.17)/2.1
        if 0<u<1:leaf(c,140+(i*331)%820+70*math.sin(u*6+i),660+u*1000,1.2,u*8+i,['3c7a58','2c6a55'][i%2])
    d0=S(57)+.75
    for q in(-1,1):                                    # the sound comes down to both ears
        k=pr(t,d0,d0+.8)
        if 0<k<1:x,y=lerp(430,540+q*128,io(k)),lerp(640,1130,k*k*.6+k*.4);[dot(c,lerp(430,x,1-j*.05),lerp(640,y,1-j*.05),15-j,15-j,GOLD,.45-.05*j) for j in range(8)];glow(c,x,y,130,GOLD,.9);dot(c,x,y,20,20,GOLD)
    a=pr(t,S(60)+.6,S(60)+.8)
    if a:q_mark(c,250,235,a,back(a)*1.05,t)
    c.restore();dark(c,540,860,1300,.66)
def hpts(n=60):
    p=[(100,200-25*i/6) for i in range(6)]
    for i in range(12):u=i/12;v=1-u;p.append((v**3*100+3*v*v*u*100+3*v*u*u*126.7+u**3*146,v**3*175+3*v*v*u*155+3*v*u*u*151.6+u**3*128.6))
    a0,a1=math.atan2(38.6,46),math.atan2(5.23,-59.77)-2*PI
    return p+[(100+60*math.cos(lerp(a0,a1,i/42)),90+60*math.sin(lerp(a0,a1,i/42))) for i in range(43)]
HP=hpts()
def bang(c,x,y,s,m,t,a=1,drop=1):                      # the Why? mark: m=0 is "?", m=1 is "!"
    c.save();c.translate(x,y);c.scale(s,s);c.translate(-100,-164);n=len(HP)-1;q=[(lerp(p[0],100,m),lerp(p[1],200-200*i/n,m)) for i,p in enumerate(HP)];c.set_line_cap(1);c.set_line_join(1);c.push_group()
    for w,al,o in((86,.07,9),(74,.12,8),(64,.2,6),(60,0,0)):
        c.new_path();[c.line_to(u+o*.6,v+o) for u,v in q];c.set_line_width(w);c.set_source_rgba(*((0,.01,.03,al) if al else (*CREAM,1)));c.stroke()
    c.pop_group_to_source();c.paint_with_alpha(a)
    if drop>0:glow(c,100,290,(160+60*m*abs(math.sin(t*5)))*1.1,GOLD,.6);dot(c,100,290,38*drop,38*drop,GOLD)
    c.restore()
def built(c,t):
    c.set_source_rgb(*C('0e2230'));c.paint();c.save();c.translate(540,700);c.rotate(t*.12)
    for i in range(14):c.rotate(PI/7);c.new_path();c.move_to(0,0);c.line_to(1700,-150);c.line_to(1700,150);c.close_path();c.set_source_rgba(*C('1b3f50'),.75);c.fill()
    c.restore();glow(c,540,700,760,GOLD,.28);t1=S(63)-.12;k=back(pr(t,S(61)-.1,S(61)+.25));m=io(pr(t,t1,t1+.42))
    if m<1:c.push_group();c.save();c.translate(540,690);c.rotate(.05*math.sin(t*3));g=5.0*k*(1-.35*m);ear(c,-28*g,0,g,1,.25+.6*m);c.restore();c.pop_group_to_source();c.paint_with_alpha(1-m)
    if m>0:x1=E(63)-.55;bang(c,540,690,lerp(1.4,2.5,back(pr(t,t1,t1+.45))),back(pr(t,x1,x1+.32)) if t>x1 else 0,t,m,back(pr(t,t1+.3,t1+.5)) if t>t1+.3 else 0)
    r=np.random.default_rng(5)
    for i in range(46):
        u=t-S(61)-r.uniform(0,.35);vx,vy,ro=r.uniform(-520,520),r.uniform(-1500,-700),r.uniform(-6,6);cl=['ffb224','f4f1ea','3f7283','b5412f'][i%4]
        if u>0:
            x,y=540+vx*u,760+vy*u*.8+560*u*u
            if y<2000:c.save();c.translate(x,y);c.rotate(ro*u);c.scale(1,abs(math.cos(u*5+i))+.15);c.rectangle(-17,-11,34,22);cut(c,C(cl),.5,.2);c.restore()
    for i,(a_,b_) in enumerate((('2 చెవులు','ఎడమ, కుడి'),('మడతలు','ముందు, వెనక, పైన'))):
        u=pr(t,S(62)-.05+i*.45,S(62)+.25+i*.45)
        if u>0:
            y=1245+i*112;c.save();c.translate(540-(1-back(u))*900,y);c.rectangle(-420,-46,840,92);cut(c,C('12303d'),1.3,.3);c.rectangle(-420,-46,14,92);c.set_source_rgb(*GOLD);c.fill();write(c,a_,-235,0,46,1,(255,178,36));write(c,b_,150,0,44);c.restore()
def point(c,x,y,s,side):                               # his own hand, one finger pointing outwards
    c.save();c.translate(x,y);c.scale(side*s,s);limb(c,[(330,560),(210,150)],120,RED,1);limb(c,[(212,165),(190,95)],84,SKIN,.8);limb(c,[(170,60),(20,34)],40,SKIN,.8)
    smooth(c,[(120,20),(200,6),(254,50),(250,120),(190,150),(128,120)]);cut(c,SKIN,1,.2)
    for i in range(3):limb(c,[(128+i*8,66+i*30),(186,70+i*28)],32,SKIND,.3)
    c.restore()
import importlib.util as _iu
_s=_iu.spec_from_file_location('cta','/home/claude/why-channel-studio/pipeline/style_v2/cta_card.py');CTA=_iu.module_from_spec(_s);_s.loader.exec_module(CTA);TC=S(64)-.2
def game(c,t):
    if t>=LOOP+.02:frontA(c,0);c.set_source_rgba(.008,.02,.03,1-io(pr(t,LOOP+.02,DUR-.12)));c.paint();return
    woods(c,t,0,1.14);mx,my,ms=540,900,1.12;dk=max(io(pr(t,S(66)-.1,S(66)+.35))*(1-io(pr(t,S(67)-.1,S(67)+.25)))*.97,io(pr(t,S(76)-.1,S(76)+.3)))
    shut=pr(t,S(68)+.1,S(68)+.22)*(1-pr(t,S(72)-.3,S(72)-.18));tl_=0
    for tt_,q in((SN[0],-1),(SN[1],1),(SN[2],-1)):tl_+=q*.09*io(pr(t,tt_+.03,tt_+.16))*(1-io(pr(t,tt_+(.42 if tt_!=SN[2] else 2.),tt_+(.62 if tt_!=SN[2] else 2.3))))
    lk=look_at(t,[(0,(0,0)),(S(64)+.3,(.8,0)),(S(65),(0,0)),(SN[3],(1,0)),(S(75)+.5,(-1,.1)),(S(76)-.3,(1,.1))]);md='happy' if S(72)-.1<t<S(74) else 'fear' if t>S(75) else 'calm'
    le=max(io(pr(t,S(65),S(65)+.3))*(1-pr(t,S(67)-.1,S(67)+.2))*(.6+.25*math.sin(t*6)),flash(t,SN[0]+.03,.5),flash(t,SN[2]+.03,1.2));ri=max(io(pr(t,S(65),S(65)+.3))*(1-pr(t,S(67)-.1,S(67)+.2))*(.6+.25*math.sin(t*6)),flash(t,SN[1]+.03,.5),flash(t,SN[3]+.03,.6))
    bob=8*math.sin(t*9) if md=='happy' else 0;man(c,mx,my+bob,ms,t,lk,1-shut,md,1,1,le,ri,tl_)
    if S(64)-.1<t<S(65)+.5:k=io(pr(t,S(64)-.05,S(64)+.45))-1.3*io(pr(t,S(65)+.05,S(65)+.5));hand(c,lerp(1250,mx+262*ms,k),lerp(1500,my+22+7*math.sin(t*8),k),1.05,1,0,('c98a5c','a86c43','b5412f'))
    for tt_,q in((SN[0],-1),(SN[1],1),(SN[2],-1),(SN[3],1)):
        if tt_==SN[3]:continue
        if tt_-.35<t<tt_+.75:
            k=back(pr(t,tt_-.35,tt_-.05))-1.2*io(pr(t,tt_+.35,tt_+.75));hx,hy=540+q*lerp(760,330,k),700+30*(tt_==SN[2]);hand(c,hx,hy+(10 if t>tt_ else 0),.95,q,.12 if t>tt_ else 0);u=pr(t,tt_,tt_+.4)
            if 0<u<1:
                for i in range(7):a=-PI/2+(i-3)*.42;c.new_path();c.move_to(hx+math.cos(a)*(34+70*u),hy-20+math.sin(a)*(34+70*u));c.line_to(hx+math.cos(a)*(60+110*u),hy-20+math.sin(a)*(60+110*u));c.set_line_width(9);c.set_line_cap(1);c.set_source_rgba(*GOLD,1-u);c.stroke()
                ring(c,hx,hy,60+330*u,1-u,0 if q<0 else PI,.7,9)
    if S(71)-.1<t<S(72)-.1:k=back(pr(t,S(71)-.1,S(71)+.22))-1.3*io(pr(t,S(72)-.45,S(72)-.12));point(c,lerp(300,90,k),lerp(1900,960,k),1.0,1)
    a=pr(t,E(70)-.1,E(70)+.1)*(1-pr(t,S(72)-.35,S(72)-.2))
    if a and t<S(72):c.save();c.translate(540,300-(1-back(a))*160);c.rectangle(-300,-48,600,96);cut(c,C('12303d'),1.3,.3);c.rectangle(-300,-48,14,96);c.set_source_rgb(*GOLD);c.fill();write(c,'ఫ్రెండ్‌కి పంపండి',6,0,48,1);c.restore()
    if S(72)-.1<t<S(74)+.1:                              # ten tries, then the score as a comment
        f=1-pr(t,S(74)-.1,S(74)+.1);n=(t-S(72))/.13
        for i in range(10):
            u=back(pr(t,S(72)-.1+i*.03,S(72)+.12+i*.03));on=n>i and i!=2 and i!=6;x=540+(i-4.5)*84;dot(c,x+2,304,30*u,30*u,(0,.01,.03),.35*f);dot(c,x,300,29*u,29*u,GOLD if on else C('35596a'),f)
            if on:glow(c,x,300,70,GOLD,.35*f)
        u=pr(t,S(73)-.05,S(73)+.2)
        if u>0:
            c.save();c.translate(540,425);c.scale(back(u),back(u));c.push_group();CTA.rrect(c,-150,-52,300,104,40);cut(c,CREAM,1.2,.2);write(c,'8 / 10',-28,0,54,1,(16,34,48));c.translate(98,4);h=1+.14*math.sin(t*12);c.scale(h,h);c.new_path();c.move_to(0,24);c.curve_to(-46,-8,-24,-40,0,-16);c.curve_to(24,-40,46,-8,0,24);c.set_source_rgb(*GOLD);c.fill();c.pop_group_to_source();c.paint_with_alpha(f);c.restore()
    if dk>0:
        c.set_source_rgba(.008,.02,.03,dk*.985);c.paint()
        if t<S(67)+.3:                                   # in the dark only the ears still work
            for q in(-1,1):FDs=1;glow(c,mx+q*196*ms,my-14,240,GOLD,.55*dk);c.push_group();ear(c,mx+q*164*ms,my-14*ms,ms,q,.75);c.pop_group_to_source();c.paint_with_alpha(dk)
        elif t>S(76)-.1:eyes(c,880,930,1.0*back(pr(t,S(76)+.25,S(76)+.5))+.001,pr(t,S(76)+.25,S(76)+.4),.5,84)
    if TC<t<S(66)+.1:CTA.draw(c,t,TC,PLAT,LG,y=CY,t_out=S(66)-.22)
    dark(c,540,860,1250,.72)
CY=300
def shot(c,i,t):
    FD[0]=1. if i>=5 and not (i==10 and t>=LOOP+.02) else 0.
    [lambda:frontA(c,t),lambda:topview(c,t,1),lambda:relief(c,t),lambda:topview(c,t,2),lambda:backhead(c,t),lambda:closeup(c,t),lambda:found(c,t),lambda:search(c,t),lambda:treetop(c,t),lambda:built(c,t),lambda:game(c,t)][i]()
_g=np.random.default_rng(1);GR=cv2.GaussianBlur(_g.normal(0,1,(H//2+40,W//2+40)).astype(np.float32),(0,0),.8);GR=cv2.resize(GR/GR.std(),(W+80,H+80));GR=np.clip(128+GR*9,0,255).astype(np.uint8);GR3=cv2.merge([GR]*3)
CAP=[]
for k,(l,a,b,x) in enumerate(P):
    n=S(k+1) if k+1<len(P) else b+.9;CAP.append((a-.04,min(n-.05,b+.25),J['w'][k]))
CAP.append((QA-.04,QB+.3,QW))
def capw(ws):return sum(label(w,54)[1]-60 for w,_ in ws)+15*(len(ws)-1)
def split(cs):                                         # a long line becomes two or three short captions
    o=[]
    for a,b,ws in cs:
        n=math.ceil(capw(ws)/900);g=[];tot=capw(ws)/n
        for w in ws:
            if not g or (len(g)<n and capw(g[-1]+[w])>min(900,tot*1.12)):g.append([w])
            else:g[-1].append(w)
        for i,x in enumerate(g):o.append((a if i==0 else x[0][1]-.04,b if i+1==len(g) else g[i+1][0][1]-.05,x))
    return o
CAP=split(CAP)
def caption(c,ws,t,y,a,px=54):                         # small caption, the word being spoken in amber
    wd=[label(w,px)[1]-60 for w,_ in ws];g=px*.27;x=540-(sum(wd)+g*(len(wd)-1))/2
    for i,((w,t0),q) in enumerate(zip(ws,wd)):
        on=t>=t0-.03 and (i+1==len(ws) or t<ws[i+1][1]-.03);write(c,w,x+q/2,y,px,a,(255,178,36) if on else (244,241,234));x+=q+g
def frame(t):
    s,c=surf();i=sum(t>=x for x in CUTS);shot(c,i,t)
    near=min(CUTS,key=lambda x:abs(x-t));d=t-near              # torn paper sheet sweeps across each scene change
    if abs(d)<.2:
        y=lerp(-420,H+420,pr(d,-.2,.2));r=np.random.default_rng(int(near*100));h=620
        smooth(c,[(-80,y-h+r.uniform(-30,30))]+[(x,y-h+r.uniform(-34,34)) for x in range(0,W+100,90)]+[(W+80,y+h)]+[(x,y+h+r.uniform(-34,34)) for x in range(W,-100,-90)]);cut(c,C('0c202c'),2.2,.35)
    for a,b,x in CAP:
        if a<=t<b:caption(c,x,t,1545-6*(1-pr(t,a,a+.12)),pr(t,a,a+.1)*(1-pr(t,b-.08,b)))
    s.flush();a=np.ndarray((H,W,4),np.uint8,s.get_data())[...,:3];g=int(t*12);ox,oy=(g*37)%80,(g*53)%80
    a=cv2.addWeighted(a,1,GR3[oy:oy+H,ox:ox+W],.36,-46.1);return a[...,::-1]
if __name__=='__main__':
    if sys.argv[1]=='sheet':
        T=[float(eval(x)) for x in sys.argv[2].split(',')];n=7;w,h=360,640;o=Image.new('RGB',(w*n,h*math.ceil(len(T)/n)))
        for i,t in enumerate(T):o.paste(Image.fromarray(frame(t)).resize((w,h)),(i%n*w,i//n*h))
        o.save('/tmp/sheet.jpg',quality=88)
    else:
        i,n=int(sys.argv[2]),int(sys.argv[3]);N=int(DUR*FPS);a,b=N*i//n,N*(i+1)//n
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','17','-pix_fmt','yuv420p',f'/tmp/{LG}_{PLAT}_{i}.mp4'],stdin=subprocess.PIPE)
        for f in range(a,b):p.stdin.write(np.ascontiguousarray(frame(f/FPS)).tobytes())
        p.stdin.close();sys.exit(p.wait())

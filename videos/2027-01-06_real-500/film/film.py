# python3 film/film.py te yt sheet "A['x']+.3;.." | video      The film: real notes, real footage; drawings only where a camera can't go.
import sys,json,math,os,subprocess,functools,numpy as np,cv2,cairo
from PIL import Image,ImageDraw,ImageFont
LG,PLAT,MODE=sys.argv[1:4];W,H,FPS=1080,1920,30;PI=math.pi;C='/home/claude/real_cache/';ROOT='/home/claude/why-channel-studio/'
sys.path[:0]=['film',ROOT+'pipeline/style_v2'];import anchors,cta_card as CTA
A,J=anchors.load(LG);S=lambda k:J['p'][k][1];E=lambda k:J['p'][k][2];D=A['end']
cl=lambda x,a=0.,b=1.:max(a,min(b,x));pr=lambda t,a,b:cl((t-a)/(b-a));io=lambda p:p*p*(3-2*p);lerp=lambda a,b,k:a+(b-a)*k
_y,_x=np.mgrid[0:H//4,0:W//4].astype(np.float32);VG=1-.34*np.clip((np.hypot((_x/(W/4)-.5)*1.1,(_y/(H/4)-.47))-.30)/.45,0,1)**1.5;VG=cv2.merge([(cv2.resize(VG,(W,H))*255).astype(np.uint8)]*3)
_g=np.random.default_rng(1);GR=[np.dstack([np.clip(128+cv2.resize(cv2.GaussianBlur(_g.normal(0,1,(H//2+8,W//2+8)).astype(np.float32),(0,0),.7),(W+16,H+16))*7,0,255).astype(np.uint8)]*3) for _ in range(6)]
exec(open('film/help_.py').read())
# ---------------------------------------------------------------- pictures
class Clip:
    def __init__(s,f):s.c=cv2.VideoCapture(C+f);s.fps=s.c.get(5);s.n=int(s.c.get(7));s.i=-1;s.im=None
    def raw(s,n):
        n=max(0,min(s.n-1,n))
        if n!=s.i:
            if n<s.i or n>s.i+45:s.c.set(1,n);s.i=n-1
            while s.i<n:
                ok,a=s.c.read();s.i+=1
                if ok:s.im=a
        return s.im
clip=functools.lru_cache(None)(Clip);img=functools.lru_cache(6)(lambda f:cv2.imread(C+f))
@functools.lru_cache(400)
def cached(f,n,cx,cy,z):return cv2.imencode('.jpg',crop(clip(f).raw(n),cx,cy,z),[1,96])[1]
def crop(a,cx,cy,z,dx=0,dy=0):                                    # z=1: full height of the picture; (cx,cy) = centre of the view, 0..1
    h,w=a.shape[:2];ch=h/z;cw=ch*9/16;x=min(max(cx*w,cw/2),w-cw/2);y=min(max(cy*h,ch/2),h-ch/2);s=H/ch
    M=np.float32([[s,0,-(x-cw/2)*s+dx],[0,s,-(y-ch/2)*s+dy]]);return cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def foot(f,t,cx,cy,z):                                            # moving footage; neighbouring frames are blended when slowed
    c=clip(f);x=t*c.fps;return crop(c.raw(int(x)),cx,cy,z)
def zoom(a,z,cx=.5,cy=.5,dx=0,dy=0):M=np.float32([[z,0,cx*W*(1-z)+dx],[0,z,cy*H*(1-z)+dy]]);return cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def grade(a,k=1.,warm=1.,sat=1.10,con=1.08):
    l=np.arange(256)/255.;f=lambda g:np.clip(((l-.5)*con+.49)*k*g*255,0,255).astype(np.uint8);a=cv2.LUT(a,np.dstack([f(2-warm),f(1.),f(warm)]).reshape(1,256,3))
    g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY);return cv2.addWeighted(a,sat,cv2.merge([g]*3),1-sat,0)
sway=lambda t,k=1:(3.2*k*math.sin(t*1.1)+1.6*k*math.sin(t*2.3+1),2.6*k*math.sin(t*.9+2)+1.4*k*math.sin(t*2.7))
def hands(t,z=1.,cx=.57,cy=.5,k=1.):x,y=sway(t);return grade(crop(img('ph33813215.jpg'),cx,cy,z,x,y),k,1.03)
# the thread: one unbroken real shot, played from green to blue
TH=[(4.4,.90),(5,.90),(5.83,.83),(6.67,.72),(7.5,.51),(8.33,.375),(9.17,.25)]
def thread(s,z=1.):
    x=s*30;n=int(x);f=x-n;g=lambda n:cv2.imdecode(cached('uhd.mp4',n,round(float(np.interp(n/30,[a for a,_ in TH],[b for _,b in TH])),4),.5,1.),1);a=g(n)
    if f>.08:a=cv2.addWeighted(a,1-f,g(n+1),f,0)
    return grade(zoom(a,z,.72,.45) if z!=1 else a,1.,1.,1.22)
def edges(s,z=1.):return grade(foot('uhd.mp4',s,float(np.interp(s,[48.55,49.1,49.75],[.52,.36,.24])),.5,z),1.02,1.,1.1)
WM=np.load(C+'wm.npy')
@functools.lru_cache(1)
def platef():return img('plate.png').astype(np.float32)/255
def plate(t,lit,wm,cx,cy,z,spot=(.5,.36)):                         # the note's blank window; lit = lamp behind it, wm = the portrait in the light
    P=platef();a=crop(P,cx,cy,z,*sway(t,.8));o=crop(WM,cx,cy,z,*sway(t,.8)) if wm>0 else None
    dark=a*np.array((1.,.93,.86),np.float32)*.42
    r=np.hypot((_x/(W/4)-spot[0])*.9,(_y/(H/4)-spot[1])*1.25);g=cv2.resize(.50+.72*np.exp(-(r/.42)**2),(W,H))[...,None]
    b=a**1.28*np.array((.60,.90,1.17),np.float32)*1.22*g
    if o is not None:b=b*(1+.22*wm*o[...,None])
    return (np.clip(dark*(1-lit)+b*lit,0,1)*255).astype(np.uint8)
def dim(a,k):return cv2.convertScaleAbs(a,alpha=k)
def mix(a,b,k):return a if k<=0 else b if k>=1 else cv2.addWeighted(a,1-k,b,k,0)
TX=lambda te,en:te if LG=='te' else en
def text(o,s,px,x,y,col=(246,243,236),al=1.,align=0):
    w=lab(s,px,col)[3];blit(o,s,px,col,x+(w/2 if align<0 else -w/2 if align>0 else 0),y,al)
def small(o,s,al=1.,y=1650):text(o,s,28,540,y,(214,212,206),al*.95)
def ill(o,al=1.):small(o,TX('ఉదాహరణ దృశ్యం','illustration'),al)
# ---------------------------------------------------------------- map
IND=json.load(open(ROOT+'videos/2026-11-08_long_golden_sparrow_s1/visuals/pipeline/india_official.json'));mer=lambda la:math.degrees(math.log(math.tan(PI/4+math.radians(la)/2)))
def _fit():
    bb={'Karnataka':(74.05,78.6,11.6,18.45),'Gujarat':(68.15,74.5,20.1,24.7),'Arunachal Pradesh':(91.55,97.4,26.63,29.47),'Tamil Nadu':(76.23,80.35,8.08,13.57),'Rajasthan':(69.48,78.27,23.05,30.2)};X=[];Y=[]
    for k,(a,b,c,d) in bb.items():
        p=np.concatenate([np.array(r) for r in IND[k]]);X+=[(a,p[:,0].min()),(b,p[:,0].max())];Y+=[(mer(c),p[:,1].max()),(mer(d),p[:,1].min())]
    f=lambda q:np.polyfit(*np.array(q).T,1);return f(X),f(Y),max(abs(np.polyval(f(X),np.array(X)[:,0])-np.array(X)[:,1]))
FX,FY,ER=_fit();geo=lambda lo,la:(np.polyval(FX,lo),np.polyval(FY,mer(la)));BEL,AHM=geo(74.50,15.85),geo(72.57,23.02)
@functools.lru_cache(None)
def dust():a=cv2.GaussianBlur(np.random.default_rng(5).normal(0,1,(H,W)).astype(np.float32),(0,0),1.2);return (a/a.std()*2.2)[...,None]
def mapv(t,c,s,pins,hot=None):
    sf=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);k=cairo.Context(sf);k.set_source_rgb(.052,.062,.070);k.paint();k.translate(540,860);k.scale(s,s);k.translate(-c[0],-c[1])
    for n,rs in IND.items():
        for r in rs:
            k.move_to(*r[0]);[k.line_to(*p) for p in r[1:]];k.close_path()
        k.set_source_rgb(*((.36,.27,.12) if n==hot else (.150,.170,.180)));k.fill_preserve();k.set_line_width(1.3/s);k.set_source_rgba(.80,.78,.70,.30);k.stroke()
    k.identity_matrix()
    for (p,a) in pins:
        x,y=540+(p[0]-c[0])*s,860+(p[1]-c[1])*s;u=pr(t,a,a+.25)
        if u>0:
            q=((t-a)*.8)%1;k.set_line_width(4);k.set_source_rgba(1,.70,.14,.7*(1-q));k.new_path();k.arc(x,y,14+62*q,0,7);k.stroke();k.set_source_rgb(1,.70,.14);k.arc(x,y,15*u,0,7);k.fill()
    sf.flush();a=np.ndarray((H,W,4),np.uint8,sf.get_data())[...,:3];return (a+dust()).clip(0,255).astype(np.uint8)
# ---------------------------------------------------------------- news cutting: only what the paper printed, with its name and date
@functools.lru_cache(None)
def serif(px,b=1):
    import glob
    for g in(ROOT+'brand/fonts/**/*Playfair*Bold*.ttf',ROOT+'brand/fonts/**/*Serif*Bold*.ttf','/usr/share/fonts/**/*Serif*Bold*.ttf','/usr/share/fonts/**/DejaVuSerif-Bold.ttf'):
        f=[x for x in glob.glob(g,recursive=True) if 'Telugu' not in x and 'Italic' not in x]
        if f:return ImageFont.truetype(f[0],px)
@functools.lru_cache(None)
def paper(outlet,date,lines,mark):
    w,h=930,250+96*len(lines);n=np.random.default_rng(8).normal(0,1,(h,w)).astype(np.float32);n=cv2.GaussianBlur(n,(0,0),1.1)*7;im=np.dstack([(np.array(228)+n),(np.array(238)+n),(np.array(243)+n)]).clip(0,255).astype(np.uint8);p=Image.fromarray(im[...,::-1].copy());d=ImageDraw.Draw(p)
    d.text((56,48),outlet,font=serif(38),fill=(24,24,26));d.text((w-56,54),date,font=serif(28),fill=(96,94,90),anchor='ra');d.line((56,112,w-56,112),fill=(40,40,42),width=3);box=[]
    for i,l in enumerate(lines):
        d.text((56,146+i*96),l,font=serif(66),fill=(20,20,22))
        if mark in l:x0=56+serif(66).getlength(l[:l.index(mark)]);box=(x0-10,150+i*96,x0+serif(66).getlength(mark)+10,150+i*96+80)
    return np.asarray(p)[...,::-1].copy(),box
def news(o,t,t0,card,tm,y=560,rot=-1.6,t1=1e9):
    im,b=paper(*card);im=im.copy();u=pr(t,tm,tm+.45)
    if u>0:x0,y0,x1,y1=[int(v) for v in b];x1=max(x0+2,int(lerp(x0,x1,io(u))));im[y0:y1,x0:x1]=cv2.multiply(im[y0:y1,x0:x1],np.full_like(im[y0:y1,x0:x1],(95,205,255)),scale=1/255.)
    h,w=im.shape[:2];q=1-(1-pr(t,t0,t0+.38))**3;M=cv2.getRotationMatrix2D((w/2,h/2),rot*(1+1.6*(1-q)),1+.02*pr(t,t0,t0+5));M[:,2]+=(540-w/2,y+(1-q)*1250);m=cv2.warpAffine(np.full((h,w),255,np.uint8),M,(W,H),flags=cv2.INTER_LINEAR);a=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR)
    sh=cv2.resize(cv2.GaussianBlur(cv2.resize(m,(W//4,H//4)),(0,0),7),(W,H));sh=np.roll(sh,18,0);o=cv2.multiply(o,cv2.merge([255-cv2.convertScaleAbs(sh,alpha=.62)]*3),scale=1/255.);k=m[...,None].astype(np.float32)/255;return (o*(1-k)+a*k).astype(np.uint8)
def ticks(o,t,names,times,y=250,t1=1e9):
    for i,(w,a) in enumerate(zip(names,times)):
        if not a<=t<t1:continue
        x=230+290*i;s=pop(t,a);al=pr(t,a,a+.1)
        def d(c):
            c.translate(x+0,y);c.scale(s,s);c.set_source_rgba(0,0,0,.35);CTA.rrect(c,-122,-44,252,102,14);c.fill();c.set_source_rgb(.95,.93,.87);CTA.rrect(c,-126,-52,252,102,14);c.fill();c.set_source_rgb(.10,.50,.33);c.set_line_width(9);c.set_line_cap(1);c.set_line_join(1);u=pr(t,a+.16,a+.36);P=[(-102,0),(-88,16),(-62,-18)];c.move_to(*P[0]);v=min(1,u*2.6);c.line_to(lerp(P[0][0],P[1][0],v),lerp(P[0][1],P[1][1],v));v=cl((u-.38)/.62)
            if v>0:c.line_to(lerp(P[1][0],P[2][0],v),lerp(P[1][1],P[2][1],v))
            c.stroke()
        paint(o,d,y-100,y+110,al);blit2(o,w,44,x+32,y-2,al)
def blit2(o,s,px,x,y,al):
    a,_,_,w=lab(s,px,(30,42,46));h,ww=a.shape[:2];x0,y0=int(x-ww/2),int(y-h/2);r=o[y0:y0+h,x0:x0+ww].astype(np.float32);o[y0:y0+h,x0:x0+ww]=(r*(1-a*al)+np.array((46,42,30),np.float32)*a*al).astype(np.uint8)
NAMES=[TX('వెలుగు','LIGHT'),TX('వంపు','TILT'),TX('స్పర్శ','TOUCH')]
# ---------------------------------------------------------------- inside the paper (drawing)
_xs=np.linspace(0,1,240);PROF=.5+.30*np.sin(_xs*9.2+.6)+.16*np.sin(_xs*21+1.2)+.05*np.sin(_xs*47);PROF=(PROF-PROF.min())/(PROF.max()-PROF.min())   # 0 thin .. 1 thick
def inside(t):
    t0=A['thin'];sf=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(sf);c.set_source_rgb(.045,.050,.058);c.paint();g=io(pr(t,t0-.1,t0+1.1));L=io(pr(t,A['pass_']-.15,A['pass_']+.6));top,base=790,1010
    lg=cairo.RadialGradient(540,1420,20,540,1420,620);lg.add_color_stop_rgba(0,1,.86,.55,.25+.75*L);lg.add_color_stop_rgba(.10,1,.70,.30,.10+.45*L);lg.add_color_stop_rgba(1,1,.5,.1,0);c.set_source(lg);c.rectangle(0,base-60,W,H-base+60);c.fill()
    th=lambda i:lerp(130,46+190*PROF[i],g);X=lambda i:-20+1120*i/239
    if L>0:
        c.set_operator(cairo.OPERATOR_ADD)
        for i in range(0,239,2):
            tr=(1-PROF[i]*g)**2.2*L;a=PI/2;h=560*(.35+.65*tr);gr=cairo.LinearGradient(0,base-th(i),0,base-th(i)-h);gr.add_color_stop_rgba(0,1,.78,.42,.62*tr);gr.add_color_stop_rgba(1,1,.70,.30,0);c.set_source(gr);c.rectangle(X(i),base-th(i)-h,X(2)-X(0)+1,h);c.fill()
        c.set_operator(cairo.OPERATOR_OVER)
    c.move_to(X(0),base);[c.line_to(X(i),base-th(i)) for i in range(240)];c.line_to(X(239),base);c.close_path();gr=cairo.LinearGradient(0,base-240,0,base);gr.add_color_stop_rgb(0,.93,.90,.82);gr.add_color_stop_rgb(1,lerp(.62,.98,L),lerp(.57,.80,L),lerp(.48,.52,L));c.set_source(gr);c.fill_preserve();c.save();c.clip();r=np.random.default_rng(4)
    for _ in range(620):                                          # cotton fibres
        x,y=r.uniform(0,W),r.uniform(base-240,base);a=r.uniform(-.5,.5);l=r.uniform(26,80);c.move_to(x,y);c.curve_to(x+l*.3,y+r.uniform(-14,14),x+l*.6,y+r.uniform(-14,14),x+l*math.cos(a),y+l*math.sin(a));c.set_line_width(r.uniform(1.2,2.6));v=r.uniform(.70,1.);c.set_source_rgba(v,v*.96,v*.86,.5);c.stroke()
    c.restore();sf.flush();o=(np.ndarray((H,W,4),np.uint8,sf.get_data())[...,:3]+dust()).clip(0,255).astype(np.uint8)
    im,ik=int(np.argmin(PROF[60:150]))+60,int(np.argmax(PROF[120:225]))+120
    leader(o,t,t0+.25,(X(im),base-th(im)-150),(X(im),base-th(im)-6),TX('పల్చన','thin'));leader(o,t,A['thick'],(X(ik),base-th(ik)-150),(X(ik),base-th(ik)-6),TX('మందం','thick'));small(o,TX('కాగితం లోపలి దృశ్యం · చిత్రణ','inside the paper · illustration'));return o
# ---------------------------------------------------------------- five raised lines found in the dark
LN=[(560,0),(650,0),(830,1),(1010,2),(1100,2)]
def dark(t):
    o=np.zeros((H,W,3),np.uint8);o[:]=(7,6,6);gs=[A['g1']+.05,A['g1']+.40,A['g2']+.08,A['g3']+.05,A['g3']+.38];al5=pr(t,A['all5'],A['all5']+.2)
    def d(c):
        c.set_line_cap(1)
        for (y,_),a in zip(LN,gs):
            u=pr(t,a,a+.10);v=.42+.58*math.exp(-max(0,t-a)*2.2)+.45*al5
            if u<=0:continue
            for w,k in((76,.05),(52,.09),(36,.16)):c.set_line_width(w);c.set_source_rgba(1,.62,.22,k*u*min(1,v));c.move_to(330,y+44);c.line_to(330+420*u,y+44-96*u);c.stroke()
            c.set_line_width(24);c.set_source_rgba(1,.80,.50,u*min(1,v));c.move_to(330,y+44);c.line_to(330+420*u,y+44-96*u);c.stroke();c.set_line_width(6);c.set_source_rgba(1,.96,.86,u*min(1,v));c.move_to(334,y+37);c.line_to(330+416*u,y+37-95*u);c.stroke()
    paint(o,d,400,1300);return o
# ---------------------------------------------------------------- one frame
FAKE=lambda:img('fake_real.jpg')
def frame(t,cap=True):
    a=A;o=None
    if t<a['light']-.10:o=hands(t,1+.10*io(pr(t,0,a['light'])))
    elif t<a['tilt']-.08:u=pr(t,a['light']-.1,a['tilt']);o=plate(t,io(pr(t,a['light']+.05,a['light']+.9)),0,.46+.06*u,.70,1.12+.08*u)
    elif t<a['edge']-.08:o=thread(lerp(8.7,6.6,pr(t,a['tilt']-.08,a['edge'])),1.04)
    elif t<a['why']-.10:o=edges(lerp(48.75,49.7,pr(t,a['edge']-.08,a['why'])),1.05)
    elif t<a['no']-.08:u=pr(t,a['why']-.1,a['no']);o=grade(foot('shop.mp4',2+(t-a['why']),.80,.46,1.12+.10*u),.92-.18*u,1.02);small(o,TX('ఉదాహరణ దృశ్యం','illustration'))
    elif t<a['date']-.10:o=np.full((H,W,3),(12,11,10),np.uint8);u=pr(t,a['real']-.05,a['date']);o=mix(o,grade(foot('v29614663.mp4',(t-a['no']),.5,.5,1.05+.05*u),.55),io(pr(t,a['real']-.05,a['real']+.6)))
    elif t<a['shop']-.10:
        u=io(pr(t,a['place']-.25,a['place']+1.0));c=(lerp(np.polyval(FX,80.5),BEL[0],u),lerp(np.polyval(FY,mer(22.5)),BEL[1],u));o=mapv(t,c,lerp(1.55,4.6,u),[(BEL,a['place']+.35)],'Karnataka' if t>a['place'] else None);q=1-pr(t,a['shop']-.25,a['shop']-.1)
        text(o,TX('2026 మార్చి 16','16 March 2026'),64,540,300,(255,178,36),pr(t,a['date'],a['date']+.2)*q)
        if t>a['place']+.4:text(o,TX('బెళగావి','Belagavi'),60,540,765,(250,247,240),pr(t,a['place']+.4,a['place']+.6)*q);text(o,TX('కర్ణాటక','Karnataka'),34,540,960,(214,212,206),pr(t,a['place']+.6,a['place']+.8)*q)
    elif t<a['pay']-.08:u=pr(t,a['shop']-.1,a['pay']);o=grade(foot('v29614663.mp4',3+(t-a['shop']),.50,.5,1.08+.12*u),.95,1.03);ill(o)
    elif t<a['susp']-.10:o=grade(foot('p15534764.mp4',.4+(t-a['pay'])*.9,.52,.45,1.35),.92,1.02);ill(o)
    elif t<a['police']-.08:u=pr(t,a['susp']-.1,a['police']);o=grade(crop(img('ph14907337.jpg'),.62-.18*u,.52,1.12+.10*u,*sway(t)),1.0-.15*u,.98)
    elif t<a['ifnot']-.10:
        o=grade(crop(img('ph14907337.jpg'),.42,.52,1.25,*sway(t)),.34);o=cv2.GaussianBlur(o,(0,0),7);o=news(o,t,a['police']-.05,('Deccan Chronicle','18 March 2026',('Belagavi: 495 Fake','Rs 500 Notes Seized,','Four Held'),'495'),a['n495']+.05)
        q=pr(t,a['n495'],a['n495']+.12)
        if q>0:text(o,str(int(495*io(pr(t,a['n495'],a['n495']+1.05)))),170,540,1250,(255,178,36),q);text(o,TX('దొంగ ₹500 నోట్లు','fake ₹500 notes'),46,540,1385,(246,243,236),q)
    elif t<a['bank']-.10:u=pr(t,a['ifnot']-.1,a['bank']);o=grade(foot('shop.mp4',.2+(t-a['ifnot'])*.9,.80,.46,1.22+.08*u),.80-.12*u,.97,.80);ill(o)
    elif t<a['three']-.10:
        u=pr(t,a['bank']-.1,a['three']);z=1.0+.05*u;fk=FAKE()[384:776,8:830];s=cv2.resize(fk,(1010,int(392*1010/822)),interpolation=cv2.INTER_CUBIC);h=s.shape[0];o=cv2.GaussianBlur(cv2.resize(img('ph14907337.jpg')[200:1400,900:1575],(W,H)),(0,0),40);o=cv2.convertScaleAbs(o,alpha=.36);sl=io(pr(t,a['noteX']-.1,a['noteX']+.6));sh=0;st=a['stamp']
        if t>st+.02:sh=math.exp(-(t-st)*14)*math.sin((t-st)*70)*10
        y=int(610+sh);lay=o.copy();cv2.rectangle(lay,(35+8,y+16),(1045+8,y+h+20),(0,0,0),-1);o=mix(o,cv2.GaussianBlur(lay,(0,0),14),.6);o[y:y+h,35:1045]=cv2.convertScaleAbs(s,alpha=.98)
        if t>st-.12:
            k=pr(t,st-.12,st+.02);zz=1+1.6*(1-k)**2
            def d(c):
                c.translate(560,y+h*.52);c.rotate(-.16);c.scale(zz,zz);c.set_source_rgba(.78,.07,.06,.90*k);c.set_line_width(11);CTA.rrect(c,-370,-112,740,224,16);c.stroke();c.set_line_width(4);CTA.rrect(c,-352,-94,704,188,10);c.stroke();c.select_font_face('Archivo Black');c.set_font_size(68)
                for i,w_ in enumerate(('COUNTERFEIT','NOTE')):e=c.text_extents(w_);c.move_to(-e[2]/2-e[0],-20+i*96);c.show_text(w_)
            paint(o,d,y-160,y+h+160)
        o=zoom(o,z,.5,.42);small(o,TX('పాత ₹500 దొంగ నోటు (2016 ముందు)','an old fake ₹500 (before 2016)'),1,1645);text(o,'Photo: Meluha66, Wikimedia Commons, CC BY-SA 3.0',24,540,1692,(190,188,184))
        for i,(k,w_) in enumerate(((a['noteX'],TX('నోటు','the note')),(a['cashX'],TX('డబ్బు','the money')))):
            if t>k:
                x=300+460*i;al=pr(t,k,k+.12);text(o,w_,60,x+34,1290,(246,243,236),al)
                def d(c,x=x,k=k,w_=w_):
                    c.set_line_width(11);c.set_line_cap(1);c.set_source_rgb(.93,.25,.20);v=pr(t,k+.1,k+.3);xx=x+34-lab(w_,60,(246,243,236))[3]/2-52;c.move_to(xx-20,1270);c.line_to(xx-20+40*v,1270+40*v);c.stroke();c.move_to(xx+20,1270);c.line_to(xx+20-40*v,1270+40*v);c.stroke()
                paint(o,d,1230,1350)
    elif t<a['got']-.10:
        k=(a['threeE']-a['three'])/3;i=min(2,int((t-a['three']+.1)/k));o=[lambda:plate(t,1,0,.5,.70,1.15),lambda:thread(7.4-(t-a['three']-k)*1.1,1.05),lambda:edges(49.1+(t-a['three']-2*k)*.3,1.05)][i]()
    elif t<a['one']-.12:
        u=pr(t,a['got']-.1,a['one']);o=hands(t,1.0+.16*u,.57,.52);q=1-pr(t,a['one']-.35,a['one']-.15);pill(o,t,a['take'],a['one']-.15,300,TX('మీ ₹500 నోటు తీయండి','Take out a ₹500 note'),lambda c:(c.set_line_width(7),c.set_source_rgba(1,1,1,.18),c.new_path(),c.arc(0,0,22,0,7),c.stroke(),c.set_source_rgb(1,.70,.14),c.new_path(),c.arc(0,0,22,-PI/2,-PI/2+2*PI*pr(t,a['take']+.3,a['one']-.3)),c.stroke()),46)
    elif t<a['cotton']-.10:
        L=io(pr(t,a['lift']-.1,a['lift']+1.0));v=io(pr(t,a['one'],a['gandhi']));g=io(pr(t,a['gandhi']-.45,a['gandhi']+.75));n=pr(t,a['noink']-.1,a['cotton']);o=plate(t,L,g,lerp(.56,.33,v),lerp(.56,.42,v),lerp(1.0,1.22,v)+.10*g+.12*n,(.5,.38))
        if t>a['gandhi']:small(o,TX('అసలు నోటు · వాటర్‌మార్క్ చిత్రణ','genuine note · watermark illustrated'),pr(t,a['gandhi']+.3,a['gandhi']+.6))
        q=pr(t,a['blank']-.05,a['blank']+.25)*(1-pr(t,a['gandhi']-.7,a['gandhi']-.4))
        if q>0:
            def d(c):
                c.set_line_width(6);c.set_line_cap(1);c.set_source_rgba(1,.96,.86,.95);g_=12*math.sin(t*3)
                for sx in(-1,1):
                    for sy in(-1,1):x,y=540+sx*(330+g_),760+sy*(400+g_);c.move_to(x-sx*70,y);c.line_to(x,y);c.line_to(x,y-sy*70);c.stroke()
            paint(o,d,300,1230,q)
    elif t<a['pulp']-.10:u=pr(t,a['cotton']-.1,a['pulp']);o=grade(foot('v13943181.mp4',2+(t-a['cotton'])*.9,.80-.05*u,.45,1.25+.10*u),1.0,1.03)
    elif t<a['thin']-.12:
        u=pr(t,a['pulp']-.1,a['thin']);b=foot('v37329039.mp4',50.5+(t-a['pulp'])*1.0,.5,.32,1.45+.08*u);g=cv2.cvtColor(b,cv2.COLOR_BGR2GRAY);b=cv2.addWeighted(b,.10,cv2.merge([cv2.convertScaleAbs(g,alpha=x) for x in(.80,.96,1.05)]),.95,0);o=grade(b,1.05,1.0,1.0,1.02);small(o,TX('చేతితో కాగితం తయారీ · ఉదాహరణ','handmade paper · illustration'))
    elif t<a['pic']-.12:o=inside(t)
    elif t<a['two']-.12:u=pr(t,a['pic']-.1,a['two']);o=plate(t,1,1,.33,.40,1.35+.10*u,(.5,.40));small(o,TX('అసలు నోటు · వాటర్‌మార్క్ చిత్రణ','genuine note · watermark illustrated'))
    elif t<a['copy']-.08:
        s=float(np.interp(t,[a['two']-.12,a['thread'],a['green'],a['tiltn'],a['blue']-.08,a['blue']+.35,a['copy']],[9.1,8.95,8.5,8.15,6.55,5.75,5.05]));o=thread(s,1.02+.05*pr(t,a['two'],a['copy']))
        if a['blue']+.1<=t:pill(o,t,a['blue']+.25,a['copy']+9,300,TX('నచ్చిందా? లైక్','Enjoying it? Like'),heart)
    elif t<a['three3']-.10:
        u=pr(t,a['copy']-.1,a['three3']);s=FAKE()
        def half(b,y0):r=cv2.resize(b,(1080,820),interpolation=cv2.INTER_CUBIC);return r
        o=np.full((H,W,3),(14,12,11),np.uint8);z=1.12+.06*u
        for i,(b,l,col) in enumerate(((s[60:370,330:738],TX('అసలు','genuine'),(120,220,160)),(s[440:750,330:738],TX('కాపీ','copy'),(240,110,95)))):
            r=cv2.resize(b,(1080,820),interpolation=cv2.INTER_CUBIC);r=cv2.warpAffine(r,np.float32([[z,0,540*(1-z)],[0,z,410*(1-z)]]),(1080,820));o[130+i*840:130+i*840+820]=grade(r,.95,1.,1.25);yy=130+i*840+76;w_=lab(l,46,col)[3];paint(o,lambda c:(c.set_source_rgba(.05,.05,.06,.90),CTA.rrect(c,40,yy-44,w_+64,88,44),c.fill()),yy-60,yy+60);text(o,l,46,72+w_/2,yy,col)
        text(o,TX('పాత ₹500 (2016 ముందు)','old ₹500 (before 2016)')+'  ·  Photo: Meluha66, Wikimedia Commons, CC BY-SA 3.0',24,540,1836,(200,198,194))
    elif t<a['eyes']+.35:o=dim(edges(48.7+(t-a['three3'])*.25,1.0),1-io(pr(t,a['eyes']-.05,a['eyes']+.35)))
    elif t<a['five']-.08:o=dark(t)
    elif t<a['only']-.12:
        o=edges(float(np.interp(t,[a['five']-.08,a['five']+.5,a['only']],[48.95,49.2,49.74])),1.0);f=1-pr(t,a['five']-.08,a['five']+.25);o=cv2.addWeighted(o,1,np.full_like(o,(120,200,255)),.45*f,0) if f>0 else o
        if t<a['blind']+.0:text(o,TX('5 గీతలు = ₹500','5 lines = ₹500'),70,540,330,(250,247,240),pr(t,a['five'],a['five']+.15)*(1-pr(t,a['blind']-.15,a['blind'])))
    elif t<a['ahm']-.10:u=pr(t,a['only']-.1,a['ahm']);o=grade(crop(img('ph6484708.jpg'),.52,.45,1.05+.12*u,*sway(t)),.92-.30*pr(t,a['noo']-.05,a['noo']+.2))
    elif t<a['thats']-.10:
        o=cv2.GaussianBlur(grade(crop(img('ph6484708.jpg'),.52,.45,1.3,*sway(t)),.30),(0,0),7);o=news(o,t,a['ahm']-.05,('ThePrint','19 March 2026',('Fake notes with face','value of Rs 2.38 crore','seized in Ahmedabad,','7 held'),'Ahmedabad'),a['ahm']+.7,430,1.3);q=pr(t,a['paper'],a['paper']+.15)
        if q>0:text(o,TX('పోలీసుల ప్రకారం','According to police'),36,540,1180,(214,212,206),q);text(o,TX('దారం ముందే ఉన్న కాగితం','paper with the thread already in it'),50,540,1258,(255,178,36),q)
    elif t<a['stat']-.10:
        k=(a['stat']-a['thats'])/3;i=min(2,int((t-a['thats']+.1)/k));o=[lambda:plate(t,1,1,.36,.42,1.15),lambda:thread(6.6-(t-a['thats']-k)*.9,1.05),lambda:edges(49.0+(t-a['thats']-2*k)*.35,1.05)][i]();ticks(o,t,NAMES,[a['thats']+.0+j*k for j in range(3)])
    elif t<a['so']-.12:
        u=pr(t,a['stat']-.1,a['so']);o=grade(foot('p15534571.mp4',.3+(t-a['stat'])*1.0,.5,.5,1.05),.66);q=pr(t,a['stat']+.1,a['stat']+.35);v=int(141907*(1-(1-pr(t,a['stat']+.5,a['lakh']+.6))**2.4))
        def d(c):c.set_source_rgba(.05,.05,.06,.86);CTA.rrect(c,110,560,820,360,34);c.fill()
        paint(o,d,540,940,q);text(o,TX('బ్యాంకుల్లో దొరికిన దొంగ ₹500 నోట్లు','fake ₹500 notes found by banks'),38,520,625,(246,243,236),q);text(o,rupee(v),136,520,748,(255,178,36),q);text(o,TX('2025-26 · మూలం: RBI వార్షిక నివేదిక, Table VIII.8','2025-26 · Source: RBI Annual Report, Table VIII.8'),26,520,870,(205,205,205),q)
    elif t<a['notd']-.10:u=pr(t,a['so']-.1,a['notd']);o=plate(t,io(pr(t,a['so'],a['so']+1.2)),io(pr(t,a['so']+.8,a['so']+2.0)),.36,.42,1.05+.12*u);small(o,TX('అసలు నోటు · వాటర్‌మార్క్ చిత్రణ','genuine note · watermark illustrated'))
    elif t<a['pass3']-.12:u=pr(t,a['notd']-.1,a['pass3']);o=grade(foot('shop.mp4',.3+pr(t,a['notd']-.1,a['pass3'])*3.9,.80,.46,1.12+.12*u),.88+.16*u,1.05,1.12);ill(o)
    elif t<a['unsure']-.10:
        u=pr(t,a['pass3']-.1,a['unsure']);o=grade(crop(img('ph6484708.jpg'),.52,.45,1.0+.12*u,*sway(t)),.86);k=(a['pass3E']-a['pass3'])/3;ticks(o,t,NAMES,[a['pass3']+j*k for j in range(3)])
        pill(o,t,a['comm']-.05,a['share']-.05,1340,TX('మీ నోటు పాసైందా?','Did your note pass?'),bubble);pill(o,t,a['share'],a['unsure']-.12,1340,TX('షాపు నడిపే ఫ్రెండ్‌కి పంపండి','Send it to a friend with a shop'),plane)
    else:
        u=io(pr(t,a['unsure']-.1,D-.04));o=hands(t if t<D-1.2 else lerp(D-1.2,0,0) if 0 else t,1+.16*(1-u));k=pr(t,a['again'],a['again']+.5)*(1-pr(t,D-.5,D-.05))
        if k>0:glow(o,560,1150,520,520,.42*k,(70,170,255))
    q0=a['blind']+.15
    if q0<=t<a['only']+.55:paint(o,lambda c:CTA.draw(c,t,q0,PLAT,LG,290,min(a['only']-.05,q0+3.6)),120,720)
    i=int(t*12);o=cv2.multiply(o,VG,scale=1/255.);ox,oy=(i*7)%16,(i*5)%16;o=cv2.addWeighted(o,1,GR[i%6][oy:oy+H,ox:ox+W],.30,-38.4)
    if cap:caption(o,t)
    return o
if __name__=='__main__':
    if MODE=='sheet':
        L=[]
        for x in sys.argv[4].strip(';').split(';'):t=eval(x);L.append(cv2.resize(frame(t),(270,480),interpolation=cv2.INTER_AREA));cv2.putText(L[-1],x.strip()[:26],(4,14),0,.38,(255,255,255),1)
        n=9
        while len(L)%n:L.append(np.zeros_like(L[0]))
        cv2.imwrite('/tmp/s.jpg',np.vstack([np.hstack(L[i:i+n]) for i in range(0,len(L),n)]))
    elif MODE=='video':
        out=f'/tmp/raju/pic_{LG}_{PLAT}.mp4';P=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for i in range(int(D*FPS)):P.stdin.write(frame(i/FPS).tobytes())
        P.stdin.close();P.wait();print(out,D)

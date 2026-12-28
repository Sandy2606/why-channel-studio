# The edit: python3 film/comp.py te yt sheet t1,t2,.. | python3 film/comp.py te yt video [end]
import sys,json,math,os,subprocess,functools,numpy as np,cv2,cairo
from PIL import Image,ImageDraw,ImageFont
LG,PLAT,MODE=sys.argv[1:4];W,H,FPS=1080,1920,24;PI=math.pi
sys.path[:0]=['film','../../pipeline/style_v2'];import cuts,cta_card as CTA
A,SHOTS,J=cuts.load(LG);S=lambda k:J['p'][k][1];E=lambda k:J['p'][k][2]
C2,CZ,CD,CO,CR=(A[k] for k in('C2','CZ','CD','CO','CR'));BW=A['BW']
cl=lambda x,a=0.,b=1.:max(a,min(b,x));pr=lambda t,a,b:cl((t-a)/(b-a));io=lambda p:p*p*(3-2*p);lerp=lambda a,b,k:a+(b-a)*k
@functools.lru_cache(None)
def mp(k):
    if k in('shop1','shop2','desk','opp','raju'):return json.load(open(f'film/v1/map_te_{k}.json'))
    f=f'film/clips/{k}.json';m=json.load(open(f)) if os.path.exists(f) else None
    if m and all(os.path.exists(x[1]) for x in m):return m
    import glob;g=sorted(glob.glob(f'/tmp/raju/test_{k}_?.png'));d=dict(sniff=1,nod=1.25,feel=.85,rcopy=2.4,rthink=1.45,laugh=1.35,rsad=1.4,rjam=1.7,phone=4.1,shuffle=1.4,fan=.9,pile=.95,peek=.6,rdraw=1.4,relief=1.,hold=2.75,light=.1,photo=1.75,thread=3.1,two=2.1,three=.7,lady=2.4,ladysmile=.9,touch=3.2,mark=.9)[k];print('draft pictures for',k);return [[d*i/3.,x] for i,x in enumerate(g)]
_y,_x=np.mgrid[0:H//4,0:W//4].astype(np.float32);VG=1-.30*np.clip((np.hypot((_x/(W/4)-.5)*1.15,(_y/(H/4)-.47)*1.0)-.32)/.45,0,1)**1.6;VG=cv2.resize(VG,(W,H));VG=(np.dstack([VG]*3)*255).astype(np.uint8)
_r=np.arange(H,dtype=np.float32)[:,None];BAND=cv2.merge([np.repeat((255*(1-.66*np.exp(-((_r-1545)/130)**2))).astype(np.uint8),W,1)]*3);TOPF=cv2.merge([np.repeat((255*np.clip((_r-150)/170,0,1)).astype(np.uint8),W,1)]*3)
_g=np.random.default_rng(1);GR=[np.dstack([np.clip(128+cv2.resize(cv2.GaussianBlur(_g.normal(0,1,(H//2+8,W//2+8)).astype(np.float32),(0,0),.7),(W+16,H+16))*9,0,255).astype(np.uint8)]*3) for _ in range(6)]
@functools.lru_cache(12)
def src(f):                                                       # graded pose: gentle bloom, a little more colour
    a=cv2.imread(f)
    if a.shape[1]<W:a=cv2.resize(a,(W,H),interpolation=cv2.INTER_LANCZOS4);a=cv2.addWeighted(a,1.35,cv2.GaussianBlur(a,(0,0),1.4),-.35,0)
    s=cv2.resize(cv2.subtract(a,(168,168,168)),None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA);b=cv2.addWeighted(cv2.GaussianBlur(s,(0,0),10),.55,cv2.GaussianBlur(s,(0,0),38),.6,0)
    a=cv2.add(a,cv2.resize(b,(a.shape[1],a.shape[0])));h=cv2.cvtColor(a,cv2.COLOR_BGR2HSV);h[...,1]=cv2.LUT(h[...,1],np.clip(np.arange(256)*(1.55 if '/c/t' in f and 'touch' not in f else .99),0,255).astype(np.uint8));return cv2.LUT(cv2.cvtColor(h,cv2.COLOR_HSV2BGR),np.clip(255*(np.arange(256)/255)**.94,0,255).astype(np.uint8))
def pick(k,t):
    f=mp(k)[0][1]
    for a,g in mp(k):
        if a<=t+1e-3:f=g
    return f
def view(a,z,cx,cy,dx=0,dy=0):                                    # z=1 shows the whole picture; (cx,cy) = point (0..1) that stays put
    h,w=a.shape[:2];s=W/w*z;M=np.float32([[s,0,cx*W-cx*w*s+dx],[0,s,cy*H-cy*h*s+dy]]);return cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_AREA if s<.8 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
# where the note's rosette sits in the last shop picture
def proj(p,cam=(0,-20.5,-.2),tg=(0,0,-.75)):
    c=np.array(cam,float);f=np.array(tg,float)-c;f/=np.linalg.norm(f);r=np.array([1.,0,0]);u=np.cross(r,f);d=np.array(p,float)-c;k=50/36*H/(d@f);return W/2+(d@r)*k,H/2-(d@u)*k,k
def ink(s,ox,oy,a=1.):                                            # the note's own lines as a vector drawing: point (ox,oy) of the note at the centre, s px per note unit
    sf=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(sf);C=lambda q:tuple(int(q[i:i+2],16)/255 for i in(0,2,4));c.set_source_rgb(*C('d9cfb2'));c.paint();c.translate(W/2,H/2);c.scale(s,s);c.translate(-ox,-oy);c.set_line_width(1.1)
    R=max(W,H)/s
    for k in range(34):
        u=np.linspace(0,2*PI,1400);X=612+np.cos(u)*(118+50*np.cos(9*u+k*.19))*1.3;Y=210+np.sin(u)*(108+46*np.cos(9*u+k*.19));on=(abs(X-ox)<R)&(abs(Y-oy)<R);c.new_path();pen=False
        for x,y,o in zip(X,Y,on):
            if o:(c.line_to if pen else c.move_to)(x,y);pen=True
            else:pen=False
        c.set_source_rgba(*C('1f6a66' if k%2 else 'b0553a'),lerp(.42,.95,cl((s-2)/12)));c.stroke()
    c.select_font_face('Archivo Black');c.set_font_size(118);e=c.text_extents('500');c.move_to(612-e[2]/2-e[0],210+e[3]/2);c.set_source_rgb(*C('1d4f50'));c.show_text('500');sf.flush();return np.ndarray((H,W,4),np.uint8,sf.get_data())[...,:3].copy()
@functools.lru_cache(2)
def engraved():
    import OpenEXR
    f=OpenEXR.File(f'/tmp/raju/bank_{LG}.exr');ch={k:v.pixels for p in f.parts for k,v in p.channels.items()};L=ch['ViewLayer.Combined'][...,:3]@np.array([.2,.7,.1],np.float32);S2=2;up=lambda a:cv2.resize(np.nan_to_num(a.astype(np.float32),posinf=60),(W*S2,H*S2),interpolation=cv2.INTER_CUBIC)
    L=up(np.clip(L,0,4));L=L/(L+.30);L=np.clip((L-.05)/.70,0,1);L=cv2.createCLAHE(1.6,(6,8)).apply((L*255).astype(np.uint8))/255.
    nx=cv2.GaussianBlur(up(ch['ViewLayer.Normal.X']),(0,0),5);nz=cv2.GaussianBlur(-up(ch['ViewLayer.Normal.Y']),(0,0),5);z=up(np.clip(np.nan_to_num(ch['ViewLayer.Depth.Z'],posinf=60),0,60));yy,xx=np.mgrid[0:H*S2,0:W*S2].astype(np.float32);d=1-L
    def ht(an,per,bow,thr,gn):a=math.radians(an);u=(xx*math.sin(a)+yy*math.cos(a))/S2+bow*(nz*30+nx*22);p=np.abs(((u/per)%1)-.5)*2;w=np.clip((d-thr)*gn,0,.86);return np.clip((p-(1-w))*per*.9+.5,0,1)*(w>.02)
    i=np.maximum(np.maximum(ht(6,8.5,1,.05,.9),ht(-50,8.5,-.8,.55,1.1)),ht(62,8.5,.6,.80,1.5));ed=np.abs(cv2.Laplacian(cv2.GaussianBlur(z,(0,0),1.2),cv2.CV_32F));i=np.maximum(i,np.clip((cv2.dilate(ed,np.ones((3,3)))-.10)*4,0,1));i=cv2.resize(i.astype(np.float32),(W,H),interpolation=cv2.INTER_AREA)[...,None]
    return (np.array((178,207,217),np.float32)*(1-i)+i*np.array((74,66,22),np.float32)).clip(0,255).astype(np.uint8)
# ---------------------------------------------------------------- captions: small, the spoken word in amber
FN='/home/claude/why-channel-studio/brand/fonts/'+('NotoSansTelugu.ttf' if LG=='te' else 'library/English/Inter/Inter[opsz,wght].ttf')
@functools.lru_cache(400)
def lab(s,px,col):
    f=ImageFont.truetype(FN,px,layout_engine=ImageFont.Layout.RAQM)
    try:f.set_variation_by_axes([700,100] if LG=='te' else [28,700])
    except Exception:pass
    w=int(f.getlength(s))+70;h=int(px*2.2);m=Image.new('L',(w,h));ImageDraw.Draw(m).text((w//2,h//2),s,font=f,fill=255,anchor='mm');a=np.asarray(m,np.float32)/255;b=np.clip(cv2.GaussianBlur(a,(0,0),px*.15)*2.1,0,1)*.85;return a[...,None],(a+b*(1-a))[...,None],np.array(col[::-1],np.float32),w-70
def blit(o,s,px,col,x,y,al):
    a,A,c,w=lab(s,px,col);h,ww=a.shape[:2];x0,y0=int(x-ww/2),int(y-h/2);xa,xb=max(0,x0),min(W,x0+ww)
    if xb<=xa:return
    r=o[y0:y0+h,xa:xb].astype(np.float32);q=slice(xa-x0,xb-x0);o[y0:y0+h,xa:xb]=(r*(1-A[:,q]*al)+c*a[:,q]*al).astype(np.uint8)
def capw(ws,px=56):return sum(lab(w,px,(244,241,234))[3] for w,_ in ws)+px*.27*(len(ws)-1)
CAP=[]
for k,(l,a,b,x) in enumerate(J['p']):
    n=S(k+1) if k+1<len(J['p']) else b+.9;ws=J['w'][k];b=min(n-.05,b+.25);m=math.ceil(capw(ws)/790);g=[]
    for w in ws:
        if not g or(len(g)<m and capw(g[-1]+[w])>min(790,capw(ws)/m*1.12)):g.append([w])
        else:g[-1].append(w)
    for i,x in enumerate(g):CAP.append((a-.04 if i==0 else x[0][1]-.04,b if i+1==len(g) else g[i+1][0][1]-.05,x))
@functools.lru_cache(64)
def _pl(tw):
    m=np.zeros((60,W//4),np.float32);cv2.rectangle(m,(int((540-tw/2)/4),24),(int((540+tw/2)/4),36),1.,-1);m=cv2.GaussianBlur(m,(0,0),7);return cv2.resize(m/max(m.max(),1e-6),(W,240))
def shade_(o,y,tw,al):                                            # a soft shadow under the words, never a box
    y0=int(y-120);k=255-cv2.convertScaleAbs(_pl(int(tw)//20*20),alpha=255*.52*al);o[y0:y0+240]=cv2.multiply(o[y0:y0+240],cv2.merge([k]*3),scale=1/255.)
def caption(o,t):
    for a,b,ws in CAP:
        if a<=t<b:
            px=56;y=1610 if C2<=t<CZ+.3 else 1500 if CR<=t<A['sees'] else 1420 if CD<=t<CO else 1545;al=pr(t,a,a+.1)*(1-pr(t,b-.08,b));wd=[lab(w,px,(244,241,234))[3] for w,_ in ws];g=px*.27;tw=sum(wd)+g*(len(wd)-1);x=540-tw/2;shade_(o,y,tw,al)
            for i,((w,t0),q) in enumerate(zip(ws,wd)):on=t>=t0-.03 and(i+1==len(ws) or t<ws[i+1][1]-.03);blit(o,w,px,(255,178,36) if on else (246,243,236),x+q/2,y-6*(1-pr(t,a,a+.12)),al);x+=q+g
# ---------------------------------------------------------------- small graphics on top of the pictures
TX=lambda te,en:te if LG=='te' else en
pop=lambda t,a:1+2.2*(pr(t,a,a+.28)-1)**3+1.2*(pr(t,a,a+.28)-1)**2
def paint(o,fn,y0=0,y1=H,al=1.):                                  # fn(cairo context) blended over rows y0..y1
    sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,y1-y0);c=cairo.Context(sf);c.translate(0,-y0);fn(c);sf.flush();b=np.ndarray((y1-y0,W,4),np.uint8,sf.get_data());m=(255-b[...,3]).astype(np.float32)/255;xs=np.where(b[...,3].any(0))[0]
    if len(xs)==0:return
    x0,x1=xs[0],xs[-1]+1;r=o[y0:y1,x0:x1].astype(np.float32);n=r*m[:,x0:x1,None]+b[:,x0:x1,:3];o[y0:y1,x0:x1]=(r+(n-r)*al).clip(0,255).astype(np.uint8)
def pill(o,t,a,b,y,txt,icon,px=42):
    if not a<=t<b:return
    al=pr(t,a,a+.12)*(1-pr(t,b-.15,b));w=lab(txt,px,(246,243,236))[3];bw=w+150;x0=540-bw/2;dy=26*(1-pop(t,a))
    def d(c):
        c.set_source_rgba(0,0,0,.35);CTA.rrect(c,x0+3,y-44+dy+8,bw,88,44);c.fill();c.set_source_rgb(.075,.075,.085);CTA.rrect(c,x0,y-44+dy,bw,88,44);c.fill();c.set_source_rgba(1,1,1,.10);c.set_line_width(2);CTA.rrect(c,x0,y-44+dy,bw,88,44);c.stroke()
        c.save();c.translate(x0+58,y+dy);k=1+.16*math.sin(PI*pr(t,a+.3,a+.55));c.scale(k,k);icon(c);c.restore()
    paint(o,d,int(y-100),int(y+110),al);blit(o,txt,px,(246,243,236),x0+100+w/2,y+dy-1,al)
def heart(c):c.move_to(0,20);c.curve_to(-34,-4,-22,-28,0,-10);c.curve_to(22,-28,34,-4,0,20);c.set_source_rgb(.96,.27,.33);c.fill()
def bubble(c):CTA.rrect(c,-22,-20,44,32,10);c.set_source_rgb(1,.70,.14);c.fill();c.move_to(-12,10);c.line_to(-14,24);c.line_to(4,10);c.fill();c.set_source_rgb(.08,.08,.09);[(c.arc(x,-4,3.2,0,7),c.fill()) for x in(-10,0,10)]
def plane(c):c.move_to(-22,2);c.line_to(24,-20);c.line_to(8,22);c.line_to(0,6);c.close_path();c.set_source_rgb(1,.70,.14);c.fill()
def leader(o,t,a,p,q,txt,al=1.,px=44):                            # a word with a thin line to the exact place it names
    if t<a:return
    u=io(pr(t,a,a+.3));e=(p[0]+(q[0]-p[0])*u,p[1]+(q[1]-p[1])*u);n=30 if q[1]>p[1] else -34
    def d(c):
        c.set_line_width(4);c.set_source_rgba(0,0,0,.4);c.move_to(p[0]+2,p[1]+n+3);c.line_to(e[0]+2,e[1]+3);c.stroke();c.set_source_rgb(1,.70,.14);c.move_to(p[0],p[1]+n);c.line_to(*e);c.stroke();c.arc(e[0],e[1],9*u,0,7);c.fill()
    paint(o,d,int(min(p[1],q[1])-60),int(max(p[1],q[1])+60),al);blit(o,txt,px,(250,247,240),p[0],p[1],al*pr(t,a,a+.12))
def glow(o,x,y,rx,ry,k,col=(120,200,255)):
    if k<=0:return
    m=np.exp(-(((_x*4-x)/rx)**2+((_y*4-y)/ry)**2));g=cv2.resize((m[...,None]*np.array(col,np.float32)*k).clip(0,255).astype(np.uint8),(W,H));cv2.add(o,g,o)
TAG=[(TX('ఎత్తి','LIFT'),'lifts',230),(TX('వంచి','TILT'),'bends',500),(TX('తాకి','FEEL'),'feels',770)]
def tags(o,t):
    b=A['clook']-.12
    for w,k,x in TAG:
        a=A[k]-.02
        if not a<=t<b:continue
        s=pop(t,a);al=pr(t,a,a+.1)
        def d(c):
            c.translate(x,250);c.rotate(-.05 if x==500 else .035);c.scale(s,s);c.set_source_rgba(0,0,0,.35);CTA.rrect(c,-112,-44,232,102,12);c.fill();c.set_source_rgb(.93,.90,.82);CTA.rrect(c,-116,-52,232,102,12);c.fill();c.set_source_rgb(.10,.50,.33);c.set_line_width(9);c.set_line_cap(1);c.set_line_join(1);u=pr(t,a+.16,a+.36);P=[(-92,0),(-78,16),(-52,-18)]
            c.move_to(*P[0]);v=min(1,u*2.6);c.line_to(lerp(P[0][0],P[1][0],v),lerp(P[0][1],P[1][1],v));v=cl((u-.38)/.62)
            if v>0:c.line_to(lerp(P[1][0],P[2][0],v),lerp(P[1][1],P[2][1],v))
            c.stroke()
        paint(o,d,150,360,al);blit2(o,w,46,x+34,248,al)
def blit2(o,s,px,x,y,al):                                          # dark ink on a paper tag: no shadow
    a,_,_,w=lab(s,px,(30,42,46));h,ww=a.shape[:2];x0,y0=int(x-ww/2),int(y-h/2);r=o[y0:y0+h,x0:x0+ww].astype(np.float32);o[y0:y0+h,x0:x0+ww]=(r*(1-a*al)+np.array((46,42,30),np.float32)*a*al).astype(np.uint8)
@functools.lru_cache(2)
def lightmask():
    g=cv2.cvtColor(cv2.GaussianBlur(cv2.imread(mp('light')[0][1]),(0,0),4),cv2.COLOR_BGR2HSV);hot=np.clip((112-g[...,1].astype(np.float32))/30,0,1)*(g[...,2]>200);n,l,st,_=cv2.connectedComponentsWithStats((hot>.5).astype(np.uint8));keep=np.isin(l,[l[int(H*1.2*.44),int(W*1.2*.5)],l[int(H*1.2*.576),int(W*1.2*.5)]]).astype(np.float32);keep=cv2.dilate(keep,np.ones((5,5)));near=cv2.dilate(keep,cv2.getStructuringElement(2,(141,141)));return (cv2.GaussianBlur(keep,(0,0),3)*255).astype(np.uint8),(cv2.GaussianBlur(near*(1-keep),(0,0),5)*255).astype(np.uint8)
def rupee(n):s=str(n);return s if len(s)<4 else (s[:-5]+',' if len(s)>5 else '')+s[-5:-3]+','+s[-3:]
# ---------------------------------------------------------------- one frame
def opening(sp,t,loc):
    if sp=='shop2':
        X,Y,k=proj((1.62*.82,-2.1-.08,-3.15));z=1.0+.05*io(pr(t,A['rem']-.2,A['remE']))-.03*io(pr(t,A['lq']-.2,A['lq']+.3))+1.6*pr(t,CZ-.05,CZ+.42)**2.2;q=io(pr(t,CZ-.05,CZ+.4));a=view(src(pick('shop2',loc)),z,lerp(.5,X/W,min(1,q*2)),lerp(.6,Y/H,min(1,q*2)),(W/2-X)*q,(H/2-Y)*q)
        if t>CZ+.18:b=ink(k*.82/100*z,612,210);m=io(pr(t,CZ+.18,CZ+.40));a=cv2.addWeighted(a,1-m,b,m,0)
        return a
    if sp=='zoom':
        if t<CZ+1.5:
            X,Y,k=proj((1.62*.82,-2.18,-3.15));s=k*.82/100*2.6*math.exp((t-CZ-.42)*3.4);w=io(pr(t,CZ+.42,CZ+.9));a=ink(s,lerp(612,612+171,w),lerp(210,210-4,w))
            u=pr(t,CZ+.75,CZ+1.5)
            if u>0:
                e=engraved();fk=io(pr(u,.72,1.));fm=np.clip(np.minimum(np.minimum(_x,W/4-1-_x)/46,np.minimum(_y,H/4-1-_y)/80),0,1);fm=cv2.resize(fm,(W,H))[...,None];fm=fm+(1-fm)*fk;e=(e*fm+np.array((178,207,217),np.float32)*(1-fm)).astype(np.uint8);sc=lerp(.10,1.0,io(u)**1.25);b=cv2.warpAffine(e,np.float32([[sc,0,W/2*(1-sc)],[0,sc,H*.45*(1-sc)]]),(W,H),flags=cv2.INTER_AREA,borderValue=(178,207,217));m=np.zeros((H//4,W//4),np.float32);cv2.ellipse(m,(W//8,int(H*.45/4)),(int(W/8*sc*1.5)+1,int(H/8*sc*1.5)+1),0,0,360,1,-1);m=cv2.resize(cv2.GaussianBlur(m,(0,0),6+14*sc),(W,H))[...,None]*min(1,u*5);a=(a*(1-m)+b*m).astype(np.uint8)
        else:a=engraved()
        if t>=CZ+1.5:
            z=1+.05*pr(t,CZ+1.5,CD);a=view(a,z,.5,.4);g=pr(t,BW-.06,BW+.50)
            if g>0:
                b=view(src(f'/tmp/raju/f/bank_{LG}.png'),z,.5,.4);R=2300*io(g)**1.4;cy=573
                if g<1:
                    d=np.hypot(_x*4-540,_y*4-cy);m=np.clip((R-d)/46,0,1);rim=np.clip(1-abs(R-d-20)/52,0,1);m=cv2.resize(m,(W,H))[...,None];rim=cv2.resize(rim,(W,H))[...,None];a=(a*(1-m)+b*m+rim*np.array((36,150,235),np.float32)*.85).clip(0,255).astype(np.uint8)
                else:a=b
        return a
    if sp=='desk':
        st=A['num']+.13;sh=math.exp(-(t-st)*16)*math.sin((t-st)*70)*9 if t>st else 0;return cv2.convertScaleAbs(view(src(pick('desk',loc)),1.015+.035*io(pr(t,CD,CO)),.62,.47,0,sh),alpha=1.14)
    if sp=='opp':return view(src(pick('opp',loc)),1+.10*pr(t,CO,CR)+2.4*pr(t,CR-.38,CR)**2.6,.5,.462)
    w=A['rj'];a=view(src(pick('raju',loc)),1.10-.10*io(pr(t,w-.1,w+.25))+.03*pr(t,w+.25,A['sees']),.5,.42);f=1-pr(t,CR,CR+.17);return cv2.addWeighted(a,1,np.full_like(a,(255,250,205)),.6*f,0) if f>0 else a
def frame(t,cap=True):
    r=[x for x in SHOTS if x['t0']<=t+1e-6][-1];n=r['n'];K=r['keys'];loc=float(np.interp(t,[k[0] for k in K],[k[1] for k in K])) if K else 0;sp=r.get('special');u=pr(t,r['t0'],r['t1']);z=lerp(*r['z'],u);cx,cy=(lerp(a,b,io(u)) for a,b in zip(r['c'],r['c1']))
    if sp in('shop2','zoom','desk','opp','raju'):a=opening(sp,t,loc)
    elif sp=='black':
        q=SHOTS[SHOTS.index(r)-1];k=(1-pr(t,r['t0'],r['t0']+.14))**2;a=np.zeros((H,W,3),np.uint8)
        if k>0:a=cv2.convertScaleAbs(view(src(pick(q['src'],9)),q['z'][1],*q['c']),alpha=k)
    else:
        if n not in('o1','back','memo'):z*=1+.035*(1-pr(t,r['t0'],r['t0']+.22))**2
        for a0,z1,c1 in r.get('punch',()):
            q=io(pr(t,a0,a0+.17));z=lerp(z,z1+.04*pr(t,a0,r['t1']),q);cx,cy=lerp(cx,c1[0],q),lerp(cy,c1[1],q)
        a=src(pick(r['src'],loc))
        if n=='light':
            hot,rim=lightmask();k=.25+1.05*pr(t,r['t0'],r['t0']+.16)-.22*io(pr(t,r['t0']+.16,r['t0']+.6));f=lambda c:max(0,math.sin(PI*pr(t,c,c+.7)))
            p1=f(A['more']+.45)+f(A['more']+1.15);p2=f(A['less']+.15)*1.0+f(A['less']+.8)*.8
            if p1>0:a=cv2.addWeighted(cv2.convertScaleAbs(a,alpha=1-.34*min(1,p1)),1,cv2.merge([cv2.convertScaleAbs(hot,alpha=.62),cv2.convertScaleAbs(hot,alpha=.5),cv2.convertScaleAbs(hot,alpha=.42)]),min(1,p1),0)
            if p2>0:m=cv2.convertScaleAbs(rim,alpha=.62*min(1,p2));a=cv2.multiply(a,cv2.merge([255-m]*3),scale=1/255.)
            a=cv2.convertScaleAbs(a,alpha=min(1.12,k))
            a=view(a,z*(1+.12*(1-pr(t,r['t0'],r['t0']+.7))**3),cx,cy);w=1-pr(t,r['t0'],r['t0']+.30)
            if w>0:a=cv2.addWeighted(a,1,np.full_like(a,(150,215,255)),.55*w*pr(t,r['t0']-.01,r['t0']+.06),0)
        else:a=view(a,z,cx,cy)
        if r['src'] in('thread','two','three','photo'):a=cv2.convertScaleAbs(a,alpha=.86)
        if r.get('memory'):g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY);a=cv2.addWeighted(a,.34,cv2.merge([cv2.convertScaleAbs(g,alpha=.80),cv2.convertScaleAbs(g,alpha=.97),cv2.convertScaleAbs(g,alpha=1.08)]),.70,0)
        if n=='lady':a=cv2.convertScaleAbs(a,alpha=.04+.96*io(pr(t,r['t0'],r['t0']+.5)))
        if n=='fan':
            q=pr(t,A['vis']+.62,A['vis']+1.25)
            if 0<q<1:y=lerp(-150,H+150,q);m=np.exp(-((_y*4-y)/70)**2)*150+np.exp(-((_y*4-y)/260)**2)*60;m=cv2.resize(m,(W,H));a=cv2.add(a,cv2.merge([cv2.convertScaleAbs(m,alpha=1.),cv2.convertScaleAbs(m,alpha=.92),cv2.convertScaleAbs(m,alpha=.55)]))
            k=pr(t,A['mari']-.05,A['mari']+.25)
            if k>0:a=cv2.convertScaleAbs(a,alpha=1-.84*k)
        if n=='phone':
            f=1-pr(t,A['photoE']-.18,A['photoE']+.05)
            if t>=A['photoE']-.18 and f>0:a=cv2.addWeighted(a,1,np.full_like(a,(255,255,255)),.85*f,0)
        if n in('rcopy','clook'):
            for v in((.25,.42),(.58,.75)):
                if v[0]<=loc<v[1]:a=cv2.addWeighted(a,1,np.full_like(a,(255,235,190)),.16*(1-(loc-v[0])/.17),0)
    if n=='light':a=cv2.multiply(a,BAND,scale=1/255.)
    if n=='relief':a=cv2.multiply(a,TOPF,scale=1/255.)
    i=int(t*12);a=cv2.multiply(a,VG,scale=1/255.)
    a=cv2.convertScaleAbs(a,alpha=1+.010*math.sin(i*2.3)+.006*math.sin(i*5.1),beta=0);ox,oy=(i*7)%16,(i*5)%16;a=cv2.addWeighted(a,1,GR[i%6][oy:oy+H,ox:ox+W],.34,-43.5)
    P=lambda x,y:(cx*W+(x-cx*W)*z,cy*H+(y-cy*H)*z);tt=r['t1']
    if n=='shuffle':
        for j,x in enumerate((294,786)):
            q=A['cant']-.08+.12*j
            if t>q:X,Y=P(x,690);blit(a,'?',int(130),(255,178,36),X,Y-10*math.sin(t*5+j*2)+30*(1-pop(t,q)),pr(t,q,q+.1))
    if n=='relief':
        q=1-pr(t,tt-.15,tt);leader(a,t,A['thick']+.35,(700,250),P(760,560),TX('మందం','THICK'),q);leader(a,t,A['thin']+.30,(330,250),P(395,700),TX('పల్చన','THIN'),q)
    if n in('rsad','won'):pill(a,t,A['still']+.55,A['dark']-.08,1340,TX('నచ్చిందా? లైక్','Enjoying it? Like'),heart)
    if n=='touch' and t>A['five']:pill(a,t,A['five']+.02,tt,300,TX('5 గీతలు = ₹500','5 lines = ₹500'),lambda c:(c.set_source_rgb(1,.70,.14),c.set_line_width(5),[(c.move_to(-18+9*k,14),c.line_to(-10+9*k,-14),c.stroke()) for k in range(5)]),50)
    q0=A['finger']+.35
    if q0<=t<A['see']+.75:paint(a,lambda c:CTA.draw(c,t,q0,PLAT,LG,290,A['see']+.40),120,720)
    if n in('c1','c2','c3'):tags(a,t)
    if n=='three':
        d=(A['threeE']-A['three']+.75)/3;k=[A['three']+.02+i*d for i in range(3)];f=lambda i:(.35+.65*(1-pr(t,k[i]+.25,k[i]+d)))*io(pr(t,k[i],k[i]+.2));q=1-pr(t,tt-.12,tt)
        a[:]=cv2.convertScaleAbs(a,alpha=1-.30*pr(t,k[0]-.1,k[0]+.25))
        glow(a,*P(232,880),150,190,f(0)*.34,(170,225,255));X,Y=P(232,880)
        if t>k[0]:blit3(a,X,Y,.75*pr(t,k[0],k[0]+.25))
        glow(a,*P(485,875),70,270,f(1)*.45,(255,170,70));glow(a,*P(985,880),80,170,f(2)*.42,(90,190,255));glow(a,*P(85,880),80,170,f(2)*.42,(90,190,255))
        leader(a,t,k[0],(270,1290),P(232,1010),TX('వాటర్‌మార్క్','watermark'),q);leader(a,t,k[1],(520,430),P(485,655),TX('రంగు మారే దారం','colour-shift thread'),q);leader(a,t,k[2],(760,1290),P(975,960),TX('ఉబ్బెత్తు గీతలు','raised lines'),q)
    if n=='pile':
        q=pr(t,A['nums']+.35,A['nums']+.6);v=int(141907*(1-(1-pr(t,A['nums']+.6,A['cnt']+.35))**2.2))
        if q>0:
            def d(c):c.set_source_rgba(.05,.05,.06,.86);CTA.rrect(c,130,190,780,330,34);c.fill()
            paint(a,d,180,530,q);blit(a,TX('దొరికిన దొంగ ₹500 నోట్లు','fake ₹500 notes caught'),40,(246,243,236),520,250,q);blit(a,rupee(v),124,(255,178,36),520,362,q);blit(a,TX('2025-26 · మూలం: RBI వార్షిక నివేదిక, Table VIII.8','2025-26 · Source: RBI Annual Report, Table VIII.8'),26,(205,205,205),520,474,q)
        pill(a,t,A['cnt']+.55,tt-.05,1340,TX('దుకాణం నడిపే ఫ్రెండ్‌కి పంపండి','Send this to a friend who runs a shop'),plane,38)
    if n=='eyes2':pill(a,t,A['comm']-.05,A['thenE'] if A['thenE']<tt else tt,300,TX('అసలుదా? దొంగదా?','Real or fake?'),bubble)
    if cap:caption(a,t)
    return a
@functools.lru_cache(4)
def qm():
    m=Image.new('L',(300,340));f=ImageFont.truetype('/home/claude/why-channel-studio/brand/fonts/ArchivoBlack.ttf' if os.path.exists('/home/claude/why-channel-studio/brand/fonts/ArchivoBlack.ttf') else FN,260);ImageDraw.Draw(m).text((150,170),'?',font=f,fill=255,anchor='mm');return cv2.GaussianBlur(np.asarray(m,np.float32)/255,(0,0),4)[...,None]
def blit3(o,x,y,al):m=qm()*al;h,w=m.shape[:2];x0,y0=int(x-w/2),int(y-h/2);x1=max(0,x0);r=o[y0:y0+h,x1:x0+w].astype(np.float32);q=m[:,x1-x0:];o[y0:y0+h,x1:x0+w]=(r+(255-r)*q*.8).astype(np.uint8)
if __name__=='__main__':
    if MODE=='sheet':
        T=[float(eval(x)) for x in sys.argv[4].strip(";").split(';')];n=6;o=[cv2.resize(frame(t),(324,576),interpolation=cv2.INTER_AREA) for t in T];o+=[np.zeros_like(o[0])]*(-len(o)%n);cv2.imwrite('/tmp/s.jpg',np.vstack([np.hstack(o[i:i+n]) for i in range(0,len(o),n)]))
    else:
        end=float(sys.argv[4]) if len(sys.argv)>4 else J['dur'];out=f'/tmp/raju/pic_{LG}_{PLAT}.mp4';p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for f in range(int(end*FPS)):p.stdin.write(frame(f/FPS).tobytes())
        p.stdin.close();sys.exit(p.wait())

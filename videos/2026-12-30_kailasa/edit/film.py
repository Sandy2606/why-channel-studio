"""Kailasa Short. python3 film.py te|en [still t1 t2 ...]   env PL=YT|IG
Real photo (Photo A), its uncut-mountain version (hill.py) and the owner's Gemini/Flow clips share one camera, so every change is a sweep, not a cut.
Timing: voice/beats.json + timeline_words_<L>.json when the voice exists; otherwise an estimate from measured speech rate (stills only)."""
import os,sys,json,re,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
HERE=os.path.dirname(os.path.abspath(__file__))+'/';V=HERE+'../';R=V+'../../';K='/home/claude/kw/'
sys.path.insert(0,HERE)
from lines import L as LN
LG=sys.argv[1];TE=LG=='te';PL=os.environ.get('PL','YT');W,H,FPS=1080,1920,24
STILL=[float(x) for x in sys.argv[3:]] if len(sys.argv)>2 and sys.argv[2]=='still' else []
T_=lambda en,te:te if TE else en
ease=lambda u:(lambda x:x*x*(3-2*x))(min(1.,max(0.,u)))
AMB=(74,184,240);CRM=(234,241,244);INK=(10,10,10)
TXT={r[0]:r[1 if TE else 2] for r in LN};HOLD={r[0]:r[3] for r in LN};ORD=[r[0] for r in LN]
# ---- timing
S,E,WORDS={},{},[]
bj=V+'voice/beats.json';REAL=os.path.exists(bj) and LG in json.load(open(bj))
if REAL:
    b=json.load(open(bj))[LG]
    for i,n in enumerate(ORD): S[n]=b['S'][str(i)];E[n]=b['E'][str(i)]
    WORDS=[(w['s'],w['e'],w['w'],ORD[w['g']]) for w in json.load(open(V+f'voice/timeline_words_{LG}.json'))];END=b['end']
else:
    t=.2
    for n in ORD:
        ws=TXT[n].split();S[n]=t;r=13.9 if TE else 16.2
        for w in ws: d=(len(w)+1)/r;WORDS.append((t,t+d*.92,w,n));t+=d
        E[n]=t;t+=.15+HOLD[n]
    END=t+.2
def wd(n,key,end=False):
    for s,e,w,g in WORDS:
        if g==n and key in w: return e if end else s
    raise KeyError((n,key))
c={n:S[n]-.06 for n in ORD};c[1]=0;c[27]=END
# ---- pictures
rd=lambda p:cv2.imread(p)
A=cv2.resize(rd(K+'img/bb57ee73-image.jpg'),(W,H),interpolation=cv2.INTER_AREA);AH=rd(K+'img/bb57ee73-image.jpg')
A2=cv2.resize(rd(K+'img/f3400ad2-image.jpg'),(W,H),interpolation=cv2.INTER_AREA);A0=rd(K+'A0.png')
STM=rd(K+'img/storm.jpg');UC=rd(K+'img/u_court.jpg');UN=rd(K+'img/u_nandi.jpg')
opt=lambda n,fb:rd(K+f'img/{n}.jpg') if os.path.exists(K+f'img/{n}.jpg') else rd(fb)
UP=opt('up','/home/claude/kailasa_research/img/06.jpg');C30=rd(K+'img/cave30.jpg')
class Clip:          # every frame kept as JPEG in memory, so clips can also run backwards
    def __init__(s,n):
        cap=cv2.VideoCapture((K+'new/' if n[0]=='n' else K+'clips/')+n+'.mp4');s.f=[];s.past=n in('n3','n4');s.buf={}
        while 1:
            ok,f=cap.read()
            if not ok:break
            s.f.append(cv2.imencode('.jpg',f,[1,96])[1])
    def at(s,t):
        x=max(0.,min(len(s.f)-1.,t*24));k=int(round(x))
        if k in s.buf:return s.buf[k]
        g=cv2.resize(cv2.imdecode(s.f[k],1),(W,H),interpolation=cv2.INTER_LANCZOS4);bl=cv2.GaussianBlur(g,(0,0),1.6);g=cv2.addWeighted(g,1.5,bl,-.5,0)
        if s.past:g=old(g)
        if len(s.buf)>30:s.buf.clear()
        s.buf[k]=g;return g
def old(im):         # the present-day white building on the far plain does not belong in the 8th century: neighbouring haze over it
    x0,x1,y0,y1=378,500,184,222;p=im[y0:y1,x0-130:x1-130].astype(np.float32);m=np.zeros((y1-y0,x1-x0),np.float32);m[8:-8,14:-14]=1;m=cv2.GaussianBlur(m,(0,0),5)[...,None];im=im.copy();im[y0:y1,x0:x1]=(im[y0:y1,x0:x1]*(1-m)+p*m).astype(np.uint8);return im
P1=old(cv2.resize(rd(K+'img/P1.jpg'),(W,H),interpolation=cv2.INTER_AREA));P2=old(cv2.resize(rd(K+'img/P2.jpg'),(W,H),interpolation=cv2.INTER_AREA))
CL={n:Clip(n) for n in('c4','c5','c6','n1','n2','n3','n4')}
PYR={}
def crop(im,cx,cy,w):          # 9:16 window, w = width in source pixels; big photos are shrunk properly first, so fine carving does not shimmer in a move
    k=1.
    while w*k>1.25*W:k*=.8
    if k<1:
        q=(id(im),round(k,4))
        if q not in PYR:PYR[q]=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
        im=PYR[q];cx,cy,w=cx*k,cy*k,w*k
    h=w*H/W;M=np.float32([[W/w,0,-(cx-w/2)*W/w],[0,W/w,-(cy-h/2)*W/w]]);return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_AREA if w>W else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
def move(im,a,b,u):            # a,b=(cx,cy,w); keeps the window inside the picture
    u=ease(u);p=[a[i]+(b[i]-a[i])*u for i in range(3)];w=min(p[2],im.shape[1],im.shape[0]*W/H);h=w*H/W
    return crop(im,min(im.shape[1]-w/2,max(w/2,p[0])),min(im.shape[0]-h/2,max(h/2,p[1])),w)
def zoom(im,z,cx=.5,cy=.45):
    return cv2.warpAffine(im,np.float32([[z,0,W*cx*(1-z)],[0,z,H*cy*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
mix=lambda a,b,k:a if k<=0 else b if k>=1 else cv2.addWeighted(a,1-k,b,k,0)
dark=lambda im,k:cv2.convertScaleAbs(im,alpha=1-k)
# ---- the sweep: one uneven front with stone dust travels over the frame and changes the state behind it
_n=lambda gx,gy,s:cv2.resize(np.random.default_rng(s).normal(size=(H//gy+3,W//gx+3)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
YY,XX=np.mgrid[0:H,0:W].astype(np.float32)
FR=YY+(XX-540)*.30+_n(230,150,1)*62+_n(60,46,2)*24+_n(14,12,3)*8;DN=np.clip(cv2.GaussianBlur(_n(260,210,5)*.42+_n(110,90,6)*.26+_n(50,42,8)*.10,(0,0),14)+.62,.12,1.1);PUFF=np.array([150,164,174],np.float32)
def sweep(a,b,u,up=False,dust=1.):
    p=-120+(H+420)*ease(u);p=(H+300)-(p+120) if up else p
    d=(FR-p) if up else (p-FR);m=np.clip(d/14+.5,0,1)[...,None]
    o=b.astype(np.float32)*m+a.astype(np.float32)*(1-m)
    q=np.exp(-((d-25)/95)**2)*DN*.78*dust;q=cv2.GaussianBlur(q,(0,0),5)[...,None];return np.clip(o*(1-q)+PUFF*q,0,255).astype(np.uint8)
# ---- temple outline inside the rock, traced from the real photo
g=cv2.cvtColor(A,cv2.COLOR_BGR2GRAY);g_=cv2.createCLAHE(3.,(8,8)).apply(cv2.bilateralFilter(g,11,60,11));g_=cv2.GaussianBlur(g_,(0,0),2.2);ed=cv2.Canny(g_,45,110)
nb,lb,stt,_c=cv2.connectedComponentsWithStats(ed,connectivity=8);keep=np.zeros(nb,np.uint8);keep[1:]=(stt[1:,4]>46)*255;ed=keep[lb].astype(np.float32)
ms=np.zeros((H,W),np.uint8);cv2.fillPoly(ms,[np.array([[430,560],[520,520],[620,550],[665,700],[700,760],[790,900],[850,1040],[890,1090],[930,1180],[1000,1300],[985,1420],[960,1600],[920,1900],[340,1900],[300,1740],[190,1640],[60,1440],[60,1290],[110,1210],[80,1030],[190,930],[330,800],[415,730],[425,640]])],255)
ed*=ms/255.;GL=np.clip(cv2.GaussianBlur(ed,(0,0),.9)*1.25+cv2.GaussianBlur(ed,(0,0),7)*.55+cv2.GaussianBlur(ed,(0,0),26)*.5,0,255)/255.
lum=cv2.createCLAHE(3.5,(10,10)).apply(g).astype(np.float32)/255.;lum=np.clip((lum-.12)/.70,0,1)**1.35
MSK=cv2.GaussianBlur(cv2.erode(ms,np.ones((9,9))).astype(np.float32)/255.,(0,0),9);HALO=cv2.GaussianBlur(ms.astype(np.float32)/255.,(0,0),60)
XR=np.array([72,158,214],np.float32)*(lum[...,None]*.92)+np.array([120,150,160],np.float32)*(lum**4)[...,None]*.4
def ghost(im,k,ymin=0,sweepy=None):      # the real temple seen as light inside the uncut rock
    m=MSK*k;h=HALO*k*.20
    if sweepy is not None: q=np.clip((sweepy-YY)/160,0,1);m=m*q;h=h*q
    if ymin: q=np.clip((YY-ymin)/110,0,1);m=m*q;h=h*q
    f=im.astype(np.float32)*(1-.62*m[...,None])+XR*m[...,None]*.95+np.array([20,90,160],np.float32)*h[...,None];return np.clip(f,0,255).astype(np.uint8)
# ---- type
FD='/tmp/kfonts/';os.makedirs(FD,exist_ok=True);import shutil
FT={'d':HERE+'fonts/WhyTE-SemiBold.ttf' if TE else '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf','m':HERE+'fonts/WhyTE-Medium.ttf' if TE else '/usr/share/fonts/opentype/inter/Inter-Medium.otf'};[shutil.copy(x,FD) for x in FT.values()]
WARM=(226,238,244)   # type system approved on the Varanasi film: warm white, one gold word, soft shadow, no boxes
_tc={}
def tim(s,px,col=CRM):
    k=(s,px,col)
    if k not in _tc:
        f=ImageFont.truetype(FT['d'],px,layout_engine=ImageFont.Layout.RAQM);w=int(f.getlength(s))+8;a,d=f.getmetrics()
        im=Image.new('L',(w,a+d),0);ImageDraw.Draw(im).text((4,0),s,font=f,fill=255);m=np.array(im);y=np.where(m.max(1)>0)[0];m=m[max(0,y[0]-2):y[-1]+3];_tc[k]=(m.astype(np.float32)/255,col)
    return _tc[k]
def blit(im,m,col,x,y,a=1.):
    h,w=m.shape;x,y=int(x),int(y);x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0:return
    q=m[y0-y:y1-y,x0-x:x1-x,None]*a;im[y0:y1,x0:x1]=(im[y0:y1,x0:x1]*(1-q)+np.array(col,np.float32)*q).astype(np.uint8)
def plate(im,x,y,w,h,a=.9,col=INK,r=16):
    m=np.zeros((h,w),np.uint8);cv2.rectangle(m,(r,0),(w-r,h),255,-1);cv2.rectangle(m,(0,r),(w,h-r),255,-1)
    for p in((r,r),(w-r-1,r),(r,h-r-1),(w-r-1,h-r-1)):cv2.circle(m,p,r,255,-1,cv2.LINE_AA)
    blit(im,m.astype(np.float32)/255,col,x,y,a)
def chip(im,s,x,y,px=56,a=1.,col=CRM,bg=INK,anchor='l',bar=True):
    if a<=0:return
    m,cc=tim(s,px,WARM if col==CRM else col);h,w=m.shape;y=y+(int(px*1.5)-h)//2;x=x-w//2 if anchor=='c' else x-w if anchor=='r' else x;x=max(48,min(W-48-w,x))
    pd=int(px*.9);sm=cv2.GaussianBlur(cv2.copyMakeBorder(m,pd,pd,pd,pd,cv2.BORDER_CONSTANT,value=0),(0,0),px*.20);blit(im,np.clip(sm*(2.1 if px<56 else 1.35),0,.8),(12,12,14),x-pd,y-pd+3,a);blit(im,m,cc,x,y,a)
def pop(t,t0,t1=1e9,f=.22): return ease((t-t0)/f)*(1-ease((t-t1+f)/f))
RECON=T_('RECREATION','ఊహాచిత్రం');SMALL=40
def tag(im,s,a=1.): chip(im,s,48,250,SMALL,a*.92,CRM,INK,bar=False)
def spot(im,x,y,t,s=None,a=1.,side='r'):
    p=.5+.5*np.sin(t*5.2);ov=im.copy();cv2.circle(ov,(x,y),int(46+22*p),AMB,5,cv2.LINE_AA);cv2.circle(ov,(x,y),20,AMB,-1,cv2.LINE_AA);cv2.addWeighted(ov,a,im,1-a,0,im)
    if s: chip(im,s,x+90 if side=='r' else x-90,y-50,72,a,anchor='l' if side=='r' else 'r')
# ---- India locator (official outline)
IND=json.load(open(R+'videos/2026-11-08_long_golden_sparrow_s1/visuals/pipeline/india_official.json'));pts=np.vstack([np.array(p) for st in IND.values() for p in st if len(p)>2]);lo,hi=pts.min(0),pts.max(0)
MS=2400/(hi[1]-lo[1]);MAP=np.full((2700,2700,3),(26,23,21),np.uint8);off=np.array([(2700-(hi[0]-lo[0])*MS)/2,150])
for nm,st in IND.items():
    for p in st:
        q=((np.array(p)-lo)*MS+off).round().astype(np.int32);cv2.fillPoly(MAP,[q],(66,78,84) if nm!='Maharashtra' else (70,112,146),cv2.LINE_AA)
for st in IND.values():
    for p in st: cv2.polylines(MAP,[((np.array(p)-lo)*MS+off).round().astype(np.int32)],True,(112,126,132),2,cv2.LINE_AA)
# Ellora 75.18E 20.02N: placed from the outline's own extent (68.1-97.4E, 6.75-37.1N), checked against Maharashtra
mh=np.vstack([np.array(p) for p in IND['Maharashtra']]);ELL=((np.array([mh[:,0].min()+(75.18-72.64)/(80.90-72.64)*np.ptp(mh[:,0]),mh[:,1].min()+(22.03-20.02)/(22.03-15.61)*np.ptp(mh[:,1])])-lo)*MS+off)
# ---- shots
SH=[]
def shot(a,b,f,n): SH.append((a,b,f,n))
# one locked camera: build(f) is the whole story, 0 = untouched hill, 1 = the finished temple (real photo)
def build(f):
    f=min(1.,max(0.,f));B=[(0,.26,'n4',.5,2.35),(.26,.46,'n4',2.95,5.2),(.46,.72,'n3',1.55,3.75),(.72,.95,'n2',.2,5.6)];X=.028
    if f<=.004:return P1
    if f>.95:return mix(CL['n2'].at(5.6),A,ease((f-.95)/.045))
    for i,(a,b,n,p,q) in enumerate(B):
        if f<=b:
            im=CL[n].at(p+(q-p)*(f-a)/(b-a))
            if i==0 and f<.03:im=mix(P1,im,f/.03)
            if i and f-a<X:im=mix(CL[B[i-1][2]].at(B[i-1][4]),im,ease((f-a)/X))
            return im
def warmgrade(im):   # low sun
    return cv2.LUT(im,LUTW)
LUTW=np.stack([np.clip(np.arange(256)*.86,0,255),np.clip(np.arange(256)*.97+1,0,255),np.clip(np.arange(256)*1.06+3,0,255)],1).astype(np.uint8)[None]
# 1 the temple runs backwards into the mountain
k1=wd(1,T_('was','ఒకప్పుడు'))
def s1(t,u):
    z=1.03
    if t<k1-.1:return zoom(A,z)
    return zoom(build(1-ease((t-k1+.1)/(c[2]-.1-k1+.0))),z)
shot(0,c[2],s1,'1')
# 2 the temple was inside all along
k2=wd(2,T_('mountain,','కొండనే'));k2b=wd(2,T_('out','బయటకు'))
def s2(t,u):
    im=zoom(P1,1.03)
    if t>k2-.15:im=ghost(im,.74*pop(t,k2-.15,1e9,.5),0,ease((t-k2+.15)/1.3)*2100)
    if t>k2b-.1:
        q=(t-k2b+.1)/max(.8,c[3]-k2b);im=mix(im,zoom(build(.46+.54*ease(q)),1.03),ease(q/.18))
    return im
shot(c[2],c[3],s2,'2')
k3=wd(3,T_('now','ఇప్పుడు'))
def s3(t,u):
    im=move(UN,(1750,2900,2600),(1900,2450,2100),u).copy();chip(im,T_('Kailasa temple','కైలాస ఆలయం'),W//2,330,96,pop(t,c[3]+.1),AMB,anchor='c');chip(im,T_('Ellora · Cave 16','ఎల్లోరా · 16వ గుహ'),W//2,480,48,pop(t,c[3]+.3),anchor='c');return im
shot(c[3],k3-.05,s3,'3')
def hands(src,ss,sp=1.):
    def f(t,u,a): return zoom(CL[src].at(ss+(t-a)*sp),1.02+.03*u)
    return f
def s3b(t,u): im=hands('c5',0,.62)(t,u,k3-.05).copy();tag(im,RECON);return im
shot(k3-.05,c[4],s3b,'3b')
def smap(t,u):
    w=2500-(2500-820)*ease(u*1.15);cx=1350+(ELL[0]-1350)*ease(u*1.15);cy=1350+(ELL[1]-1350)*ease(u*1.15);im=np.full((H,W,3),(26,23,21),np.uint8);s=W/w
    im=cv2.warpAffine(MAP,np.float32([[s,0,W/2-cx*s],[0,s,H*.42-cy*s]]),(W,H),flags=cv2.INTER_AREA,borderValue=(26,23,21));x,y=W/2+(ELL[0]-cx)*s,H*.42+(ELL[1]-cy)*s
    spot(im,int(x),int(y),t,T_('Ellora','ఎల్లోరా') if u>.35 else None);chip(im,T_('Maharashtra','మహారాష్ట్ర'),W//2,1180,54,pop(t,c[4]+.5),anchor='c');return im
k4=wd(4,T_('time','రాష్ట్రకూట'));k4b=wd(4,T_('chisel','ఉలి'))
shot(c[4],k4-.05,smap,'4map')
def s4(t,u):
    im=warmgrade(zoom(P1,1.16-.10*u,.6,.35)).copy();chip(im,T_('King Krishna I','రాజు కృష్ణుడు'),W//2,330,88,pop(t,k4+.1),AMB,anchor='c');chip(im,T_('Rashtrakuta · about 756-773 CE','రాష్ట్రకూట · దాదాపు క్రీ.శ. 756-773'),W//2,470,46,pop(t,k4+.3),anchor='c');tag(im,RECON);return im
shot(k4-.05,k4b-.05,s4,'4')
k5=wd(5,T_('where','ఎక్కడ'))
def s4b(t,u): im=CL['n1'].at(3.35+(t-k4b+.05)*1.0).copy();tag(im,RECON);return im
shot(k4b-.05,k5-.05,s4b,'4b')
def s5(t,u):
    im=zoom(P1,1.03+.03*u).copy();spot(im,430,1150,t,T_('Bottom?','కింద?'),pop(t,k5));spot(im,640,640,t+.6,T_('Top?','పైన?'),pop(t,k5+.35),'r');return im
shot(k5-.05,c[6],s5,'5')
# 6 start at the bottom: carve, pillars, crash (the pillar clip backwards)
k6=wd(6,T_('pillars','స్తంభాలు'));CR=E[6]+.22;WI=T_('WHAT IF?','ఇలా చేస్తే?')
def s6a(t,u): im=zoom(CL['c4'].at(.05+(t-c[6])*.55),1.03+.03*u).copy();tag(im,WI);return im
def s6b(t,u): im=zoom(CL['c4'].at(8.0+(t-k6)*.55),1+.05*u,.35,.4).copy();tag(im,WI);return im
def shake(im,t,t0,amp=22,dc=.5):
    q=max(0,1-(t-t0)/dc)*amp;return cv2.warpAffine(im,np.float32([[1.03,0,-16+np.sin(t*97)*q],[0,1.03,-28+np.cos(t*83)*q]]),(W,H),borderMode=cv2.BORDER_REFLECT)
def s6c(t,u):
    q=t-CR;im=CL['c4'].at(max(6.05,7.35-q*2.6));im=shake(im,t,CR)
    d=DN*np.clip(q/.18,0,1)*np.clip(1.25-q/1.5,.18,1)*.75;d=np.roll(d,int(-60*q),0)[...,None];im=np.clip(im*(1-d)+PUFF*.8*d,0,255).astype(np.uint8);tag(im,WI);return im
shot(c[6],k6-.05,s6a,'6a');shot(k6-.05,CR,s6b,'6b');shot(CR,c[8],s6c,'6c')
k8=wd(8,T_('time','ఈసారి'));k8b=wd(8,T_('top','పై'));k8c=wd(8,T_('mountain','మీరు'));k8d=wd(8,T_('Carve','చెక్కుతూ'))
shot(c[8],k8-.05,lambda t,u:CL['c4'].at(6.05+2.1*ease(u*1.05)),'8a')
def s8b(t,u):
    im=zoom(P1,1.20-.12*ease((t-k8)/1.4),.6,.30).copy();spot(im,650,600,t,T_('From the top!','పై నుంచి!'),pop(t,k8b));return im
shot(k8-.05,k8c-.05,s8b,'8b')
A2H=rd(K+'img/f3400ad2-image.jpg');LEDGE=np.array([[70,1690],[330,1760],[690,1830],[760,1800],[1010,1700],[1230,1560]],np.float32)
def s8c(t,u):     # carvers standing on uncut rock: their floor is the mountain itself
    w=A2H.shape[1];q=ease(u);cx,cy,ww=650,1560+150*q,1000+60*q;im=crop(A2H,cx,cy,ww).copy();s=W/ww;a=pop(t,k8c+.35)
    if a>0:
        P=((LEDGE-[cx-ww/2,cy-ww*H/W/2])*s);L_=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];n=ease((t-k8c-.35)/.7)*L_[-1];pp=np.array([[np.interp(d,L_,P[:,0]),np.interp(d,L_,P[:,1])] for d in np.linspace(0,n,60)]).round().astype(np.int32);ov=im.copy();cv2.polylines(ov,[pp],False,(10,10,12),11,cv2.LINE_AA);cv2.polylines(ov,[pp],False,AMB,5,cv2.LINE_AA);cv2.addWeighted(ov,.9*a,im,1-.9*a,0,im)
        chip(im,T_('your floor','మీ నేల'),W//2,int(P[2][1])+30,60,a*ease((t-k8c-.8)/.3),AMB,anchor='c')
    tag(im,RECON);return im
shot(k8c-.05,c[9],s8c,'8c')
# 9 three trenches open one after another in the same hill; one gold line runs round the three sides
SC=W/1449.
def soft(p,b=11):
    m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[(np.array(p)*SC).round().astype(np.int32)],255);return cv2.GaussianBlur(m.astype(np.float32)/255.,(0,0),b)
TM=[soft([(-60,860),(300,860),(660,670),(725,720),(690,890),(480,1040),(290,1290),(280,1600),(600,1830),(-60,1880)]),soft([(700,560),(1500,470),(1500,790),(1250,790),(1180,960),(640,920),(725,720)]),soft([(1165,950),(1250,770),(1500,760),(1500,1980),(780,1980),(850,1860),(960,1650),(1175,1150)])]
RIM=[[(-10,1290),(300,1045),(700,727)],[(700,727),(1100,765),(1412,757)],[(1412,757),(1200,1430),(1035,1865)]]
k9=[wd(9,w)-.05 for w in (T_(('deep','trenches','three'),('లోతైన','కందకాలు','తవ్వి')))];k9r=wd(9,T_('free','రాయిని'))
DY=np.clip((YY-520)/900,0,1)*.55+np.clip(_n(120,90,41)*.16+.22,0,.45)
def s9(t,u):
    live=CL['n4'].at(4.2+(t-k9[0])*.9) if t>k9[0]-.1 else None;im=zoom(CL['n4'].at(.7+(t-c[9])*1.05),1.)
    if live is not None:
        o=im.astype(np.float32);L_=live.astype(np.float32);du=np.zeros((H,W),np.float32)
        for m,k0 in zip(TM+[None],k9+[k9r]):
            q=(t-k0)/.75
            if q<=0:continue
            e=np.clip((q*1.45-DY)/.25,0,1)
            if m is not None:e=e*m;du+=4*np.clip(e,0,1)*(1-np.clip(e,0,1))*.0+m*np.sin(np.pi*min(1,q))*DN*.75
            elif q>=1:o=L_;break
            e=e[...,None];o=o*(1-e)+L_*e
        d=np.clip(du,0,.85)[...,None];im=np.clip(o*(1-d)+PUFF*d,0,255).astype(np.uint8)
    im=im.copy()
    for i,R_ in enumerate(RIM):
        q=ease((t-k9[i]-.35)/.6)
        if q<=0:continue
        P=np.array(R_,np.float32)*SC;L_=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];pp=np.array([[np.interp(d_,L_,P[:,0]),np.interp(d_,L_,P[:,1])] for d_ in np.linspace(0,q*L_[-1],40)]).round().astype(np.int32);cv2.polylines(im,[pp],False,(10,10,12),12,cv2.LINE_AA);cv2.polylines(im,[pp],False,AMB,6,cv2.LINE_AA)
        x,y,an=[(60,560,'l'),(790,440,'c'),(1032,1150,'r')][i];chip(im,T_(('1 · 90 m','2 · 50 m','3 · 90 m')[i],('1 · 90 మీ','2 · 50 మీ','3 · 90 మీ')[i]),x,y,62,ease((t-k9[i]-.6)/.25),anchor=an)
    tag(im,RECON);return im
shot(c[9],c[10],s9,'9')
k10=wd(10,T_('ten','పది'))
def s10(t,u):
    im=zoom(CL['n4'].at(5.6+(t-c[10])*.62),1+.05*u,.55,.6).copy();q=ease((t-k10+.35)/.5)
    if q>0:
        im=dark(im,.42*q);n=int(round(10000*ease((t-k10+.25)/1.1)/100.)*100);chip(im,f'{n:,}'+('+' if n>=10000 else ''),W//2,620,190,q if n>=100 else 0,AMB,anchor='c');chip(im,T_('truckloads of rock','లారీల రాయి'),W//2,890,78,pop(t,k10+.25),anchor='c');chip(im,T_('estimate · 10 tonnes a truck','అంచనా · ఒక్కో లారీ 10 టన్నులు'),W//2,1020,42,pop(t,k10+.5)*.9,anchor='c')
    tag(im,RECON);return im
shot(c[10],c[11],s10,'10')
# 11 hero
k11=wd(11,T_('there','అదిగో'));k11a=wd(11,T_('temple','పైన'));k11b=wd(11,T_('still','కింద'))
def s11(t,u):
    if t<k11-.12: im=CL['n1'].at(6.6+(t-c[11])*1.1).copy();tag(im,RECON);return im
    q=t-k11+.12;sp=2.2/max(1.4,k11a-k11)
    im=CL['n3'].at(1.52+q*sp) if q*sp<2.2 else mix(CL['n3'].at(3.72),CL['n2'].at(.1+(q-2.2/sp)*.3),ease((q-2.2/sp)/.35));im=im.copy()
    for tx,k,y in((T_('temple','గుడి'),k11a,640),(T_('mountain','కొండ'),k11b,1210)):
        a=pop(t,k)
        if a>0: chip(im,tx,W-56,y,92,a,AMB if y<900 else CRM,anchor='r')
    a=pop(t,k11b-.1)
    if a>0:
        ov=im.copy();P=((np.array([[70,1330],[420,1480],[700,1560],[1000,1420],[1200,1260]])*W/1440.)).round().astype(np.int32);cv2.polylines(ov,[P],False,(10,10,12),11,cv2.LINE_AA);cv2.polylines(ov,[P],False,AMB,5,cv2.LINE_AA);cv2.addWeighted(ov,.85*a,im,1-.85*a,0,im)
    tag(im,RECON);return im
shot(c[11],c[12],s11,'11')
k12=wd(12,T_('Shall','కొట్టేద్దామా'))
def s12(t,u):
    q=min(1.62,(t-c[12])*.42) if t<k12 else min(1.78,(k12-c[12])*.42+(t-k12)*.22);im=zoom(CL['c5'].at(q),1.03+.10*u,.35,.32).copy();tag(im,RECON);return im
shot(c[12],c[13],s12,'12')
k13=wd(13,T_('leads','నంది'))
def icon_like(im,t,t0):
    a=pop(t,t0,t0+1.5)
    if a>0: plate(im,850,250,150,150,.88*a,INK,30);m=Image.new('L',(400,400),0);d=ImageDraw.Draw(m);d.rounded_rectangle((70,190,130,340),12,fill=255);d.polygon([(150,190),(210,70),(245,70),(255,100),(240,170),(325,170),(345,190),(325,330),(300,345),(150,335)],fill=255);blit(im,cv2.resize(np.array(m),(110,110),interpolation=cv2.INTER_AREA)/255.,AMB,870,268,a)
def s13a(t,u): im=zoom(CL['c5'].at(3.05+(t-c[13])*1.9),1+.03*u).copy();tag(im,RECON);return im
def s13b(t,u):
    im=move(UC,(640,1700,900),(1250,1600,1500),u);im=im.copy();tag(im,T_('REAL · ELLORA','నిజమైన ఫోటో · ఎల్లోరా'));icon_like(im,t,k13+.3);return im
shot(c[13],k13+.45,s13a,'13a');shot(k13+.45,c[14],s13b,'13b')
k14=wd(14,T_('leave','వదిలేయాలో'));k14a=wd(14,T_('and','ఏ',) if not TE else 'కాదు')
shot(c[14],k14a+.1,lambda t,u:move(UN,(2080,3000,1050),(2060,2150,1350),u),'14a');shot(k14a+.1,c[15],lambda t,u:move(AH,(720,1050,900),(720,1250,1080),u),'14b')
k15=[wd(15,T_('While','శిఖరం')),wd(15,T_('bridge','వంతెన')),wd(15,T_('pillars','స్తంభాలు')),wd(15,T_('elephants','ఏనుగులు')),0];k15[4]=(wd(15,'ముందే') if TE else E[15]-.02)
def s15(t,u):
    if t<k15[0]-.1: im=zoom(CL['n2'].at(.05+(t-c[15])*.25),1.05).copy();tag(im,RECON);return im
    for i,(cl,ss,lab) in enumerate((('c5',8.3,T_('BRIDGE','వంతెన')),('c4',8.6,T_('PILLARS','స్తంభాలు')),('c6',9.0,T_('ELEPHANTS','ఏనుగులు')))):
        nx=k15[i+2]-.08
        if k15[i+1]-.08<=t<nx: im=zoom(CL[cl].at(ss+(t-k15[i+1])*.5),1.05).copy();chip(im,lab,W//2,1180,80,1,AMB,anchor='c',bar=False);return im
    im=ghost(zoom(A2,1.),1.0*pop(t,k15[0]),1090,1100+ease((t-k15[0])/1.6)*1000);return im
shot(c[15],c[16],s15,'15')
# 16 labour time-lapse, ends on the real photo
k16=wd(16,T_('ten','పది'));TL=c[17]-c[16]
def s16(t,u):
    q=t-c[16];sw=c[17]-1.5;im=CL['n2'].at(.1+q*(5.55/(sw-c[16]))) if t<sw else mix(CL['n2'].at(5.65),A,ease((t-sw)/.6))
    im=im.copy();a=pop(t,k16,sw+.6);chip(im,T_('10-12 years','10-12 ఏళ్లు'),W//2,330,120,a,AMB,anchor='c');chip(im,T_("estimate · M. K. Dhavalikar",'అంచనా · ఎం.కె. ధవళీకర్'),W//2,510,42,a,anchor='c')
    if t<sw:tag(im,RECON,1-ease((t-sw+.3)/.3))
    return im
shot(c[16],c[17],s16,'16')
k17=wd(17,T_("Don't",'గుడి'));uw=UP.shape[1];us=uw/1280
shot(c[17],k17-.05,lambda t,u:zoom(CL['c6'].at(3.0+(t-c[17])*1.1),1.02+.04*u,.6,.35),'17a')
shot(k17-.05,c[18],lambda t,u:move(UP,(600*us,600*us,300*us),(760*us,520*us,420*us),u),'17b')
k18=wd(18,T_('painted','రంగులు'));k18b=wd(18,T_('Rang','రంగ్'))
def s18(t,u):
    im=move(UC,(2550,1600,1150),(2640,1430,800),u) if t<k18b-.05 else move(UC,(2620,1450,900),(2500,1702,1900),(t-k18b)/2.8);im=im.copy()
    if t>=k18b-.05: chip(im,T_('Rang Mahal','రంగ్ మహల్'),W//2,1130,92,pop(t,k18b),AMB,anchor='c',bar=False)
    elif t>k18-.05: chip(im,T_('old plaster still on the wall','గోడ మీద ఇంకా మిగిలిన పాత పూత'),W//2,300,44,pop(t,k18),anchor='c')
    return im
shot(c[18],c[19],s18,'18')
k19=wd(19,T_('aliens','ఏలియన్స్'))
NIGHT=cv2.LUT(A,np.stack([np.clip(np.arange(256)*.46+10,0,255),np.arange(256)*.30,np.arange(256)*.20],1).astype(np.uint8)[None])
def s19(t,u):     # the claim, shown as a question of light, not as a cartoon
    im=zoom(A,1.10-.06*u,.5,.35);q=ease((t-k19+.35)/.45)
    if q>0:
        im=mix(im,zoom(NIGHT,1.10-.06*u,.5,.35),q);x=480+int(26*np.sin((t-k19)*1.6));b=np.zeros((H,W),np.float32);cv2.fillPoly(b,[np.array([[x-60,-20],[x+60,-20],[x+300,1700],[x-300,1700]])],1.);b=cv2.GaussianBlur(b,(0,0),30)*np.clip(1.1-YY/1750,0,1)*q;lit=zoom(A,1.10-.06*u,.5,.35).astype(np.float32)*np.array([1.05,.98,.78],np.float32)+np.array([46,40,26],np.float32);im=np.clip(im*(1-.8*b[...,None])+lit*.8*b[...,None],0,255).astype(np.uint8)
    return im
shot(c[19],c[20],s19,'19')
k20=wd(20,T_('smaller','దగ్గర్లోనే'));k20b=wd(20,T_('stopped','సగంలోనే'));k20c=wd(20,T_('So','గుడిని'))
def fitw(im): return min(im.shape[1],im.shape[0]*W/H)
def s20(t,u):
    if t<k20c-.05:
        q=(t-c[20])/(k20c-c[20]);im=move(C30,(700,784,882),(1790,784,882),min(1,q*1.35)).copy()
        chip(im,T_('Small Kailasa · Cave 30','చిన్న కైలాసం · 30వ గుహ'),W//2,1010,64,pop(t,k20,k20b),anchor='c');chip(im,T_('left unfinished','సగంలో ఆగిన పని'),W//2,1000,84,pop(t,k20b),AMB,anchor='c');return im
    im=move(C30,(1790,784,882),(1700,760,800),(t-k20c)/(c[21]-k20c)).copy();q=ease((t-k20c)/.6);y=int(H*.40)
    P=np.array([[40,y-60],[540,y-10],[1040,y+30]],np.int32);P[:,0]=40+(P[:,0]-40)*q;cv2.polylines(im,[P],False,(10,10,12),11,cv2.LINE_AA);cv2.polylines(im,[P],False,AMB,5,cv2.LINE_AA)
    chip(im,T_('carved','చెక్కిన భాగం'),1024,y-330,80,pop(t,k20c+.3),AMB,anchor='r');chip(im,T_('still rock','ఇంకా రాయే'),60,y+90,76,pop(t,k20c+.9));return im
shot(c[20],c[21],s20,'20')
def s21(t,u):
    im=move(C30,(1500,1000,700),(1600,820,860),u).copy();a=pop(t,wd(21,T_('Send','పంపండి'))-.1)
    if a>0:
        plate(im,850,250,150,150,.88*a,INK,30);m=np.zeros((400,400),np.uint8);cv2.arrowedLine(m,(70,300),(320,130),255,44,cv2.LINE_AA,tipLength=.4);blit(im,cv2.resize(m,(110,110),interpolation=cv2.INTER_AREA)/255.,AMB,870,268,a)
    return im
shot(c[21],c[22],s21,'21')
# 22 last blow, dusty hand, look up
k22=wd(22,T_('Put','ఉలి'));k22b=wd(22,T_('look','తల'));AVT=cv2.resize(rd(R+f"brand/avatars/{'why_telugu_profile_2160.png' if TE else 'why_profile_2160.png'}"),(104,104),interpolation=cv2.INTER_AREA)
def follow(im,t,t0):
    a=pop(t,t0,t0+2.6)
    if a<=0:return
    s=T_('SUBSCRIBE','సబ్‌స్క్రైబ్') if PL=='YT' else T_('FOLLOW','ఫాలో');m,cc=tim(s,46,INK);w=m.shape[1]+150+34;x=W-60-w;y=250;plate(im,x,y,w,124,.95*a,AMB,62);cm=np.zeros((104,104),np.float32);cv2.circle(cm,(52,52),51,1.,-1,cv2.LINE_AA);r=im[y+10:y+114,x+10:x+114].astype(np.float32);cm=cm[...,None]*a;im[y+10:y+114,x+10:x+114]=(r*(1-cm)+AVT*cm).astype(np.uint8);blit(im,m,cc,x+130,y+(124-m.shape[0])//2,a)
def s22(t,u):
    if t<k22-.05: im=zoom(CL['c5'].at(.1+(t-c[22])*.8),1.12,.3,.35).copy();tag(im,RECON);return im
    if t<k22b-.05: im=zoom(CL['c6'].at(6.15+(t-k22+.05)*(3.15/max(1.,k22b-k22))),1.02).copy();tag(im,RECON);follow(im,t,k22+.1);return im
    return lookup(t)
def lookup(t):
    q=ease((t-k22b+.05)/(c[24]-k22b-.4));h=UP.shape[0];w0,w1=430*us,min(uw,h*W/H);im=move(UP,(650*us,650*us,w0),(648*us,426*us,w1),(t-k22b+.05)/3.4);return im
shot(c[22],c[23],s22,'22')
k23=wd(23,T_('And','ఆ'));k23b=wd(23,T_('temple','గుడి'))
def s23(t,u):
    f=(t-c[23])/max(1.,k23b+.45-c[23]);return mix(lookup(t),zoom(build(f*f*(3-2*f) if f<1 else 1),1.02),pop(t,c[23]-.02,1e9,.3))
shot(c[23],c[24],s23,'23')
# 24 copper plate, then the same hand
cu=np.zeros((H,W,3),np.float32);cu[:]=(38,30,28);px0,py0,px1,py1=90,480,990,1330
nx=_n(300,240,31)*.5+_n(40,30,32)*.25+_n(5,5,33)*.18;cc_=np.array([70,112,184],np.float32)*(1+.16*nx[...,None])+np.array([60,70,40],np.float32)*np.clip(_n(120,90,34)-.6,0,1)[...,None]*.7
pm=np.zeros((H,W),np.uint8);cv2.rectangle(pm,(px0+26,py0),(px1-26,py1),255,-1);cv2.rectangle(pm,(px0,py0+26),(px1,py1-26),255,-1);[cv2.circle(pm,p,26,255,-1,cv2.LINE_AA) for p in((px0+26,py0+26),(px1-26,py0+26),(px0+26,py1-26),(px1-26,py1-26))];cv2.circle(pm,(540,py0+60),24,0,-1,cv2.LINE_AA)
en_=np.zeros((H,W),np.float32);r_=np.random.default_rng(8)
for y in range(py0+130,py1-40,46):
    x=px0+50
    while x<px1-70:
        w=int(r_.integers(14,34));cv2.line(en_,(x,y),(x+w,y),1.,3,cv2.LINE_AA);cv2.ellipse(en_,(x+w//2,y+14),(w//3,int(r_.integers(6,11))),0,0,int(r_.integers(180,340)),1.,3,cv2.LINE_AA);x+=w+int(r_.integers(6,14))
cc_=cc_*(1-.5*en_[...,None])+np.roll(en_,2,0)[...,None]*22;p_=cv2.GaussianBlur(pm,(0,0),1)[...,None]/255.;sh_=cv2.GaussianBlur(pm,(0,0),40)[...,None]/255.;CU=cu*(1-.6*sh_)+0;CU=CU*(1-p_)+cc_*p_
k24=wd(24,T_('Oh','ఆహా'));k24b=wd(24,T_('I','నేనెలా') if TE else 'was')
def s24(t,u):
    if t<k24-.05:
        lx=260+560*ease((t-c[24])/(k24-c[24]));L_=np.exp(-(((XX-lx)/430)**2+((YY-860)/560)**2))[...,None]*1.15+.16;im=np.clip(CU*L_,0,255).astype(np.uint8);im=zoom(im,1+.06*u);chip(im,T_('BARODA COPPER PLATE · about 812 CE','బరోడా రాగి శాసనం · దాదాపు క్రీ.శ. 812'),W//2,300,42,pop(t,c[24]+.2),anchor='c');chip(im,T_('illustration','ఊహాచిత్రం'),W//2,392,34,pop(t,c[24]+.3)*.9,anchor='c',bar=False);return im
    im=zoom(CL['c6'].at(8.0+(t-k24)*.5),1.12,.35,.32) if t<E[24]-.5 else move(UP,(648*us,426*us,470*us),(648*us,430*us,420*us),(t-E[24]+.5)/2);return im
shot(c[24],c[25],s24,'24')
k25=wd(25,T_('Comment','కామెంట్'))
def s25(t,u):
    im=move(UN,(1700,2700,2950),(1900,2500,2300),u).copy();chip(im,T_('WHICH TEMPLE NEXT?','తర్వాత ఏ గుడి?'),W//2,1130,78,pop(t,k25-.1),AMB,anchor='c',bar=False);return im
shot(c[25],c[26],s25,'25')
shot(c[26],END,lambda t,u:zoom(A,1.0+.03*1),'26')
def frame(t):
    for i,(a,b,f,n) in enumerate(SH):
        if a<=t<b or i==len(SH)-1: return f(t,(t-a)/max(.01,b-a))
# ---- captions (word by word, active word amber)
# short phrases, at most two lines, one gold key word (the style approved on Varanasi v6), a size smaller on the owner's note of Dec 22
ts=lambda x:f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}";CS=86 if TE else 78;CF=ImageFont.truetype(FT['d'],100,layout_engine=ImageFont.Layout.RAQM);FN='WhyTE SemiBold' if TE else 'Inter SemiBold';_as=sum(CF.getmetrics());tw=lambda q:CF.getlength(q)*CS/_as;EV=[]
nm=lambda w:w.strip('.,!?"')
KEY=set('కొండ గుడిని కైలాస ఉలి ఎక్కడ స్తంభాలు మనమే పై కందకాలు పది శిఖరం కొట్టేద్దామా వంతెన వదిలేయాలో రాదు పన్నెండేళ్లు ఏనుగులు రంగ్ ఏలియన్స్ సగంలోనే పంపండి పైకెత్తండి నేనెలా కామెంట్'.split() if TE else 'mountain temple Kailasa chisel where pillars smashed top trenches ten spire knock bridge leave never twelve elephants Rang aliens halfway Send up built Comment'.split())
for n in ORD:
    ws=[w for w in WORDS if w[3]==n];bl=[];cur=[]
    for i,w in enumerate(ws):
        cur.append(w)
        if w[2][-1] in '.?!,' or len(cur)>=6 or tw(' '.join(x[2] for x in cur))>1450: bl.append(cur);cur=[]
    if cur: bl.append(cur)
    mg=[]
    for b in bl:
        if mg and (len(b)==1 or len(mg[-1])==1) and mg[-1][-1][2][-1] not in '.?!' and tw(' '.join(x[2] for x in mg[-1]+b))<1450: mg[-1]=mg[-1]+b
        else: mg.append(b)
    for i,b in enumerate(mg):
        a=b[0][0]-.04;z=mg[i+1][0][0]-.06 if i+1<len(mg) else min(b[-1][1]+.35,(S[n+1]-.06) if n+1 in S else END);ww=[x[2] for x in b];ls=[ww]
        if tw(' '.join(ww))>800: q=min(range(1,len(ww)),key=lambda j:abs(tw(' '.join(ww[:j]))-tw(' '.join(ww[j:]))));ls=[ww[:q],ww[q:]]
        hl=False;out=[]
        for l in ls:
            o=[]
            for w in l:
                if nm(w) in KEY and not hl:o.append('{\\c&H4AB8F0&}'+w+'{\\c&HE2EEF4&}');hl=True
                else:o.append(w)
            out.append(' '.join(o))
        EV.append(f"Dialogue: 1,{ts(a)},{ts(z)},Cap,,0,0,0,,{{\\an2\\pos(540,1500)\\fad(80,60)}}"+'\\N'.join(out))
ASS=f'/tmp/k_{LG}_{PL}.ass';open(ASS,'w').write(f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{FN},{CS},&H00E2EEF4,&H00E2EEF4,&H00141312,&H8C000000,0,0,0,0,100,100,0,0,1,1.6,3,2,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""+'\n'.join(EV)+'\n')
if __name__=='__main__' and STILL:
    ims=[]
    for i,t in enumerate(STILL):
        cv2.imwrite('/tmp/_k.png',frame(t));subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-t','0.2','-i','/tmp/_k.png','-vf',f"setpts=PTS+{t}/TB,ass={ASS}:fontsdir={FD},scale=324:-1",'-frames:v','1',f'/tmp/_k{i}.png']);ims.append(cv2.imread(f'/tmp/_k{i}.png'))
    while len(ims)%6: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(f'/tmp/k_{LG}.jpg',np.vstack([np.hstack(ims[i:i+6]) for i in range(0,len(ims),6)]),[1,85]);print('END',round(END,1),' '.join(f'{n}:{a:.1f}' for a,b,f,n in SH));sys.exit()

# ---- sound
sf=R+'sfx/';am=sf+'amb/';SN=[]
def snd(f,t,vol=0,ss=0,d=None,fi=.03,fo=.3,lp=None):
    if t<0: ss-=t;d=(d+t) if d else d;t=0
    SN.append((f,t,vol,ss,d,fi,fo,lp))
MAS=am+'stone_masons.mp3';PIK=am+'picks_carts.mp3';EAR=am+'earth_dump.mp3';WND=sf+'wind_ambience.wav';COL=am+'hampi_stone_collapse_a.mp3';KN=sf+'sub_knock.wav'
def loop(f,a,b,vol,dur,fi=.3,fo=.3,lp=None,ss=0):
    t=a
    while t<b-.1: d=min(dur,b-t+.15);snd(f,t,vol,ss,d,fi if t==a else .15,fo if t+d>=b else .2,lp);t+=dur-.2
loop(WND,0,c[3],-15,55,.05,.5);snd(EAR,k1-.1,-7,0,c[2]-k1+.3,.05,.4);snd(COL,k1,-10,.4,2.4,.05,.6);snd(EAR,k2b-.1,-8,1,c[3]-k2b,.05,.4);snd(sf+'boom_distant.wav',k1-.2,-9,0,3,.02,1);snd(KN,c[3]+.12,-5)
loop(MAS,k3-.1,c[4]+.1,-9,9.6,.05,.3);snd(am+'village.mp3',c[4],-13,4,k4b-c[4]+.3,.5,.4);snd(sf+'map_unfold.wav',c[4],-10);snd(sf+'pin_push.wav',c[4]+.9,-6);snd(KN,k4+.12,-6);loop(MAS,k4b-.05,c[5],-7,9.6,.05,.1)
loop(WND,c[5],c[6],-13,50,.2,.3);snd(sf+'heartbeat.wav',E[5],-8,0,1.5,.05,.2);snd(KN,k5,-7);snd(KN,k5+.35,-7)
loop(MAS,c[6],CR,-8,9.6,.05,.04);snd(COL,CR-.42,-1,0,3.2,.02,1.4);snd(sf+'impact_big.wav',CR-2.17,-5,0,3.6,.3,1.2);snd(EAR,CR+.35,-14,2,2,.2,1)
snd(sf+'woosh_tunnel.wav',c[8]-.05,-9,0,1.5,.05,.3);snd(sf+'ticker_run.wav',c[8]+.1,-11);loop(WND,k8-.1,c[9],-12,50,.2,.3,None,20);snd(KN,k8b,-3);[snd(KN,k8d+.16*i,-9) for i in range(5)];loop(MAS,k8d,c[9],-13,9.6)
for w_ in k9: snd(COL,w_-.35,-7,0,1.7,.02,.8)
loop(PIK,c[9],c[11],-12,9.6);snd(EAR,c[10],-13,0,5,.3,1);snd(sf+'ticker_run.wav',k10-.75,-9);snd(KN,k10+.1,-3)
loop(MAS,c[11],k11-.1,-8,9.6,.05,.05);snd(sf+'riser.wav',k11-.1-2.53,-13);snd(sf+'impact_trailer.wav',k11-.1-.93,-5,0,4.4,.05,1.6);loop(MAS,k11+.5,c[12],-14,9.6,.8,.3);loop(WND,k11,c[12],-14,40,.3,.3);snd(EAR,k11+1.5,-19,0,5,.5,1)
loop(MAS,c[12],k12,-8,9.6,.05,.03);snd(sf+'heartbeat.wav',k12+.3,-7,0,1.6,.05,.1);snd(KN,c[13],-1);snd(EAR,c[13]+.3,-11,0,2.6,.1,.6);loop(PIK,c[13]+.2,k13+.45,-15,9);snd(sf+'ui_pop.wav',k13+.3,-14)
loop(am+'village.mp3',k13+.45,c[15],-18,60,.4,.4);loop(MAS,c[15],k15[0],-13,9.6);[snd(KN,x-.05,-5) for x in k15[1:]]
loop(MAS,c[16],c[17]-1.7,-8,9.6);loop(PIK,c[16],c[17]-1.7,-14,9.6);snd(sf+'rain_light_loop.wav',c[16]+(c[17]-1.75-c[16])*.62,-7,0,(c[17]-c[16])*.34,.5,.9);snd(sf+'boom_distant.wav',c[16]+(c[17]-1.75-c[16])*.62-.2,-11,0,3.5,.05,1.2,500);snd(EAR,c[17]-1.8,-8,0,1.9,.1,.4);snd(KN,k16,-4)
loop(MAS,c[17],k17-.05,-9,9.6);snd(am+'elephant.mp3',k17-.05,-21,0,1.9,.05,.6,2200);loop(am+'village.mp3',k17,c[19],-18,60,.3,.3,None,80);snd(KN,k18b,-3)
snd(sf+'space_drone.wav',k19-.15,-7,0,c[20]-k19+.1,.05,.02);snd(sf+'woosh_deep.wav',k19-.2,-9,0,1.2);snd(KN,c[20],0);loop(WND,c[20],c[22],-13,50,.3,.4,None,10);snd(KN,k20b,-5);snd(sf+'ui_pop.wav',wd(21,T_('Send','పంపండి')),-14)
snd(MAS,c[22],-5,0,k22-c[22],.02,.05);snd(am+'footsteps_stone.mp3' if os.path.exists(am+'footsteps_stone.mp3') else sf+'footsteps_stone.mp3',k22+.5,-60,0,.2);snd(sf+'broom_sweep.wav',k22+.9,-15,0,1.4,.1,.5);loop(WND,k22,c[24],-10,50,.5,.6,None,2);snd(sf+'ui_click.wav',k22+.75,-15)
snd(EAR,k23-.05,-13,0,1.5,.1,.5);snd(sf+'match_light.wav',c[24]+.05,-13);loop(sf+'lab_room_tone.mp3' if os.path.exists(sf+'lab_room_tone.mp3') else am+'lab_room_tone.mp3',c[24],c[25],-22,20);loop(WND,k24,END,-13,50,.4,.05,None,25);snd(KN,k25,-7)
N=round(END*FPS);MUS=R+'music/the_quiet_meridian.mp3';MS0=float(os.environ.get('MS0','0'))
def mixdown(wav):
    inp=[];fl=[];k=0
    for f,t,vol,ss,d,fi,fo,lp in SN:
        if vol<=-50: continue
        dd=d or float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)-ss;dd=min(dd,END-t)
        if dd<.06: continue
        inp+=['-ss',f'{ss:.3f}','-t',f'{dd:.3f}','-i',f];fl.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo"+(f",lowpass=f={lp}" if lp else '')+f",volume={vol}dB,afade=t=in:d={fi:.3f},afade=t=out:st={max(0,dd-fo):.3f}:d={fo:.3f},adelay={int(t*1000)}:all=1[a{k}]");k+=1
    dips=f"volume=enable='between(t,{E[5]:.2f},{c[6]:.2f})+between(t,{CR:.2f},{c[8]:.2f})+between(t,{k12+.4:.2f},{c[13]:.2f})+between(t,{k19-.1:.2f},{c[20]:.2f})':volume=0.12,volume=enable='between(t,{k22b:.2f},{c[24]:.2f})+between(t,{k11-.1:.2f},{c[12]:.2f})+between(t,{k16:.2f},{c[17]:.2f})':volume=1.75"
    inp+=['-ss',f'{MS0}','-t',f'{END:.3f}','-i',MUS];fl.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume=-15dB,{dips},afade=t=in:d=0.4,afade=t=out:st={END-.5:.2f}:d=0.5[a{k}]");k+=1
    fl.append(''.join(f'[a{i}]' for i in range(k))+f"amix=inputs={k}:normalize=0:duration=longest,loudnorm=I=-23:TP=-4:LRA=13,aresample=48000[bed]")
    inp+=['-i',VOICE];fl.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{N/FPS+1:.3f},asplit[v][key]")
    fl.append(f"[bed][key]sidechaincompress=threshold=0.02:ratio=3.2:attack=25:release=320[bd];[bd][v]amix=inputs=2:normalize=0:duration=longest,loudnorm=I=-14:TP=-1.5:LRA=10,aresample=48000,alimiter=limit=0.76:level=disabled,asetpts=N/SR/TB,apad,atrim=0:{N/FPS:.3f}[m]")
    subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fl),'-map','[m]',wav],check=True)
if __name__=='__main__':
    VOICE=V+f'voice/voice_{LG}.wav'
    if not REAL:
        assert os.environ.get('PREVIEW'),'no voice yet: stills or PREVIEW=1 only';VOICE='/tmp/silence.wav';subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i','anoisesrc=a=0.00001:r=48000','-t','200',VOICE],check=True)
    tg=f'{LG.upper()}_{PL}';wav=f'/tmp/k_{tg}.wav';mixdown(wav);out=os.environ.get('OUT','/home/claude/kw/')+f"Kailasa_{tg}{'' if REAL else '_NOVOICE_preview'}.mp4"
    if os.environ.get('MIXONLY'): sys.exit()
    pr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-i',wav,'-vf',f'ass={ASS}:fontsdir={FD},format=yuv420p','-c:v','libx264','-preset','medium','-crf','19','-maxrate','14M','-bufsize','28M','-c:a','aac','-b:a','256k','-movflags','+faststart','-shortest',out],stdin=subprocess.PIPE)
    for i in range(N): pr.stdin.write(frame(i/FPS).tobytes())
    pr.stdin.close();pr.wait();print(out,round(END,2))

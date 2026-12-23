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
AMB=(34,178,255);CRM=(234,241,244);INK=(10,10,10)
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
UP=opt('up','/home/claude/kailasa_research/img/06.jpg');C30=opt('cave30a',K+'img/storm.jpg')
class Clip:
    def __init__(s,n):
        s.cap=cv2.VideoCapture(K+f'clips/{n}.mp4');s.i=-1;s.f=None;s.buf={}
    def at(s,t):
        k=int(min(239,max(0,round(t*24))))
        if k in s.buf: return s.buf[k]
        if k<s.i or k>s.i+40: s.cap.set(cv2.CAP_PROP_POS_FRAMES,k);s.i=k-1
        while s.i<k: ok,f=s.cap.read();s.i+=1;s.f=f if ok else s.f
        g=cv2.resize(s.f,(W,H),interpolation=cv2.INTER_LANCZOS4);bl=cv2.GaussianBlur(g,(0,0),1.6);g=cv2.addWeighted(g,1.55,bl,-.55,0)
        if len(s.buf)>60: s.buf.clear()
        s.buf[k]=g;return g
CL={n:Clip(n) for n in('c1','c2','c3','c4','c5','c6')}
def crop(im,cx,cy,w):          # 9:16 window, w = width in source pixels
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
XR=np.array([28,150,255],np.float32)*lum[...,None]+np.array([120,170,190],np.float32)*(lum**4)[...,None]*.5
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
    pd=int(px*.9);sm=cv2.GaussianBlur(cv2.copyMakeBorder(m,pd,pd,pd,pd,cv2.BORDER_CONSTANT,value=0),(0,0),px*.22);blit(im,np.clip(sm*1.25,0,.72),(12,12,14),x-pd,y-pd+3,a);blit(im,m,cc,x,y,a)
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
# 1 temple -> mountain
k1=wd(1,T_('was','ఒకప్పుడు'));
def s1(t,u):
    if t<k1-.05: return zoom(A,1+.03*(1-ease(t/.9)))
    q=(t-k1+.05)/max(.5,(c[2]-k1)*.95);return sweep(A,A2,q/.55,True,.8) if q<.55 else sweep(A2,A0,(q-.55)/.45,True)
s1b=lambda t:sweep(A,A0,(t-k1+.05)/max(.6,c[2]-.12-k1),True)
shot(0,c[2],lambda t,u:s1(t,u) if t<k1-.05 else s1b(t),'1')
k2=wd(2,T_('brought','లోపలున్న'));k2b=wd(2,T_('out','బయటకు'))
def s2(t,u):
    z=1+.035*ease((t-c[2])/(c[3]-c[2]));im=A0
    if t>k2-1.0: im=ghost(im,.95*pop(t,k2-1.0,1e9,.7),0,ease((t-k2+1.0)/1.2)*2100)
    if t>k2b-.05: im=sweep(im,A,(t-k2b+.05)/max(.7,c[3]-k2b-.05))
    return im
shot(c[2],c[3],s2,'2')
k3=wd(3,T_('now','ఇప్పుడు'));k3a=wd(3,T_('Ellora','ఎల్లోరాలోని'))
def s3(t,u):
    im=zoom(A,1+.05*u,.5,.35).copy();chip(im,T_('KAILASA TEMPLE','కైలాస ఆలయం'),W//2,1130,88,pop(t,c[3]+.1),AMB,anchor='c',bar=False);chip(im,T_('ELLORA · CAVE 16','ఎల్లోరా · 16వ గుహ'),W//2,1285,50,pop(t,c[3]+.3),anchor='c',bar=False);return im
def smap(t,u):
    w=2500-(2500-820)*ease(u*1.15);cx=1350+(ELL[0]-1350)*ease(u*1.15);cy=1350+(ELL[1]-1350)*ease(u*1.15);im=np.full((H,W,3),(26,23,21),np.uint8);s=W/w
    im=cv2.warpAffine(MAP,np.float32([[s,0,W/2-cx*s],[0,s,H*.42-cy*s]]),(W,H),flags=cv2.INTER_AREA,borderValue=(26,23,21));x,y=W/2+(ELL[0]-cx)*s,H*.42+(ELL[1]-cy)*s
    spot(im,int(x),int(y),t,T_('ELLORA','ఎల్లోరా') if u>.35 else None);chip(im,T_('Maharashtra','మహారాష్ట్ర'),W//2,1180,54,pop(t,c[4]+.5),anchor='c');return im
shot(c[3],k3-.05,s3,'3')
def hands(src,ss,sp=1.):
    def f(t,u,a): return zoom(CL[src].at(ss+(t-a)*sp),1.02+.03*u)
    return f
def s3b(t,u): im=hands('c5',0,.62)(t,u,k3-.05).copy();tag(im,RECON);return im
shot(k3-.05,c[4],s3b,'3b')
k4=wd(4,T_('time','రాష్ట్రకూట'));k4b=wd(4,T_('chisel','ఉలి'))
shot(c[4],k4-.05,smap,'4map')
def s4(t,u):
    im=ghost(zoom(A0,1.12-.08*u),0);chip(im,T_('KING KRISHNA I','రాజు కృష్ణుడు'),W//2,860,74,pop(t,k4+.1),AMB,anchor='c',bar=False);chip(im,T_('about 756-773 CE · Rashtrakuta','దాదాపు క్రీ.శ. 756-773 · రాష్ట్రకూట'),W//2,1000,46,pop(t,k4+.35),anchor='c',bar=False);return im
shot(k4-.05,k4b-.05,s4,'4')
def s4b(t,u): im=hands('c3',0,.75)(t,u,k4b-.05).copy();tag(im,RECON);return im
shot(k4b-.05,c[5],s4b,'4b')
k5=wd(5,T_('where','ఎక్కడ'))
def s5(t,u):
    im=dark(zoom(A0,1+.04*u),.12);spot(im,560,1640,t,T_('BOTTOM?','కిందా?'),pop(t,k5));spot(im,700,560,t+.6,T_('TOP?','పైనా?'),pop(t,k5+.35),'r');return im
shot(c[5],c[6],s5,'5')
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
def s8a(t,u):
    im=CL['c4'].at(6.05+2.1*ease(u*1.05)).copy()
    for i,y in enumerate(range(0,H,6)): im[y:y+2]=(im[y:y+2]*.72).astype(np.uint8)
    j=int((t*24)%5)*380;im[j:j+70]=np.roll(im[j:j+70],38,1);m=np.zeros((130,190),np.uint8)
    for x in(0,80): cv2.fillPoly(m,[np.array([[x+90,5],[x+90,125],[x+8,65]])],255,cv2.LINE_AA)
    blit(im,m/255.,CRM,440,820,.6+.4*np.sin(t*14));return im
shot(c[8],k8-.05,s8a,'8a')
def s8b(t,u):
    im=zoom(A0,1.16-.10*ease((t-k8)/1.2),.6,.28).copy();spot(im,700,560,t,T_('TOP!','పై నుంచి!'),pop(t,k8b,k8d))
    if t>k8d-.05:
        for i in range(5):
            q=ease((t-k8d-.16*i+.05)/.25)
            if q>0:
                y=640+i*200;ov=im.copy();p=np.array([[int(540-(230+i*62)*q),y+int((230+i*62)*q*.30)],[540,y-20],[int(540+(230+i*62)*q),y-int((230+i*62)*q*.02)]]);cv2.polylines(ov,[p],False,AMB,9,cv2.LINE_AA);cv2.addWeighted(ov,.9*q,im,1-.9*q,0,im)
    return im
shot(k8-.05,c[9],s8b,'8b')
# 9-10 trenches on the real photo
sx=W/1920*1.0
def stv(t,u,w0,w1,cx0,cy0,cx1,cy1): return move(STM,(cx0,cy0,w0),(cx1,cy1,w1),u)
TR=[np.array([[70,1960],[440,1640],[425,1700],[250,1990],[120,2130],[0,2230],[0,2080]]),np.array([[1440,1920],[1555,1900],[1760,2560],[1800,2895],[1440,2895],[1455,2200]]),np.array([[420,2895],[930,2300],[1010,2090],[1130,2300],[1160,2500],[1130,2895]])]
P9=dict(w=1500,cx=990,cy=1565)
def s9(t,u):
    w=1628;x0=min(1920-w,max(0,960-w/2+80));h=w*H/W;y0=2898-h
    im=crop(STM,x0+w/2,y0+h/2,w);s=W/w;kk=[wd(9,T_('three','మూడు')),wd(9,T_('sides','లోతైన')),wd(9,T_('free','తవ్వి'))]
    im=mix(crop(STM,x0+w/2,y0+h/2,w),im,1);im=cv2.convertScaleAbs(im,alpha=1.22,beta=4)
    for i,(p,n) in enumerate(zip(TR,((90),(90),(50)))):
        q=ease((t-kk[i])/.4)
        if q<=0: continue
        P=((p-[x0,y0])*s).round().astype(np.int32);ov=im.copy();cv2.fillPoly(ov,[P],AMB,cv2.LINE_AA);cv2.addWeighted(ov,.40*q,im,1-.40*q,0,im);cv2.polylines(im,[P],True,AMB,4,cv2.LINE_AA)
        ctr=[(150,1190),(870,1330),(560,1610)][i];chip(im,T_(f'{i+1} · {n} m',f'{i+1} · {n} మీ'),ctr[0],ctr[1],54,q,anchor='c',bar=False)
    tag(im,T_('REAL · ELLORA','నిజమైన ఫోటో · ఎల్లోరా'));return im
shot(c[9],c[10],s9,'9')
k10=wd(10,T_('ten','పది'));GX,GY=100,100
rng=np.random.default_rng(3);ordr=np.argsort(np.add.outer(np.arange(GY),np.zeros(GX)).ravel()+rng.random(GX*GY)*14)
def s10(t,u):
    base=zoom(CL['c1'].at(1.0+(t-c[10])*.8),1.04)
    if t<k10-.9: im=base.copy();tag(im,RECON);return im
    im=dark(base,.72*ease((t-k10+.9)/.4));n=int(GX*GY*ease((t-k10+.8)/1.5));q=ordr[:n];ys,xs=np.divmod(q,GX);px=(70+xs*9.4).astype(int);py=(560+ys*7.7).astype(int)
    for dx in range(6):
        for dy in range(4): im[py+dy,px+dx]=AMB
    chip(im,T_('10,000+ TRUCKS','10,000+ లారీలు'),W//2,300,84,pop(t,k10),AMB,anchor='c',bar=False);chip(im,T_('each dot = one 10-tonne truck','ఒక్కో చుక్క = ఒక 10 టన్నుల లారీ'),W//2,442,42,pop(t,k10+.2),anchor='c',bar=False)
    return im
shot(c[10],c[11],s10,'10')
# 11 hero
k11=wd(11,T_('spire','శిఖరం'))
def s11(t,u):
    if t<k11-.12: im=zoom(CL['c5'].at(.1+(t-c[11])*.7),1.04).copy();tag(im,RECON);return im
    im=zoom(CL['c2'].at((t-k11+.12)*1.0),1.0+.03*ease((t-k11)/5)).copy();f=max(0,1-(t-k11+.12)/.18);im=mix(im,np.full_like(im,235),f*.5);tag(im,RECON);return im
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
    if t<k15[0]-.1: im=zoom(CL['c1'].at(2.2+(t-c[15])*1.),1.05).copy();tag(im,RECON);return im
    for i,(cl,ss,lab) in enumerate((('c5',8.3,T_('BRIDGE','వంతెన')),('c4',8.6,T_('PILLARS','స్తంభాలు')),('c6',9.0,T_('ELEPHANTS','ఏనుగులు')))):
        nx=k15[i+2]-.08
        if k15[i+1]-.08<=t<nx: im=zoom(CL[cl].at(ss+(t-k15[i+1])*.5),1.05).copy();chip(im,lab,W//2,1180,80,1,AMB,anchor='c',bar=False);return im
    im=ghost(zoom(A2,1.),1.0*pop(t,k15[0]),1090,1100+ease((t-k15[0])/1.6)*1000);return im
shot(c[15],c[16],s15,'15')
# 16 labour time-lapse, ends on the real photo
k16=wd(16,T_('ten','పది'));TL=c[17]-c[16]
def s16(t,u):
    q=t-c[16];sw=c[17]-1.75;im=CL['c1'].at(.4+q*(5.05/(sw-c[16])))
    if t>sw: im=sweep(im,A,(t-sw)/1.55)
    im=im.copy();a=pop(t,k16,sw+.2);chip(im,T_('10-12 YEARS','10-12 ఏళ్లు'),W//2,300,92,a,AMB,anchor='c',bar=False);chip(im,T_("an estimate · M. K. Dhavalikar",'అంచనా · ఎం.కె. ధవళీకర్'),W//2,448,42,a,anchor='c',bar=False);return im
shot(c[16],c[17],s16,'16')
k17=wd(17,T_("Don't",'గుడి'));uw=UP.shape[1];us=uw/1280
shot(c[17],k17-.05,lambda t,u:zoom(CL['c6'].at(3.0+(t-c[17])*1.1),1.02+.04*u,.6,.35),'17a')
shot(k17-.05,c[18],lambda t,u:move(UP,(600*us,600*us,300*us),(760*us,520*us,420*us),u),'17b')
k18=wd(18,T_('painted','రంగులు'));k18b=wd(18,T_('Rang','రంగ్'))
def s18(t,u):
    im=move(UC,(2550,1600,1150),(2640,1430,800),u) if t<k18b-.05 else move(UC,(2620,1450,900),(2500,1702,1900),(t-k18b)/2.8);im=im.copy()
    if t>=k18b-.05: chip(im,T_('RANG MAHAL','రంగ్ మహల్'),W//2,1130,92,pop(t,k18b),AMB,anchor='c',bar=False)
    elif t>k18-.05: chip(im,T_('old plaster still on the wall','గోడ మీద ఇంకా మిగిలిన పాత పూత'),W//2,300,44,pop(t,k18),anchor='c')
    return im
shot(c[18],c[19],s18,'18')
k19=wd(19,T_('aliens','ఏలియన్స్'))
def s19(t,u):
    im=zoom(A,1.10-.06*u,.5,.35)
    if t>k19-.1:
        q=t-k19+.1;a=pop(t,k19-.1,c[20]-.05,.18);x=540+int(20*np.sin(q*4));y=int(-120+430*ease(q/.35));ov=im.astype(np.float32);bm=np.zeros((H,W),np.float32);cv2.fillPoly(bm,[np.array([[x-90,y+30],[x+90,y+30],[x+330,1500],[x-330,1500]])],1.);bm=cv2.GaussianBlur(bm,(0,0),26)*np.clip(1.15-(YY-y)/1500,0,1)*.42*a;im=np.clip(ov*(1-bm[...,None])+np.array([190,235,160],np.float32)*bm[...,None]*1.0,0,255).astype(np.uint8)
        cv2.ellipse(im,(x,y-26),(92,62),0,180,360,(210,205,190),-1,cv2.LINE_AA);cv2.ellipse(im,(x,y),(215,48),0,0,360,(70,72,78),-1,cv2.LINE_AA);cv2.ellipse(im,(x,y-9),(215,40),0,0,360,(128,130,136),-1,cv2.LINE_AA)
        for i in range(-3,4): cv2.circle(im,(x+i*56,y+int(20-abs(i)*4)),9,AMB if (int(t*10)+i)%2 else (90,200,255),-1,cv2.LINE_AA)
    return im
shot(c[19],c[20],s19,'19')
k20=wd(20,T_('smaller','దగ్గర్లోనే'));k20b=wd(20,T_('stopped','సగంలోనే'));k20c=wd(20,T_('So','గుడిని'))
def fitw(im): return min(im.shape[1],im.shape[0]*W/H)
def s20(t,u):
    if t<k20c-.05:
        w=fitw(C30);im=move(C30,(C30.shape[1]*.42,C30.shape[0]*.5,w),(C30.shape[1]*.56,C30.shape[0]*.5,w*.86),(t-c[20])/(k20c-c[20])).copy()
        chip(im,T_('SMALL KAILASA · CAVE 30','చిన్న కైలాసం · 30వ గుహ'),W//2,300,54,pop(t,k20),anchor='c');chip(im,T_('LEFT UNFINISHED','సగంలో ఆగిన పని'),W//2,1180,72,pop(t,k20b),AMB,anchor='c',bar=False);return im
    h=C30.shape[0];return move(C30,(C30.shape[1]*.50,h*.80,fitw(C30)*.55),(C30.shape[1]*.50,h*.40,fitw(C30)*.72),(t-k20c)/(c[22]-k20c)).copy()
shot(c[20],c[21],s20,'20')
def s21(t,u):
    im=s20(t,u);a=pop(t,wd(21,T_('Send','పంపండి'))-.1)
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
    if t<k23-.05: return mix(lookup(t),zoom(A0,1.02),pop(t,c[23]-.02,1e9,.35))
    return sweep(zoom(A0,1.02),zoom(A,1.02),(t-k23)/max(.6,k23b-k23+.55))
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
        if mg and (len(b)==1 or len(mg[-1])==1) and mg[-1][-1][2][-1] not in '?!' and tw(' '.join(x[2] for x in mg[-1]+b))<1450: mg[-1]=mg[-1]+b
        else: mg.append(b)
    for i,b in enumerate(mg):
        a=b[0][0]-.04;z=mg[i+1][0][0]-.06 if i+1<len(mg) else min(b[-1][1]+.35,(S[n+1]-.06) if n+1 in S else END);ww=[x[2] for x in b];ls=[ww]
        if tw(' '.join(ww))>800: q=min(range(1,len(ww)),key=lambda j:abs(tw(' '.join(ww[:j]))-tw(' '.join(ww[j:]))));ls=[ww[:q],ww[q:]]
        hl=False;out=[]
        for l in ls:
            o=[]
            for w in l:
                if nm(w) in KEY and not hl:o.append('{\\c&H5FAFD4&}'+w+'{\\c&HE2EEF4&}');hl=True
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
for w_ in (T_('three','మూడు'),T_('sides','లోతైన'),T_('free','తవ్వి')): snd(COL,wd(9,w_)-.4,-7,0,1.7,.02,.8)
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

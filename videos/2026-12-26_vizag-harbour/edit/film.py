"""Vizag Harbour, full film (script v5). python3 film.py te|en YT|IG [still times ...]   env SRC = rendered shots, VO = voice folder, CUT=a,b = export only that part
Picture is cut to the real voice. The spoken loop line runs over the last wave; the last frame is the frame before frame one."""
import cv2,numpy as np,subprocess,sys,json,os,re,itertools,difflib
LG=sys.argv[1]; TE=LG=='te'; PL=(sys.argv[2] if len(sys.argv)>2 else 'YT').upper(); IG=PL=='IG'; STILL=[float(x) for x in sys.argv[3:]]
HERE=os.path.dirname(os.path.abspath(__file__))+'/'; V=HERE+'../'; R=V+'../../'; W,H,FPS=1080,1920,24
SRC=os.environ.get('SRC','/tmp/r2/'); OLD='/tmp/r/'; VO=os.environ.get('VO','/tmp/vo2/'); FT='/tmp/ft/'; U='/mnt/user-data/uploads/'
CA,CB,CC=U+'c7a39c8f-45249.mp4',U+'a9b4ba39-45248.mp4',U+'9b74e31c-45250.mp4'
L={int(a):b for a,b in (l.rstrip('\n').split('\t') for l in open(V+f'script_{LG}_v5.txt') if l.strip())}; ORD=list(L)
WT=json.load(open(VO+f'timeline_words_{LG}.json')); S={};E={}
for g in ORD: q=[x for x in WT if x['g']==g-1]; S[g]=q[0]['s']; E[g]=q[-1]['e']
nm=lambda q:re.sub(r'[^\w]','',q).replace('\u200c','').lower()
def wd(g,w,n=0):
    c=[x['s'] for x in WT if x['g']==g-1 and nm(x['w']).startswith(nm(w))]
    if not c: raise SystemExit(f'no word {w} in {g}')
    return c[n]
T_=lambda en,te: te if TE else en
ease=lambda a:(lambda x:x*x*(3-2*x))(min(1,max(0,a)))
class Clip:
    def __init__(s,f,ss=0): s.c=cv2.VideoCapture(f);s.f=s.c.get(5);s.i=-1;s.im=None;s.pv=None;s.ss=ss;s.n=int(s.c.get(7));s.name=f; assert s.n>0,f
    def fr(s,k):
        k=min(s.n-1,max(0,k))
        if k==s.i-1 and s.pv is not None: return s.pv
        if k<s.i or k>s.i+120: s.c.set(1,k);s.i=k-1;s.im=None
        while s.i<k:
            ok,im=s.c.read()
            if not ok:
                if s.im is None and k>0: s.c.set(1,0);s.i=-1;return s.fr(k-2)
                break
            s.pv=s.im;s.im=im;s.i+=1
        return s.im
    def raw(s,t): return s.fr(int(round((t+s.ss)*s.f)))
    def at(s,t): return cv2.resize(s.raw(t),(W,H),interpolation=cv2.INTER_LANCZOS4)
    def atb(s,t):   # between two frames when a shot runs slower than it was filmed, so no frame repeats
        q=max(0,(t+s.ss)*s.f); k=int(q); a=s.fr(k); u=q-k
        return cv2.resize(a if u<.04 else cv2.addWeighted(a,1-u,s.fr(k+1),u,0),(W,H),interpolation=cv2.INTER_LANCZOS4)
def P_(n): return SRC+n+'.mp4' if os.path.exists(SRC+n+'.mp4') else OLD+n+'.mp4'
_c={}
def C(n,f=None,ss=0):
    if n not in _c: _c[n]=Clip(f or P_(n),ss)
    return _c[n]
def warp(t,a):   # piecewise-linear map from film time to shot time
    for (x0,y0),(x1,y1) in zip(a,a[1:]):
        if t<=x1 or (x1,y1)==a[-1]: return y0+(t-x0)*(y1-y0)/max(1e-6,x1-x0)
# ---- viewer comment
cm=cv2.imread(U+'4b01fba6-image.jpg'); CW=1000; ch=int(cm.shape[0]*CW/cm.shape[1]); K2=2*CW/cm.shape[1]; card=cv2.resize(cm,(CW*2,ch*2),interpolation=cv2.INTER_LANCZOS4)
def rr(w,h,r):
    m=np.zeros((h,w),np.uint8);cv2.rectangle(m,(r,0),(w-r,h),255,-1);cv2.rectangle(m,(0,r),(w,h-r),255,-1)
    for c in((r,r),(w-r,r),(r,h-r),(w-r,h-r)):cv2.circle(m,c,r,255,-1,cv2.LINE_AA)
    return m
MASK=rr(CW*2,ch*2,44); HL=[[int(v*K2) for v in q] for q in ([771,132,1052,197],)]   # only the Vizag request: this film is one chapter of it
def draw_card(bg,t,TT,hl=3.0,cy0=.40,zoom=True,out=True,side='top'):
    e=ease(t/.55); o=ease((t-(TT-.45))/.45) if out else 0; z=ease((t-hl+.5)/1.1) if zoom else 0; z2=z*(1-ease((t-hl-2.6)/1.0)) ; sc=(.5 if side=='top' else .43)*(1+.30*z2); rot=-5*(1-e)-1.2*(1-z2)
    cy=H*cy0-((1-e)*1500 if side=='top' else 0)-o*1500+H*.03*z2; ex=(1-e)*1250-50 if side=='right' else 0; c=card.copy(); g=ease((t-hl)/.8)
    for x0,y0,x1,y1 in HL:
        x1b=int(x0+(x1-x0)*g)
        if x1b-x0>2: a=c[y0:y1,x0:x1b].astype(np.int16); c[y0:y1,x0:x1b]=np.minimum(a,np.array([70,196,255])[None,None]).astype(np.uint8)
    M=cv2.getRotationMatrix2D((CW,ch),-rot,sc); fx=(771+1096)/2*K2*.5+611*K2*0; M[0,2]+=ex+W/2-CW-(fx*.0+ (850*K2-CW)*sc*.42*z2/ .5*.5); M[1,2]+=cy-ch+ (ch-200*K2)*sc*.55*z2
    warpi=cv2.warpAffine(c,M,(W,H),flags=cv2.INTER_AREA); m=cv2.warpAffine(MASK,M,(W,H),flags=cv2.INTER_AREA)
    sh=cv2.GaussianBlur(cv2.resize(m,(W//4,H//4)),(0,0),9); sh=np.roll(sh,(9,5),(0,1)); sh[:9]=0; sh[:,:5]=0; sh=cv2.resize(sh,(W,H)); b=bg*(1-.55*sh[...,None].astype(np.float32)/255); a=m[...,None].astype(np.float32)/255
    return (b*(1-a)+warpi*a).astype(np.uint8)
blur=lambda im,s:cv2.resize(cv2.GaussianBlur(cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),s),(W,H)) if s>.3 else im
rs=np.random.RandomState(3); foamtex2=np.abs(sum(cv2.resize(rs.rand(H//q+2,W//q+2).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*w for q,w in((70,.45),(26,.33),(9,.22)))-.5)*2.4
def wave_wipe(a,b,u,seed=0):
    x=np.arange(W); y=H*(1.15-1.40*u)+46*np.sin(x/170+seed)+22*np.sin(x/61+2+seed); d=(np.arange(H)[:,None]-y[None,:]).astype(np.float32); m=np.clip(d/6,0,1)[...,None]; o=a*(1-m)+b*m
    f=np.zeros((H,W),np.float32)
    for off,wdt,g in((34,46,1.5),(120,95,.95),(235,120,.55)): f=np.maximum(f,g*(1-np.abs(d-off)/wdt)-1.25*foamtex2)
    f=np.clip(f*2.6,0,1)[...,None]*np.clip((d+14)/14,0,1)[...,None]; tq=np.array([170,162,52],np.float32); k=np.clip(1-np.abs(d-190)/330,0,1)[...,None]*.62
    o=o*(1-k*m)+tq*k*m; o=o*(1-.94*f)+np.array([232,240,236])*.94*f; return np.clip(o,0,255).astype(np.uint8)
mixf=lambda a,b,k:cv2.addWeighted(a,1-k,b,k,0)
# ---- real RK Beach, 4K, full-height crop following the shore; graded gently towards the film's warm light
grade=lambda im,m=(.97,1.05,1.13),k=1.10:np.clip(im.astype(np.float32)*np.array(m)*k-4,0,255).astype(np.uint8)
TRK={k:sorted((int(a),b) for a,b in v.items()) for k,v in json.load(open(VO+'track.json')).items()}
RATE=.55
def rk_src(t): L_=END-rk0; return max(0,20.2-L_*RATE)+t*RATE, 2080+545*ease(t/2.4)
def rk(t):
    st,x=rk_src(t); q=st*C('rk',FT+'E4k.mp4').f; a=C('rk').fr(int(q)); b=C('rk').fr(int(q)+1); im=cv2.addWeighted(a,1-q%1,b,q%1,0); return grade(cv2.resize(cv2.warpAffine(im,np.float32([[1,0,-x],[0,1,0]]),(1215,2160),flags=cv2.INTER_LINEAR),(W,H),interpolation=cv2.INTER_AREA))
def rk_pt(key,t):
    st,x=rk_src(t); k=st*30000/1001; q=TRK[key]; X=np.interp(k,[a for a,_ in q],[b[0] for _,b in q]); Y=np.interp(k,[a for a,_ in q],[b[1] for _,b in q]); return (X-x)*W/1215,Y*H/2160
def rkA(u): im=C('rkA',FT+'E4k.mp4').raw(.3+u); x=760+50*u; return grade(cv2.resize(cv2.warpAffine(im,np.float32([[1,0,-x],[0,1,0]]),(1215,2160),flags=cv2.INTER_LINEAR),(W,H),interpolation=cv2.INTER_AREA))
# ---- real photos: a slow move inside the photo (position of the frame centre and its width in photo pixels)
PHD=VO+'ph/'; _ph={}
def photo(n,cx,cy,w):
    if n not in _ph: im=cv2.imread(PHD+n+'.jpg'); _ph[n]=[im,cv2.resize(im,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)]
    z=W/w; im=_ph[n][0]; h=w*H/W; cx=min(im.shape[1]-w/2,max(w/2,cx)); cy=min(im.shape[0]-h/2,max(h/2,cy)); f=1
    if z<.75: im=_ph[n][1]; f=.5
    return cv2.warpAffine(im,np.float32([[z/f,0,W/2-cx*z],[0,z/f,H/2-cy*z]]),(W,H),flags=cv2.INTER_CUBIC if z>.75 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
NX=lambda u:(1250+800*ease(u/3.2),1224+250*ease((u-.6)/4.5),1377-420*ease((u-.6)/4.5))
def f_nose(t): return grade(photo('nose',*NX(t-nose0)),(.93,1.02,1.09),1.06)
def nose_pt(x,y,t): cx,cy,w=NX(t-nose0); h=w*H/W; cx=min(3264-w/2,max(w/2,cx)); cy=min(2448-h/2,max(h/2,cy)); return (x-cx)*W/w+W/2,(y-cy)*W/w+H/2
PX=lambda u:(2725-30*ease(u/2.6),1545,1660-60*ease(u/2.6))
def prt_pt(x,y,t): cx,cy,w=PX(t-prt0); h=w*H/W; cx=min(4096-w/2,max(w/2,cx)); cy=min(3072-h/2,max(h/2,cy)); return (x-cx)*W/w+W/2,(y-cy)*W/w+H/2
def f_prt(t): u=t-prt0; return grade(photo('port',*PX(u)),(.97,1.0,1.05),1.02)
# ---- cut list
SH=[]; cut=lambda g,d=.12:S[g]-d
def shot(n,a,b,f): SH.append((n,a,b,f))
mid5=wd(5,T_('But','కానీ'))-.10; wall0=wd(13,T_('We','అలలని'))-.12; dr=wd(16,T_('Dredgers','డ్రెడ్జర్లు'))-.10; port0=wd(18,T_('but','కానీ'))-.10; now=wd(20,T_('Today','ఇప్పుడు'))-.10
c3,c31,c6,c7,c8,c10,c12,c14,c15,c16,c17,c18,c19,c20,c21=[cut(i) for i in(3,31,6,7,8,10,12,14,15,16,17,18,19,20,21)]
nose0=wd(31,T_('See','దూరంగా'))-.12; prt0=wd(31,T_('Ships','ఓడలు'))-.10; c32=wd(31,T_('it','వెళ్తాయి'))-.05; yr=wd(4,T_('hundred','వందేళ్లు')); c4=wd(4,T_('Vizag','వైజాగ్'))-.12
dv=wd(10,T_('Our','మన'))-.08; rk0=(wd(20,'తిరిగి')+.15 if TE else E[20]+.12)
cd0=wd(21,T_('one','ఒక్క'))-.30; END=E[22]+.34; PRE=30/24
ht=lambda t:warp(t,[(0,0),(6,6),(c3,10.5)]); hz=lambda t:1+.16*ease((ht(t)-7.0)/4.6)   # the frame closes in on the two ships and keeps the cut edge of the model's channel out of the picture
hp=lambda x,y,t:(x*hz(t),(y-.6*H)*hz(t)+.6*H)
def f_hook(t):
    im=C('hook').at(t) if t<6 else C('hook').atb(ht(t)); z=hz(t)
    return im if z<1.0005 else cv2.warpAffine(im,np.float32([[z,0,0],[0,z,.6*H*(1-z)]]),(W,H),flags=cv2.INTER_CUBIC)
shot('hook',0,c3,f_hook)
def f_rew(t):
    u=t-c3; im=C('rewind').at(u); im=blur(im,3.2*ease((u-.1)/.5)*(1-ease((u-(c31-c3-.5))/.45))); return draw_card(im,u-.1,c31-c3-.15,hl=wd(3,T_("Vizag",'వైజాగ్'))-c3-.2)
shot('rewind',c3,c31,f_rew)
shot('rkA',c31,nose0,lambda t:rkA(t-c31)); shot('nose',nose0,prt0,f_nose); shot('prt',prt0,c32,f_prt)
# today's city from above, then the same view a hundred years earlier
wtd=[(c32,0.),(yr-.1,5.0),(c4,6.75)]
def f_td(t):
    q=warp(t,wtd); k=ease((t-yr+.05)/.95)
    if k<=0: return C('today').at(q)
    b=C('reveal').at(max(0,q-4.5)); return b if k>=1 else mixf(C('today').at(min(q,6.9)),b,k)
shot('td',c32,c4,f_td)
wbt=[(c4,max(0,11.75-(mid5-c4)*1.22)),(mid5,11.75)]; shot('boat',c4,mid5,lambda t:C('boat').at(warp(t,wbt)))
shot('clipA',mid5,c6,lambda t:C('A',CA,3.0).at(t-mid5))
shot('site',c6,c7,lambda t:C('site').at(t-c6))
stick=wd(7,T_('two','రెండు')); wrev=[(c7,6.6),(wd(7,T_('A','వెనకాల'))-.05,8.8),*([] if TE else [(wd(7,'swamp')+.45,11.2)]),(wd(7,T_('Except','కానీ')),12.0),(stick,13.0),(c8,17.1)]
shot('reveal',c7,c8,lambda t:C('reveal').atb(warp(t,wrev)-4.5))
pushD=2.8; bl=c10-c8-pushD; b0=max(0,5.9-bl)
def f_B(t):
    u=t-c8
    if u<bl: return C('B',CB).at(min(5.9,b0+u*(5.9-b0)/bl))
    q=u-bl; im=C('push',OLD+'push.mp4').at(q); return mixf(C('B',CB).at(5.9),im,q/.21) if q<.21 else im
shot('clipB',c8,c10,f_B)
wch=[(dv,1.7),(c12,13.3)]; shot('dive',c10,dv,lambda t:C('dive').at(warp(t,[(c10,0),(dv,2.38)]))); shot('channel',dv,c12,lambda t:C('channel').at(warp(t,wch)))
shot('pit',c12,wall0,lambda t:C('pit').at(warp(t,[(c12,0),(S[13],6.3),(wall0,6.3+min(3.2,max(2.6,wall0-S[13])))])))
shot('wall',wall0,c14,lambda t:C('wall').at(t-wall0))
shot('tow',c14,c15,lambda t:C('tow').atb(warp(t,[(c14,0),(c15,8.2)])))
shot('build',c15,c16,lambda t:C('build').at(warp(t,[(c15,0),(c16,6.1)])))
shot('system',c16,dr,lambda t:C('system').at(warp(t,[(c16,0),(dr,4.95)])))
shot('section',dr,c17,lambda t:C('section').at(warp(t,[(dr,.2),(c17,min(5.7,max(4.9,c17-dr+.2)))])))
shot('arrive',c17,c18,lambda t:C('arrive').at(warp(t,[(c17,0),(c18,9.9)])))
shot('clipC',c18,port0,lambda t:C('C',CC,.5 if TE else .7).at(t-c18))
shot('port',port0,c19,lambda t:C('port2').at(t-port0))
shot('shore',c19,c20,lambda t:C('shore').at(warp(t,[(c19,0),(c20,7.05)])))
shot('caught',c20,now,lambda t:C('caught').at(t-c20))
w3=[(now,.25),(rk0,5.95)]; shot('today3',now,rk0,lambda t:C('today3').at(warp(t,w3)))
def f_end(t):
    u=t-rk0; im=rk(u); v=t-cd0
    if v>-.05: im=draw_card(im,v,99,hl=.75,cy0=.598,zoom=False,out=False,side='right')
    return im
shot('rk',rk0,9999,f_end)
WIPE={'rewind','rkA','channel','rk','section'}; DISS={'clipA':.30,'today3':.45,'caught':.35,'port':.35,'clipC':.30,'shore':.35,'nose':.30,'prt':.30,'td':.35,'boat':.40,'site':.30,'reveal':.45}
def base(t):
    for i,(n,a,b,f) in enumerate(SH):
        if a<=t<b:
            im=f(t)
            if n in DISS and t-a<DISS[n]: im=mixf(SH[i-1][3](a-.001),im,(t-a)/DISS[n])
            if n in WIPE and t-a<.36: im=wave_wipe(SH[i-1][3](a-.001),im,.5+(t-a)/.72,i)
            elif i+1<len(SH) and SH[i+1][0] in WIPE and b-t<.36: im=wave_wipe(im,SH[i+1][3](b+.001),.5-(b-t)/.72,i+1)
            return im
def frame(t):
    # the wave uncovers the last 1.25 s before frame one, and has left the picture before the end: the join is two neighbouring frames of one shot
    if t>END-1.15: return wave_wipe(base(t),C('pre').at(t-(END-PRE)),1.06*(t-(END-1.15))/.85,7) if t<END-.30 else C('pre').at(t-(END-PRE))
    return base(t)
# ---- words on screen
EV=[]; PINS=[]; lab_xy={}; ts=lambda x:f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"; AMB='{\\c&H0024B2FF&}'
def ev(a,b,s,x=60,y=230,st='Chip'):
    if b-a>.2: EV.append(f"Dialogue: 1,{ts(a)},{ts(b)},{st},,0,0,0,,{{\\an7\\pos({x},{y})\\fad(150,150)}}{s}")
from PIL import ImageFont,features
FD='/tmp/filmfonts'; os.makedirs(FD,exist_ok=True); subprocess.run(f"find {R}pipeline -name '*.ttf' -exec cp -n {{}} {FD}/ \\; 2>/dev/null",shell=True)
CS=84 if TE else 80; CAPF=[q for q in (subprocess.run(['fc-scan','-f','%{file}|%{fullname}|%{family}\n']+[FD+'/'+x for x in os.listdir(FD)],capture_output=True,text=True).stdout.split('\n')) if ('WhyTelugu Black' if TE else 'Archivo Black') in q][0].split('|')[0]
_f=ImageFont.truetype(CAPF,100); _as=sum(_f.getmetrics()); tw=lambda q:_f.getlength(q)*CS/_as   # libass sizes a font by its full line height
def phrases(line):
    ph=[]; MAXW=930
    for s in re.split(r'(?<=[.?!])\s+',line):
        w=s.split(); best=None
        for k in range(1,len(w)+1):
            for c in itertools.combinations(range(1,len(w)),k-1):
                q=[' '.join(w[a:b]) for a,b in zip((0,)+c,c+(len(w),))]; ws=[tw(x) for x in q]
                if max(ws)>MAXW and k<len(w): continue
                bad=('డెబ్బై','మూడు','రెండు','పది','ఒక','ఈ','ఏడాదికి','దాదాపు','మీ','మన','ఆ','the','a','an','of','to','in','for','from','and','her','its','this','your','our','two','one','three','seventy-two','be','is','was','San','SS','Nagpur','Bengal','RK','at','could','that','Ravindranatha','Vizag','way','got','or','మధ్య','పోర్ట్','SS','ఎస్‌ఎస్')
                cost=sum((x/33-sum(ws)/33/k)**2 for x in ws)-sum(60 for x in q[:-1] if x.endswith((',','...')))+sum(700 for x in q[:-1] if x.split()[-1].strip(',') in bad)
                if best is None or cost<best[0]: best=(cost,q)
            if best: break
        ph+=best[1]
    return ph
def say(g,y=1446):
    w=[x for x in WT if x['g']==g-1]; line=L[g]; dw=line.split(); st=[None]*len(dw)
    for bl_ in difflib.SequenceMatcher(None,[nm(q) for q in dw],[nm(x['w']) for x in w],autojunk=False).get_matching_blocks():
        for j in range(bl_.size): st[bl_.a+j]=w[bl_.b+j]['s']
    if st[0] is None: st[0]=S[g]
    for i in range(len(dw)):
        if st[i] is None: j=next((k for k in range(i,len(dw)) if st[k] is not None),None); st[i]=(st[i-1]+(st[j] if j else E[g]))/2
    ph=phrases(line); k=0; T0=[]
    for p in ph: T0.append(st[k]); k+=len(p.split())
    nxt=S[ORD[ORD.index(g)+1]]-.06 if g!=ORD[-1] else END
    for i,p in enumerate(ph):
        en=T0[i+1]-.05 if i+1<len(ph) else (nxt if g==21 else min(nxt,E[g]+.25)); w_=p.split(); j0=sum(len(q.split()) for q in ph[:i]); CAPS.append((max(0,T0[i]-.05),en,w_,[st[j0+j] for j in range(len(w_))],y))
def labels(n):
    d={}; p=(SRC if os.path.exists(SRC+n+'.mp4') else OLD)+f'lbl_{n}.txt'
    if os.path.exists(p):
        for l in open(p):
            x=l.split()
            if x and x[0]=='LBL': d[(int(x[1]),x[2])]=(float(x[3])*W,float(x[4])*H)
    return d
def pin(n,key,text,a,b,x,y,tm,amber=False,w=330,clampx=None,first=0,st='Chip',dy=84,fn=None):
    """text box with a line to a real point of the 3D world; tm(t) = time inside the rendered shot"""
    lb=labels(n) if fn is None else {}; ev(a,b,(AMB if amber else '')+text,x,y,st); X,Y=x+w/2,y+dy
    def f(im,t):
        if not a<=t<b: return im
        k=int(round(tm(t)*24)) if tm else 0; p=fn(t) if fn else (lb.get((k,key)) or lb.get((k-1,key)) or lb.get((k+1,key)))
        if p is None: return im
        px,py=p
        if clampx: px=min(clampx*W,max((1-clampx)*W,px))
        if not(0<px<W and 0<py<H): return im
        g=ease((t-a)/.3)*ease((b-t)/.2); col=(36,178,255) if amber else (255,255,255); ov=im.copy(); A_,B_=(int(X),int(Y)),(int(px),int(py))
        for wdt,cc in((9,(20,18,16)),(4,col)): cv2.line(ov,A_,B_,cc,wdt,cv2.LINE_AA)
        for rd,cc in((13,(20,18,16)),(9,col)): cv2.circle(ov,B_,rd,cc,-1,cv2.LINE_AA)
        return cv2.addWeighted(ov,g,im,1-g,0)
    PINS.append(f)
CAPS=[]
for g in ORD: say(g)
REC=T_('RECONSTRUCTION','పునర్నిర్మాణ దృశ్యం'); ILL=T_('ILLUSTRATION','ఉదాహరణ దృశ్యం'); SIM=T_('SIMPLIFIED MODEL · NOT TO SCALE','సులభంగా చూపిన నమూనా'); SAT=T_('VIZAG TODAY · SATELLITE','ఈరోజు వైజాగ్ · శాటిలైట్')
SMC='Contains modified Copernicus Sentinel data 2026'
for a,b,s in((.3,c3,REC),(c4+.2,mid5,REC),(mid5+.1,c6,ILL),(c8+.1,c10-.3,ILL),(c10+.1,wall0,SIM),(wall0,c16,REC),(c16,c17,SIM),(c17,c18,REC),(c18+.1,port0,ILL),(c19+.2,now,SIM)): ev(a,b,s,60,150,'Small')
t0=wd(2,T_('They','రెండు'))-.1
ev(t0,c3-.35,T_('SS JANUS','ఎస్ఎస్ జానస్'),640,420); ev(t0+.7,c3-.35,T_('WELLESDON','వెల్లెస్‌డన్'),70,560)
def hookpins(im,t):
    lb=labels_h
    for key,a,X,Y in(('janus',t0,795,504),('well',t0+.7,215,644)):
        if a<=t<c3-.35:
            p=lb.get((int(round(ht(t)*24)),'janus'))
            if key=='janus':
                if p is None: continue
                px,py=hp(p[0],p[1]-.012*H,t); px=min(.93*W,px)
            else: px,py=hp((.148+.0187*(ht(t)-9.5))*W,wellY(t),t)
            g=ease((t-a)/.3)*ease((c3-.35-t)/.2); ov=im.copy()
            for wdt,cc in((9,(20,18,16)),(4,(255,255,255))): cv2.line(ov,(X,Y),(int(px),int(py)),cc,wdt,cv2.LINE_AA)
            for rd,cc in((13,(20,18,16)),(9,(255,255,255))): cv2.circle(ov,(int(px),int(py)),rd,cc,-1,cv2.LINE_AA)
            im=cv2.addWeighted(ov,g,im,1-g,0)
    return im
labels_h=labels('hook'); wellY=lambda t:.515*H
PINS.append(hookpins)
ev(c4+.3,c4+3.3,AMB+T_('BEFORE THE HARBOUR','హార్బర్ కట్టకముందు')); ev(wd(5,T_('manganese','మాంగనీస్'))-.1,c6,AMB+T_('MANGANESE ORE','మాంగనీస్ ఖనిజం'))
BES=T_('SEEN FROM BESIDE RK BEACH · TODAY','RK బీచ్ పక్క నుంచి · ఈరోజు')
ev(c31+.15,nose0,T_('RK BEACH · TODAY','RK బీచ్ · ఈరోజు'),60,150,'Small'); ev(c31+.15,nose0,'FOOTAGE: LENSKACHAKKAR / PEXELS',60,1850,'Tiny')
ev(nose0,prt0,BES,60,150,'Small'); ev(nose0,prt0,'PHOTOS: VIZAG EXPLORE, YOGI RAVI TEJA YEDLA / UNSPLASH',60,1850,'Tiny')
lit0=wd(31,T_('lighthouse','లైట్'))-.05; dn0=wd(31,T_("Dolphin's",'డాల్ఫిన్స్'))-.1
pin('','',T_("DOLPHIN'S NOSE",'డాల్ఫిన్స్ నోస్'),dn0,prt0-.05,480,1240,None,amber=True,w=430,dy=-18,fn=lambda t:nose_pt(2060,1560,t))
LI=cv2.imread(PHD+'light.jpg')[40:1440,350:1750]; LI=cv2.resize(LI,(520,520),interpolation=cv2.INTER_AREA); LM=np.zeros((520,520),np.uint8); cv2.circle(LM,(260,260),250,255,-1,cv2.LINE_AA)
def litpin(im,t):   # the lighthouse itself, opened out of its real place on the hill
    a,b=lit0,prt0-.05
    if not a<=t<b: return im
    g=ease((t-a)/.35)*ease((b-t)/.2); px,py=nose_pt(1835,1497,t); cx,cy,r=360+(px-360)*(1-g),640+(py-640)*(1-g),max(4,int(250*g)); ov=im.copy()
    for wdt,cc in((10,(20,18,16)),(4,(255,255,255))): cv2.line(ov,(int(cx),int(cy)),(int(px),int(py)),cc,wdt,cv2.LINE_AA)
    cv2.circle(ov,(int(px),int(py)),9,(255,255,255),-1,cv2.LINE_AA); q=r*2; L_=cv2.resize(LI,(q,q),interpolation=cv2.INTER_AREA); M_=cv2.resize(LM,(q,q),interpolation=cv2.INTER_AREA)[...,None].astype(np.float32)/255; y0,x0=int(cy)-r,int(cx)-r
    if y0>=0 and x0>=0: ov[y0:y0+q,x0:x0+q]=(ov[y0:y0+q,x0:x0+q]*(1-M_)+L_*M_).astype(np.uint8)
    cv2.circle(ov,(int(cx),int(cy)),r,(255,255,255),6,cv2.LINE_AA); return cv2.addWeighted(ov,min(1,g*1.6),im,1-min(1,g*1.6),0)
PINS.append(litpin)
ev(prt0+.05,c32,T_('VISAKHAPATNAM PORT · TODAY','విశాఖపట్నం పోర్ట్ · ఈరోజు'),60,150,'Small'); ev(prt0+.05,c32,'PHOTO: VIZAG EXPLORE / UNSPLASH',60,1850,'Tiny'); ev(prt0+.25,c32,AMB+T_('THE WAY INTO THE PORT','పోర్ట్‌లోకి వెళ్లే దారి'),60,240)
td=lambda t:warp(t,wtd); tdx=yr+.1
ev(c32+.1,tdx,SAT,60,150,'Small'); ev(c32+.1,tdx,SMC,60,1850,'Tiny'); ev(tdx+.1,c4,T_('THE SAME PLACE, 1920s · RECONSTRUCTION','అదే చోటు, 1920లలో · పునర్నిర్మాణ దృశ్యం'),60,150,'Small')
tl=wd(32,T_('like','లైక్'))-.12
pin('today','nose',T_("DOLPHIN'S NOSE",'డాల్ఫిన్స్ నోస్'),c32+.25,tl-.02,60,330,td,amber=True,w=400)
pin('today','mouth',T_('PORT ENTRANCE','పోర్ట్ ముఖద్వారం'),c32+1.0,tl-.02,560,1180,td,w=400,dy=-18)
sx=S[6]+.2; q6=wd(6,T_('Where','మీరైతే'))-.15; sm=lambda t:t-c6
ev(c6+.1,q6-.05,REC,60,150,'Small'); pin('site','nose',T_("DOLPHIN'S NOSE",'డాల్ఫిన్స్ నోస్'),c6+.35,q6-.1,60,420,lambda t:t-c6,amber=True,w=400,clampx=.93,fn=None); ev(q6,c7-.1,T_('YOUR PICK · AN ILLUSTRATION','మీరే ఎంచుకోండి · ఊహాత్మకం'),60,150,'Small')
for i_,(key,tx,x,y,w) in enumerate((('a',T_('1 · OPEN BEACH','1 · తెరిచిన తీరం'),560,1250,400),('b',T_('2 · TOWN SHORE','2 · ఊరి ఒడ్డు'),250,1120,400),('c',T_('3 · BEHIND THE HILL','3 · కొండ వెనక'),420,330,500))):
    pin('site',key,tx,q6+.28*i_,c7-.08,x,y,sm,amber=True,w=w,dy=84 if y<900 else -18,clampx=.95)
tr=trv=lambda t:warp(t,wrev)
ev(c7,c8-.05,T_('THE SAME PLACE, 1920s · RECONSTRUCTION','అదే చోటు, 1920లలో · పునర్నిర్మాణ దృశ్యం'),60,150,'Small')
pin('reveal','swamp',T_('SWAMP','చిత్తడి నేల'),wd(7,T_('swamp','చిత్తడి'))+T_(.2,-.3),wd(7,T_('Except','కానీ'))-.1,640,300,trv,w=270); pin('reveal','stick',T_('2–3 FEET AT TIMES','కొన్నిసార్లు 2–3 అడుగులే'),stick-.1,c8-.05,300,420,trv,amber=True,w=480)
chE=c8+.35+(c10-pushD-c8-.5)*.46; ev(c8+.35,chE,AMB+T_('SWAMP TO HARBOUR','చిత్తడి నేల నుంచి హార్బర్')); ev(c8+.35,chE,'1927–1933',60,330,'Small')
wdv=lambda t:warp(t,[(c10,0),(dv,2.38)]); pin('dive','chan',T_('OUR NEW CHANNEL','మన కొత్త దారి'),c10+.2,dv-.35,480,300,wdv,w=500); ev(dv+.5,S[11]+.5,T_('SHIP CHANNEL','ఓడల దారి')); ev(wd(11,T_('about','ఏడాదికి'))-.1,c12-.1,T_('ONE OLD ESTIMATE','పాత అంచనా'),60,330,'Small'); ev(wd(11,T_('about','ఏడాదికి'))-.1,c12-.1,AMB+T_('≈ 1 MILLION TONS OF SAND A YEAR'.replace('≈ ','ABOUT '),'ఏడాదికి దాదాపు 10 లక్షల టన్నుల ఇసుక'))
tp=lambda t:warp(t,[(c12,0),(S[13],6.3),(wall0,6.3+min(3.2,max(2.6,wall0-S[13])))])
pin('pit','trap',T_('SAND TRAP','ఇసుక గొయ్యి'),wd(12,T_('deep','లోతైన')),S[13]-.1,90,300,tp,amber=True); pin('wall','bw',T_('A WALL HERE?','ఇక్కడ గోడ?'),wall0+1.0,c14-.1,330,420,lambda t:t-wall0,amber=True,w=360)
j1=wd(14,T_('This','ఇదే'))-.1; j2=wd(14,T_('seventy-two','డెబ్బై'))-.1; j3=wd(14,T_('three','మూడు'))-.1
ev(j1,j2-.1,T_('SS JANUS · BUILT 1910','ఎస్ఎస్ జానస్ · 1910')); ev(j2,j3-.05,'£72,000'); ev(j3,c15-.1,AMB+T_('£72,000 TO £3,000','£72,000 నుంచి £3,000'))
ev(c15+.2,c15+2.1,T_('JANUS + WELLESDON','జానస్ + వెల్లెస్‌డన్')); pin('build','bw',T_('BREAKWATER','అలలను ఆపే గోడ'),wd(15,T_('pile','చుట్టూ'))-.1,c16-.1,300,420,lambda t:warp(t,[(c15,0),(c16,6.1)]),w=420)
pin('system','trap',T_('SAND TRAP','ఇసుక గొయ్యి'),wd(16,T_('sand','ఇసుక'))-.2,dr-.1,90,300,lambda t:warp(t,[(c16,0),(dr,4.95)]),amber=True)
ts_=lambda t:warp(t,[(dr,.2),(c17,min(5.7,max(4.9,c17-dr+.2)))])
pin('section','trap',T_('SAND TRAP','ఇసుక గొయ్యి'),dr+.4,dr+(c17-dr)*.52,90,300,ts_,amber=True); pin('section','chan',T_('SHIP CHANNEL','ఓడల దారి'),dr+(c17-dr)*.68,c17-.1,600,380,ts_,w=330,clampx=.9)
ev(c17+.1,c17+3.6,AMB+T_('7 OCTOBER 1933','7 అక్టోబర్ 1933')); ev(wd(17,T_('Jaladurga','జలదుర్గ'))-.1,wd(17,T_('No','ఈసారి'))-.1,T_('SS JALADURGA','ఎస్ఎస్ జలదుర్గ'),60,330)
s1=wd(18,T_('shipyard','షిప్‌యార్డ్'))-.1; s2=wd(18,T_('oil','ఆయిల్'))-.1; ev(s1,port0-.1,T_('SHIPYARD · 1941','షిప్‌యార్డ్ · 1941')); ev(s2,port0-.1,AMB+T_('OIL REFINERY · 1957','ఆయిల్ రిఫైనరీ · 1957'),60,330)
ev(port0+.1,c19-.1,SAT,60,150,'Small'); ev(port0+.1,c19-.1,SMC,60,1850,'Tiny'); pin('port','harbour',T_('VIZAG HARBOUR','వైజాగ్ హార్బర్'),port0+.3,wd(181,T_('Share','పంపండి'))-.65,560,300,lambda t:t-port0,amber=True,w=400)
tsq=lambda t:warp(t,[(c19,0),(c20,7.05)])
pin('shore','trap',T_('SAND STOPS HERE','ఇసుక ఇక్కడే ఆగింది'),wd(19,T_('With','హార్బర్'))-.1-1.2,wd(19,T_('With','హార్బర్'))+.9,60,300,tsq,amber=True,w=480); pin('shore','line',T_('THE OLD BEACH LINE','పాత తీరం గీత'),wd(19,T_('And','తీరం'))-.1,c20-.1,470,330,tsq,amber=True,w=430)
pin('caught','trap',T_('SAND TRAP','ఇసుక గొయ్యి'),c20+.3,now-.1,420,330,lambda t:t-c20,amber=True)
t3=lambda t:warp(t,w3); ev(now+.2,rk0,T_('SATELLITE VIEW · SAND ROUTE ILLUSTRATED','శాటిలైట్ దృశ్యం · ఇసుక దారి ఊహాచిత్రం'),60,150,'Small'); ev(now+.2,rk0,SMC,60,1850,'Tiny')
pin('today3','trap',T_("TODAY'S SAND TRAP",'ఈరోజు ఇసుక గొయ్యి'),now+.25,now+(rk0-now)*.38,60,1010,t3,amber=True,w=420,dy=-18); pin('today3','rk',T_('RK BEACH','RK బీచ్'),now+(rk0-now)*.68,rk0-.05,640,300,t3,w=270,clampx=.94)
ev(now+(rk0-now)*.40,now+(rk0-now)*.67,T_('MOVED BY DREDGER AND PIPE','డ్రెడ్జర్, పైప్‌తో తరలిస్తారు'),60,1250)
ev(rk0+.3,END-1.2,T_('RK BEACH TODAY · SAND SENT BACK HERE','RK బీచ్ ఈరోజు · ఇసుకని పంపేది ఇక్కడికే'),60,150,'Small'); ev(rk0+.3,END-1.2,'FOOTAGE: LENSKACHAKKAR / PEXELS',60,1850,'Tiny')
pin('','',T_('TU-142 AIRCRAFT MUSEUM','TU-142 విమాన మ్యూజియం'),rk0+1.0,cd0-.02,100,420,None,w=780,fn=lambda t:rk_pt('tu',t-rk0),clampx=.97); pin('','',T_('INS KURSURA SUBMARINE','INS కురుసుర జలాంతర్గామి'),rk0+1.6,cd0-.02,100,1180,None,amber=True,w=780,fn=lambda t:rk_pt('sub',t-rk0),dy=-18,clampx=.97)
# a comment box the viewer could fill in: town + question, typed just above the comment that started this film
cb0=wd(21,T_('Tell','కామెంట్'),0 if not TE else 1)-.15; cb1=END-1.2; CBT=T_('Your town + One question','మీ ఊరి పేరు + మీ ప్రశ్న'); ev(cb0+.05,cb1,T_('COMMENT LIKE THIS','ఇలా కామెంట్ చేయండి'),60,648); ev(cb0+.35,cb1,'{\\c&H00141312&\\bord0\\fs%d}'%T_(50,56)+CBT,196,T_(811,801),'Box')
def combox(im,t):
    if not cb0<=t<cb1: return im
    g=ease((t-cb0)/.25)*ease((cb1-t)/.2); def_=im.copy(); x0,y0,w,h=60,768,860,136
    cv2.rectangle(def_,(x0+68,y0),(x0+w-68,y0+h),(238,244,246),-1)
    for cx in(x0+68,x0+w-68): cv2.circle(def_,(cx,y0+68),68,(238,244,246),-1,cv2.LINE_AA)
    cv2.circle(def_,(x0+68,y0+68),44,(36,178,255),-1,cv2.LINE_AA); cv2.circle(def_,(x0+68,y0+54),15,(238,244,246),-1,cv2.LINE_AA); cv2.ellipse(def_,(x0+68,y0+96),(27,20),0,180,360,(238,244,246),-1,cv2.LINE_AA)
    return cv2.addWeighted(def_,g,im,1-g,0)
PINS.append(combox)
# ---- Dolphin's Nose keeps one amber outline: in the photo, over the satellite view and in the 1920s model
_sk=[(1640,1622),(1656,1608),(1672,1590)]+[(int(x),int(y)) for x,y in json.load(open(HERE+'hill_skyline.json'))]
def glowline(im,P,g,k=1.):
    if len(P)<2 or g<=0: return im
    n=max(2,int(len(P)*k)); P=np.round(np.array(P[:n])*8).astype(np.int32); ov=im.copy()
    for wdt,cc in((13,(22,20,18)),(6,(36,178,255))): cv2.polylines(ov,[P],False,cc,wdt,cv2.LINE_AA,3)
    return cv2.addWeighted(ov,g*.95,im,1-g*.95,0)
hl0=max(nose0+.25,wd(31,T_('hill','కొండ'))-.45)
def hillphoto(im,t):
    if not hl0<=t<prt0: return im
    return glowline(im,[nose_pt(x,y,t) for x,y in _sk],ease((prt0-t)/.2),ease((t-hl0)/.8))
PINS.insert(0,hillphoto)
CAMD=HERE+'../world/cams/'; _cam={}
def camof(sh):
    if sh not in _cam: _cam[sh]={int(l.split()[1]):np.array([float(q) for q in l.split()[2:]]) for l in open(CAMD+sh+'.txt') if l.startswith('CAM')}
    return _cam[sh]
ZC=-560; _hp={}; _X,_Z=np.meshgrid(-2500+np.arange(901)*3000/900.,-2100+np.arange(781)*2600/780.)
def hillpts(which):
    if which not in _hp:
        h=np.fromfile(CAMD+f'heights_{which}.bin',np.float32).reshape(261,301); h=cv2.resize(h,(901,781),interpolation=cv2.INTER_LINEAR)
        _,lb=cv2.connectedComponents(((h>9)&(((_X+640)/640)**2+(_Z/455)**2<1)).astype(np.uint8)); m=lb==lb[np.argmin(abs(_Z[:,0]+50)),np.argmin(abs(_X[0]+600))]; ce=m
        _hp[which]=(np.stack([_X[m],h[m],_Z[m]],1),np.stack([_X[ce],h[ce],_Z[ce]],1))
    return _hp[which]
def proj(P,c): q=P-c[:3]; z=np.maximum(1.,q@c[3:6]); th=c[12]; return np.stack([(.5+q@c[6:9]/z/th)*W,(.5-q@c[9:12]/z/th*W/H)*H],1),z
_hc={}
def hillcontour(sh,k):
    if (sh,k) in _hc: return _hc[sh,k]
    _HP,_CP=hillpts('today' if sh=='today' else '1920s'); cs=camof(sh); c=cs[min(max(cs),max(min(cs),k))]; p,z=proj(_HP,c); pad=200; w2,h2=(W+2*pad)//4,(H+2*pad)//4; q=np.round((p+pad)/4).astype(int); ok=(q[:,0]>=0)&(q[:,0]<w2)&(q[:,1]>=0)&(q[:,1]<h2); M=np.zeros((h2,w2),np.uint8); M[q[ok,1],q[ok,0]]=255
    st=3.34*W/(c[12]*np.median(z))/4; ks=2*int(st*1.6+1)+1; M=cv2.morphologyEx(M,cv2.MORPH_CLOSE,np.ones((ks,ks),np.uint8)); M=cv2.GaussianBlur(cv2.resize(M,None,fx=2,fy=2,interpolation=cv2.INTER_LINEAR),(0,0),5); cn,_=cv2.findContours((M>127).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    if not cn: _hc[sh,k]=[]; return []
    C_=max(cn,key=cv2.contourArea)[:,0].astype(np.float32); n=len(C_); K_=9; C_=sum(np.roll(C_,i,0) for i in range(-K_,K_+1))/(2*K_+1); P=C_*2-pad
    cp,_z=proj(_CP,c); D=cv2.distanceTransform(255-cv2.dilate(_pts(cp,pad,w2,h2),np.ones((5,5),np.uint8)),cv2.DIST_L2,3); qi=np.clip(np.round((P+pad)/4).astype(int),0,[w2-1,h2-1]); keep=P[:,0]>-pad+30
    bk,_=proj(np.array([[-640.,90.,-440.]]),c); i0=int(np.argmin(keep)) if not keep.all() else int(np.argmin(((P-bk[0])**2).sum(1)));   # always drawn from the same point of the hill
    keep=np.roll(keep,-i0); P=np.roll(P,-i0,0); runs=[];a_=None
    for i,v in enumerate(list(keep)+[False]):
        if v and a_ is None: a_=i
        if not v and a_ is not None:
            if i-a_>25: runs.append(P[a_:i])
            a_=None
    _hc[sh,k]=runs; return runs
def _pts(p,pad,w2,h2):
    M=np.zeros((h2,w2),np.uint8); q=np.round((p+pad)/4).astype(int); ok=(q[:,0]>=0)&(q[:,0]<w2)&(q[:,1]>=0)&(q[:,1]<h2); M[q[ok,1],q[ok,0]]=255; return M
def hill3d(sh,a,b,tm,grow=.7):
    def f(im,t):
        if not a<=t<b: return im
        for r in hillcontour(sh,int(round(tm(t)*24))): im=glowline(im,r,ease((t-a)/.25)*ease((b-t)/.3),ease((t-a)/grow))
        return im
    PINS.insert(0,f)
hill3d('today',c32+.05,c4-.05,lambda t:td(t)); hill3d('site',c6+.2,c7+.0,lambda t:t-c6); hill3d('reveal',c7+.3,wd(7,T_('A','వెనకాల'))+.5,lambda t:trv(t))
# the channel ships use, traced on the water of the port photo
CH=[(878,690),(950,668),(1030,653),(1120,640),(1210,626),(1300,611),(1380,600)]; CH=np.array(CH,float)*2.56; _d=np.r_[0,np.cumsum(np.hypot(*np.diff(CH,axis=0).T))]
def channel_(im,t):
    if not prt0+.25<=t<c32: return im
    g=ease((t-prt0-.25)/.25)*ease((c32-t)/.15); k=ease((t-prt0-.25)/.9); ov=im.copy(); n=13; ph=(t*1.1)%1
    for i in range(-1,n):
        a_,b_=(i+ph)/n,(i+ph+.58)/n; a_,b_=max(0,a_),min(k,b_)
        if b_<=a_: continue
        q=[prt_pt(np.interp(v*_d[-1],_d,CH[:,0]),np.interp(v*_d[-1],_d,CH[:,1]),t) for v in (a_,b_)]; q=[(int(x),int(y)) for x,y in q]
        cv2.line(ov,*q,(20,18,16),13,cv2.LINE_AA); cv2.line(ov,*q,(36,178,255),7,cv2.LINE_AA)
    return cv2.addWeighted(ov,g,im,1-g,0)
PINS.append(channel_)
# ---- like, share, subscribe / follow: small badges, drawn for each platform
import cairocffi as cairo,math
def overlay(img,draw):
    sf_=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(sf_); draw(c); sf_.flush(); a=np.frombuffer(bytes(sf_.get_data()),np.uint8).reshape(H,W,4); al=a[:,:,3:4].astype(np.float32)/255
    return (img.astype(np.float32)*(1-al)+a[:,:,:3].astype(np.float32)).clip(0,255).astype(np.uint8)
def thumb(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);c.rectangle(-30,-6,14,38);c.fill();c.move_to(-12,-6);c.line_to(-2,-30);c.curve_to(2,-44,18,-42,14,-24);c.line_to(10,-8);c.line_to(30,-8);c.curve_to(40,-8,40,2,34,6);c.curve_to(40,10,38,18,32,20);c.curve_to(36,24,34,31,28,32);c.line_to(-12,32);c.close_path();c.fill();c.restore()
def heart(c,x,y,s): c.save();c.translate(x,y);c.scale(s,s);c.move_to(0,30);c.curve_to(-46,0,-30,-36,0,-14);c.curve_to(30,-36,46,0,0,30);c.close_path();c.fill();c.restore()
def yt_share(c,x,y,s): c.save();c.translate(x,y);c.scale(s,s);c.move_to(-30,24);c.curve_to(-26,-6,-6,-14,10,-14);c.line_to(10,-32);c.line_to(38,-2);c.line_to(10,26);c.line_to(10,8);c.curve_to(-8,8,-22,12,-30,24);c.close_path();c.fill();c.restore()
def ig_share(c,x,y,s): c.save();c.translate(x,y);c.scale(s,s);c.move_to(-34,-4);c.line_to(34,-30);c.line_to(10,32);c.line_to(0,6);c.close_path();c.fill();c.set_source_rgba(.08,.07,.06,.9);c.set_line_width(3);c.move_to(0,6);c.line_to(34,-30);c.stroke();c.restore()
def badge(t0,icon,x,y,tap=.55,D=1.9):
    def f(im,t):
        u=t-t0
        if not 0<=u<D: return im
        def d(c):
            a=min(1,u/.15,(D-u)/.25); sc=1+.18*math.exp(-((u-tap)/.08)**2)-.08*(1-min(1,u/.15)); c.set_source_rgba(.07,.07,.06,.62*a); c.arc(x,y,78*sc,0,2*math.pi); c.fill(); c.set_source_rgba(1,.70,.14,a); icon(c,x,y,1.5*sc); r=(u-tap)/.45
            if 0<r<1: c.set_source_rgba(1,.70,.14,.7*(1-r)*a); c.set_line_width(5); c.arc(x,y,78+80*r,0,2*math.pi); c.stroke()
        return overlay(im,d)
    PINS.append(f)
tsh=wd(181,T_('Share','పంపండి'))-.60; badge(tl,heart if IG else thumb,540,1270); badge(tsh,ig_share if IG else yt_share,540,1270,D=min(1.9,c19-.05-tsh))
AVA=cv2.imread(R+'brand/avatars/'+('why_telugu_profile_2160.png' if TE else 'why_profile_2160.png')); AVA=cv2.resize(AVA,(120,120),interpolation=cv2.INTER_AREA); AVM=np.zeros((120,120),np.uint8); cv2.circle(AVM,(60,60),59,255,-1,cv2.LINE_AA)
ts0=chE+.1; ts1=min(c10-pushD-.15,ts0+3.0); SUBT=T_('FOLLOW FOR MORE CITY STORIES','మరిన్ని ఊరి కథలకి ఫాలో అవ్వండి') if IG else T_('SUBSCRIBE FOR MORE CITY STORIES','మరిన్ని ఊరి కథలకి సబ్‌స్క్రైబ్ చేయండి')
ev(ts0+.1,ts1,'{\\fs40}'+SUBT,222,1262,'Small')
def subpin(im,t):
    if not ts0<=t<ts1: return im
    g=ease((t-ts0)/.25)*ease((ts1-t)/.2); x,y=76,1224; r=im[y:y+120,x:x+120].astype(np.float32); m=AVM[...,None].astype(np.float32)/255*g; im=im.copy(); im[y:y+120,x:x+120]=(r*(1-m)+AVA*m).astype(np.uint8); cv2.circle(im,(x+60,y+60),60,(36,178,255),4,cv2.LINE_AA) if g>.5 else 0; return im
PINS.append(subpin)
CAPS.sort(key=lambda c:c[0])
for i,(a_,b_,w_,st_,y_) in enumerate(CAPS):   # the spoken word is amber; a caption always ends before the next one starts
    if i+1<len(CAPS): b_=min(b_,CAPS[i+1][0])
    for j in range(len(w_)):
        x0=a_ if j==0 else min(b_,st_[j]); x1=b_ if j==len(w_)-1 else min(b_,st_[j+1])
        if x1-x0<.01: continue
        EV.append(f"Dialogue: 2,{ts(x0)},{ts(x1)},Cap,,0,0,0,,{{\\an5\\pos(540,{y_})}}"+' '.join((AMB+q+'{\\c&H00FFFFFF&}') if n==j else q for n,q in enumerate(w_)))
F='WhyTelugu Black' if TE else 'Archivo Black'; ASS=f'/tmp/film_{LG}.ass'
open(ASS,'w').write(f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Chip,{F},{58 if TE else 52},&H00E2EEF4,&H00E2EEF4,&H33141312,&H00000000,0,0,0,0,100,100,0,0,3,16,0,7,0,0,0,1
Style: Small,{F if TE else 'Space Mono'},{40 if TE else 36},&H00D0DCE0,&H00D0DCE0,&H33141312,&H00000000,{0 if TE else -1},0,0,0,100,100,0,0,3,12,0,7,0,0,0,1
Style: Tiny,Space Mono,22,&H00C8D2D6,&H00C8D2D6,&H66141312,&H00000000,0,0,0,0,100,100,0,0,3,6,0,7,0,0,0,1
Style: Box,{F},50,&H00141312,&H00141312,&H00FFFFFF,&H00000000,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1
Style: Cap,{F},{CS},&H00FFFFFF,&H00FFFFFF,&H00141312,&H80000000,0,0,0,0,100,100,0,0,1,6,2,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""+'\n'.join(EV)+'\n')
def full(t):
    im=frame(t)
    if t<END-1.15:
        for p in PINS: im=p(im,t)
    return im
if STILL:
    ims=[]
    for i,t in enumerate(STILL):
        cv2.imwrite(f'/tmp/_f{LG}.png',full(t)); subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-t','0.2','-i',f'/tmp/_f{LG}.png','-vf',f"setpts=PTS+{t}/TB,ass={ASS}:fontsdir={FD},scale=432:-1",'-frames:v','1',f'/tmp/_f{LG}{i}.png']); ims.append(cv2.imread(f'/tmp/_f{LG}{i}.png'))
    r=[np.hstack(ims[i:i+10]+[np.zeros_like(ims[0])]*(max(0,10-len(ims[i:i+10])) if len(ims)>10 else 0)) for i in range(0,len(ims),10)]; cv2.imwrite(f'/tmp/film_{LG}.jpg',np.vstack(r),[1,86]); sys.exit()
# ---- sound
sf=R+'sfx/'; am=sf+'amb/'; SN=[]
def snd(f,t,vol=0,ss=0,d=None,fi=.05,fo=.3,lp=None):
    if t<0: ss-=t; d=(d+t) if d else d; t=0
    SN.append((f,t,vol,ss,d,fi,fo,lp))
snd(am+'surf_gap.mp3',0,-9,.35,1.4,.01,.9); snd(sf+'harbour_waves.wav',0,-9,5,c3+.3,.01,.6); snd(am+'waves_wall.mp3',.2,-13,0,9.6,.3,.8); snd(sf+'ship_creak.mp3',.1,-7,1,min(10,c3),.05,1.5); snd(sf+'water_bubbles.wav',.3,-12,0,5,.3,1.5); snd(sf+'boom_distant.wav',0,-10,.2,4,.02,1,400); snd(sf+'sub_knock.wav',wd(1,T_('on','కావాలనే'))-.05,-7)
wv=lambda t,v=-9:snd(am+'surf_gap.mp3',t-.38,v,0,1.9,.15,.9)
wv(c3); snd(sf+'paper_drop.wav',c3+.35,-9); snd(sf+'marker.wav',wd(3,T_('Vizag','వైజాగ్'))-.2,-11)
wv(c31,-8); snd(am+'night_seafront.mp3',c31,-9,0,min(10,c32-c31+.3),.2,.5); snd(sf+'harbour_waves.wav',nose0,-11,60,prt0-nose0+.3,.3,.4); snd(sf+'ui_pop.wav',lit0+.05,-12); snd(am+'ship_bell.mp3',prt0+.1,-12); snd(sf+'ui_pop.wav',tl+.5,-9); snd(sf+'city_bridge_air.mp3',c32,-13,0,yr-c32+.6,.3,.8); snd(sf+'sub_knock.wav',yr,-6); snd(sf+'wind_ambience.wav',yr,-12,20,c4-yr+.4,.5,.4)
snd(am+'ship_bell.mp3',c4+.1,-14); snd(sf+'ship_creak.mp3',c4+.2,-9,9,min(10,mid5-c4-.2),.3,.6); snd(am+'waves_wall.mp3',c4+1.8,-10,0,min(9.5,mid5-c4-1.8+.2),1.2,.4); snd(am+'boat_capsize.mp3',c4+(mid5-c4)*.63,-9,.3,2.6,.2,1)
snd(CA,mid5,+7,3.0,c6-mid5,.3,.4)
snd(sf+'wind_ambience.wav',c6,-11,6,c8-c6,.5,.6); snd(sf+'harbour_waves.wav',c6,-13,30,c8-c6,.4,.5); [snd(sf+'pin_push.wav',q6+.28*i_,-7) for i_ in range(3)]; snd(am+'tide_flats.mp3',wd(7,T_('A','వెనకాల')),-11,0,min(9.5,c8-wd(7,T_('A','వెనకాల'))),.6,.5); snd(sf+'pin_push.wav',stick-.25,-5); snd(am+'boat_capsize.mp3',stick-.1,-17,.4,1.2,.02,.6)
snd(CB,c8,+6,b0,bl,.1,.3); snd(sf+'paper_slide.wav',c8+bl,-10); snd(sf+'harbour_waves.wav',c8,-18,9,c10-c8+.3,.4,.5)
snd(sf+'wind_ambience.wav',c10,-11,3,dv-c10+.2,.2,.2); snd(sf+'harbour_waves.wav',c10,-12,12,dv-c10+.2,.3,.2); wv(dv,-7); snd(sf+'sub_knock.wav',dv,-6); snd(sf+'water_bubbles.wav',dv+.1,-12,0,5,.1,1.5); snd(sf+'harbour_waves.wav',dv,-11,20,wall0-dv,.4,.3,900)
for k in np.arange(dv+.8,c12-2,4.9): snd(am+'water_drain.mp3',k,-12,0,5.6,1,1)
snd(sf+'machine_hum.wav',c12,-17,4,S[13]-c12,.6,.8,600); snd(am+'earth_dump.mp3',c12+.6,-13,0,4.6,.4,1); snd(am+'waves_wall.mp3',S[13]-.3,-8,1,c14-S[13]+.4,.6,.4)
snd(sf+'harbour_waves.wav',c14,-10,12,c16-c14,.2,.5); snd(sf+'machine_hum.wav',c14,-20,2,c15-c14,.5,.8,300); snd(sf+'ship_creak.mp3',c14+.1,-9,3,c15-c14,.3,.8); snd(am+'ship_bell.mp3',c14+.3,-17); snd(sf+'sub_knock.wav',j3,-6)
snd(am+'hampi_stone_collapse_a.mp3',c15+1.5,-9,0,min(5,c16-c15-1.4),.3,1); snd(am+'earth_dump.mp3',c15+1.2,-11,0,4,.2,1); snd(am+'waves_wall.mp3',c16-.2,-12,0,dr-c16+.6,.3,1.2)
wv(dr,-11); snd(sf+'water_bubbles.wav',dr+.1,-14,0,5,.2,1); snd(sf+'machine_hum.wav',dr+.1,-18,10,c17-dr,.5,.6,500); snd(am+'water_drain.mp3',dr+.5,-13,0,c17-dr-.4,.6,.8)
snd(am+'ship_bell.mp3',c17+.15,-9); snd(sf+'harbour_waves.wav',c17,-8,30,c18-c17+.2,.4,.5); snd(sf+'ship_creak.mp3',c17+.8,-15,5,c18-c17-.8,.5,.8); snd(sf+'machine_hum.wav',c17,-25,20,c18-c17,.5,.8,250)
snd(CC,c18,+6,.5 if TE else .7,port0-c18,.1,.4); snd(sf+'city_bridge_air.mp3',port0,-12,2,c19-port0+.2,.3,.4); snd(sf+'ui_pop.wav',tsh+.5,-9)
snd(sf+'harbour_waves.wav',c19,-9,44,now-c19,.3,.5); snd(sf+'wind_ambience.wav',c19,-14,20,now-c19,.5,.5); snd(sf+'city_bridge_air.mp3',now,-13,0,rk0-now+.3,.3,.4); snd(sf+'sub_knock.wav',now+.1,-9); snd(am+'earth_dump.mp3',now+(rk0-now)*.66,-12,0,3,.2,1)
wv(rk0,-9); snd(am+'night_seafront.mp3',rk0,-9,0,min(10,END-rk0),.3,.6); snd(sf+'harbour_waves.wav',rk0,-11,60,END-rk0,.3,.3); snd(sf+'paper_drop.wav',c21+.35,-9); wv(END-.72,-8)
MUS=R+'music/beneath_the_rising_current.mp3'
snd(MUS,END-.6,-13,2.4,1.6,.6,.005); snd(sf+'harbour_waves.wav',END-.6,-9,4.4,1.6,.5,.005)   # music and sea run into their own first second, so the sound has no seam either
N=round(END*FPS); tag=LG.upper()+'_'+PL; CT=[float(x) for x in os.environ['CUT'].split(',')] if os.environ.get('CUT') else None; WAV=f'/tmp/film_{tag}.wav'
inp=[];fl=[];k=0
for f,t,vol,ss,d,fi,fo,lp in SN:
    dd=d or float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)-ss; dd=min(dd,END-t)
    if dd<.1: continue
    inp+=['-ss',f'{ss:.3f}','-t',f'{dd:.3f}','-i',f]; fl.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo"+(f",lowpass=f={lp}" if lp else '')+f",volume={vol}dB,afade=t=in:d={fi:.3f},afade=t=out:st={max(0,dd-fo):.3f}:d={fo:.3f},adelay={int(t*1000)}:all=1[a{k}]");k+=1
inp+=['-ss','3','-t',f'{END:.3f}','-i',MUS]; fl.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume=-13dB,afade=t=out:st={END-.6:.2f}:d=0.6[a{k}]");k+=1
fl.append(''.join(f'[a{i}]' for i in range(k))+f"amix=inputs={k}:normalize=0:duration=longest,loudnorm=I=-24:TP=-5:LRA=11,aresample=48000[bed]")
vend=END-.02; inp+=['-t',f'{vend:.3f}','-i',VO+f'voice_{LG}.wav']; fl.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=out:st={vend-.08:.3f}:d=0.08,apad,atrim=0:{N/FPS+1:.3f},asplit[v][key]")
fl.append(f"[bed][key]sidechaincompress=threshold=0.02:ratio=3.5:attack=25:release=350[bd];[bd][v]amix=inputs=2:normalize=0:duration=longest,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000,alimiter=limit=0.84:level=disabled,asetpts=N/SR/TB,apad,atrim=0:{N/FPS:.3f}[m]")
subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fl),'-map','[m]',WAV],check=True)
out=f'/tmp/film_{tag}.mp4'
F0,F1=(int(CT[0]*FPS),min(N,int(CT[1]*FPS))) if CT else (0,N); ASX=f"setpts=PTS+{F0/FPS}/TB,ass={ASS}:fontsdir={FD},setpts=PTS-{F0/FPS}/TB" if CT else f"ass={ASS}:fontsdir={FD}"
if CT: out=out.replace('.mp4','_cut.mp4')
PR=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-ss',f'{F0/FPS:.4f}','-i',WAV,'-vf',ASX+',format=yuv420p','-c:v','libx264','-preset','medium','-crf','20','-maxrate','12M','-bufsize','24M','-af','apad','-c:a','aac','-b:a','256k','-movflags','+faststart','-shortest',out],stdin=subprocess.PIPE)
for i in range(F0,F1): PR.stdin.write(full(i/FPS).tobytes())
PR.stdin.close();PR.wait();print(out,N,round(END,2))
print(' '.join(f'{n}:{a:.1f}' for n,a,b,f in SH))

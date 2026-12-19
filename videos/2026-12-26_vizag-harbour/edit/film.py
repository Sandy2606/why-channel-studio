"""Vizag Harbour, full film. python3 film.py te|en [B|A] [still times ...]   (SRC = folder with the rendered shots)
Picture is cut to the real voice. Ending B (default): last words are the invitation, then the wave. Ending A: the spoken loop line over the wave."""
import cv2,numpy as np,subprocess,sys,json,os,re,itertools,difflib
LG=sys.argv[1]; TE=LG=='te'; END_A=len(sys.argv)>2 and sys.argv[2]=='A'; STILL=[float(x) for x in sys.argv[3:]]
HERE=os.path.dirname(os.path.abspath(__file__))+'/'; V=HERE+'../'; R=V+'../../'; W,H,FPS=1080,1920,24
SRC=os.environ.get('SRC','/tmp/r2/'); OLD='/tmp/r/'; VO=os.environ.get('VO','/tmp/vo/'); FT='/tmp/ft/'; U='/mnt/user-data/uploads/'
CA,CB,CC=U+'c7a39c8f-45249.mp4',U+'a9b4ba39-45248.mp4',U+'9b74e31c-45250.mp4'
L=[l.strip() for l in open(V+f'script_{LG}_v4.txt') if l.strip()]
WT=json.load(open(VO+f'timeline_words_{LG}.json')); S={};E={}
for g in range(22): q=[x for x in WT if x['g']==g]; S[g+1]=q[0]['s']; E[g+1]=q[-1]['e']
nm=lambda q:re.sub(r'[^\w]','',q).replace('\u200c','').lower()
def wd(g,w,n=0):
    c=[x['s'] for x in WT if x['g']==g-1 and nm(x['w']).startswith(nm(w))]
    if not c: raise SystemExit(f'no word {w} in {g}')
    return c[n]
T_=lambda en,te: te if TE else en
ease=lambda a:(lambda x:x*x*(3-2*x))(min(1,max(0,a)))
class Clip:
    def __init__(s,f,ss=0): s.c=cv2.VideoCapture(f);s.f=s.c.get(5);s.i=-1;s.im=None;s.ss=ss;s.n=int(s.c.get(7));s.name=f; assert s.n>0,f
    def fr(s,k):
        k=min(s.n-1,max(0,k))
        if k<s.i or k>s.i+120: s.c.set(1,k);s.i=k-1
        while s.i<k:
            ok,im=s.c.read()
            if not ok:
                if s.im is None and k>0: s.c.set(1,0);s.i=-1;return s.fr(k-2)
                break
            s.im=im;s.i+=1
        return s.im
    def raw(s,t): return s.fr(int(round((t+s.ss)*s.f)))
    def at(s,t): return cv2.resize(s.raw(t),(W,H),interpolation=cv2.INTER_LANCZOS4)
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
MASK=rr(CW*2,ch*2,44); HL=[[int(v*K2) for v in q] for q in ([771,132,1052,197],[611,209,1096,269])]
def draw_card(bg,t,TT,hl=3.0,cy0=.40,zoom=True,out=True):
    e=ease(t/.55); o=ease((t-(TT-.45))/.45) if out else 0; z=ease((t-hl+.5)/1.1) if zoom else 0; z2=z*(1-ease((t-hl-2.6)/1.0)) ; sc=.5*(1+.30*z2); rot=-5*(1-e)-1.2*(1-z2)
    cy=H*cy0+(1-e)*1500-o*1500+H*.03*z2; c=card.copy(); g=ease((t-hl)/.8)
    for x0,y0,x1,y1 in HL:
        x1b=int(x0+(x1-x0)*g)
        if x1b-x0>2: a=c[y0:y1,x0:x1b].astype(np.int16); c[y0:y1,x0:x1b]=np.minimum(a,np.array([70,196,255])[None,None]).astype(np.uint8)
    M=cv2.getRotationMatrix2D((CW,ch),-rot,sc); fx=(771+1096)/2*K2*.5+611*K2*0; M[0,2]+=W/2-CW-(fx*.0+ (850*K2-CW)*sc*.42*z2/ .5*.5); M[1,2]+=cy-ch+ (ch-200*K2)*sc*.55*z2
    warpi=cv2.warpAffine(c,M,(W,H),flags=cv2.INTER_AREA); m=cv2.warpAffine(MASK,M,(W,H),flags=cv2.INTER_AREA)
    sh=cv2.GaussianBlur(cv2.resize(m,(W//4,H//4)),(0,0),9); sh=cv2.resize(np.roll(sh,(9,5),(0,1)),(W,H)); b=bg*(1-.55*sh[...,None].astype(np.float32)/255); a=m[...,None].astype(np.float32)/255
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
def rk(t):
    L=END-rk0; im=C('rk',FT+'E4k.mp4',max(6,min(11.3,20.2-L))).raw(t); x=int(1850+775*(1-(1-min(1,t/5.5))**2)); im=cv2.resize(im[:,x:x+1215],(W,H),interpolation=cv2.INTER_AREA)
    return np.clip(im.astype(np.float32)*np.array([.97,1.05,1.13])*1.10-4,0,255).astype(np.uint8)
# ---- cut list
SH=[]; cut=lambda g,d=.12:S[g]-d
def shot(n,a,b,f): SH.append((n,a,b,f))
mid5=wd(5,T_('But','కానీ'))-.10; wall0=wd(13,T_('We','అలలని'))-.12; dr=wd(16,T_('Dredgers','డ్రెడ్జర్లు'))-.10; port0=wd(18,T_('but','కానీ'))-.10; now=wd(20,T_('Today','ఇప్పుడు'))-.10; rk0=wd(20,T_('save','తిరిగి'),1 if not TE else 0)-.05
c3,c4,c6,c7,c8,c10,c12,c14,c15,c16,c17,c18,c19,c20,c21=[cut(i) for i in(3,4,6,7,8,10,12,14,15,16,17,18,19,20,21)]
TAIL=1.05 if not END_A else E[22]-S[22]+1.0
t21=E[21]+.18; END=t21+(.50 if not END_A else E[22]-S[22]+.55)
shot('hook',0,c3,lambda t:C('hook').at(t))
def f_rew(t):
    u=t-c3; im=C('rewind').at(u); im=blur(im,3.2*ease((u-.1)/.5)*(1-ease((u-(c4-c3-.5))/.45))); return draw_card(im,u-.1,c4-c3-.15,hl=wd(3,T_("Vizag",'వైజాగ్'))-c3-.2)
shot('rewind',c3,c4,f_rew)
shot('boat',c4,mid5,lambda t:C('boat').at(warp(t,[(c4,0),(mid5,min(11.85,mid5-c4) if mid5-c4>10.2 else 11.7)])))
shot('clipA',mid5,c6,lambda t:C('A',CA,3.0).at(t-mid5))
stick=wd(7,T_('two','రెండు')); wrev=[(c6,0),(c7,5.8),(wd(7,T_('A','వెనకాల'))-.1,8.9),(wd(7,T_('Except','కానీ')),12.0),(stick,13.0),(c8,17.1)]
def f_rev(t):
    q=warp(t,wrev); k=ease((q-5.0)/1.3)
    if k<=0: return C('today').at(q)
    b=C('reveal').at(q-4.5); return b if k>=1 else mixf(C('today').at(min(q,6.85)),b,k)
shot('reveal',c6,c8,f_rev)
pushD=2.8; bl=c10-c8-pushD; b0=max(0,5.9-bl)
def f_B(t):
    u=t-c8
    if u<bl: return C('B',CB).at(min(5.9,b0+u*(5.9-b0)/bl))
    q=u-bl; im=C('push',OLD+'push.mp4').at(q); return mixf(C('B',CB).at(5.9),im,q/.21) if q<.21 else im
shot('clipB',c8,c10,f_B)
shot('channel',c10,c12,lambda t:C('channel').at(warp(t,[(c10,0),(c12,min(13.3,max(12.6,c12-c10)))])))
shot('pit',c12,wall0,lambda t:C('pit').at(warp(t,[(c12,0),(S[13],6.3),(wall0,6.3+min(3.2,max(2.6,wall0-S[13])))])))
shot('wall',wall0,c14,lambda t:C('wall').at(t-wall0))
shot('tow',c14,c15,lambda t:C('tow').at(warp(t,[(c14,0),(c15,min(9.8,max(9.0,c15-c14)))])))
shot('build',c15,c16,lambda t:C('build').at(warp(t,[(c15,0),(c16,6.1)])))
shot('system',c16,dr,lambda t:C('system').at(warp(t,[(c16,0),(dr,4.95)])))
shot('section',dr,c17,lambda t:C('section').at(warp(t,[(dr,.2),(c17,min(5.7,max(4.9,c17-dr+.2)))])))
shot('arrive',c17,c18,lambda t:C('arrive').at(warp(t,[(c17,0),(c18,9.9)])))
shot('clipC',c18,port0,lambda t:C('C',CC,.5 if TE else .7).at(t-c18))
shot('port',port0,c19,lambda t:C('port').at(t-port0))
shot('shore',c19,c20,lambda t:C('shore').at(warp(t,[(c19,0),(c20,7.05)])))
shot('caught',c20,now,lambda t:C('caught').at(t-c20))
shot('today2',now,rk0,lambda t:C('today2').at(warp(t,[(now,0.4),(rk0,max(3.4,rk0-now+.4))])))
def f_end(t):
    u=t-rk0; im=rk(u); v=t-(c21+.15)
    if v>-.05: im=draw_card(im,v,99,hl=wd(21,T_('one','కామెంట్'))-c21-.1,cy0=.665,zoom=False,out=False)
    return im
shot('rk',rk0,9999,f_end)
WIPE={'rewind','channel','rk','section'}; DISS={'clipA':.30,'today2':.45,'caught':.35,'port':.35,'clipC':.30,'shore':.35}
def base(t):
    for i,(n,a,b,f) in enumerate(SH):
        if a<=t<b:
            im=f(t)
            if n in DISS and t-a<DISS[n]: im=mixf(SH[i-1][3](a-.001),im,(t-a)/DISS[n])
            if n in WIPE and t-a<.36: im=wave_wipe(SH[i-1][3](a-.001),im,.5+(t-a)/.72,i)
            elif i+1<len(SH) and SH[i+1][0] in WIPE and b-t<.36: im=wave_wipe(im,SH[i+1][3](b+.001),.5-(b-t)/.72,i+1)
            return im
def frame(t):
    LP=.22   # the film opens on the last fifth of the same wave it ends on, so the loop has no seam
    if t<LP: return wave_wipe(f_end(END-.001),C('hook').at(t),.74+.30*t/LP,7)
    if t>END-.50: return wave_wipe(base(t),C('hook').at(0),.74*(t-(END-.50))/.50,7)
    return base(t)
# ---- words on screen
EV=[]; PINS=[]; lab_xy={}; ts=lambda x:f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"; AMB='{\\c&H0024B2FF&}'
def ev(a,b,s,x=60,y=230,st='Chip'):
    if b-a>.2: EV.append(f"Dialogue: 1,{ts(a)},{ts(b)},{st},,0,0,0,,{{\\an7\\pos({x},{y})\\fad(150,150)}}{s}")
def phrases(line):
    ph=[]; LIM=28 if TE else 27
    for s in re.split(r'(?<=[.?!])\s+',line):
        w=s.split(); k=max(1,-(-len(s)//LIM)); best=None
        for c in itertools.combinations(range(1,len(w)),k-1):
            q=[' '.join(w[a:b]) for a,b in zip((0,)+c,c+(len(w),))]
            bad=('డెబ్బై','మూడు','రెండు','పది','ఒక','ఈ','ఏడాదికి','దాదాపు','మీ','మన','ఆ','the','a','an','of','to','in','for','from','and','her','its','this','your','our','two','one','three','seventy-two','be','is','was','San','SS','Nagpur','Bengal')
            cost=max(map(len,q))**2+sum((len(x)-len(s)/k)**2 for x in q)-sum(60 for x in q[:-1] if x.endswith((',','...')))+sum(700 for x in q[:-1] if x.split()[-1].strip(',') in bad)
            if best is None or cost<best[0]: best=(cost,q)
        ph+=best[1]
    return ph
def say(g,y=1640):
    w=[x for x in WT if x['g']==g-1]; line=L[g-1]; dw=line.split(); st=[None]*len(dw)
    for bl_ in difflib.SequenceMatcher(None,[nm(q) for q in dw],[nm(x['w']) for x in w],autojunk=False).get_matching_blocks():
        for j in range(bl_.size): st[bl_.a+j]=w[bl_.b+j]['s']
    if st[0] is None: st[0]=S[g]
    for i in range(len(dw)):
        if st[i] is None: j=next((k for k in range(i,len(dw)) if st[k] is not None),None); st[i]=(st[i-1]+(st[j] if j else E[g]))/2
    ph=phrases(line); k=0; T0=[]
    for p in ph: T0.append(st[k]); k+=len(p.split())
    nxt=S.get(g+1,9999)-.06
    for i,p in enumerate(ph):
        en=T0[i+1]-.05 if i+1<len(ph) else min(nxt,E[g]+.25); EV.append(f"Dialogue: 2,{ts(max(0,T0[i]-.05))},{ts(en)},Cap,,0,0,0,,{{\\an5\\pos(540,{y})\\fad(50,30)}}{p}")
def labels(n):
    d={}; p=(SRC if os.path.exists(SRC+n+'.mp4') else OLD)+f'lbl_{n}.txt'
    if os.path.exists(p):
        for l in open(p):
            x=l.split()
            if x and x[0]=='LBL': d[(int(x[1]),x[2])]=(float(x[3])*W,float(x[4])*H)
    return d
def pin(n,key,text,a,b,x,y,tm,amber=False,w=330,clampx=None,first=0):
    """text box with a line to a real point of the 3D world; tm(t) = time inside the rendered shot"""
    lb=labels(n); ev(a,b,(AMB if amber else '')+text,x,y); X,Y=x+w/2,y+84
    def f(im,t):
        if not a<=t<b: return im
        k=int(round(tm(t)*24)); p=lb.get((k,key)) or lb.get((k-1,key)) or lb.get((k+1,key))
        if p is None: return im
        px,py=p
        if clampx: px=min(clampx*W,max((1-clampx)*W,px))
        if not(0<px<W and 0<py<H): return im
        g=ease((t-a)/.3)*ease((b-t)/.2); col=(36,178,255) if amber else (255,255,255); ov=im.copy(); A_,B_=(int(X),int(Y)),(int(px),int(py))
        for wdt,cc in((9,(20,18,16)),(4,col)): cv2.line(ov,A_,B_,cc,wdt,cv2.LINE_AA)
        for rd,cc in((13,(20,18,16)),(9,col)): cv2.circle(ov,B_,rd,cc,-1,cv2.LINE_AA)
        return cv2.addWeighted(ov,g,im,1-g,0)
    PINS.append(f)
for g in range(1,22): say(g)
if END_A: say(22)
REC=T_('RECONSTRUCTION','పునర్నిర్మాణ దృశ్యం'); ILL=T_('ILLUSTRATION','ఉదాహరణ దృశ్యం'); SIM=T_('SIMPLIFIED MODEL · NOT TO SCALE','సులభంగా చూపిన నమూనా'); SAT=T_('VIZAG TODAY · SATELLITE','ఈరోజు వైజాగ్ · శాటిలైట్')
SMC='Contains modified Copernicus Sentinel data 2026'
for a,b,s in((.3,c3,REC),(c4+.2,mid5,REC),(mid5+.1,c6,ILL),(c8+.1,c10-.3,ILL),(c10+.4,wall0,SIM),(wall0,c16,REC),(c16,c17,SIM),(c17,c18,REC),(c18+.1,port0,ILL),(c19+.2,now,SIM)): ev(a,b,s,60,150,'Small')
t0=wd(2,T_('They','రెండు'))-.1
ev(t0,c3-.35,T_('SS JANUS','ఎస్ఎస్ జానస్'),640,420); ev(t0+.7,c3-.35,T_('WELLESDON','వెల్లెస్‌డన్'),70,560)
def hookpins(im,t):
    lb=labels_h
    for key,a,X,Y in(('janus',t0,795,504),('well',t0+.7,215,644)):
        if a<=t<c3-.35:
            p=lb.get((int(round(t*24)),'janus'))
            if key=='janus':
                if p is None: continue
                px,py=min(.93*W,p[0]),p[1]-.012*H
            else: px,py=(.148+.0187*(t-9.5))*W,.585*H if False else wellY(t)
            g=ease((t-a)/.3)*ease((c3-.35-t)/.2); ov=im.copy()
            for wdt,cc in((9,(20,18,16)),(4,(255,255,255))): cv2.line(ov,(X,Y),(int(px),int(py)),cc,wdt,cv2.LINE_AA)
            for rd,cc in((13,(20,18,16)),(9,(255,255,255))): cv2.circle(ov,(int(px),int(py)),rd,cc,-1,cv2.LINE_AA)
            im=cv2.addWeighted(ov,g,im,1-g,0)
    return im
labels_h=labels('hook'); wellY=lambda t:.515*H
PINS.append(hookpins)
ev(c4+.3,c4+3.3,AMB+T_('BEFORE THE HARBOUR','హార్బర్ కట్టకముందు')); ev(wd(5,T_('manganese','మాంగనీస్'))-.1,c6,AMB+T_('MANGANESE ORE','మాంగనీస్ ఖనిజం'))
xf=next(t for t in np.arange(c6,c8,.02) if warp(t,wrev)>5.5)
ev(c6+.1,xf,SAT,60,150,'Small'); ev(c6+.1,xf,SMC,60,1850,'Tiny'); ev(xf,c8-.05,T_('THE SAME PLACE, 1920s · RECONSTRUCTION','అదే చోటు, 1920లలో · పునర్నిర్మాణ దృశ్యం'),60,150,'Small')
tr=lambda t:warp(t,wrev); trv=lambda t:warp(t,wrev)
pin('today','rk',T_('RK BEACH','RK బీచ్'),c6+.5,c6+(c7-c6)*.62,650,360,tr,w=260); pin('today','nose',T_("DOLPHIN'S NOSE",'డాల్ఫిన్స్ నోస్'),c6+.9,xf-.1,60,260,tr,w=400)
nz=wd(7,T_("Dolphin's",'డాల్ఫిన్స్'))-.1; pin('reveal','nose',T_("DOLPHIN'S NOSE",'డాల్ఫిన్స్ నోస్'),max(nz,xf+.2),wd(7,T_('A','వెనకాల'))+.3,60,300,trv,w=400)
pin('reveal','swamp',T_('SWAMP','చిత్తడి నేల'),wd(7,T_('swamp','చిత్తడి'))-.3,wd(7,T_('Except','కానీ'))-.1,640,300,trv,w=270); pin('reveal','stick',T_('2–3 FEET AT TIMES','కొన్నిసార్లు 2–3 అడుగులే'),stick-.1,c8-.05,300,420,trv,amber=True,w=480)
ev(c8+.9,c10-pushD-.3,AMB+T_('SWAMP TO HARBOUR','చిత్తడి నేల నుంచి హార్బర్')); ev(c8+.9,c10-pushD-.3,'1927–1933',60,330,'Small')
ev(c10+.7,S[11]+.5,T_('SHIP CHANNEL','ఓడల దారి')); ev(wd(11,T_('about','ఏడాదికి'))-.1,c12-.1,T_('ONE OLD ESTIMATE','పాత అంచనా'),60,330,'Small'); ev(wd(11,T_('about','ఏడాదికి'))-.1,c12-.1,AMB+T_('≈ 1 MILLION TONS OF SAND A YEAR'.replace('≈ ','ABOUT '),'ఏడాదికి దాదాపు 10 లక్షల టన్నుల ఇసుక'))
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
ev(port0+.1,c19-.1,SAT,60,150,'Small'); ev(port0+.1,c19-.1,SMC,60,1850,'Tiny'); pin('port','harbour',T_('VIZAG HARBOUR','వైజాగ్ హార్బర్'),port0+.3,c19-.1,560,300,lambda t:t-port0,amber=True,w=400)
tsq=lambda t:warp(t,[(c19,0),(c20,7.05)])
pin('shore','trap',T_('SAND STOPS HERE','ఇసుక ఇక్కడే ఆగింది'),wd(19,T_('With','హార్బర్'))-.1-1.2,wd(19,T_('With','హార్బర్'))+.9,60,300,tsq,amber=True,w=480); pin('shore','line',T_('THE OLD BEACH LINE','పాత తీరం గీత'),wd(19,T_('And','తీరం'))-.1,c20-.1,470,330,tsq,amber=True,w=430)
pin('caught','trap',T_('SAND TRAP','ఇసుక గొయ్యి'),c20+.3,now-.1,420,330,lambda t:t-c20,amber=True)
t2=lambda t:warp(t,[(now,0.4),(rk0,max(3.4,rk0-now+.4))]); ev(now+.2,rk0,SAT,60,150,'Small'); ev(now+.2,rk0,SMC,60,1850,'Tiny')
pin('today2','harbour',T_("HARBOUR",'హార్బర్'),now+.2,rk0-.05,60,260,t2,w=260,clampx=.97); pin('today2','rk',T_('RK BEACH','RK బీచ్'),wd(20,T_('pump','ఆర్కే'))-.1,rk0-.05,640,360,t2,amber=True,w=270,clampx=.93)
ev(rk0+.3,END-.55,T_('RK BEACH, VIZAG · TODAY','RK బీచ్, వైజాగ్ · ఈరోజు'),60,150,'Small'); ev(rk0+.3,END-.55,'FOOTAGE: LENSKACHAKKAR / PEXELS',60,1850,'Tiny')
ev(wd(21,T_('Does','మీ'))-.05,END-.55,AMB+T_('WHAT IS YOUR TOWN\'S STORY?','మీ ఊరి కథ ఏంటి?'),60,240); ev(wd(21,T_('Tell','కామెంట్'),0 if not TE else 1)-.05,END-.55,T_('TELL US IN THE COMMENTS','కామెంట్‌లో చెప్పండి'),60,345,'Small')
_s=lambda x:(lambda q:int(q[0])*3600+int(q[1])*60+float(q[2]))(x.split(':')); _k=sorted([i for i,e in enumerate(EV) if ',Cap,' in e],key=lambda i:_s(EV[i].split(',')[1]))
for i,j in zip(_k,_k[1:]):
    a=EV[i].split(',',3); n=_s(EV[j].split(',')[1])
    if _s(a[2])>n: EV[i]=','.join([a[0],a[1],ts(n),a[3]])
F='WhyTelugu Black' if TE else 'Archivo Black'; ASS=f'/tmp/film_{LG}.ass'
open(ASS,'w').write(f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Chip,{F},{58 if TE else 50},&H00E2EEF4,&H00E2EEF4,&H33141312,&H00000000,0,0,0,0,100,100,0,0,3,16,0,7,0,0,0,1
Style: Small,{F if TE else 'Space Mono'},{36 if TE else 32},&H00D0DCE0,&H00D0DCE0,&H33141312,&H00000000,{0 if TE else -1},0,0,0,100,100,0,0,3,12,0,7,0,0,0,1
Style: Tiny,Space Mono,22,&H00C8D2D6,&H00C8D2D6,&H66141312,&H00000000,0,0,0,0,100,100,0,0,3,6,0,7,0,0,0,1
Style: Cap,{F},{70 if TE else 64},&H00FFFFFF,&H00FFFFFF,&H00141312,&H80000000,0,0,0,0,100,100,0,0,1,6,2,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""+'\n'.join(EV)+'\n')
FD='/tmp/filmfonts'; os.makedirs(FD,exist_ok=True); subprocess.run(f"find {R}pipeline -name '*.ttf' -exec cp -n {{}} {FD}/ \\; 2>/dev/null",shell=True)
def full(t):
    im=frame(t)
    if .22<=t<END-.50:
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
snd(am+'surf_gap.mp3',0,-9,.35,1.4,.01,.9); snd(sf+'harbour_waves.wav',0,-9,5,c3+.3,.05,.6); snd(am+'waves_wall.mp3',.2,-13,0,9.6,.3,.8); snd(sf+'ship_creak.mp3',.1,-7,1,min(10,c3),.05,1.5); snd(sf+'water_bubbles.wav',.3,-12,0,5,.3,1.5); snd(sf+'boom_distant.wav',0,-10,.2,4,.02,1,400); snd(sf+'sub_knock.wav',wd(1,T_('on','కావాలనే'))-.05,-7)
wv=lambda t,v=-9:snd(am+'surf_gap.mp3',t-.38,v,0,1.9,.15,.9)
wv(c3); snd(sf+'paper_drop.wav',c3+.35,-9); snd(sf+'marker.wav',wd(3,T_('Vizag','వైజాగ్'))-.2,-11)
snd(am+'ship_bell.mp3',c4+.1,-14); snd(sf+'ship_creak.mp3',c4+.4,-9,9,min(10,mid5-c4-.4),.3,.6); snd(am+'waves_wall.mp3',c4+2.6,-10,0,min(9.5,mid5-c4-2.6+.2),1.5,.4); snd(am+'boat_capsize.mp3',c4+(mid5-c4)*.63,-9,.3,2.6,.2,1)
snd(CA,mid5,+7,3.0,c6-mid5,.3,.4)
snd(sf+'wind_ambience.wav',c6,-11,6,c8-c6,.5,.6); snd(sf+'city_bridge_air.mp3',c6,-15,0,xf-c6+.6,.3,.8); snd(sf+'sub_knock.wav',xf,-6); snd(am+'tide_flats.mp3',wd(7,T_('A','వెనకాల')),-11,0,min(9.5,c8-wd(7,T_('A','వెనకాల'))),.6,.5); snd(sf+'pin_push.wav',stick-.25,-5); snd(am+'boat_capsize.mp3',stick-.1,-17,.4,1.2,.02,.6)
snd(CB,c8,+6,b0,bl,.1,.3); snd(sf+'paper_slide.wav',c8+bl,-10); snd(sf+'harbour_waves.wav',c8,-18,9,c10-c8+.3,.4,.5)
wv(c10,-8); snd(sf+'sub_knock.wav',c10,-6); snd(sf+'water_bubbles.wav',c10+.1,-13,0,5,.1,1.5); snd(sf+'harbour_waves.wav',c10,-11,20,wall0-c10,.4,.3,900)
for k in np.arange(c10+1.4,c12-2,4.9): snd(am+'water_drain.mp3',k,-12,0,5.6,1,1)
snd(sf+'machine_hum.wav',c12,-17,4,S[13]-c12,.6,.8,600); snd(am+'earth_dump.mp3',c12+.6,-13,0,4.6,.4,1); snd(am+'waves_wall.mp3',S[13]-.3,-8,1,c14-S[13]+.4,.6,.4)
snd(sf+'harbour_waves.wav',c14,-10,12,c16-c14,.2,.5); snd(sf+'machine_hum.wav',c14,-20,2,c15-c14,.5,.8,300); snd(sf+'ship_creak.mp3',c14+.1,-9,3,c15-c14,.3,.8); snd(am+'ship_bell.mp3',c14+.3,-17); snd(sf+'sub_knock.wav',j3,-6)
snd(am+'hampi_stone_collapse_a.mp3',c15+1.5,-9,0,min(5,c16-c15-1.4),.3,1); snd(am+'earth_dump.mp3',c15+1.2,-11,0,4,.2,1); snd(am+'waves_wall.mp3',c16-.2,-12,0,dr-c16+.6,.3,1.2)
wv(dr,-11); snd(sf+'water_bubbles.wav',dr+.1,-14,0,5,.2,1); snd(sf+'machine_hum.wav',dr+.1,-18,10,c17-dr,.5,.6,500); snd(am+'water_drain.mp3',dr+.5,-13,0,c17-dr-.4,.6,.8)
snd(am+'ship_bell.mp3',c17+.15,-9); snd(sf+'harbour_waves.wav',c17,-8,30,c18-c17+.2,.4,.5); snd(sf+'ship_creak.mp3',c17+.8,-15,5,c18-c17-.8,.5,.8); snd(sf+'machine_hum.wav',c17,-25,20,c18-c17,.5,.8,250)
snd(CC,c18,+6,.5 if TE else .7,port0-c18,.1,.4); snd(sf+'city_bridge_air.mp3',port0,-12,2,c19-port0+.2,.3,.4)
snd(sf+'harbour_waves.wav',c19,-9,44,now-c19,.3,.5); snd(sf+'wind_ambience.wav',c19,-14,20,now-c19,.5,.5); snd(sf+'city_bridge_air.mp3',now,-13,0,rk0-now+.3,.3,.4); snd(sf+'sub_knock.wav',now+.1,-9)
wv(rk0,-9); snd(am+'night_seafront.mp3',rk0,-9,0,min(10,END-rk0),.3,.6); snd(sf+'harbour_waves.wav',rk0,-11,60,END-rk0,.3,.3); snd(sf+'paper_drop.wav',c21+.35,-9); wv(END-.15,-9)
MUS=R+'music/beneath_the_rising_current.mp3'; N=round(END*FPS); tag=LG.upper()+('_A' if END_A else '_B'); WAV=f'/tmp/film_{tag}.wav'
inp=[];fl=[];k=0
for f,t,vol,ss,d,fi,fo,lp in SN:
    dd=d or float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)-ss; dd=min(dd,END-t)
    if dd<.1: continue
    inp+=['-ss',f'{ss:.3f}','-t',f'{dd:.3f}','-i',f]; fl.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo"+(f",lowpass=f={lp}" if lp else '')+f",volume={vol}dB,afade=t=in:d={fi:.3f},afade=t=out:st={max(0,dd-fo):.3f}:d={fo:.3f},adelay={int(t*1000)}:all=1[a{k}]");k+=1
inp+=['-t',f'{END:.3f}','-i',MUS]; fl.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume=-13dB,afade=t=in:d=0.3,afade=t=out:st={END-1.6:.2f}:d=1.6[a{k}]");k+=1
fl.append(''.join(f'[a{i}]' for i in range(k))+f"amix=inputs={k}:normalize=0:duration=longest,loudnorm=I=-24:TP=-5:LRA=11,aresample=48000[bed]")
vend=E[22]+.25 if END_A else E[21]+.2; inp+=['-t',f'{vend:.3f}','-i',VO+f'voice_{LG}.wav']; fl.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=out:st={vend-.08:.3f}:d=0.08,apad,atrim=0:{N/FPS:.3f},asplit[v][key]")
fl.append(f"[bed][key]sidechaincompress=threshold=0.02:ratio=3.5:attack=25:release=350[bd];[bd][v]amix=inputs=2:normalize=0:duration=longest,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000,alimiter=limit=0.84:level=disabled,apad,atrim=0:{N/FPS:.3f}[m]")
subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fl),'-map','[m]',WAV],check=True)
out=f'/tmp/film_{tag}.mp4'
PR=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-i',WAV,'-vf',f"ass={ASS}:fontsdir={FD},format=yuv420p",'-c:v','libx264','-preset','medium','-crf','20','-maxrate','12M','-bufsize','24M','-c:a','aac','-b:a','256k','-movflags','+faststart','-shortest',out],stdin=subprocess.PIPE)
for i in range(N): PR.stdin.write(full(i/FPS).tobytes())
PR.stdin.close();PR.wait();print(out,N,round(END,2))
print(' '.join(f'{n}:{a:.1f}' for n,a,b,f in SH))

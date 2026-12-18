# Vizag Harbour previews: assembles P1..P3 from renders + Flow clips. Telugu timing. python3 edit.py 1 [still times...]
import cv2,numpy as np,subprocess,sys,json,os
R='/home/claude/why-channel-studio/'; U='/mnt/user-data/uploads/'; W,H,FPS=1080,1920,24
CA,CB=U+'c7a39c8f-45249.mp4',U+'a9b4ba39-45248.mp4'
D=os.environ.get('SRC','/tmp/r/')
L=[l.strip() for l in open(R+'videos/2026-12-26_vizag-harbour/script_te_v4.txt') if l.strip()]
T=json.load(open('/tmp/times.json'))['te']; dur=lambda i:T[i-1][1]-T[i-1][0]
class Clip:
    def __init__(s,f,ss=0): s.c=cv2.VideoCapture(f);s.f=s.c.get(5);s.i=-1;s.im=None;s.ss=ss;s.n=int(s.c.get(7))
    def at(s,t):
        k=min(s.n-1,max(0,int((t+s.ss)*s.f+.01)))
        if k<s.i or k>s.i+200: s.c.set(1,k);s.i=k-1
        while s.i<k:
            ok,im=s.c.read()
            if not ok: break
            s.im=im;s.i+=1
        return cv2.resize(s.im,(W,H),interpolation=cv2.INTER_LANCZOS4)
def labels(shot):
    d={}
    p=D+f'lbl_{shot}.txt'
    if os.path.exists(p):
        for l in open(p):
            x=l.split()
            if x and x[0]=='LBL': d[(int(x[1]),x[2])]=(float(x[3])*W,float(x[4])*H,float(x[5]))
    return d
ease=lambda a:(lambda x:x*x*(3-2*x))(min(1,max(0,a)))
def grade_flow(im): # bring the warmer, more contrasty Flow clips a touch nearer the miniature grade
    return im
# ---------- comment card: the viewer's real screenshot, untouched, on a paper card with a soft shadow
cm=cv2.imread(U+'4b01fba6-image.jpg'); CW=980; ch=int(cm.shape[0]*CW/cm.shape[1]); card=cv2.resize(cm,(CW*2,ch*2),interpolation=cv2.INTER_LANCZOS4)
def rr(w,h,r):
    m=np.zeros((h,w),np.uint8);cv2.rectangle(m,(r,0),(w-r,h),255,-1);cv2.rectangle(m,(0,r),(w,h-r),255,-1)
    for c in((r,r),(w-r,r),(r,h-r),(w-r,h-r)):cv2.circle(m,c,r,255,-1,cv2.LINE_AA)
    return m
MASK=rr(CW*2,ch*2,44)
HL=json.loads(os.environ.get('HL','[[1050,180,1432,268],[832,284,1492,366]]'))
def draw_card(bg,t,TT):
    # t: seconds since the card enters; rises from the water, settles, then a slow push to the request
    e=ease(t/.55); out=ease((t-(TT-.45))/.45)
    z=ease((t-2.0)/1.6); sc=.5*(1+.0*z); rot=(-5*(1-e)+(-1.2)) ; cy=H*.40+ (1-e)*1500 - out*1500; 
    c=card.copy()
    g=ease((t-3.0)/.8)
    for (x0,y0,x1,y1) in HL:
        x1b=x0+(x1-x0)*g
        if x1b-x0>2:
            a=c[y0:y1,x0:int(x1b)].astype(np.int16); a=np.minimum(a,np.array([120,214,255])[None,None]*1).astype(np.uint8) if c.mean()>128 else np.maximum(a,np.array([20,90,130])[None,None]).astype(np.uint8); c[y0:y1,x0:int(x1b)]=a
    M=cv2.getRotationMatrix2D((CW,ch),rot*-1,sc*(1+.06*z)); M[0,2]+=W/2-CW; M[1,2]+=cy-ch
    warp=cv2.warpAffine(c,M,(W,H),flags=cv2.INTER_AREA); m=cv2.warpAffine(MASK,M,(W,H),flags=cv2.INTER_AREA)
    sh=cv2.GaussianBlur(cv2.resize(m,(W//4,H//4)),(0,0),9); sh=cv2.resize(np.roll(sh,(9,5),(0,1)),(W,H))
    b=(bg*(1-.55*sh[...,None].astype(np.float32)/255)); a=m[...,None].astype(np.float32)/255
    return (b*(1-a)+warp*a).astype(np.uint8)
blur=lambda im,s:cv2.resize(cv2.GaussianBlur(cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),s),(W,H)) if s>.3 else im
def wave_wipe(a,b,u,seed=0): # b revealed under a rising band of foam: used where the story goes through water
    x=np.arange(W); y=H*(1.15-1.35*u)+46*np.sin(x/170+seed)+22*np.sin(x/61+2+seed); Y=np.arange(H)[:,None]
    d=(Y-y[None,:]).astype(np.float32); m=np.clip(d/6,0,1)[...,None]; o=a*(1-m)+b*m
    f=np.zeros((H,W),np.float32)   # broken foam: a dense crest, thinning lace trailing behind it
    for off,wd,g in((34,46,1.5),(120,95,.95),(235,120,.55)): f=np.maximum(f,g*(1-np.abs(d-off)/wd)-1.25*foamtex2)
    f=np.clip(f*2.6,0,1)[...,None]*np.clip((d+14)/14,0,1)[...,None]; tq=np.array([170,162,52],np.float32); k=np.clip(1-np.abs(d-190)/330,0,1)[...,None]*.62
    o=o*(1-k*m)+tq*k*m; o=o*(1-.94*f)+np.array([232,240,236])*.94*f; return np.clip(o,0,255).astype(np.uint8)
rs=np.random.RandomState(3); foamtex=sum(cv2.resize(rs.rand(H//s,W//s).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*w for s,w in((90,.5),(30,.3),(10,.2)))
foamtex2=np.abs(sum(cv2.resize(rs.rand(H//q+2,W//q+2).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*w for q,w in((70,.45),(26,.33),(9,.22)))-.5)*2.4
# ---------- timeline
EV=[];SND=[];ts=lambda x:f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"; AMB='{\\c&H0024B2FF&}'
def ev(a,b,s,x=60,y=230,st='Chip'): EV.append(f"Dialogue: 1,{ts(a)},{ts(b)},{st},,0,0,0,,{{\\an7\\pos({x},{y})\\fad(160,160)}}{s}")
WT=json.load(open('/tmp/vo/timeline_words_te.json')); VO=[]
def say(g,at,y=1640,until=None):
    """Place narration line g (1-based) so its first word lands at `at`; captions follow the real word times."""
    w=[x for x in WT if x['g']==g-1]; s0,e0=w[0]['s'],w[-1]['e']; nx=[x['s'] for x in WT if x['g']==g]; tail=min(.30,(nx[0]-e0-.02) if nx else .3)
    VO.append((at-.06,s0-.06,e0+max(.05,tail)))
    import difflib,re
    nm=lambda q:re.sub(r'[^\w]','',q).replace('\u200c','')
    line=L[g-1]; dw=line.split(); a=[nm(q) for q in dw]; b=[nm(x['w']) for x in w]; st=[None]*len(dw)
    for bl in difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks():
        for j in range(bl.size): st[bl.a+j]=w[bl.b+j]['s']
    if st[0] is None: st[0]=s0
    for i in range(len(dw)):
        if st[i] is None:
            j=next((k for k in range(i,len(dw)) if st[k] is not None),None); st[i]=(st[i-1]+(st[j] if j else e0))/2
    ph=phrases(line); k=0; T0=[]
    for p in ph: T0.append(st[k]-s0+at); k+=len(p.split())
    for i,p in enumerate(ph):
        end=T0[i+1]-.02 if i+1<len(ph) else (until or e0-s0+at+.25)
        EV.append(f"Dialogue: 2,{ts(max(0,T0[i]-.05))},{ts(end)},Cap,,0,0,0,,{{\\an5\\pos(540,{y})\\fad(50,30)}}{p}")
    return lambda word,n=0:[x['s'] for x in w if nm(x['w']).startswith(nm(word))][n]-s0+at
def phrases(line):
    import re
    ph=[];
    for s in re.split(r'(?<=[.?!])\s+',line):
        w=s.split(); k=max(1,-(-len(s)//28)); best=None   # balanced lines, so numbers and verbs stay with their phrase
        import itertools
        for c in itertools.combinations(range(1,len(w)),k-1):
            q=[' '.join(w[a:b]) for a,b in zip((0,)+c,c+(len(w),))]
            cost=max(map(len,q))**2+sum((len(x)-len(s)/k)**2 for x in q)-sum(60 for x in q[:-1] if x.endswith(','))+sum(900 for x in q[:-1] if x.split()[-1] in('డెబ్బై','మూడు','రెండు','పది','ఒక','ఈ','ఏడాదికి','దాదాపు'))
            if best is None or cost<best[0]: best=(cost,q)
        ph+=best[1]
    return ph
def label(shot,name,text,t0shot,a,b,dx=0,dy=-210,amber=False):
    """label pinned to a point of the 3D world with a leader line; returns a draw function"""
    lb=labels(shot); ev_pts=[]
    def f(im,t):
        if not(a<=t<b): return im
        k=int((t-t0shot)*24); p=lb.get((k,name)) if name!='well' else ((.148+.0187*(t-9.5))*W,.515*H,0)
        if p is None: return im
        if shot=='hook': p=(min(.93*W,max(.07*W,p[0])),p[1]-(0.012*H if name=='janus' else 0))
        elif not(0<p[0]<W): return im
        g=ease((t-a)/.3)*ease((b-t)/.2); x,y=p[0],p[1]; col=(255*1,)*3 if not amber else (36,178,255)
        X,Y=lab_xy[(shot,name)]; ov=im.copy(); cv2.line(ov,(int(X),int(Y)),(int(x),int(y)),(20,18,16),9,cv2.LINE_AA);cv2.line(ov,(int(X),int(Y)),(int(x),int(y)),col,4,cv2.LINE_AA);cv2.circle(ov,(int(x),int(y)),13,(20,18,16),-1,cv2.LINE_AA);cv2.circle(ov,(int(x),int(y)),9,col,-1,cv2.LINE_AA)
        return cv2.addWeighted(ov,g,im,1-g,0)
    return f
lab_xy={}; PINS=[]
def pin(shot,name,text,t0,a,b,x,y,amber=False,w=None):
    lab_xy[(shot,name)]=(x+(w or 120)/2,y+(84 if True else 0)); PINS.append(label(shot,name,text,t0,a,b,amber=amber)); ev(a,b,(AMB if amber else '')+text,x,y)
def snd(f,t,vol=0,ss=0,d=None,fi=.02,fo=.15,lp=None,hp=None): SND.append((f,t,vol,ss,d,fi,fo,lp,hp))
which=sys.argv[1]
if which=='1':
    h=11.5; r=7.2; b=11.7; a=7.0; t1=h; t2=h+r; t3=h+r+b; END=t3+a; X1=.5
    hook,rew,boat,ca=Clip(D+'hook.mp4'),Clip(D+'rewind.mp4'),Clip(D+'boat.mp4'),Clip(CA,3.0)
    def frame(t):
        if t<t1: 
            im=hook.at(t)
            if t>t1-.35: im=wave_wipe(im,rew.at(0),(t-(t1-.35))/.7,1)
            return im
        if t<t2:
            u=t-t1; im=rew.at(u); s=3.2*ease((u-.1)/.5)*(1-ease((u-(r-.6))/.5)); im=blur(im,s); im=draw_card(im,u-.1,r-.35)
            if u<.35: im=wave_wipe(hook.at(h),im,.5+u/.7,1)
            return im
        if t<t3: return boat.at(t-t2)
        u=t-t3; im=ca.at(u)
        if u<.30: im=cv2.addWeighted(boat.at(b),1-u/.30,im,u/.30,0)   # the swell that hid the town dissolves into the paper hills
        return im
    say(1,.12); w2=say(2,6.72); w3=say(3,t1+.15); say(4,t2+.05); w5=say(5,t2+8.85)
    ev(.15,11.2,'పునర్నిర్మాణ దృశ్యం',60,150,'Small')
    pin('hook','janus','ఎస్ఎస్ జానస్',0,7.2,11.2,640,420,w=330); pin('hook','well','వెల్లెస్‌డన్',0,8.6,11.2,70,560,w=330)
    ev(t2+.2,t3-.1,'పునర్నిర్మాణ దృశ్యం',60,150,'Small'); ev(t2+.3,t2+3.4,AMB+'హార్బర్ కట్టకముందు',60,230)
    ev(t3+.1,END,'ఉదాహరణ దృశ్యం',60,150,'Small'); ev(w5('మాంగనీస్')-.1,END,AMB+'మాంగనీస్ ఖనిజం',60,230)
    S=R+'sfx/'
    snd(S+'harbour_waves.wav',0,-9,5,t3+.4,.2,.6);snd(S+'amb/waves_wall.mp3',0,-13,0,10,.3,.5);snd(S+'ship_creak.mp3',.1,-8,1,9.5,.1,1.5);snd(S+'water_bubbles.wav',.3,-12,0,5,.3,1.5);snd(S+'boom_distant.wav',0.0,-10,.2,4,.02,1,400);snd(S+'sub_knock.wav',6.05,-8)
    snd(S+'amb/surf_gap.mp3',t1-.35,-9,0,1.9,.15,.9);snd(S+'paper_drop.wav',t1+.35,-9);snd(S+'marker.wav',t1+3.1,-12);snd(S+'amb/surf_gap.mp3',t2-.5,-14,2,1.6,.2,.8)
    snd(S+'amb/ship_bell.mp3',t2+.2,-15);snd(S+'ship_creak.mp3',t2+.5,-10,9,10,.3,.6);snd(S+'amb/waves_wall.mp3',t2+3.5,-11,0,8.4,2,.4);snd(S+'amb/boat_capsize.mp3',t2+7.4,-9,.3,2.6,.2,1)
    snd(CA,t3,+7,3.0,7.0,.3,.4)
    MUS=(R+'music/beneath_the_rising_current.mp3',float(os.environ.get('M1','0')),-15)
elif which=='2':
    b=5.9; p=2.8; c=12.8; t1=b; t2=b+p; END=b+p+c
    cb,pu,chn=Clip(CB),Clip(D+'push.mp4'),Clip(D+'channel.mp4')
    def frame(t):
        if t<t1: return cb.at(t)
        if t<t2:
            u=t-t1; im=pu.at(u)
            if u<.21: im=cv2.addWeighted(cb.at(b),1-u/.21,im,u/.21,0)
            if u>p-.42: im=wave_wipe(im,chn.at(0),(u-(p-.42))/.84,2)
            return im
        u=t-t2; im=chn.at(u)
        if u<.42: im=wave_wipe(pu.at(p),im,.5+u/.84,2)
        return im
    say(8,.10); say(9,4.50); say(10,8.40); w11=say(11,12.15)
    ev(.1,t2-.3,'ఉదాహరణ దృశ్యం',60,150,'Small');ev(1.0,4.6,AMB+'చిత్తడి నేల నుంచి హార్బర్',60,230);ev(t2+.5,END,'సులభంగా చూపిన నమూనా',60,150,'Small')
    ev(t2+.7,w11('అలలు')+.6,'ఓడల దారి',60,230);ev(w11('ఏడాదికి')-.1,END-.1,AMB+'ఏడాదికి దాదాపు 10 లక్షల టన్నుల ఇసుక',60,230);ev(w11('ఒక')-.1,END-.1,'పాత అంచనా',60,330,'Small')
    S=R+'sfx/'
    snd(CB,0,+6,0,5.9,.1,.3);snd(S+'paper_slide.wav',b+.1,-10);snd(S+'harbour_waves.wav',0,-18,9,t2+.4,.4,.6)
    snd(S+'amb/surf_gap.mp3',t2-.45,-8,0,1.8,.15,.9);snd(S+'sub_knock.wav',t2,-6);snd(S+'water_bubbles.wav',t2+.1,-13,0,5,.1,1.5);snd(S+'harbour_waves.wav',t2,-12,20,c,.5,.4,900);snd(S+'amb/water_drain.mp3',t2+1.4,-12,0,6,1,1);snd(S+'amb/water_drain.mp3',t2+6.6,-12,0,6,1,1)
    MUS=(R+'music/beneath_the_rising_current.mp3',float(os.environ.get('M2','40')),-15)
elif which=='4':   # loop test: last comment line -> wave -> opening frame. Ending A speaks line 22, ending B cuts straight to the wave
    END=12.2; rew,hook=Clip(D+'rewind.mp4'),Clip(D+'hook.mp4')
    def part(t,c): # c = moment the crest reaches mid-screen
        if t<c-.35 or t<c+.35 and 0: im=draw_card(blur(rew.at(min(7.6,t+.8)),3.2),t+.7,99); return im
        if t<c+.35: return wave_wipe(draw_card(blur(rew.at(min(7.6,t+.8)),3.2),t+.7,99),hook.at(max(0,t-c-.35)),(t-c+.35)/.7,1)
        return hook.at(t-c-.35)
    def frame(t): return part(t,4.6) if t<7.4 else part(t-7.4,2.4)
    say(22,2.3)
    ev(.1,7.3,'ENDING A',60,150,'Small');ev(7.45,END,'ENDING B',60,150,'Small');ev(5.0,7.3,AMB+'1933 జనవరి · వైజాగ్',60,230);ev(10.2,END,AMB+'1933 జనవరి · వైజాగ్',60,230)
    S=R+'sfx/'
    for o,c in((0,4.6),(7.4,2.4)): snd(S+'harbour_waves.wav',o,-15,3,c+.4,.2,.5);snd(S+'amb/surf_gap.mp3',o+c-.4,-8,0,1.9,.15,.9);snd(S+'ship_creak.mp3',o+c+.35,-8,1,2.2,.1,.3);snd(S+'boom_distant.wav',o+c+.35,-10,.2,2.2,.02,.5,400)
    MUS=(R+'music/beneath_the_rising_current.mp3',0,-16)
else:
    a,b,c,d=9.8,6.2,5.0,5.8; t1=a;t2=a+b;t3=t2+c;END=t3+d
    A_,B_,C_,D_=Clip(D+'tow.mp4'),Clip(D+'build.mp4'),Clip(D+'system.mp4'),Clip(D+'section.mp4')
    def frame(t):
        if t<t1: return A_.at(t)
        if t<t2: return B_.at(t-t1)
        if t<t3: 
            im=C_.at(t-t2); return im
        u=t-t3; im=D_.at(u)
        if u<.4: im=wave_wipe(C_.at(c),im,u/.4*.9+.1,3)
        return im
    w14=say(14,.12); w15=say(15,t1+.25); w16=say(16,t2+.25)
    ev(.1,t2-.1,'పునర్నిర్మాణ దృశ్యం',60,150,'Small');ev(t2+.1,END,'సులభంగా చూపిన నమూనా',60,150,'Small')
    ev(w14('ఇదే')-.1,w14('డెబ్బై')-.25,'ఎస్ఎస్ జానస్ · 1910',60,230);ev(w14('డెబ్బై')-.1,w14('మూడు')-.12,'£72,000',60,230);ev(w14('మూడు')-.1,t1-.1,AMB+'£72,000 నుంచి £3,000',60,230)
    ev(t1+.2,t1+2.2,'జానస్ + వెల్లెస్‌డన్',60,230); 
    pin('build','bw','అలలను ఆపే గోడ',t1,w15('చుట్టూ')-.1,t2-.1,300,470,w=420)
    pin('system','trap','ఇసుక గొయ్యి',t2,w16('అందుకే')-.1,t3-.15,90,300,amber=True,w=330)
    pin('section','trap','ఇసుక గొయ్యి',t3,t3+.6,t3+3.0,90,300,amber=True,w=330); pin('section','chan','ఓడల దారి',t3,t3+3.9,END-.1,640,470,w=300)
    S=R+'sfx/'
    snd(S+'harbour_waves.wav',0,-10,12,END,.2,.6);snd(S+'machine_hum.wav',0,-22,2,t1,.5,1,300);snd(S+'ship_creak.mp3',.2,-10,3,9.4,.3,.8);snd(S+'sub_knock.wav',w14('మూడు')-.1,-7)
    snd(S+'amb/hampi_stone_collapse_a.mp3',t1+1.7,-10,0,4,.3,1);snd(S+'amb/earth_dump.mp3',t1+1.9,-11,0,3.6,.2,1);snd(S+'amb/waves_wall.mp3',t1,-12,0,9,.3,1.5)
    snd(S+'amb/surf_gap.mp3',t3-.1,-11,0,1.6,.1,.8);snd(S+'water_bubbles.wav',t3+.1,-14,0,5.5,.2,1);snd(S+'machine_hum.wav',t3+.3,-19,10,5.4,1,.5,500);snd(S+'amb/water_drain.mp3',t2+2.4,-13,0,6,.8,1)
    MUS=(R+'music/beneath_the_rising_current.mp3',float(os.environ.get('M3','94')),-14)
def _s(x): h,m,c=x.split(':'); return int(h)*3600+int(m)*60+float(c)
_c=sorted([i for i,e in enumerate(EV) if ',Cap,' in e],key=lambda i:_s(EV[i].split(',')[1]))
for i,j in zip(_c,_c[1:]):
    a=EV[i].split(',',3); n=_s(EV[j].split(',')[1])
    if _s(a[2])>n: EV[i]=','.join([a[0],a[1],ts(n),a[3]])
ASS=f'/tmp/p{which}.ass'
open(ASS,'w').write(f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Chip,WhyTelugu Black,58,&H00E2EEF4,&H00E2EEF4,&H33141312,&H00000000,0,0,0,0,100,100,0,0,3,16,0,7,0,0,0,1
Style: Small,WhyTelugu Black,36,&H00D0DCE0,&H00D0DCE0,&H33141312,&H00000000,0,0,0,0,100,100,0,0,3,12,0,7,0,0,0,1
Style: Cap,WhyTelugu Black,70,&H00FFFFFF,&H00FFFFFF,&H00141312,&H80000000,0,0,0,0,100,100,0,0,1,6,2,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""+'\n'.join(EV)+'\n')
FD=R+'pipeline/why_engine/engine/fonts'
vf=f"ass={ASS}:fontsdir={FD},format=yuv420p"
def full(t):
    im=frame(t)
    for p in PINS: im=p(im,t)
    return im
if len(sys.argv)>2:
    ims=[]
    for i,t in enumerate(map(float,sys.argv[2:])):
        cv2.imwrite('/tmp/_s.png',full(t)); subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-t','0.2','-i','/tmp/_s.png','-vf',f"setpts=PTS+{t}/TB,ass={ASS}:fontsdir={FD},scale=540:-1",'-frames:v','1',f'/tmp/_s{i}.png']); ims.append(cv2.imread(f'/tmp/_s{i}.png'))
    cv2.imwrite(f'/tmp/still{which}.jpg',np.hstack(ims),[1,88]); sys.exit()
N=round(END*FPS); out=f'/tmp/P{which}.mp4'
# sound: music bed + real recordings, limiter at the end
inp=[];fl=[];k=0
for f,t,vol,ss,d,fi,fo,lp,hp in SND:
    inp+=['-ss',str(ss)]+(['-t',str(d)] if d else [])+['-i',f]
    dd=d or float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
    dd=min(dd,END-t)
    fl.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{dd:.3f}"+(f",lowpass=f={lp}" if lp else '')+f",volume={vol}dB,afade=t=in:d={fi},afade=t=out:st={max(0,dd-fo):.3f}:d={fo},adelay={int(t*1000)}:all=1[a{k}]");k+=1
inp+=['-ss',str(MUS[1]),'-t',str(END),'-i',MUS[0]];fl.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={MUS[2]}dB,afade=t=in:d=0.4,afade=t=out:st={END-1.2:.2f}:d=1.2[a{k}]");k+=1
vi=k
for at,a,b in VO:
    inp+=['-ss',f'{a:.3f}','-t',f'{b-a:.3f}','-i','/tmp/vo/voice_te.wav']; off=max(0,at); fl.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.02,afade=t=out:st={b-a-.06:.3f}:d=0.06,adelay={int(off*1000)}:all=1[a{k}]"); k+=1
fl.append(''.join(f'[a{i}]' for i in range(vi))+f"amix=inputs={vi}:normalize=0:duration=longest,loudnorm=I=-25:TP=-6:LRA=9,aresample=48000[bed]")
fl.append(''.join(f'[a{i}]' for i in range(vi,k))+f"amix=inputs={k-vi}:normalize=0:duration=longest,apad,atrim=0:{N/FPS:.3f},asplit[v][key]")
fl.append(f"[bed][key]sidechaincompress=threshold=0.02:ratio=4:attack=25:release=350[bd];[bd][v]amix=inputs=2:normalize=0:duration=longest,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000,alimiter=limit=0.84:level=disabled,apad,atrim=0:{N/FPS:.3f}[m]")
subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fl),'-map','[m]',f'/tmp/P{which}.wav'],check=True)
PR=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-i',f'/tmp/P{which}.wav','-vf',vf,'-c:v','libx264','-preset','medium','-crf','20','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',out],stdin=subprocess.PIPE)
for i in range(N): PR.stdin.write(full(i/FPS).tobytes())
PR.stdin.close();PR.wait();print(out,N)

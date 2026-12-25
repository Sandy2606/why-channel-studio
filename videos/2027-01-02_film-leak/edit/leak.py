"""Film leak Short, Telugu. python3 leak.py len | still t.. | seg a b out.mp4"""
import sys,os,json,math,glob,random,subprocess
_a=sys.argv;sys.argv=['x','no'];sys.path.insert(0,'/home/claude/tv')
from film import cv2,np,txt,put,rr,plate,card,mix,dim,BG,AMB,CRM,WHT,W,H,win,fr,f4,lru_cache,chipL,cardflow,flow_cards
import film as F;sys.argv=_a
sys.path.insert(0,'/home/claude/leak')
from lang import LG,PF,CAPS,SPL,patch
txt=patch(F)
sys.path.insert(0,'/home/claude/leak');import gflow;FPS=24;L_='/home/claude/leak/'
c1=json.load(open(L_+'chunks.json'))[:70];c2=json.load(open(L_+'chunks2.json'))
CH=[(0,c[1],c[2]) for c in c1]+[(1,c[1],c[2]) for c in c2]
if LG=='en':CH=[(int(c[0]>45),c[1],c[2]) for c in json.load(open(L_+'chunks_en.json'))]
GAP={6:.45,9:.4,12:.35,14:.45,16:.35,21:.55,27:.55,32:.4,36:.45,39:2.1,43:.45,45:.25,46:3.5,49:.6,53:.4,58:.5,59:3.0,67:.8,69:.45,72:.7,78:.55,80:.35,81:1.25,84:.45,90:.12}
S,E=[],[];t=.10
for i,(k,a,b) in enumerate(CH):
    S.append(t);t+=b-a;E.append(t);nx=CH[i+1] if i+1<len(CH) else None;t+=GAP.get(i,min(.32,max(.10 if LG=='te' else 0,nx[1]-b)) if nx and nx[0]==k else .3)
END=round(t*FPS)/FPS
u=lambda t,a,b:min(1.,max(0.,(t-a)/(b-a)));es=lambda x:x*x*(3-2*x);eo=lambda x:1-(1-x)**3;fade=lambda t,a,b,d=.2:es(u(t,a,a+d))*(1-es(u(t,b-d,b)))
# ---- 3D sequences (rendered every 2nd or 3rd frame, blended to a smooth move)
def sq(n,k):return _sq(n,k).copy()
@lru_cache(40)
def _sq(n,k):
    p=L_+f'seq/{n}_i/{k:04d}.jpg';im=cv2.imread(p)
    if im is None:
        g=sorted(glob.glob(L_+f'seq/{n}/*.jpg'));im=cv2.imread(g[min(len(g)-1,k//(3 if n=='glide' else 2))]) if g else (cv2.imread(L_+('Hall_reference.png' if n=='glide' else 'box.png')))
    return cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC)
def quad(k):
    p=L_+'seq/glide/quad_0.json'
    if not os.path.exists(p):return None
    q=json.load(open(p));ks=sorted(map(int,q));a=max(x for x in ks if x<=k);b=min([x for x in ks if x>=k] or [a]);r=0 if a==b else (k-a)/(b-a);return (1-r)*np.float32(q[str(a)])+r*np.float32(q[str(b)])
def hall(k,pic,light=1.,z=1.,cy=.5):    # the hall at glide position k (0..111) with our film really on the screen
    im=cv2.resize(gflow.at(round(float(k),3)),(W,H),interpolation=cv2.INTER_CUBIC)
    if light<1:im=dim(im,light)
    q=quad(k)
    if q is not None and pic is not None:
        d=q*np.float32([W,H]);d=d.mean(0)+(d-d.mean(0))*np.float32([1.014,1.03]);ph,pw=pic.shape[:2];x0,y0=np.floor(d.min(0)).astype(int)-2;x1,y1=np.ceil(d.max(0)).astype(int)+2;x0,y0,x1,y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
        if pw>2000:pic=cv2.resize(pic,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);ph,pw=pic.shape[:2]
        M=cv2.getPerspectiveTransform(np.float32([[0,0],[pw,0],[pw,ph],[0,ph]]),d-np.float32([x0,y0]));w=cv2.warpPerspective(pic,M,(x1-x0,y1-y0),flags=cv2.INTER_AREA);m=cv2.warpPerspective(np.full((ph,pw),255,np.uint8),M,(x1-x0,y1-y0)).astype(np.float32)[...,None]/255
        r=im[y0:y1,x0:x1].astype(np.float32);im[y0:y1,x0:x1]=(r*(1-m)+w*m).astype(np.uint8)
    if z>1.001:im=cv2.warpAffine(im,np.float32([[z,0,W/2*(1-z)],[0,z,H*cy*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR)
    return im
walk=lambda t,o=0:f4('walk',(int(t*24)+o)%180);rope=lambda t:f4('rope',int(t*24)%41);shoot=lambda t:f4('shoot',23+int(t*24)%32)
full=lambda im,cx=.40,w=964:win(im,cx*im.shape[1],857,w)
@lru_cache(8)
def noise(s):
    r=np.random.default_rng(s);n=r.integers(0,256,(107,240,3),np.uint8);return cv2.resize(n,(1920,857),interpolation=cv2.INTER_NEAREST)
@lru_cache(2)
def title():
    im=dim(cv2.resize(f4('rope',10),(1920,857),interpolation=cv2.INTER_AREA),.42);pad=np.zeros((H,W,3),np.uint8);c,al=txt('రేపు విడుదల',150,(235,240,245));h,w=al.shape;y,x=(857-h)//2,(1920-w)//2;r=im[y:y+h,x:x+w].astype(np.float32);im[y:y+h,x:x+w]=np.clip(r*(1-al[...,None])+c,0,255).astype(np.uint8);return im
CL={1:('మొదటి రోజు జనం','first-day crowd'),2:('ఫోన్ బయటికి తీస్తున్న మనిషి','the phone comes up'),3:('విసుక్కుంటున్న ప్రేక్షకులు','annoyed audience'),4:('అందరి ఫోన్లలో సినిమా','everyone\'s phones'),5:('సీట్లని వెతుకుతున్న వెలుగు','a light searches the seats'),6:('ఇంట్లో దొంగ','the thief at home')}
HB=None;NC={}
SH={}
def shade(im,n):      # a soft dark band behind the caption, so it reads over bright footage
    k={1:.42,4:.50,1500:.52}.get(n,.28)
    if (k,n==1) not in SH:
        y=np.arange(H,dtype=np.float32);c=1095 if n==1 else 1500;SH[(k,n==1)]=np.repeat(((1-k*np.exp(-((y-c)/150)**4))[:,None,None]),W,1).repeat(3,2).astype(np.float32)
    return cv2.multiply(im,SH[(k,n==1)],dtype=cv2.CV_8U)
def slot(n,t):
    global HB
    g=len(glob.glob(L_+f'clips/{'en_' if LG=='en' else ''}c{n}/*.jpg')) if n not in NC else NC[n];NC[n]=g
    if g:return shade(cv2.imread(L_+f'clips/{'en_' if LG=='en' else ''}c{n}/{min(g-1,max(0,int(round(t*FPS)))):04d}.jpg'),n)
    if HB is None:HB=dim(cv2.GaussianBlur(cv2.imread(L_+'Hall_reference.png'),(0,0),20),.55)
    im=HB.copy()
    for a in range(80,1000,44):cv2.line(im,(a,420),(min(a+24,1000),420),AMB,3);cv2.line(im,(a,1180),(min(a+24,1000),1180),AMB,3)
    put(im,f'CLIP {n}',540,700,130,1,AMB,'i');put(im,CL[n][0],540,840,50,1,CRM);put(im,'Google Flow: '+CL[n][1],540,930,34,.7,CRM,'i');return im
bB=12;_r=np.random.default_rng(1);PN=np.kron(_r.integers(0,2,(H//bB,W//bB))*2-1,np.ones((bB,bB),int))
def _mark():
    p=L_+'marks/mask.npy'
    if not os.path.exists(p):
        g=cv2.resize(cv2.imread('/home/claude/tv/fr/walk_4k/0060.jpg')[:,1100:2064],(W,H),interpolation=cv2.INTER_AREA);c=cv2.VideoCapture(L_+'marks/e2.mp4');A=np.zeros((H,W,3),np.float32);n=0
        while 1:
            k,f=c.read()
            if not k:break
            A+=f;n+=1
        q=((A/n-g).mean(2)*PN).reshape(H//bB,bB,W//bB,bB).mean((1,3)).astype(np.float32);m=cv2.resize(cv2.GaussianBlur(q,(0,0),1.15),(W,H),interpolation=cv2.INTER_CUBIC);np.save(p,np.clip((m-.45)/.75,0,1)[...,None])
    return cv2.imread(L_+'marks/m.png'),np.load(p)
MK=None
def reveal(sw):
    global MK
    if MK is None:MK=_mark()
    g,m=MK
    if sw<=0:return g.copy()
    x=np.arange(W)[None,:,None]/W;y=np.arange(H)[:,None,None]/H;w=np.clip((sw*1.12+.10*(y-.5)-x)/.004,0,1).astype(np.float32);gray=cv2.cvtColor(cv2.cvtColor(g,6),8)*.22;rev=gray*(1-m)+np.float32(AMB)*m;im=(g*(1-w)+rev*w).astype(np.uint8);s=sw*1.12
    if sw<1:cv2.line(im,(int(W*(s-.05)),0),(int(W*(s+.05)),H),AMB,5,cv2.LINE_AA)
    return im
SPEC=None
def wave(im,t,a,amp=1.,col=AMB):       # the real spectrum of the sound that is playing
    global SPEC
    if SPEC is None:
        import soundfile as sf;x,sr=sf.read(L_+'marks/demo.wav');n=4096;e=np.geomspace(4,700,46).astype(int);S_=[]
        for k in range(int(len(x)/sr*48)):
            y=x[max(0,k*sr//48-n//2):][:n];y=np.pad(y,(0,n-len(y)))*np.hanning(n);f=20*np.log10(np.abs(np.fft.rfft(y))+1e-6);S_.append([f[p:max(q,p+1)].max() for p,q in zip(e,e[1:])])
        S_=np.array(S_);S_+=np.linspace(0,16,45);hi=np.percentile(S_,99);SPEC=np.clip((S_-hi+42)/42,0,1)
        for k in range(1,len(SPEC)):SPEC[k]=np.maximum(SPEC[k],SPEC[k-1]*.90)
    v=SPEC[min(len(SPEC)-1,max(0,int(t*48)))]
    for j in range(45):
        h=int(230*v[j]**1.4*amp)+4;c=tuple(int(q*a*(1-.55*j/45)) for q in col)
        for s in(1,-1):xx=int(540+s*(j+.5)*10.4);cv2.line(im,(xx,900-h),(xx,900+h),c,6,cv2.LINE_AA)
import importlib.util as _u;_s=_u.spec_from_file_location('bd',L_+'boards_lib.py');bd=_u.module_from_spec(_s);_s.loader.exec_module(bd)
def src_card(im,a,k):
    plate(im,80,470,920,640,34,(34,29,26),.95*a);put(im,'సూర్య · *24* · 2016',540,560,52,a,WHT);cv2.line(im,(140,625),(940,625),(80,72,66),2)
    for i,(l,v) in enumerate((('ఊరు','బెంగళూరు'),('స్క్రీన్','3'),('షో','ఉదయం 9:45'))):q=a*es(u(k,i*.33,i*.33+.18));put(im,l,150,715+i*110,34,q*.65,CRM,anchor='l');put(im,v,900 if 0 else 420,715+i*110,62,q,AMB,anchor='l')
    put(im,'మే 6, 2016 · Qube వాటర్‌మార్క్ రిపోర్ట్ · The News Minute',540,1050,26,.7*a)
def watch(im,cx,cy,R,mins,a):
    lay=im.copy();cv2.circle(lay,(cx,cy),R+22,(38,40,46),-1,cv2.LINE_AA);cv2.circle(lay,(cx,cy),R+22,AMB,4,cv2.LINE_AA);cv2.circle(lay,(cx,cy),R,(20,19,20),-1,cv2.LINE_AA)
    for i in range(60):
        g=i*math.pi/30;r0=R*(.86 if i%5==0 else .94);cv2.line(lay,(int(cx+r0*math.sin(g)),int(cy-r0*math.cos(g))),(int(cx+R*.98*math.sin(g)),int(cy-R*.98*math.cos(g))),WHT if i%5==0 else (120,120,120),5 if i%5==0 else 2,cv2.LINE_AA)
    for g,l,w in((mins/720*2*math.pi,.52,14),(mins/60*2*math.pi,.80,8)):cv2.line(lay,(cx,cy),(int(cx+R*l*math.sin(g)),int(cy-R*l*math.cos(g))),WHT,w,cv2.LINE_AA)
    cv2.circle(lay,(cx,cy),13,AMB,-1,cv2.LINE_AA);cv2.addWeighted(lay,a,im,1-a,0,im)
def route(t):
    im=BG.copy();q=t-S[10];P=[(230,1130,'హైదరాబాద్'),(540,1220,'చెన్నై'),(850,1130,'బెంగళూరు')];a=es(u(q,-.1,.25));pic=win(rope(q),1760,857,1500,560,316);card(im,pic,260,300,560,316,AMB,4,a);put(im,'మీ సినిమా',540,670,44,a,CRM)
    steal=es(u(t,S[12]+1.05,S[12]+1.5))
    for x,y,n in P:
        g=es(u(q,.35,1.0));x1,y1=540+(x-540)*g,720+(y-90-720)*g;cv2.line(im,(540,720),(int(x1),int(y1)),tuple(int(c*.45) for c in AMB),10,cv2.LINE_AA)
        for j in range(5):
            r=((q*.55+j/5)%1);
            if r<g:cx,cy=540+(x-540)*r,720+(y-90-720)*r;cv2.circle(im,(int(cx),int(cy)),9,AMB,-1,cv2.LINE_AA)
        b=es(u(q,.9,1.2));plate(im,x-125,y-80,250,120,20,(48,40,36),.95*b);put(im,n,x,y-20,38,b,WHT)
    if steal>0:
        mx,my=(540+850)/2,(720+1040)/2;ex,ey=mx+230*steal,my-190*steal;cv2.line(im,(int(mx),int(my)),(int(ex),int(ey)),(70,70,235),10,cv2.LINE_AA);cv2.circle(im,(int(mx),int(my)),18,(70,70,235),-1,cv2.LINE_AA);put(im,'కాపీ!',ex+10,ey-40,56,steal,(90,90,245))
    return im
def phone(im,pic,cx,cy,w,a=1.,rot=0):
    h=int(w*.50);lay=np.zeros((h+44,w+44,3),np.uint8);lay[:]=(26,24,23);lay[22:22+h,22:22+w]=cv2.resize(pic,(w,h),interpolation=cv2.INTER_AREA);m=rr(w+44,h+44,44);M=cv2.getRotationMatrix2D(((w+44)/2,(h+44)/2),rot,1);M[0,2]+=cx-(w+44)/2;M[1,2]+=cy-(h+44)/2
    o=cv2.warpAffine(lay,M,(W,H));mm=cv2.warpAffine(m,M,(W,H)).astype(np.float32)[...,None]/255*a;im[:]=(im*(1-mm)+o*mm).astype(np.uint8)
def code(im,cx,cy,a,px=96):put(im,'*M472*',cx-190,cy,px,a,WHT,'i');put(im,'*09:45*',cx+190,cy,px,a,WHT,'i')
GP=lambda t,a,b,k0,k1:k0+(k1-k0)*u(t,a,b)
def frame(t):
    B=lambda i:S[i]-.06
    if t<B(3):im=hall(GP(t,-.3,B(3),0,46),title())
    elif t<B(7):im=slot(1,t-B(3))
    elif t<B(10):im=hall(GP(t,B(7),B(10),46,111),title())
    elif t<B(13):im=route(t)
    elif t<B(14):im=sq('lock',int(GP(t,B(13),B(14)-.05,0,72)))
    elif t<B(15):
        q=t-B(14);im=dim(sq('lock',72),.45);phone(im,noise(int(q*9)),540,840,860,es(u(q,0,.25)));put(im,'దొంగకి కనిపించేది ఇదే',540,1140,42,es(u(q,.4,.7)))
    elif t<B(17):im=hall(GP(t,B(15),B(17),30,60),noise(int(t*9)%8),.8)
    elif t<B(19):
        im=sq('open',int(GP(t,B(17),B(19),0,60)));put(im,'KDM · Key Delivery Message',540,1690,30,.75*fade(t,S[18],B(19)),CRM,'i')
    elif t<B(20):im=sq('fail',int(GP(t,B(19),B(20),14,60)));put(im,'పక్క స్క్రీన్',540,250,46,fade(t,B(19),B(20)),CRM)
    elif t<B(22):
        q=u(t,B(20),S[21]+.1);im=dim(sq('open',60),1-.55*q);v=int((1-q)*45*60);put(im,f'{v//60:02d}:{v%60:02d}',540,330,150,1,WHT if v else (90,90,245),'i');put(im,'కీ టైమ్',540,215,40,.8)
        chipL(im,'సబ్‌స్క్రైబ్',fade(t,S[21]+.1,B(22)+.0),1760 if 0 else 1210)
    elif t<B(26):im=hall(GP(t,B(22),B(26),60,100),walk(t-B(22),40),1-.62*es(u(t,B(22),B(22)+1.0)))
    elif t<B(28):im=slot(2,t-B(26))
    elif t<B(30):
        q=t-B(29);im=full(shoot(t-B(28)),.585);a=es(u(q,.75,.95))
        if a>0:im=dim(im,1-.25*a);put(im,'బెంగళూరు\nస్క్రీన్ 3',540,840,210 if LG=='te' else 184,a,WHT)
    elif t<B(31):im=slot(3,t-B(30))
    elif t<B(33):
        q=u(t,S[32]+.1,S[32]+.8);im=full(shoot(t-B(28)),.585);put(im,'బెంగళూరు\nస్క్రీన్ 3',540,840,210 if LG=='te' else 184,1,WHT)
        if q>0:
            x=min(W-1,int(W*q));b=cv2.GaussianBlur(cv2.resize(im[560:1140,:x+1],(max(2,x//40),14)),(3,3),0) if x>60 else None
            if b is not None:im[560:1140,:x+1]=cv2.resize(b,(x+1,580),interpolation=cv2.INTER_CUBIC)
    elif t<B(37):
        im=full(walk(t-B(33),0),.395)
        for k in range(int((B(36)-S[35]-.6)/.62)):
            t0=S[35]+.35+k*.62;a=fade(t,t0,t0+.72,.3)*(1 if t<B(36) else 0)
            if a>0:put(im,'M472 · 09:45',540,1180-420*u(t,t0,t0+.72),64,a*.85*(1-u(t,t0+.1,t0+.72)),AMB,'i')
        a=es(u(t,S[36],S[36]+.3));put(im,'Forensic Watermark',540,300,76,a,WHT,'i')
    elif t<B(40):
        q=u(t,E[39]+.95,E[39]+1.75);im=reveal(es(q));put(im,'మేము చేసిన చిన్న డెమో',540,1690,26,.7);chipL(im,'లైక్',fade(t,E[39]+1.35,B(40)+.1),260)
    elif t<B(42):
        q=t-B(40);g=full(walk(q,60),.395);r=np.random.default_rng(int(t*24));s=cv2.resize(cv2.GaussianBlur(cv2.resize(g,(270,480),interpolation=cv2.INTER_AREA),(0,0),1.6),(W,H),interpolation=cv2.INTER_LINEAR);k=es(u(q,.5,1.0));dx,dy=26*math.sin(q*13)*k,20*math.cos(q*17)*k;im=mix(g,s,k);im=cv2.warpAffine(im,np.float32([[1.06,.03*k,dx-32],[-.03*k,1.06,dy-57]]),(W,H),borderMode=cv2.BORDER_REFLECT);im=cv2.add(im,r.integers(0,int(1+30*k),(H//3,W//3,1),np.uint8).repeat(3,0).repeat(3,1).repeat(3,2)[:H,:W])
        cv2.circle(im,(90,210),16,(60,60,235),-1,cv2.LINE_AA);put(im,'REC',130,212,40,1,WHT,'i',anchor='l')
    elif t<B(44):
        im=cardflow(1.,-9,F.S[7]+1.0+(t-B(42))*.55)
        for j in range(8):a=fade((t-B(42))-j*.10,.4,9,.3);put(im,'M472' if j%2==0 else '09:45',[230,452,590,700,790,865,925,975][j],[1360,1262,1195,1150,1118,1093,1072,1055][j],[52,42,34,28,24,21,18,16][j],a,AMB,'i')
    elif t<B(47):
        im=np.zeros((H,W,3),np.uint8);q=t-B(44);d=u(q,S[45]-B(44),S[45]-B(44)+.35)
        if t<S[45]+.5:im=dim(full(walk(q,90),.395),1-d)
        q=t-(E[46]+.12)
        if q>.45:wave(im,q,es(u(q,.45,.9)))
    elif t<B(50):
        im=np.zeros((H,W,3),np.uint8);q=t-B(47);wave(im,2.6,.35*(1-.5*u(q,0,.8)));a=es(u(t,S[47]+1.0,S[47]+1.6))
        bits=format(472,'012b')
        for i,b in enumerate(bits):
            g=es(u(t,S[47]+1.0+i*.06,S[47]+1.3+i*.06));put(im,b,150+i*71,900,80,g*(1-u(t,S[48]+.1,S[48]+.5)),AMB if b=='1' else (120,120,120),'i')
        put(im,'*472*',540,900,230,es(u(t,S[48]+.2,S[48]+.6)),WHT,'i');put(im,'సౌండ్‌లోంచి చదివిన నంబర్ · మా డెమో',540,1080,32,.75*a)
        chipL(im,'సినిమా పిచ్చి ఉన్న ఫ్రెండ్‌కి పంపండి',fade(t,E[49]-.4,B(50)+.25),1210)
    elif t<B(53):im=slot(4,t-B(50))
    elif t<B(56):
        q=t-B(53);im=BG.copy();phone(im,cv2.resize(walk(q,20),(960,428),interpolation=cv2.INTER_AREA),540,620,820,es(u(q,0,.25)));a=es(u(t,S[53]+.9,S[53]+1.7));code(im,540,620+430*a,a)
    elif t<B(59):
        im=BG.copy();x=es(u(t,S[58]-.1,S[58]+.5));y=1050-800*x
        for i,(l,v,k) in enumerate((('మెషిన్ నంబర్','M472',56),('టైమ్','09:45',57))):
            a=1;put(im,'*'+v+'*',350+i*380,y,96+ (20*fade(t,S[k],E[k]+.3) if x==0 else 0) if 0 else 96,a,WHT,'i');put(im,l,350+i*380,y-100,36,es(u(t,S[k]-.05,S[k]+.2))*(1-x),CRM)
        for i,(c,m) in enumerate((('హైదరాబాద్ · స్క్రీన్ 1','M118'),('వరంగల్ · స్క్రీన్ 2','M390'),('చెన్నై · స్క్రీన్ 5','M203'),('గుంటూరు · స్క్రీన్ 4','M512'),('విజయవాడ · స్క్రీన్ 2','M356'),('మైసూరు · స్క్రీన్ 1','M641'))):
            a=es(u(t,S[58]+.4+i*.14,S[58]+.7+i*.14));plate(im,100,420+i*150,880,124,20,(42,36,32),.95*a);put(im,c,140,482+i*150,40,a*.9,WHT,'s',False,'l');put(im,m,800,482+i*150,48,a,CRM,'i',False)
        put(im,'ఊహాత్మక లిస్ట్',540,1690,26,.6*x)
    elif t<B(68):
        s1=1 if t>S[61] else 0;s3=1 if t>S[64] else 0;s2=2 if t>S[66] else 0;im=bd.board((s1,s2,s3),es(u(t,B(59),B(59)+.35)));q=u(t,E[59]+.2,S[60]-.15)
        if 0<q<1:cv2.rectangle(im,(70,1318),(70+int(940*(1-q)),1324),AMB,-1)
    elif t<B(70):
        q=t-B(69);im=BG.copy();k=es(u(q,-.1,1.0));watch(im,540,800,300,585+(1-k)*720*5,es(u(t,B(68),B(68)+.4)));y=int(2026-10*k);put(im,str(y),540,1235,110,es(u(q,-.1,.2)),AMB if y==2016 else WHT,'i')
    elif t<B(73):im=hall(70,None,.32);im=cv2.GaussianBlur(im,(0,0),9);src_card(im,es(u(t,B(70),B(70)+.35)),u(t,S[71]-.1,E[72]))
    elif t<B(76):im=slot(5,t-B(73))
    elif t<B(79):im=hall(GP(t,B(76),B(79),100,70),walk(t-B(76),70),.55)
    elif t<B(82):im=slot(6,t-B(79))
    else:im=hall(max(0,GP(t,B(82),END,52,-.3*46/(S[3]+.24))),title())
    if B(28)<=t<B(30) or B(31)<=t<B(42):im=shade(im,1500)
    cap(im,t);return im
CAP=json.load(open(L_+'cap.json')) if LG=='te' else CAPS
@lru_cache(200)
def fitpx(s):
    p=60
    while p>44 and max(F.ImageFont.truetype(F.FT['i'],p).getlength(l) for l in s.replace('*','').split('\n'))>970:p-=1
    return p
HI=[(0,3),(7,10),(15,17),(22,26),(76,79),(82,91)]
def cap(im,t):
    for n,(a,b,s) in enumerate(CAP):
        e=min(E[b]+.3,S[CAP[n+1][0]]-.04 if n+1<len(CAP) else END)
        if S[a]-.05<=t<e:
            if '||' in s:
                p=s.split('||');s=p[sum(t>=S[a]+q-.05 for q in SPL[a])]
            y=1095 if n==1 else 1082 if any(p<=a<q for p,q in HI) else 1500;put(im,s,540,y,60 if LG=='te' else fitpx(s),min(1,u(t,S[a]-.05,S[a]+.07)),dy=8*(1-eo(u(t,S[a]-.05,S[a]+.12))));return
if __name__=='__main__':
    c=sys.argv[1]
    if c=='len':print(END,[(i,round(s,2)) for i,s in enumerate(S)])
    if c=='still':
        for x in sys.argv[2:]:cv2.imwrite(f'/tmp/k_{float(x):06.2f}.jpg',cv2.resize(frame(float(x)),(405,720),interpolation=cv2.INTER_AREA))
    if c=='seg':
        a,b=int(sys.argv[2]),int(sys.argv[3]);p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 17 -preset veryfast -threads 1 -pix_fmt yuv420p {sys.argv[4]}'.split(),stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(frame(i/FPS).tobytes())
        p.stdin.close();p.wait()

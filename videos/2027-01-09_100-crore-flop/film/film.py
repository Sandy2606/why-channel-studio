# python3 film/film.py te|en yt|ig sheet "t;t;.." | video out.mp4 t0 t1      Real footage + one rendered desk (bundles use a genuine note's photo)
import sys,json,math,os,subprocess,functools,numpy as np,cv2,cairo
from PIL import Image,ImageDraw,ImageFont
LG,PLAT,MODE=sys.argv[1:4];W,H,FPS=1080,1920,30;PI=math.pi;ROOT='/home/claude/why-channel-studio/';F='/home/claude/foot/';TB='/home/claude/tbl/f/'
sys.path[:0]=[ROOT+'pipeline/style_v2'];import cta_card as CTA
T=json.load(open(f'film/time_{LG}.json'));LN={x['line']:x for x in T};st=lambda i:LN[i]['start'];en=lambda i:LN[i]['end'];wd=lambda i,k:LN[i]['words'][k][1]
J={'p':[],'w':[]}
for x in T:
    c=[]
    for k,w in enumerate(x['words']):
        c.append(w)
        if w[0][-1] in '.!?' and not w[0].endswith('...') or k==len(x['words'])-1:J['p'].append([x['line'],c[0][1],x['words'][k+1][1]-.08 if k+1<len(x['words']) else x['end'],'']);J['w'].append(c);c=[]
S=lambda k:J['p'][k][1];E=lambda k:J['p'][k][2]
cl=lambda x,a=0.,b=1.:max(a,min(b,x));pr=lambda t,a,b:cl((t-a)/(b-a));io=lambda p:p*p*(3-2*p);lerp=lambda a,b,k:a+(b-a)*k
_y,_x=np.mgrid[0:H//4,0:W//4].astype(np.float32);VG=1-.30*np.clip((np.hypot((_x/(W/4)-.5)*1.1,(_y/(H/4)-.47))-.32)/.45,0,1)**1.5;VG=cv2.merge([(cv2.resize(VG,(W,H))*255).astype(np.uint8)]*3)
exec(open('film/help_.py').read())
TEB=ROOT+'brand/fonts/NotoSansTelugu.ttf'
def font(px,w=900,en=False):
    if LG=='te' and not en:f=ImageFont.truetype(TEB,px,layout_engine=ImageFont.Layout.RAQM);f.set_variation_by_axes([w,100]);return f
    f=ImageFont.truetype(ROOT+'brand/fonts/library/English/Inter/Inter[opsz,wght].ttf',px);f.set_variation_by_axes([32,w]);return f
def put(o,s,px,x,y,col=(246,243,236),al=1.,anchor='mm',w=800,sh=.8):           # text with a soft shadow, drawn once and cached
    a,ox,oy=_put(s,px,anchor,w);x0,y0=int(x+ox),int(y+oy);h,ww=a.shape
    xa,ya,xb,yb=max(0,x0),max(0,y0),min(W,x0+ww),min(H,y0+h);q=a[ya-y0:yb-y0,xa-x0:xb-x0];b=_blur(s,px,anchor,w)[ya-y0:yb-y0,xa-x0:xb-x0]*sh
    r=o[ya:yb,xa:xb].astype(np.float32);r*=(1-b*al)[...,None];o[ya:yb,xa:xb]=(r*(1-q*al)[...,None]+np.array(col[::-1],np.float32)*(q*al)[...,None]).astype(np.uint8)
@functools.lru_cache(200)
def _put(s,px,anchor,w):
    f=font(px,w);b=f.getbbox(s,anchor=anchor);p=int(px*.5);m=Image.new('L',(int(b[2]-b[0]+2*p),int(b[3]-b[1]+2*p)));ImageDraw.Draw(m).text((p-b[0],p-b[1]),s,font=f,fill=255,anchor=anchor);return np.asarray(m,np.float32)/255,b[0]-p,b[1]-p
@functools.lru_cache(200)
def _blur(s,px,anchor,w):a=_put(s,px,anchor,w)[0];return np.clip(cv2.GaussianBlur(a,(0,0),px*.13)*1.5,0,1)
class Clip:
    def __init__(s,f):s.c=cv2.VideoCapture(F+f);s.fps=s.c.get(5);s.n=int(s.c.get(7));s.i=-1;s.im=None
    def raw(s,x):
        n=max(0,min(s.n-1,int(x*s.fps)))
        if n!=s.i:
            if n<s.i or n>s.i+60:s.c.set(1,n);s.i=n-1
            while s.i<n:
                ok,a=s.c.read();s.i+=1
                if ok:s.im=a
        return s.im
clip=functools.lru_cache(None)(Clip);pic=functools.lru_cache(40)(lambda n:cv2.imread(TB+n+'.png'))
def crop(a,cx,cy,z,dx=0,dy=0):
    h,w=a.shape[:2];ch=h/z;cw=ch*9/16;x=min(max(cx*w,cw/2),w-cw/2);y=min(max(cy*h,ch/2),h-ch/2);s=H/ch;return cv2.warpAffine(a,np.float32([[s,0,-(x-cw/2)*s+dx],[0,s,-(y-ch/2)*s+dy]]),(W,H),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def Z(z,cx=540,cy=900,dx=0,dy=0):return np.float32([[z,0,cx*(1-z)+dx],[0,z,cy*(1-z)+dy]])
warp=lambda a,M:cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
sway=lambda t:(2.2*math.sin(t*.9)+1.1*math.sin(t*2.1+1),1.8*math.sin(t*.7+2)+1.*math.sin(t*2.4))
def grade(a,k=1.,warm=1.,sat=1.08,con=1.06):
    l=np.arange(256)/255.;f=lambda g:np.clip(((l-.5)*con+.49)*k*g*255,0,255).astype(np.uint8);a=cv2.LUT(a,np.dstack([f(2-warm),f(1.),f(warm)]).reshape(1,256,3));g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY);return cv2.addWeighted(a,sat,cv2.merge([g]*3),1-sat,0)
def mix(a,b,k):return a if k<=0 else b if k>=1 else cv2.addWeighted(a,1-k,b,k,0)
AMB=(255,178,36);CRE=(246,243,236)
CR=TX('కోట్లు','crore')
# ---------------------------------------------------------------- our invented poster
@functools.lru_cache(1)
def poster():
    w,h=900,1950;a=clip('34580610.mp4').raw(9.3);hh,ww=a.shape[:2];a=a[int(hh*.10):,:];cw=int(a.shape[0]*w/h);a=cv2.resize(a[:,(ww-cw)//2:(ww+cw)//2],(w,h),interpolation=cv2.INTER_AREA).astype(np.float32);g0=a.mean(2,keepdims=True);a=np.clip((g0*.55+a*.45)*np.array([.30,.62,1.25]),0,255)
    yy=np.linspace(0,1,h)[:,None,None];a=a*np.clip(.18+1.5*np.abs(yy-.16)*(yy<.16)+.95*np.exp(-((yy-.80)/.20)**2)+.10,0,1);g=np.exp(-(((np.mgrid[0:h,0:w][0]/h-.40)/.20)**2+((np.mgrid[0:h,0:w][1]/w-.5)/.55)**2))[...,None];a=a+g*np.array([10,62,150])*.75
    p=Image.fromarray(a.clip(0,255).astype(np.uint8)[...,::-1].copy());d=ImageDraw.Draw(p)
    def gold(s,y,px,f):
        m=Image.new('L',(w,h));ImageDraw.Draw(m).text((w/2,y),s,font=f,fill=255,anchor='mm');m=np.asarray(m,np.float32)[...,None]/255;yy=np.mgrid[0:h,0:w][0][...,None];k=np.clip((yy-(y-px*.5))/px,0,1);c=np.array([255,240,190])*(1-k)+np.array([236,142,26])*k;sh=cv2.GaussianBlur(m[...,0],(0,0),16)[...,None];b=np.asarray(p,np.float32);return Image.fromarray((b*(1-.75*sh)*(1-m)+c*m).clip(0,255).astype(np.uint8))
    p=gold('₹100',650,330,font(330,900,True));p=gold(TX('కోట్ల గ్రాస్','CRORE GROSS'),900,TX(150,112),font(TX(150,112),900))
    d=ImageDraw.Draw(p);d.text((w/2,1090),TX('బ్లాక్‌బస్టర్','BLOCKBUSTER'),font=font(TX(92,88),800),fill=(255,248,232),anchor='mm');d.line((210,1190,690,1190),fill=(236,160,50),width=5);d.text((w/2,1260),TX('ఏపీ · తెలంగాణ','ANDHRA PRADESH · TELANGANA'),font=font(TX(56,40),600),fill=(250,232,205),anchor='mm');d.text((w/2,330),TX('మీ సినిమా','YOUR FILM'),font=font(TX(84,76),700),fill=(255,244,225),anchor='mm')
    return np.asarray(p)[...,::-1].copy()
@functools.lru_cache(300)
def quad(n):                                                  # the green screen's four corners in frame n of the phone clip
    a=clip('7657446.mp4').raw((n+.5)/50);b=a.astype(np.int16);m=((b[...,1]-np.maximum(b[...,0],b[...,2]))>38).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8));c=max(cv2.findContours(m,0,2)[0],key=cv2.contourArea);r=cv2.boxPoints(cv2.minAreaRect(c));r=r[np.argsort(r[:,1])];t=r[:2][np.argsort(r[:2,0])];u=r[2:][np.argsort(r[2:,0])];return np.float32([t[0],t[1],u[1],u[0]])
def phone(t,src,z,ang,cx,cy):                                 # z, angle and centre of the phone in the output
    n=int(src*50);Q=np.mean([quad(max(0,min(395,n+k))) for k in(-4,-2,0,2,4)],0);a=clip('7657446.mp4').raw((n+.5)/50);c=Q.mean(0);R=cv2.getRotationMatrix2D((float(c[0]),float(c[1])),ang,z);R[:,2]+=(cx-c[0],cy-c[1]);o=cv2.warpAffine(a,R,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    b=o.astype(np.float32);k=np.clip((b[...,1]-np.maximum(b[...,0],b[...,2])-8)/34,0,1);k=cv2.GaussianBlur(k,(0,0),1.1)[...,None];q=(np.c_[Q,np.ones(4)]@R.T).astype(np.float32);P=poster();h,w=P.shape[:2];p=cv2.warpPerspective(P,cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),q),(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
    b[...,1]=np.minimum(b[...,1],np.maximum(b[...,0],b[...,2])+6);b=b*np.array([.50,.56,.66]);r=np.hypot((_x/(W/4)-cx/W),(_y/(H/4)-cy/H)*1.5);gl=cv2.resize(.45+.75*np.exp(-(r/.5)**2),(W,H))[...,None];return (b*gl*(1-k)+p*k).clip(0,255).astype(np.uint8)
# ---------------------------------------------------------------- the desk
PJ=json.load(open('/home/claude/tbl/proj.json'));IND=json.load(open(ROOT+'videos/2026-11-08_long_golden_sparrow_s1/visuals/pipeline/india_official.json'))
def tp(M,p):return [(M[0][0]*x+M[0][1]*y+M[0][2],M[1][0]*x+M[1][1]*y+M[1][2]) for x,y in p]
def ghosts(o,t,a,ids,M):
    def d(c):
        for k,i in enumerate(ids):
            u=pr(t,a+k*.022,a+k*.022+.16)
            if u<=0:continue
            q=tp(M,PJ[i]);c.move_to(*q[0]);[c.line_to(*v) for v in q[1:]];c.close_path();c.set_source_rgba(1,.66,.16,.10*u);c.fill_preserve();c.set_line_width(4);c.set_dash([16,10]);c.set_source_rgba(1,.72,.22,.9*u);c.stroke()
    paint(o,d,300,1600)
@functools.lru_cache(8)
def deed(hl,stamp):                                           # the contract: one sheet of paper, the two states printed on it
    w,h=900,1290;r=np.random.default_rng(4);a=np.full((h,w,3),(214,232,240),np.float32)+cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),1.2)[...,None]*7;p=Image.fromarray(a.clip(0,255).astype(np.uint8)[...,::-1].copy());d=ImageDraw.Draw(p);ink=(38,36,40)
    d.text((w/2,92),TX('ప్రదర్శన హక్కుల ఒప్పందం','THEATRE RIGHTS AGREEMENT'),font=font(TX(54,46),800),fill=ink,anchor='mm');d.line((70,150,w-70,150),fill=ink,width=4)
    R={n:[np.array(x) for x in IND[n]] for n in('Andhra Pradesh','Telangana')};A=np.concatenate([x for v in R.values() for x in v if len(x)>20]);lo,hi=A.min(0),A.max(0);s=min(640/(hi[0]-lo[0]),590/(hi[1]-lo[1]));off=np.array([w/2,505])-s*(lo+hi)/2
    for k,(n,v) in enumerate(R.items()):
        on=(k==0 and hl>=1) or (k==1 and hl>=2)
        for x in v:
            if len(x)>8:d.polygon([tuple(z) for z in x*s+off],fill=(214,140,34) if on else (196,190,176),outline=(70,62,50))
        c=v[int(np.argmax([len(x) for x in v]))]*s+off
    d.text(TX((330,600),(345,610)),TX('ఆంధ్రప్రదేశ్','ANDHRA PRADESH'),font=font(TX(40,30),800),fill=ink,anchor='mm');d.text((400,385),TX('తెలంగాణ','TELANGANA'),font=font(TX(42,34),800),fill=ink,anchor='mm')
    d.line((70,850,w-70,850),fill=(150,144,132),width=3);d.text((80,905),TX('కొన్నవారు: మీరు','BUYER: YOU'),font=font(44,700),fill=ink,anchor='lm');d.text((80,985),TX('లాభం, నష్టం: మీదే','PROFIT OR LOSS: YOURS'),font=font(TX(44,40),700),fill=ink,anchor='lm');d.text((80,1210),TX('ఉదాహరణ','EXAMPLE'),font=font(30,500),fill=(120,114,104),anchor='lm')
    if stamp:
        m=Image.new('RGBA',(470,190));e=ImageDraw.Draw(m);e.rounded_rectangle((8,8,462,182),20,outline=(24,60,120,235),width=9);e.text((235,98),'₹70 '+CR,font=font(TX(84,80),900),fill=(24,60,120,240),anchor='mm') if LG=='en' else (e.text((28,98),'₹70',font=font(92,900,True),fill=(24,60,120,240),anchor='lm'),e.text((222,98),CR,font=font(76,900),fill=(24,60,120,240),anchor='lm'));m=m.rotate(7,expand=True,resample=Image.BICUBIC);p.paste(m,(w-m.width-36,h-m.height-22),m)
    return np.asarray(p)[...,::-1].copy()
def sheet(o,im,q,al=1.,sh=.55):
    h,w=im.shape[:2];q=np.float32(q);M=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),q);m=cv2.warpPerspective(np.full((h,w),255,np.uint8),M,(W,H),flags=cv2.INTER_LINEAR);a=cv2.warpPerspective(im,M,(W,H),flags=cv2.INTER_AREA)
    s=cv2.resize(cv2.GaussianBlur(cv2.resize(m,(W//4,H//4)),(0,0),6),(W,H));s=np.roll(np.roll(s,16,0),14,1);o=cv2.multiply(o,cv2.merge([255-cv2.convertScaleAbs(s,alpha=sh*al)]*3),scale=1/255.)
    lx=np.clip(1.05-.34*(_x/(W/4))-.12*(_y/(H/4)),0,1.1);lx=cv2.resize(lx,(W,H))[...,None]*np.array([.80,.90,.98],np.float32);k=(m.astype(np.float32)/255*al)[...,None];return (o*(1-k)+a*lx*k).clip(0,255).astype(np.uint8)
BIG=[(205,330),(842,330),(908,1350),(124,1350)];SMALL=[(806,80),(1006,80),(1025,366),(789,366)]
def desk(t,name,z=1.,f=1.):
    M=Z(z,540,850,*sway(t));return warp(pic(name),M),M
def door(t,a,ks):                                             # from inside: the door jumps at each knock
    o=crop(clip('6406024.mp4').raw(17.2+(t-a)*.6),.5,.46,1.10+.05*(t-a));k=sum(math.exp(-(t-x)*22)*math.cos((t-x)*95) for x in ks if t>=x);o=warp(o,Z(1.02+.010*abs(k),540,900,7*k,3*k));return grade(o,.80+.10*abs(k),1.05,.95,1.15)
# ---------------------------------------------------------------- times
TE=LG=='te'
A=dict(loss=wd(1,TX(3,4)),both=st(2),how=wd(2,TX(3,5)),chair=wd(2,TX(4,6))-.08,deed=LN[2]['words'][-1 if LG=='te' else -5][1]-.10,ap=wd(3,TX(0,10)),tg=wd(3,TX(1,13)),stamp=next(t for w,t in LN[3]['words'] if w.startswith(('డెబ్బై','Seventy')))+.05,rel=st(4)-.06,same=wd(4,TX(1,2))-.1,hund=next(t for w,t in LN[4]['words'] if w.startswith(('వంద','hundred'))),prof=next(t for w,t in LN[4]['words'] if w.startswith(('ముప్పై','thirty'))),money=st(5)-.1,kn=en(5)+.12)
A['drop']=A['hund']-1.60;A['rate']=12;KN=[A['kn']+.10,A['kn']+.36,A['kn']+.62];CUT=en(5)+1.3;json.dump({**A,'KN':KN,'CUT':CUT},open(f'film/anchors_{LG}.json','w'))
def amount(o,t,a,small,big,x,y,col=CRE,px=118):
    u=pr(t,a,a+.16);put(o,small,44,x,y-98,(226,220,208),u,w=600);put(o,big,px,x,y,col,u,w=900)
def frame(t,cap=True):
    a=A
    if t<a['loss']-.03:u=io(pr(t,0,a['loss']));o=phone(t,5.3+t,lerp(2.55,2.30,u),22,540,lerp(1010,985,u))
    elif t<a['both']-.05:
        o,M=desk(t,'s058',1.05+.03*pr(t,a['loss'],a['both']));ghosts(o,t,a['loss']+.02,(59,64,69),M);amount(o,t,a['loss'],TX('నష్టం','LOSS'),TX('₹12 కోట్లు','₹12 crore'),560,1345,AMB)
    elif t<a['chair']:
        p=phone(t,6.1+(t-a['both'])*.8,1.62,22,540,560);M=np.float32([[.62,0,-60+sway(t)[0]],[0,.62,755+sway(t)[1]]]);q=cv2.warpAffine(pic('s058'),M,(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE).astype(np.float32);e=np.zeros((H,W),np.float32);e[int(M[1,2])+40:,:560]=1;e=cv2.resize(cv2.GaussianBlur(cv2.resize(e,(W//4,H//4)),(0,0),14),(W,H))[...,None];d=(pic('s000')*(1-e)+q*e).astype(np.uint8);ghosts(d,t,0,(59,64,69),M);amount(d,t,0,TX('నష్టం','LOSS'),TX('₹12 కోట్లు','₹12 crore'),800,1225,AMB,TX(92,96));k=1-(1-pr(t,a['both']-.05,a['both']+.22))**3;y=int(lerp(0,960,k));o=d.copy();o[:960]=p[80:1040];o[954:966]=(20,22,26)
        if k<1:o2=d;o=mix(o2,o,k)
    elif t<a['deed']+.02:u=pr(t,a['chair'],a['deed']);o,M=desk(t,'s000',lerp(1.28,1.06,io(u)));o=cv2.convertScaleAbs(o,alpha=lerp(.35,1,min(1,u*2.2)))
    elif t<a['rel']:
        o,M=desk(t,'s000',1.06+.02*pr(t,a['deed'],a['rel']));k=1-(1-pr(t,a['deed'],a['deed']+.42))**3;hl=(1 if t>=a['ap'] else 0)+(1 if t>=a['tg'] else 0);s=t>=a['stamp'];j=6*math.exp(-(t-a['stamp'])*14)*math.cos((t-a['stamp'])*60) if s else 0;o=sheet(o,deed(hl,s),tp(Z(1+.02*pr(t,a['deed'],a['rel']),540,850),[(x+30*(1-k),y+1250*(1-k)+j) for x,y in BIG]))
    elif t<a['same']:o=grade(crop(clip('34580610.mp4').raw(8.95+(t-a['rel'])),.5,.55,1.03+.05*(t-a['rel'])),.96,1.03,1.05)
    elif t<a['kn']-.06:
        n='s000' if t<a['drop'] else 's100' if t>=a['drop']+23/a['rate'] else f"d{int((t-a['drop'])*a['rate']):02d}";o,M=desk(t,n,1.0+.02*pr(t,a['same'],a['money'])+.075*io(pr(t,a['money'],a['kn'])));o=sheet(o,deed(2,True),tp(M,SMALL))
        put(o,TX('ఏపీ + తెలంగాణ','AP + TELANGANA'),42,70,140,(232,226,214),pr(t,a['same'],a['same']+.2),'lm',700);put(o,TX('మొత్తం టికెట్ల డబ్బు','total ticket money'),36,70,200,(206,200,188),pr(t,a['same']+.1,a['same']+.3),'lm',500)
        n=int(round(100*io(pr(t,a['drop']+.2,a['hund']+.25))));put(o,f'₹{n} '+CR if TE else f'₹{n} crore',84,70,292,AMB if n==100 else CRE,pr(t,a['drop'],a['drop']+.15),'lm',900)
        u=pr(t,a['prof'],a['prof']+.2)*(1-pr(t,a['money']-.15,a['money']+.05))
        if u>0:                                               # the 30 you think you made: the six stacks beyond the 70 you paid
            b=o.copy();ghosts(b,t,a['prof'],(74,79,84,89,94,99),M)
            def g(c):c.rectangle(0,1120,W,150);k=cairo.LinearGradient(0,1120,0,1270);k.add_color_stop_rgba(0,0,0,0,0);k.add_color_stop_rgba(.5,0,0,0,.62);k.add_color_stop_rgba(1,0,0,0,0);c.set_source(k);c.fill()
            paint(b,g,1100,1290);put(b,TX('లాభం ₹30 కోట్లు?','₹30 crore profit?'),TX(82,80),540,1196,AMB,1,w=900);o=mix(o,b,u)
    else:o=door(t,a['kn']-.06,KN)
    o=cv2.multiply(o,VG,scale=1/255.)
    if cap:caption(o,t)
    return o
if MODE=='sheet':
    fs=[frame(float(eval(x,{'A':A,'KN':KN,'CUT':CUT}))) for x in sys.argv[4].split(';')];im=[cv2.resize(f,(432,768),interpolation=cv2.INTER_AREA) for f in fs];n=5;im+=[np.zeros_like(im[0])]*(-len(im)%n);cv2.imwrite(f'/home/claude/sheet_{LG}.jpg',np.vstack([np.hstack(im[i:i+n]) for i in range(0,len(im),n)]),[1,90])
else:
    t0,t1=float(sys.argv[5]),float(eval(sys.argv[6],{'CUT':CUT}));p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p',sys.argv[4]],stdin=subprocess.PIPE)
    for i in range(int(t0*FPS),int(t1*FPS)):p.stdin.write(frame(i/FPS).tobytes())
    p.stdin.close();p.wait()

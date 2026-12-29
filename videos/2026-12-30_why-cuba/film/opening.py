# python3 film/opening.py te|en sheet "1,2.2,.." | video    Opening preview: real satellite pictures, White House footage, the two evidence photos.
import sys,json,math,subprocess,functools,numpy as np,cv2,cairo
from PIL import Image,ImageDraw,ImageFont
LG,MODE=sys.argv[1:3];W,H,FPS=1080,1920,30;PI=math.pi;ROOT='/home/claude/why-channel-studio/';GEO='/home/claude/geo/'
sys.path[:0]=[ROOT+'pipeline/style_v2'];import cta_card as CTA
J=json.load(open(f'film/time_{LG}.json'));S=lambda k:J['p'][k][1];E=lambda k:J['p'][k][2];END=S(7)-.12
cl=lambda x,a=0.,b=1.:max(a,min(b,x));pr=lambda t,a,b:cl((t-a)/(b-a));io=lambda p:p*p*(3-2*p);out=lambda p:1-(1-p)**3;lerp=lambda a,b,k:a+(b-a)*k
_y,_x=np.mgrid[0:H//4,0:W//4].astype(np.float32);VG=1-.42*np.clip((np.hypot((_x/(W/4)-.5)*1.1,(_y/(H/4)-.47))-.28)/.5,0,1)**1.5;VG=cv2.merge([(cv2.resize(VG,(W,H))*255).astype(np.uint8)]*3)
_g=np.random.default_rng(1);GR=[np.dstack([np.clip(128+cv2.resize(cv2.GaussianBlur(_g.normal(0,1,(H//2+8,W//2+8)).astype(np.float32),(0,0),.7),(W,H))*5,0,255).astype(np.uint8)]*3) for _ in range(6)]
exec(open('film/help_.py').read())
CR,AM=(246,243,236),(255,178,36)
def text(o,s,px,x,y,col=CR,al=1.,align=0):
    if al<=0 or not 90<y<H-90:return
    w=lab(s,px,col)[3];blit(o,s,px,col,x+(w/2 if align<0 else -w/2 if align>0 else 0),y,al)
small=lambda o,s,al=1.,y=1660:text(o,s,27,540,y,(206,204,198),al*.9)
# ---------------------------------------------------------------- satellite map in one projection
R=6378137.;mx=lambda lon:math.radians(lon)*R;my=lambda lat:R*math.log(math.tan(PI/4+math.radians(lat)/2))
NI=cv2.imread(GEO+'night.jpg');MI,HV=cv2.imread(GEO+'mid.png'),cv2.imread(GEO+'hav.png')
def tone(a):                                                      # daylight picture turned to the hour before sunrise
    g=a.astype(np.float32)/255;l=g.mean(2,keepdims=True);g=l*.45+g*.55;return (np.clip(g**1.02*np.array((1.00,.83,.72),np.float32)*1.12,0,1)*255).astype(np.uint8)
MI,HV=tone(MI),tone(HV);SEA=np.median(MI[60:400,200:1500].reshape(-1,3),0)
def edge(a,k):
    h,w=a.shape[:2];f=lambda n:np.clip(np.minimum(np.arange(n),n-1-np.arange(n))/(n*k),0,1);m=np.minimum(f(h)[:,None],f(w)[None])[...,None];m=m*m*(3-2*m);return (a*m+SEA*(1-m)).astype(np.uint8)
MI=edge(MI,.10);HV=edge(HV,.04);BX={'m':(mx(-82.95),my(22.52),mx(-81.90),my(23.49)),'h':(mx(-82.52),my(23.02),mx(-82.20),my(23.30))}
def lay(a,b,cx,cy,w):
    s=W/w*(b[2]-b[0])/a.shape[1];x0=(cx-w/2-b[0])/(b[2]-b[0])*a.shape[1];h=w*H/W;y0=(b[3]-(cy+h/2))/(b[3]-b[1])*a.shape[0];k=1/s
    if k>1.6:                                                     # shrink first so the zoom never shimmers
        f=1/k;a=pyr(id(a),round(math.log2(k)));q=a.shape[1]/(HV if b is BX['h'] else MI).shape[1];x0*=q;y0*=q;k*=q
    return cv2.warpAffine(a,np.float32([[k,0,x0],[0,k,y0]]),(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
@functools.lru_cache(None)
def pyr(i,n):a=HV if i==id(HV) else MI;return cv2.resize(a,None,fx=.5**n,fy=.5**n,interpolation=cv2.INTER_AREA)
def night(cx,cy,w):
    lon=np.degrees((cx+(np.arange(W)+.5-W/2)*w/W)/R);lat=np.degrees(2*np.arctan(np.exp((cy-(np.arange(H)+.5-H/2)*w/W)/R))-PI/2)
    a=np.tile(((lon+84.6)/5.4*NI.shape[1]).astype(np.float32),(H,1));b=np.tile(((29.8-lat)/9.6*NI.shape[0]).astype(np.float32)[:,None],(1,W));o=cv2.remap(NI,a,b,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    return cv2.addWeighted(o,1.12,np.full_like(o,(16,9,5)),1,0)
def sat(cx,cy,w):
    lw=math.log(w/1000);n=io(cl((lw-math.log(48))/(math.log(130)-math.log(48))));m=cl((lw-math.log(12.5))/(math.log(17)-math.log(12.5)));o=None
    if n<1:
        o=lay(MI,BX['m'],cx,cy,w) if m>0 else None
        if m<1:h=lay(HV,BX['h'],cx,cy,w);o=h if o is None else cv2.addWeighted(o,m,h,1-m,0)
    if n>0:q=night(cx,cy,w);o=q if o is None else cv2.addWeighted(q,n,o,1-n,0)
    return o
HB=(mx(-82.343),my(23.137));KW=(mx(-82.05),my(24.56));CN=(mx(-82.05),my(23.205))
at=lambda p,c,w:(540+(p[0]-c[0])*W/w,960-(p[1]-c[1])*W/w)
def aim(w,sx,sy):return (HB[0]-(sx-540)*w/W,HB[1]+(sy-960)*w/W)       # camera centre that puts the harbour at (sx,sy)
WA,WB,WC=600e3,11.5e3,300e3
def view(t):                                                      # one dive to the harbour, then up again to the strait
    if t<S(1)-.1:p=io(pr(t,.10,1.95))**.95;w=math.exp(lerp(math.log(WA),math.log(WB),p))*(1-.05*pr(t,1.9,S(1)));return aim(w,lerp(455,560,p),lerp(1290,1010,p)),w
    p=io(pr(t,S(1)-.1,S(1)+.85));w=math.exp(lerp(math.log(WB*.95),math.log(WC),p))*(1+.03*pr(t,S(1)+.85,S(2)+.3));return aim(w,lerp(560,385,p),lerp(1010,1255,p)),w
def mapshot(t):
    c,w=view(t);d=abs(math.log(view(t+1/60)[1]/view(t-1/60)[1]))
    if d>.03:o=np.mean([sat(*view(t+j/420)[0],view(t+j/420)[1]).astype(np.float32) for j in(-3,-2,-1,0,1,2,3)],0).astype(np.uint8)
    else:o=sat(*c,w)
    return o,c,w
def ring(o,x,y,t,a):                                              # quiet locator, not an explosion
    k=pr(t,a,a+.35)
    if k<=0:return
    def d(c):
        for j in(0,.55):
            u=((t-a+j)%1.6)/1.6;c.set_line_width(4);c.set_source_rgba(1,.70,.14,(1-u)*.8*k);c.arc(x,y,26+120*out(u),0,7);c.stroke()
        c.set_source_rgba(1,.70,.14,k);c.arc(x,y,11,0,7);c.fill()
    paint(o,d,int(y-170),int(y+170))
# ---------------------------------------------------------------- the press conference
CLIP=cv2.VideoCapture('/home/claude/in_clips/00-source-section-56-20-to-57-40-1080p-original-stream.mp4');CI=[-1,None]
def vid(s):
    n=int(round(s*30000/1001))
    if n!=CI[0]:
        if n<CI[0] or n>CI[0]+60:CLIP.set(1,n);CI[0]=n-1
        while CI[0]<n:
            ok,a=CLIP.read();CI[0]+=1
            if ok:CI[1]=a
    return CI[1]
VH=1300;FD=np.clip((np.arange(VH)-1090)/210,0,1)[:,None,None]**1.4
def podium(s,cx,h,cy0=0):                                         # upper part of the frame; the station strip below is left out
    a=vid(s);w=h*W/VH;x=cx-w/2;k=W/w;o=np.full((H,W,3),(13,11,10),np.uint8)
    v=cv2.warpAffine(a,np.float32([[k,0,-x*k],[0,k,-cy0*k]]),(W,VH),flags=cv2.INTER_CUBIC);b=cv2.GaussianBlur(v,(0,0),1.3);v=cv2.addWeighted(v,1.35,b,-.35,0)
    o[:VH]=(v*(1-FD)+np.array((13,11,10))*FD).astype(np.uint8);return o
A0=16.45;CS=E(2)+.33;off=CS-A0                                    # footage time = film time - off, sound and picture together
QW=[[('Did',16.70),('we',16.84),('find',17.02),('a',17.36),('statement,',18.38)],[('somewhere',18.78),('along',19.16),('the',19.40),('line,',19.52)],[('they',19.72),('will',19.82),('be',19.98),('attacking?',20.12)]];NO=20.62
QB=[[('we’ll',62.18),('see',62.34),('what',62.46),('happens.',62.62)],[('And',63.42),('if',63.66),('it',63.76),('doesn’t',63.86),('happen',64.12)],[('to',64.42),('our',64.62),('satisfaction,',64.78)],[('we’re',65.60),('not',65.92),('finished.',66.10)]]
def karaoke(o,s,L,px,y,step,al=1.):                              # the word he is saying is amber, then it hands over to the next
    fl=[t for l in L for _,t in l];n=0
    for i,l in enumerate(L):
        wd=[lab(w,px,CR)[3] for w,_ in l];g=px*.27;x=540-(sum(wd)+g*(len(l)-1))/2;k=al*pr(s,l[0][1]-.16,l[0][1]-.04)
        for (w,t0),q in zip(l,wd):
            e=fl[n+1] if n+1<len(fl) else t0+9;on=t0-.03<=s<e-.03;blit(o,w,px,AM if on else CR if s>=t0 else (150,149,145),x+q/2,y+i*step,k);x+=q+g;n+=1
def quote(o,s):
    al=1-pr(s,NO-.06,NO+.02);big=LG=='en';karaoke(o,s,QW,60 if big else 50,1290 if big else 1262,86 if big else 68,al)
    if not big:
        for i,(l,a) in enumerate((('వాళ్లు దాడి చేస్తారని చెప్పే ప్రకటన',16.6),('మాకు ఎక్కడైనా దొరికిందా?',18.4))):text(o,l,44,540,1490+i*64,(222,219,212),pr(s,a,a+.15)*al)
    if s>=NO-.04:
        k=pop(s,NO-.04);text(o,'No.',int(150*min(1.0,.72+.28*k)),540,1345,AM,pr(s,NO-.04,NO+.03))
        if not big:text(o,'లేదు.',76,540,1490,CR,pr(s,NO,NO+.08))
# ---------------------------------------------------------------- title and the two photos
TFN=ROOT+'brand/fonts/'+('NotoSansTelugu.ttf' if LG=='te' else 'ArchivoBlack-Regular.ttf');ARC=ROOT+'brand/fonts/ArchivoBlack-Regular.ttf'
@functools.lru_cache(60)
def big(s,px,fn):
    f=ImageFont.truetype(fn,px,layout_engine=ImageFont.Layout.RAQM)
    try:f.set_variation_by_axes([850,100])
    except Exception:pass
    w=int(f.getlength(s))+60;h=int(px*2);m=Image.new('L',(w,h));ImageDraw.Draw(m).text((w//2,h//2),s,font=f,fill=255,anchor='mm');return np.asarray(m,np.float32)/255
def put(o,s,px,x,y,col,al,fn=None,left=False):
    a=big(s,px,fn or TFN);h,w=a.shape;x0=int(x-(30 if left else w/2));y0=int(y-h/2)
    if al<=0 or y0<0 or y0+h>H:return w-60
    xa,xb=max(0,x0),min(W,x0+w);m=a[:,xa-x0:xb-x0,None]
    r=o[y0:y0+h,xa:xb].astype(np.float32);sh=cv2.GaussianBlur(a,(0,0),14)[:,xa-x0:xb-x0,None];r*=1-.7*al*np.clip(sh*1.5,0,1);o[y0:y0+h,xa:xb]=(r*(1-m*al)+np.array(col[::-1],np.float32)*m*al).astype(np.uint8);return w-60
def title(o,t,a):
    L=TX([('అమెరికా',CR),('క్యూబాపై ఎందుకు',CR),('దాడి చేసింది?',AM)],[('Why did',CR),('America',CR),('attack Cuba?',AM)]);px=TX(104,112)
    for i,(s,c) in enumerate(L):k=out(pr(t,a+.10*i,a+.10*i+.35));put(o,s,px,540,760+i*TX(158,146)+34*(1-k),c,k)
    k=pr(t,a+.45,a+.75);w=big('WHY',58,ARC).shape[1]-60;q=big('?',58,ARC).shape[1]-60;x=540-(w+q)/2;put(o,'WHY',58,x,560,CR,k,ARC,True);put(o,'?',58,x+w,560,AM,k,ARC,True)
def prn(f,w,rot):                                                 # a photographic print with a white edge
    a=cv2.imread('assets/'+f);h=int(a.shape[0]*w/a.shape[1]);a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA if w<a.shape[1] else cv2.INTER_CUBIC);a=cv2.copyMakeBorder(a,16,16,16,16,cv2.BORDER_CONSTANT,value=(232,238,242));p=90;h,w=a.shape[:2];M=cv2.getRotationMatrix2D((w/2,h/2),rot,1);M[:,2]+=p
    m=cv2.warpAffine(np.full((h,w),255,np.uint8),M,(w+2*p,h+2*p),flags=cv2.INTER_LINEAR);return cv2.warpAffine(a,M,(w+2*p,h+2*p),flags=cv2.INTER_LINEAR).astype(np.float32),(m/255.).astype(np.float32)[...,None],cv2.GaussianBlur(m,(0,0),26).astype(np.float32)[...,None]/255
P1=prn('u2_1962_b.jpg',720,2.2);P2=prn('drone_2026_a.jpg',800,-1.8)
def lay_print(o,p,x,y,k):
    if k<=0:return
    a,m,s=p;h,w=m.shape[:2];x0=int(x-w/2);y0=int(y-h/2)
    for z,dy in((s*.6,22),(None,0)):
        ya,yb=max(0,y0+dy),min(H,y0+dy+h);xa,xb=max(0,x0),min(W,x0+w);sl=(slice(ya-y0-dy,yb-y0-dy),slice(xa-x0,xb-x0));r=o[ya:yb,xa:xb].astype(np.float32)
        o[ya:yb,xa:xb]=(r*(1-z[sl]*k) if z is not None else r*(1-m[sl]*k)+a[sl]*k).astype(np.uint8)
def tag(o,s,x,y,k,w=0,h=80,px=46):
    if k<=0:return
    w=w or lab(s,46,(20,18,16))[3]+56
    def d(c):c.set_source_rgb(1,.70,.14);CTA.rrect(c,x-w/2,y-h/2,w,h,8);c.fill()
    paint(o,d,int(y-h/2-10),int(y+h/2+10),k)
    f=big(s,px,ROOT+'brand/fonts/SpaceMono-Bold.ttf');h,q=f.shape;x0=int(x-q/2);y0=int(y-h/2);r=o[y0:y0+h,x0:x0+q].astype(np.float32);o[y0:y0+h,x0:x0+q]=(r*(1-f[...,None]*k)+np.array((14,16,18))*f[...,None]*k).astype(np.uint8)
mix_=lambda a,b,k:a if k<=0 else cv2.addWeighted(a,1-k,b,k,0)
def frame(t):
    CT=CS+(21.0-A0)+.02;q0=S(3)-.12;t0=S(4)-.10;e0=S(5)-.06;cap=True
    if t<S(2)-.10:
        o,c,w=mapshot(t);x,y=at(HB,c,w)
        if t<S(1):
            ring(o,x,y,t,1.8);k=pr(t,1.65,1.85)*(1-pr(t,S(1)-.15,S(1)))
            text(o,TX('హవానా హార్బర్, క్యూబా','Havana harbour, Cuba'),52,540,430,CR,k);text(o,TX('డిసెంబర్ 28, 2026 · తెల్లవారుజామున','December 28, 2026 · before sunrise'),36,540,500,(214,212,206),k)
        else:
            a=S(1)+.80;g=out(pr(t,a,a+.75));p,q=at(HB,c,w),at(KW,c,w);n=int(60*g)
            pts=[(p[0]+(q[0]-p[0])*i/60-70*math.sin(PI*i/60),p[1]+(q[1]-p[1])*i/60) for i in range(n+1)]
            def d(c_):
                c_.set_line_width(6);c_.set_source_rgb(1,.70,.14);c_.set_dash([18,14],-t*30);c_.move_to(*pts[0]);[c_.line_to(*z) for z in pts[1:]];c_.stroke();c_.set_dash([]);c_.arc(*p,12,0,7);c_.fill()
            if n>1:paint(o,d,100,1700)
            k=pr(t,S(1)+.6,S(1)+.85);text(o,TX('ఫ్లోరిడా','FLORIDA'),46,at((mx(-81.2),my(25.5)),c,w)[0],at((0,my(25.75)),c,w)[1],CR,k);text(o,TX('క్యూబా','CUBA'),46,at((mx(-81.75),0),c,w)[0],at((0,my(22.72)),c,w)[1],CR,k)
            put(o,'?',int(150),q[0]-10,q[1]-70,AM,pr(t,a+.6,a+.8),ARC)
        k=1-pr(t,.22,.42)
        if t<.42:text(o,TX('అమెరికా','AMERICA'),50,at((mx(-81.6),0),c,w)[0],at((0,my(27.4)),c,w)[1],CR,k);text(o,TX('క్యూబా','CUBA'),50,at((mx(-81.3),0),c,w)[0],at((0,my(21.9)),c,w)[1],CR,k)
        small(o,'NASA Black Marble · Copernicus Sentinel-2, 2026',1.,1690)
    elif t<q0:
        s=min(t-off,20.97);o=podium(s,1085,820-14*pr(t,S(2),CT),30)
        text(o,TX('వైట్ హౌస్ ప్రెస్ కాన్ఫరెన్స్ · డిసెంబర్ 28, 2026','White House press conference · December 28, 2026'),31,540,1665,(206,204,198),.9);cap=t<E(2)+.22
        if s>=16.4:quote(o,s)
    elif t<t0:
        s=42.95+(t-q0);o=podium(s,lerp(372,985,io(pr(t,q0+.75,q0+2.7))),lerp(850,800,io(pr(t,q0+.75,q0+2.7))),lerp(2,40,io(pr(t,q0+.75,q0+2.7))));wt=lambda n:next(b for a,b in J['w'][3] if a.strip('"').startswith(n));z=q0+.1 if LG=='te' else wt('a')-.05;k=pr(t,z,z+.15);cap=LG=='te' or t<z;z2=q0+1.6 if LG=='te' else wt('something')-.05
        text(o,TX('ట్రంప్ మాటల్లో:','In Trump’s words:'),34,540,1235,(214,212,206),k);text(o,'“a very strong indication”',60,540,1310,AM,k);k=pr(t,z2,z2+.2);text(o,'“something would have happened at some point”',38,540,1395,CR,k)
        text(o,TX('వైట్ హౌస్ ప్రెస్ కాన్ఫరెన్స్ · డిసెంబర్ 28, 2026','White House press conference · December 28, 2026'),31,540,1665,(206,204,198),.9)
    else:
        w=11.5e3*(1-.10*pr(t,t0,END+1));o=sat(HB[0],HB[1]+900,w);e=pr(t,e0,e0+.4)
        o=cv2.convertScaleAbs(o,alpha=lerp(.62,.30,e))
        if e>0:o=cv2.GaussianBlur(o,(0,0),1+7*e)
        if t<e0:
            z=o.copy();title(z,t,t0+.02);o=mix_(z,o,pr(t,e0-.14,e0))
        a,b=e0,e0+.42;k=out(pr(t,a,a+.32));lay_print(o,P1,505-160*(1-k),570,cl(k*1.4));k2=out(pr(t,b,b+.32));lay_print(o,P2,560+180*(1-k2),1145,cl(k2*1.4))
        tag(o,'1962',282,352,pr(t,a+.02,a+.1),270,138,76);tag(o,'2026',860,890,pr(t,b+.25,b+.35));cap=t>=e0
        if t>b+.4:small(o,TX('ఫోటోలు: US National Archives · US Southern Command / DVIDS','Photos: US National Archives · US Southern Command / DVIDS'),pr(t,b+.4,b+.6),1690)
    if cap:caption(o,t)
    o=cv2.multiply(o,VG,scale=1/255.);return cv2.addWeighted(o,1,GR[int(t*FPS)%6],1,-128)
if __name__=='__main__':
    if MODE=='sheet':
        T=[float(x) for x in sys.argv[3].split(',')];I=[cv2.resize(frame(t),(432,768),interpolation=cv2.INTER_AREA) for t in T];n=4
        while len(I)%n:I.append(np.zeros_like(I[0]))
        cv2.imwrite(f'/tmp/op_{LG}.jpg',np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]),[1,90]);print('ok',END)
    else:
        n=int(END*FPS);p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','fast','-crf','15','-pix_fmt','yuv420p',f'/tmp/op_{LG}.mp4'],stdin=subprocess.PIPE)
        for i in range(n):p.stdin.write(frame(i/FPS).tobytes())
        p.stdin.close();p.wait();print('frames',n)

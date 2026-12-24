"""TV motion Short (TE). python3 film.py still t1 t2.. | seg a b out.mp4 | audio | len"""
import cv2,numpy as np,sys,math,subprocess,random,os
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
cv2.setNumThreads(1);W,H,FPS=1080,1920,60;D='/home/claude/tv/';R='/home/claude/why-channel-studio/'
CH=[(0.04,1.67),(1.88,3.37),(3.91,4.94),(5.38,7.26),(7.67,8.11),(8.61,9.1),(9.32,9.78),(10.27,12.64),(13.09,14.24),(14.76,16.03),(16.36,16.91),(17.37,17.86),(18.36,18.93),(19.45,21.71),(22.2,24.01),(24.17,25.73),(26.18,27.31),(27.67,29.37),(29.82,30.49),(30.9,32.81),(33.15,34.53),(34.92,35.54),(35.97,36.3),(36.66,37.17),(37.65,39.26),(39.65,40.08),(40.32,40.98),(41.49,42.05),(42.27,43.48),(43.91,44.31),(44.5,46.14),(46.58,48.58),(49.09,51.25),(51.7,53.19),(53.56,55.73),(56.19,59.66),(60.04,60.44),(60.7,62.06),(62.36,63.56),(63.95,64.81),(65.24,66.07),(66.33,66.73),(67.29,68.0),(68.45,70.57),(71.0,73.26),(73.64,74.19),(74.35,75.8),(76.1,77.3),(77.7,78.72),(79.14,80.67),(81.0,82.18),(82.44,83.68),(84.1,86.58),(86.9,88.16),(88.58,90.06)]
GAP={1:.45,5:.18,6:.75,8:.4,12:.4,13:.3,14:.2,15:.7,17:.75,21:2.5,22:.55,23:.4,24:.65,26:.3,28:1.3,30:.35,31:.45,32:.75,33:.3,34:.55,35:.45,38:.85,39:.4,41:.75,42:1.05,43:.5,44:1.0,45:.2,46:.35,47:.8,51:.75,52:.35,53:.75,54:.12}
S,E=[],[];t=.12
for i,(a,b) in enumerate(CH):
    S.append(t);t+=b-a;E.append(t);t+=GAP.get(i,min(.34,(CH[i+1][0]-b) if i+1<len(CH) else .3))
END=round(t*FPS)/FPS
u=lambda t,a,b:min(1.,max(0.,(t-a)/(b-a)))
es=lambda x:x*x*(3-2*x);eo=lambda x:1-(1-x)**3
AMB=(74,184,240);CRM=(226,238,244);WHT=(245,245,245)
@lru_cache(24)
def fr(n,k):return cv2.imread(D+f'fr/{n}/{k:04d}.jpg')
N={'walk':186,'rope':41,'girl':140,'shoot':55,'pair':53}
@lru_cache(12)
def f4(n,k):           # 4K master matched to the 1080p grade
    im=cv2.imread(D+f'fr/{n}_4k/{min(max(k,0),N[n]-1):04d}.jpg');return cv2.LUT(im,LUT4)
x=np.arange(256)/255.;LUT4=np.clip(255*(.5+(x-.5)*1.10+.06*np.sin((x-.5)*2*np.pi)*.5)-3,0,255).astype(np.uint8)
def win(im,cx,cy,w,ow=W,oh=H):
    h=w*oh/ow;cx=min(im.shape[1]-w/2,max(w/2,cx));cy=min(im.shape[0]-h/2,max(h/2,cy));s=ow/w
    return cv2.warpAffine(im,np.float32([[s,0,-(cx-w/2)*s],[0,s,-(cy-h/2)*s]]),(ow,oh),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
# ---------- text
FT={'s':R+'videos/2026-12-30_kailasa/edit/fonts/WhyTE-SemiBold.ttf','m':R+'videos/2026-12-30_kailasa/edit/fonts/WhyTE-Medium.ttf','i':'/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'}
@lru_cache(200)
def txt(s,px,col=CRM,ft='s',sh=True):    # returns premultiplied BGR float + alpha, *word* = amber
    f=ImageFont.truetype(FT[ft],px,layout_engine=ImageFont.Layout.RAQM);ls=s.split('\n');lh=int(px*1.42);P=26
    ps=[l.split('*') for l in ls];ws=[sum(f.getlength(q) for q in p) for p in ps];w=int(max(ws))+2*P;h=lh*len(ls)+2*P
    im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im)
    for r,(p,ww) in enumerate(zip(ps,ws)):
        x=(w-ww)/2
        for j,q in enumerate(p):
            c=AMB if j%2 else col;d.text((x,P+r*lh),q,font=f,fill=(c[2],c[1],c[0],255));x+=f.getlength(q)
    a=np.array(im).astype(np.float32);al=a[...,3]/255;c=a[...,2::-1]*al[...,None]
    if sh:
        s1=cv2.GaussianBlur(al,(0,0),9)*.75;s2=cv2.GaussianBlur(np.roll(al,2,0),(0,0),2.5)*.6;sa=1-(1-np.clip(s1,0,1))*(1-np.clip(s2,0,1));al=al+(1-al)*sa
    return c,al
def put(im,s,cx,cy,px,a=1.,col=CRM,ft='s',sh=True,anchor='c',dy=0):
    if a<=0:return
    c,al=txt(s,px,col,ft,sh);h,w=al.shape;x=int(round(cx-w/2 if anchor=='c' else cx-26));y=int(round(cy-h/2+dy))
    x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0:return
    r=im[y0:y1,x0:x1].astype(np.float32);sl=(slice(y0-y,y1-y),slice(x0-x,x1-x));A=al[sl][...,None]*a;im[y0:y1,x0:x1]=np.clip(r*(1-A)+c[sl]*a,0,255).astype(np.uint8)
def rr(w,h,r):
    m=np.zeros((h,w),np.uint8);cv2.rectangle(m,(r,0),(w-r-1,h-1),255,-1);cv2.rectangle(m,(0,r),(w-1,h-r-1),255,-1)
    for x,y in((r,r),(w-r-1,r),(r,h-r-1),(w-r-1,h-r-1)):cv2.circle(m,(x,y),r,255,-1,cv2.LINE_AA)
    return m
rr=lru_cache(200)(rr)
def plate(im,x,y,w,h,r,col,a):
    x,y,w,h=map(int,(x,y,w,h));m=rr(w,h,r).astype(np.float32)[...,None]/255*a;q=im[y:y+h,x:x+w].astype(np.float32);im[y:y+h,x:x+w]=(q*(1-m)+np.float32(col)*m).astype(np.uint8)
def card(im,pic,x,y,w,h,bc=None,bw=4,a=1.,dash=False):   # picture card with hairline border
    if a<=0:return
    x,y,w,h=map(int,map(round,(x,y,w,h)));
    if bc is not None and not dash:plate(im,x-bw,y-bw,w+2*bw,h+2*bw,18+bw,bc,a)
    if pic is not None:
        if pic.shape[:2]!=(h,w):pic=cv2.resize(pic,(w,h),interpolation=cv2.INTER_AREA)
        y0,y1=max(0,y),min(H,y+h)
        if y1<=y0:return
        m=rr(w,h,18).astype(np.float32)[y0-y:y1-y,:,None]/255*a;q=im[y0:y1,x:x+w].astype(np.float32);im[y0:y1,x:x+w]=(q*(1-m)+pic[y0-y:y1-y]*m).astype(np.uint8)
mix=lambda a,b,k:a if k<=0 else b if k>=1 else cv2.addWeighted(a,1-k,b,k,0)
dim=lambda im,k:cv2.convertScaleAbs(im,alpha=k)
_g=np.linspace(0,1,H)[:,None]*np.ones((1,W));BG=np.zeros((H,W,3),np.uint8)
_v=np.clip(1-np.hypot((np.arange(W)[None]-W/2)/900,(np.arange(H)[:,None]-820)/1250),0,1)**1.4
for i,(lo,hi) in enumerate(((13,40),(11,31),(9,26))):BG[...,i]=(lo+(hi-lo)*_v+np.random.default_rng(1).normal(0,.7,(H,W))).clip(0,255)
# ---------- rooms
def rd(p,alt):return cv2.imread(p) if os.path.exists(p) else cv2.resize(cv2.imread(alt),(W,H),interpolation=cv2.INTER_CUBIC)
ROOM=rd(D+'room/room.png','/tmp/room.png');CRT=rd(D+'room/crt.png','/tmp/crt.png')
SX0,SX1,SY0,SY1=178,902,757,1163;FCX,FCY=(SX0+SX1)/2,(SY0+SY1)/2;FW=SX1-SX0;FH=FW*1714/3840
def warp(im,z,cx,cy,ty=None):
    ty=cy if ty is None else ty;return cv2.warpAffine(im,np.float32([[z,0,W/2-z*cx],[0,z,ty-z*cy]]),(W,H),flags=cv2.INTER_LINEAR if z<2.5 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
def room(z,pic,ui=None,px=.5,cxs=0,light=1.):     # living room, camera zoom z on the TV, film picture drawn at full sharpness
    im=warp(dim(ROOM,light),z,FCX,FCY)
    w,h=FW*z,(SY1-SY0)*z;x0,y0=W/2-w/2,FCY-h/2
    cv2.rectangle(im,(int(x0),int(y0)),(int(x0+w),int(y0+h)),(5,4,4),-1)
    fh=FH*z;fy=FCY-fh/2;s=w/pic.shape[1];a,b=max(0,int(round(fy))),min(H,int(round(fy+fh)))
    # px = which part of the film stays centred as the frame fills the phone
    ex=max(0,w-W);x0f=W/2-w/2+ex*(.5-px)
    l=cv2.warpAffine(pic,np.float32([[s,0,x0f],[0,s,fy-a]]),(W,b-a),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC)
    c0,c1=max(0,int(round(x0f))),min(W,int(round(x0f+w)));im[a:b,c0:c1]=l[:,c0:c1]
    return im
def crt(z,pic,dy=0):
    im=warp(CRT,z,540,1024,900+dy);x0,x1,y0,y1=[(v-c)*z+o for v,c,o in((111,540,540),(768,540,540),(780,1024,900+dy),(1269,1024,900+dy))]
    w,h=int(x1-x0),int(y1-y0);p=cv2.resize(pic,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)
    p=cv2.convertScaleAbs(p,alpha=1.06,beta=10).astype(np.float32);p*=(.86+.14*np.cos(np.arange(h)*2*np.pi/4.0))[:,None,None]
    yy,xx=np.mgrid[-1:1:h*1j,-1:1:w*1j];p*=(1-.38*np.clip((xx**2+yy**2)-.35,0,2)**1.3)[...,None];p+=np.clip(18*np.exp(-((xx+.55)**2+(yy+.7)**2)*7),0,40)[...,None]
    m=rr(w,h,int(34*z)).astype(np.float32)[...,None]/255;X,Y=int(x0),int(y0);xa,xb,ya,yb=max(0,X),min(W,X+w),max(0,Y),min(H,Y+h)
    q=im[ya:yb,xa:xb].astype(np.float32);sl=(slice(ya-Y,yb-Y),slice(xa-X,xb-X));im[ya:yb,xa:xb]=np.clip(q*(1-m[sl])+p[sl]*m[sl],0,255).astype(np.uint8);return im
# ---------- the frames used in the explanation
K1,K2,MID=91,92,229       # camera, camera, made (source position 91.6)
def bgshift():
    g=[cv2.cvtColor(fr('walk_a',k),6)for k in(K1,K2)];a=cv2.goodFeaturesToTrack(g[0][:, 1050:1700],150,.01,10)+np.float32([[1050,0]]);b,s,_=cv2.calcOpticalFlowPyrLK(g[0],g[1],a.astype(np.float32),None,winSize=(41,41));return float(np.median((b-a)[s[:,0]==1][...,0]))
BS=bgshift();CW,CHH=900,392;CX=90;CY=(150,574,998);SC=1.5
def headcard(src,pos):    # pos 0..1 between the two camera frames; background held still so only the man moves
    im=fr(*src);x=610+BS*pos;return cv2.warpAffine(im,np.float32([[SC,0,-x*SC],[0,SC,-38*SC]]),(CW,CHH),flags=cv2.INTER_CUBIC)
C1,C2,CM=headcard(('walk_a',K1),0),headcard(('walk_a',K2),1),headcard(('walk_b',MID),.6)
def nose(src,pos):        # nose tip x in the card, found on the face edge against the background
    return None
NOSE1=(888-610)*SC+20;NX=lambda pos:NOSE1-BS*SC*pos   # man is nearly still in the film frame, so against the held background he moves by the background shift
def _arw():
    g=[cv2.cvtColor(x,6) for x in(C1,C2)];f=cv2.calcOpticalFlowFarneback(g[0],g[1],None,.5,5,41,4,7,1.5,0);o=[]
    for r in range(8):
        for c in range(18):
            v=np.median(f[r*49:r*49+49,c*50:c*50+50].reshape(-1,2),0);L=np.hypot(*v)
            if L>14:o.append(((r,c),v*min(1,42/L)))
    return o
ARW=_arw()
TL=[(r,c) for r in range(5) for c in range(12)];random.seed(5);TD=[(random.random()*.55,random.random()<.4) for _ in TL]
def tick(im,t60,a,y=1010):
    x0,x1=110,970;n=24
    for i in range(60):
        x=x0+(x1-x0)*i/59;w=i%5==0;k=es(u(t60,i/60*.8,i/60*.8+.2))
        if not w:cv2.line(im,(int(x),int(y+34-50*k)),(int(x),int(y+34)),tuple(int(v*k*a+22*(1-k*a)) for v in AMB),6,cv2.LINE_AA) if k>0 else 0
        else:cv2.line(im,(int(x),y-22),(int(x),y+34),tuple(int(v*a+22*(1-a)) for v in WHT),6,cv2.LINE_AA)
# coverflow of 24 real frames
FC=[]
def flow_cards():
    if FC:return FC
    for i in range(100):
        c=win(fr('walk_a',K1-23+i),760,400,450,540,960);b=np.full((976,556,3),235,np.uint8);b[8:968,8:548]=c;FC.append(cv2.imencode('.jpg',b,[1,95])[1])
    return FC
@lru_cache(60)
def fcard(i):return cv2.imdecode(flow_cards()[i],1)
def cardflow(p,lit,t):    # p 0..1 pull back
    im=BG.copy();f=1500.;sh=max(0,min(76,int((t-S[7]-1.0)*24)));e=es(p);cam=(-1080*e,-560*e,-(1500*540/1080*1.0)-1750*e);yaw=.52*e;pt=.13*e
    for j in range(23,-1,-1):       # j = distance behind the front (newest) frame
        i=23-j;X=j*92*eo(u(p,0,.8));Y=-j*26*e;Z=j*250*e+0.
        if j and p<.02:continue
        w,h=270,480;q=[]
        for dx,dy in((-w,-h),(w,-h),(w,h),(-w,h)):
            x,y,z=X+dx-cam[0]*0,Y+dy,Z
            x,z=x-60*e*0,z;xr=(x)*math.cos(yaw)+(z)*math.sin(yaw);zr=-(x)*math.sin(yaw)+z*math.cos(yaw);yr=y*math.cos(pt)-zr*math.sin(pt);zr=y*math.sin(pt)+zr*math.cos(pt);zc=zr+750+1250*e;q.append((W/2-300*e+f*xr/zc,900-30*e+f*yr/zc))
        q=np.float32(q);x0,y0=np.floor(q.min(0)).astype(int);x1,y1=np.ceil(q.max(0)).astype(int);x0,y0=max(0,x0-1),max(0,y0-1);x1,y1=min(W,x1+1),min(H,y1+1)
        if x1-x0<3 or y1-y0<3:continue
        M=cv2.getPerspectiveTransform(np.float32([[0,0],[556,0],[556,976],[0,976]]),q-np.float32([x0,y0]));c=fcard(i+sh)
        l=1-.5*(j/23)*e;g=max(0,1-abs(lit-i)/1.6)*e;l=min(1.25,l*(.78 if e>.5 else 1)+.45*g)
        sw=np.linalg.norm(q[1]-q[0])/556
        if sw<.6:c=cv2.resize(c,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);M=M@np.diag([2,2,1.])
        c2=cv2.warpPerspective(c,M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR);m=cv2.warpPerspective(np.full(c.shape[:2],255,np.uint8),M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR).astype(np.float32)[...,None]/255
        r=im[y0:y1,x0:x1].astype(np.float32);im[y0:y1,x0:x1]=np.clip(r*(1-m)+c2*l*m if True else 0,0,255).astype(np.uint8)
    return im
# ---------- A/B stack
PY=(120,776);PH=632
def stack(a,b,ha=1.,hb=1.):
    im=BG.copy();im[PY[0]:PY[0]+PH]=dim(a,ha);im[PY[1]:PY[1]+PH]=dim(b,hb);return im
hw=lambda im,x=430,y=70:im[y:y+PH,x:x+W]
def lab(im,s,i,a=1.,col=CRM):put(im,s,44,PY[i]+54,42,a,col,anchor='l')
def chipL(im,s,a,y=250,ic='bell'):
    if a<=0:return
    c,al=txt(s,42,(12,12,12),'s',False);w=al.shape[1]-52+64;x=W-w-54;plate(im,x,y,w,84,42,AMB,.96*a);put(im,s,x+w/2,y+40,42,a,(12,12,12),'s',False)
fade=lambda t,a,b,d=.22:es(u(t,a,a+d))*(1-es(u(t,b-d,b)))
def crash(t,t0,T=(0,.42,.84)):    # serial-style triple zoom
    k=sum(t>=t0+q for q in T);d=t-(t0+T[max(0,k-1)]);return k,d
def menu(im,on,a,knob,y=0):       # settings row drawn on the TV
    if a<=0:return
    x,w,h=215,650,118;y=900;plate(im,x,y,w,h,24,(26,24,22),.93*a);put(im,'Motion Smoothing',x+34,y+57,38,a,WHT,'i',False,'l')
    c=tuple(int(p+(q-p)*knob) for p,q in zip((92,88,84),AMB));plate(im,x+w-142,y+33,104,52,26,c,a);cv2.circle(im,(int(x+w-142+26+52*knob),y+59),20,(250,250,250),-1,cv2.LINE_AA)
BR=[('Samsung','Picture Clarity','(Auto Motion Plus)'),('LG','TruMotion',''),('Sony','Motionflow',''),('ఇతర టీవీలు','Filmmaker Mode','/ Motion / MEMC')]
RBL=None
def pan(t,t0,n0,spd=24.):return n0+int((t-t0)*spd+1e-6)
def frame(t):
    global RBL
    if t<S[1]-.06:                                   # hero entry on the TV
        k=min(40,int(t*24)+6);im=room(1.10+.12*es(u(t,-.4,S[1])),f4('rope',k));put(im,'Tears of Steel · (CC) Blender Foundation',540,1800,24,.55*u(t,.2,.5),CRM,'i')
    elif t<S[2]-.12:                                 # the serial zoom
        k,d=crash(t,S[1]-.06);k=max(1,k);z=(960,720,500)[k-1]*(1-.10*eo(u(d,0,.16))-.02*u(d,.16,1.2));im=win(f4('pair',18+int((t-S[1]+.06)*24)),2420,(700,600,520)[k-1],z);
        fl=max(0,1-d/.11);im=cv2.convertScaleAbs(im,alpha=1.05+.5*fl,beta=6+60*fl)
    elif t<S[4]-.10:                                 # back in the room, fly into the TV
        ts=S[6]+.40-91/24.;q=t-(S[2]-.12)
        if t<ts:k=23+int(q*24);pic=f4('shoot',min(54,k)) if k<=54 else f4('girl',min(32,k-55))
        else:pic=f4('walk',int((t-ts)*24))
        z=math.exp(math.log(1.12)+(math.log(H/FH+.02)-math.log(1.12))*es(u(t,S[2]+.2,E[3]+.15)));im=room(z,pic,px=.395 if True else .5)
    elif t<S[7]-.05:                                 # full screen, freeze
        ts=S[6]+.40-91/24.;k=min(91,int((t-ts)*24));im=win(f4('walk',k),.395*3840+ (0),857,964)
        fz=t-(S[6]+.40)
        if fz>0:im=cv2.convertScaleAbs(im,alpha=1+.55*max(0,1-fz/.18));
        if fz>.1:
            a=u(fz,.1,.3);cv2.rectangle(im,(500,840),(524,960),WHT,-1);cv2.rectangle(im,(556,840),(580,960),WHT,-1)
    elif t<S[9]-.12:                                 # one frame becomes a row of 24
        p=u(t,S[7]-.05,S[7]+1.7);im=cardflow(p,-9,t)
        if p<.12:im=mix(win(f4('walk',91),.395*3840,857,964),im,p/.12)
        a=fade(t,S[8]-.1,S[9]+.5);n=int(24*eo(u(t,S[8]-.1,S[8]+.8)));put(im,f'{n}',540,215,170,a,WHT,'i');put(im,'ఫ్రేమ్స్ / సెకనుకి',540,335,44,a,CRM)
    elif t<S[18]-.12:                                # two camera frames, the gap, the made frame
        im=BG.copy();o=es(u(t,E[16]+.02,E[16]+.5));a1=eo(u(t,S[9]-.1,S[9]+.35))*(1-o);a2=eo(u(t,S[10]-.12,S[10]+.3))*(1-o)
        card(im,C1,CX,CY[0]-60*(1-a1)*(o==0),CW,CHH,WHT,3,a1);card(im,C2,CX,CY[2]+60*(1-a2)*(o==0),CW,CHH,WHT,3,a2)
        put(im,'కెమెరా తీసిన ఫ్రేమ్ 1',CX+30,CY[0]+44,34,a1,WHT,anchor='l');put(im,'కెమెరా తీసిన ఫ్రేమ్ 2',CX+30,CY[2]+44,34,a2,WHT,anchor='l')
        ga=es(u(t,S[11]-.1,S[11]+.3))*(1-u(t,S[15]+.95,S[15]+1.15))
        if ga>0:
            pul=.55+.45*math.sin((t-S[11])*5.2)**2;ph=int(t*40)%36;x0,y0,x1,y1=CX,CY[1],CX+CW,CY[1]+CHH;c=tuple(int(v*ga*pul) for v in AMB)
            for x in range(x0-ph,x1,36):
                a,b=max(x0,x),min(x1,x+20)
                if b>a:cv2.line(im,(a,y0),(b,y0),c,3,cv2.LINE_AA);cv2.line(im,(x0+x1-a,y1),(x0+x1-b,y1),c,3,cv2.LINE_AA)
            for y in range(y0-ph,y1,36):
                a,b=max(y0,y),min(y1,y+20)
                if b>a:cv2.line(im,(x1,a),(x1,b),c,3,cv2.LINE_AA);cv2.line(im,(x0,y0+y1-a),(x0,y0+y1-b),c,3,cv2.LINE_AA)
            put(im,'?',540,CY[1]+CHH/2,150,ga*pul*(1-u(t,S[15]-.1,S[15]+.1)),AMB,'i',False)
        sc=t-S[13]
        if sc>0 and t<S[14]+.3:
            aa=1-u(t,S[14]-.05,S[14]+.3);lay=im.copy();yy=int(u(sc,.1,1.9)*CHH)
            for cy,fl in((CY[0],1),(CY[2],-1)):
                for (r_,c_),(dx,dy) in ARW:
                    y0=r_*49;
                    if y0+25>yy:continue
                    x,y=CX+c_*50+25,cy+y0+24;g=max(0,1-(yy-y0)/90);cl=tuple(int(v+(w-v)*g) for v,w in zip(AMB,(255,255,255)));cv2.arrowedLine(lay,(x,y),(int(x+fl*dx),int(y+fl*dy)),cl,2,cv2.LINE_AA,0,.38)
                if yy<CHH:cv2.line(lay,(CX,cy+yy),(CX+CW,cy+yy),AMB,3,cv2.LINE_AA)
            cv2.addWeighted(lay,aa,im,1-aa,0,im)
        # the man's position, marked
        m1,m2,m3=es(u(t,S[14]+.35,S[14]+.6))*(1-o),es(u(t,S[14]+.95,S[14]+1.2))*(1-o),es(u(t,S[15]+.1,S[15]+.4))*(1-o);dy=118
        def dot(x,y,a,c):
            if a>0:
                lay=im.copy();cv2.line(lay,(int(x),int(y-86)),(int(x),int(y+250)),c,3,cv2.LINE_AA);cv2.circle(lay,(int(x),int(y)),11,c,-1,cv2.LINE_AA);cv2.addWeighted(lay,a,im,1-a,0,im)
        tl=t-(S[15]+.15)
        if 0<tl<1.35 or (tl>=1.35 and t<E[16]+.55):
            th,tw=CHH//5+1,CW//12
            if tl<1.2:
                for (r,c),(d,s) in zip(TL,TD):
                    k=es(u(tl,d,d+.55))
                    if k<=0:continue
                    y1,y2=r*th,min(CHH,(r+1)*th);x1,x2=c*tw,(c+1)*tw;sy=CY[2] if s else CY[0];yy=int(sy+(CY[1]-sy)*k)+y1;im[yy:yy+(y2-y1),CX+x1:CX+x2]=CM[y1:y2,x1:x2]
            else:
                g=es(u(tl,1.1,1.3));yy=CY[1]+(300-CY[1])*o;card(im,CM,CX,yy,CW,CHH,AMB,int(3+5*max(0,1-(tl-1.2)/.5)),1);put(im,'మధ్యలో పుట్టిన ఫ్రేమ్',CX+30,yy+44,34,g*(1-o),AMB,anchor='l')
        dot(CX+NX(0),CY[0]+dy,m1,WHT);dot(CX+NX(1),CY[2]+dy,m2,WHT);dot(CX+NX(.6),CY[1]+dy,m3*(1-o) if tl>1.2 or m3<=1 else 0,AMB)
        if o>0:
            if t>=E[16]+.55:card(im,CM,CX,300,CW,CHH,AMB,3,1)
            put(im,'Motion Smoothing',540,810,84,es(u(t,S[17]-.1,S[17]+.3)),WHT,'i')
            a=es(u(t,S[17]+.45,S[17]+.75))
            if a>0:
                q=t-(S[17]+.9);n=24+int(36*es(u(q,0,1.0)))
                if q<0:
                    for i in range(24):x=110+860*i/23;cv2.line(im,(int(x),988),(int(x),1044),tuple(int(v*a+20*(1-a)) for v in WHT),6,cv2.LINE_AA)
                else:
                    tick(im,q,1.);a0=1-u(q,.0,.5)
                    if a0>0:
                        for i in range(24):x=110+860*i/23;cv2.line(im,(int(x),988),(int(x),1044),tuple(int(v*a0+20*(1-a0)) for v in WHT),6,cv2.LINE_AA)
                put(im,f'{n}',470,1165,96,a,WHT if q<0 else AMB,'i');put(im,'/ సెకను',640,1172,42,a,CRM)
    elif t<S[25]-.10:                                # A or B?
        A,B=hw(fr('walk_a',91),500,60),hw(fr('walk_b',228),500,60);rv=S[22]-.02;im=stack(A,B)
        z=1+.03*u(t,S[18],rv)
        a=es(u(t,S[18]-.1,S[18]+.2));
        for i,s in enumerate('AB'):put(im,s,70,PY[i]+66,76,a,WHT,'i')
        w0,w1=E[21]+.1,rv-.1
        if w0<t<w1:cv2.rectangle(im,(0,762),(int(W*(1-u(t,w0,w1))),767),AMB,-1)
        if t>rv:
            q=t-rv;fl=max(0,1-q/.25);im[PY[0]:PY[0]+PH]=dim(im[PY[0]:PY[0]+PH],1-.55*es(u(q,0,.25)));cv2.rectangle(im,(5,PY[1]+4),(W-6,PY[1]+PH-5),AMB,int(8+10*fl));put(im,'కెమెరా తీయలేదు',W-300,PY[1]+66,46,es(u(q,.1,.3)),AMB);put(im,'కెమెరా తీసింది',W-300,PY[0]+66,46,es(u(q,.1,.3)),WHT)
        if t<S[18]+.12:im=mix(BG,im,u(t,S[18]-.12,S[18]+.12))
        chipL(im,'దొరికిందా? లైక్ కొట్టు',fade(t,S[24]+.1,S[25]+.0),1290)
    elif t<S[33]-.10:                                # both playing
        half=t>=S[29]-.12
        if not half:
            t0=S[25]-.10;q=t-t0;ka=min(180,70+int(q*24+1e-6));kb=min(452,175+int(round(q*60)))
        else:
            t0=S[29]-.12;q=t-t0;ka=min(184,80+int(q*12+1e-6));kb=min(459,200+int(q*30+1e-6))      # every made frame held twice: no extra smoothing
        hl=fade(t,S[28]-.05,S[28]+1.6,.3);A,B=hw(fr('walk_a',ka)),hw(fr('walk_b',kb))
        fa=1-.5*fade(t,S[32]-.1,S[33]+.4,.3);fb=1-.5*fade(t,S[29]-.05,S[32]-.05,.3) if half else 1;im=stack(A,B,fa,fb)
        if hl>0:
            m=np.full((PH,1,1),1-.62*hl,np.float32);ya,yb=395,632
            r=np.clip((np.arange(PH)-ya)/50.,0,1)[:,None,None];m=m+(1-m)*r
            for y in PY:im[y:y+PH]=(im[y:y+PH]*m).astype(np.uint8)
        lab(im,'సినిమా తీసినట్టు · 24',0);lab(im,'స్మూతింగ్‌తో · 60',1,1,AMB)
        if half:put(im,'0.5× వేగం',W-120,764,32,.9,WHT)
        put(im,'స్మూతింగ్ డెమో: software తో చేసింది',540,1425+215,26,.6)
    elif t<S[36]-.10:                                # old serial on an old TV
        q=t-(S[33]-.10);kk=S[34]+1.35;k,d=crash(t,kk);g=fr('girl_b',178+int(q*60)%112);w=1040
        if t>=kk:w=(900,720,540)[k-1]*(1-.08*eo(u(d,0,.15)))
        p=win(g,1200 if t>=kk else 1180,(330,285,250)[k-1] if t>=kk else 400,min(w,1060),900,672);
        if t>=kk:p=cv2.convertScaleAbs(p,alpha=1+.6*max(0,1-d/.12))
        im=crt(1.0+.12*es(u(t,S[33],S[36])),p);im=mix(np.zeros_like(im),im,u(q,0,.22))
        a=fade(t,S[35]+.5,S[36]-.05);put(im,'*50 – 60*',540,235,120,a,CRM,'i');put(im,'సార్లు / సెకనుకి',540,335,44,a)
    elif t<S[39]-.10:                                # same hero, same scene, serial feeling
        q=t-(S[36]-.10);kk=S[38]+.42;im4=f4('shoot',min(54,23+int(q*12)))
        if t<kk:im=win(im4,2230,857,964*(1-.06*u(t,S[36],kk)))
        else:
            k,d=crash(t,kk,(0,.36,.72));fl=max(0,1-d/.11);im=cv2.convertScaleAbs(win(im4,(2290,2270,2250)[k-1],(760,640,570)[k-1],(820,680,560)[k-1]*(1-.08*eo(u(d,0,.15)))),alpha=1.02+.5*fl,beta=50*fl)
        chipL(im,'సబ్‌స్క్రైబ్',fade(t,E[38]-.05,S[39]+.35),230)
    elif t<S[42]-.08:                                # what if the guess is wrong?
        q=t-(S[39]-.10);ks=(41,44,46,49,51,54,56,59,61,64,66,69);im=win(fr('rope_b',ks[int(q*7)%12]),900+20*q,400,440-8*q);k=es(u(t,S[40]-.1,S[41]+.3));im=dim(cv2.GaussianBlur(im,(0,0),.1+14*(1-k)),.5+.3*k);im=mix(np.zeros_like(im),im,u(q,0,.3))
    elif t<S[43]-.10:                                # hero entry at full speed
        q=t-(S[42]-.08);k=min(40,int(q*24));im=win(f4('rope',k),1760,857,964);im=cv2.convertScaleAbs(im,alpha=1+.6*max(0,1-q/.12))
    elif t<S[45]-.08:                                # camera frame against the made one
        g1=es(u(t,S[43]+1.25,S[43]+1.8));w=1080+(820-1080)*g1;cx=1320+(1360-1320)*g1;cy=484+(570-484)*g1
        A=win(fr('rope_a',27),cx,cy,w,W,PH);B=win(fr('rope_b',69),cx,cy,w,W,PH);b=es(u(t,S[44]-.1,S[44]+.2));im=stack(A,B,1,1);im[PY[1]:PY[1]+PH]=mix(BG[PY[1]:PY[1]+PH],im[PY[1]:PY[1]+PH],b)
        lab(im,'కెమెరా తీసిన ఫ్రేమ్',0);lab(im,'మధ్యలో పుట్టిన ఫ్రేమ్',1,b,AMB)
        h=t-(S[44]+1.35)
        if h>0:
            f=max(0,1-h/.3);im[PY[0]:PY[0]+PH]=dim(im[PY[0]:PY[0]+PH],1-.35*es(u(h,0,.3)));cv2.rectangle(im,(5,PY[1]+4),(W-6,PY[1]+PH-5),AMB,int(6+12*f));
        put(im,'స్మూతింగ్ డెమో: software తో చేసింది',540,1640,26,.6)
    elif t<S[48]-.10 or S[52]-.12<=t<S[54]-.10:       # the switch, on the TV
        if t<S[48]:
            kn=es(u(t,S[45]+.1,S[45]+.35))*(1-es(u(t,S[47]+.65,S[47]+.85)));z=1.12+.06*u(t,S[45],S[48]);k0=int((t-S[45])*24);a=es(u(t,S[45]+.0,S[45]+.25))
        else:
            q=t-S[52];kn=es(u(q,0,.2)) if q<.95 else 1-es(u(q,1.25,1.45));z=1.12+.05*u(t,S[52],S[54]);k0=60+int(q*24);a=es(u(q,-.1,.15))
        im=room(z,dim(f4('walk',min(185,k0+20)),.8));menu(im,0,a,kn)
    elif t<S[52]-.12:                                # the card to screenshot
        if RBL is None:RBL=dim(cv2.GaussianBlur(warp(ROOM,1.2,FCX,FCY),(0,0),26),.5)
        im=RBL.copy();a=es(u(t,S[48]-.1,S[48]+.2));put(im,'సినిమా చూసేటప్పుడు ఇది OFF',540,235,56,a,WHT);put(im,'Settings › Picture',540,325,40,a,AMB,'i')
        for i,(b,n,s) in enumerate(BR):
            ta=(S[49],S[50],S[51],S[51]+.75)[i];y=400+i*232;l=es(u(t,ta-.05,ta+.2));q=a*es(u(t,S[48]+.1+i*.08,S[48]+.4+i*.08));plate(im,90,y,900,206,28,(44,36,32),.86*q);
            if l>0:cv2.rectangle(im,(90,y+28),(97,y+178),tuple(int(v*l+40*(1-l)) for v in AMB),-1)
            put(im,b,140,y+58,38,q*(.55+.45*l),CRM,'s' if i==3 else 'i',False,'l');put(im,n,140,y+126,58,q*(.45+.55*l),WHT,'i',False,'l')
            if s:put(im,s,(600,0,0,585)[i]+ (26 if i==0 else 30),y+130,30,q*(.4+.4*l),CRM,'i',False,'l')
        put(im,'మోడల్‌ని బట్టి పేరు కొంచెం మారొచ్చు',540,1650,30,.75*a)
        chipL(im,'కొత్త టీవీ కొన్నవాళ్లకి పంపు',fade(t,S[51]+.95,S[52]+.15),1290+60)
    else:                                            # loop
        q=t-(S[54]-.10);z=1.17+(room0-1.17)*es(u(t,S[54]-.1,END-.05));z=max(z,room0);k=int((t-END)*24)+6-1 if t>END-6/24 else None
        pic=f4('rope',max(0,k)) if k is not None else dim(f4('walk',min(185,80+int(q*24))),1);im=room(z,pic)
    cap(im,t);return im
room0=1.10+.12*es(u(0,-.4,S[1]))
CAP=[(0,0,'కొత్త టీవీలో *సినిమా* పెడితే...'),(1,1,'*సీరియల్* చూస్తున్నట్టు\nఎందుకు ఉంటుంది?'),(2,2,'చాలా కొత్త టీవీలు...'),(3,3,'*కెమెరా తీయని ఫ్రేమ్స్* కూడా\nనీకు చూపిస్తాయి!'),(4,6,'నమ్మవా? ఇతన్ని... ఇక్కడ *ఆపుదాం.*'),(7,7,'సినిమా అంటే...\nవేగంగా మారే *ఫొటోలే.*'),(8,8,'సెకనుకి *ఇరవై నాలుగు.*'),(9,10,'కెమెరా *ఈ ఫొటో* తీసింది...\nతర్వాత *ఇది.*'),(11,12,'మరి మధ్యలో? *ఏమీ లేదు.*'),(13,13,'ఆ ఖాళీని... టీవీ\n*ఊహించి* నింపుతుంది.'),(14,14,'ఇతను ఇక్కడి నుంచి\nఇక్కడికి వచ్చాడంటే...'),(15,15,'మధ్యలో *ఇక్కడే* ఉండుంటాడని!'),(16,16,'అలా పుట్టిందే *ఈ ఫ్రేమ్.*'),(17,17,'దీన్నే *మోషన్ స్మూతింగ్* అంటారు.'),(18,18,'ఇప్పుడు *నీ వంతు.*'),(19,19,'ఈ రెండింట్లో ఒకటి\n*కెమెరా* తీసింది.'),(20,20,'ఇంకోటి *మధ్యలో పుట్టింది.*'),(21,21,'ఏదో *కనిపెట్టు!*'),(22,23,'*కిందది!* దొరకలేదా?'),(24,24,'విడిగా చూస్తే\nదొరకడం *కష్టమే.*'),(25,26,'కానీ... *కలిపి ఆడిస్తే?*'),(27,28,'ఇతన్ని కాదు...\nవెనకున్న *రెయిలింగ్‌ని* చూడు.'),(29,30,'పైన... కొంచెం\n*ఆగి ఆగి* కదులుతుంది.'),(31,31,'అదే మనకి అలవాటైన\n*సినిమా ఫీల్.*'),(32,32,'కింద... *మరీ స్మూత్‌గా*\nవెళ్లిపోతోంది.'),(33,33,'అంత స్మూత్‌గా\nమనం *ఎక్కడ* చూశాం?'),(34,34,'వీడియో కెమెరాతో తీసిన\n*పాత సీరియల్స్‌లో!*'),(35,35,'వాటిలో కదలిక... సెకనుకి\n*యాభై, అరవై* సార్లు కనిపించేది.'),(36,37,'అందుకే... హీరో అదే, సీన్ అదే...'),(38,38,'ఫీల్ మాత్రం *సీరియల్!*'),(39,39,'ఇంకో సమస్య ఉంది.'),(40,41,'టీవీ ఊహ... *తప్పితే?*'),(42,42,'*హీరో ఎంట్రీ* చూడు.'),(43,43,'కెమెరా తీసిన ఫ్రేమ్‌లో...\nచేతిలో *గన్ ఉంది.*'),(44,44,'మధ్యలో పుట్టిన ఫ్రేమ్‌లో...\n*గన్ కరిగిపోయింది!*'),(45,46,'కాబట్టి... *మ్యాచ్‌కి*\nకావాలంటే ఉంచుకో.'),(47,47,'*సినిమాకి* మాత్రం ఆపేయ్!'),(48,48,'పిక్చర్ సెట్టింగ్స్‌లోకి వెళ్లు.'),(49,49,'శాంసంగ్‌లో *పిక్చర్ క్లారిటీ.*'),(50,50,'ఎల్‌జీలో *ట్రూమోషన్.*'),(51,51,'సోనీలో *మోషన్‌ఫ్లో.*'),(52,52,'నీ టీవీలో అది *ఆన్‌లో* ఉందా,\n*ఆఫ్‌లో* ఉందా?'),(53,53,'చూసొచ్చి *కామెంట్‌లో* చెప్పు.'),(54,54,'ఈసారి ఎవరైనా నిన్ను అడిగితే...')]
def cap(im,t):
    for a,b,s in CAP:
        i=CAP.index((a,b,s));e=min(E[b]+.25,(S[CAP[i+1][0]]-.04) if i+1<len(CAP) else END)
        if S[a]-.05<=t<e:put(im,s,540,1525,60,min(1,u(t,S[a]-.05,S[a]+.07)),dy=8*(1-eo(u(t,S[a]-.05,S[a]+.12))));return
if __name__=='__main__':
    c=sys.argv[1]
    if c=='len':print(END,[(i,round(a,2)) for i,a in enumerate(S)],'bg shift',BS)
    if c=='still':
        for x in sys.argv[2:]:cv2.imwrite(f'/tmp/s_{float(x):06.2f}.jpg',cv2.resize(frame(float(x)),(540,960),interpolation=cv2.INTER_AREA),[1,90])
    if c=='seg':
        a,b=int(sys.argv[2]),int(sys.argv[3]);p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 15 -preset veryfast -threads 1 -pix_fmt yuv420p {sys.argv[4]}'.split(),stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(frame(i/FPS).tobytes())
        p.stdin.close();p.wait()

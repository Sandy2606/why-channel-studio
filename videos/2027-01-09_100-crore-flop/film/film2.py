# python3 film/film2.py te|en yt|ig sheet "t;t;.." | video out.mp4 t0 t1     VERSION 2 LOOK: the whole screen IS the money (full height = Rs 100 crore, never rescaled). Real footage only.
import json
exec(open('film/film.py').read().split('# ---------------------------------------------------------------- the desk')[0])
TE=LG=='te';PX='px/';QC=np.array(json.load(open(F+'px/cin.json')));CLIPS='../clips/'
L16=len(LN);at=lambda l,te,en_,k=0:[t for w,t in LN[l]['words'] if w.lower().startswith((te if LG=='te' else en_).lower())][k]
IV0,IV1=LN['clip']['start'],LN['clip']['end'];END=en(19)+.62
RED=(255,104,88);Y=lambda v:int(round(1920*(1-v/100)));cub=lambda p:1-(1-p)**3
kn=lambda a,*d:[a+x for x in d]
A=dict(loss=wd(1,TX(3,4)),both=st(2),chair=at(2,'కొన్నవాడి','Come')-.05,l3=st(3)-.12,rights=at(3,'ఈ','run'),paid=at(3,'డెబ్బై','Seventy'),prof3=at(3,'లాభ','Profit'),loss3=at(3,'నష్ట','loss'),yours=at(3,'మీదే',"it's"),rel=st(4)-.06,rise=at(4,'అవే','In')-.05,hund=at(4,'వంద','hundred'),p30=at(4,'ముప్పై','thirty'),tab=st(5)-.06,
 gst=st(6)-.06,tick=at(6,'మన','In'),pct=at(6,'పద్దెని','eighteen'),incl=at(6,'టికెట్','already') if LG=='en' else at(6,'టికెట్','x',1),out=at(6,'అంటే','So'),g15=at(6,'పదిహేను','fifteen'),th=at(7,'ఈసారి','This'),dep=at(7,'వాళ్లకి','What'),t27=at(7,'ఇరవై','twenty'),cnt=st(8)-.05,c0=en(8)+.15,l9=st(9),n58=at(9,'యాభై','fifty'),share=at(9,'షేర్','share'),you=at(9,'మీరు','And'),n70=at(9,'డెబ్బై','seventy'),
 again=st(10),open=at(11,'తీస్తే','door'),drum=at(11,'డప్పులు','drums'),post=at(11,'వాళ్ల','And')-.05,l12=st(12)-.06,pay=at(12,'డెబ్బై','seventy'),one=at(12,'ఒకే','The'),gain=at(12,'లాభం','make'),lose=at(12,'నష్టం','lose'),sold=at(12,'అమ్మాడు','sold'),risk=at(12,'రిస్క్','risk'),l13=st(13)-.1,war=at(13,'వార్','War'),l15=st(15)-.1,iru=at(15,'ఇరుముడి','Irumudi'),i15=at(15,'పదిహేను','fifteen'),i45=at(15,'నలభై','forty'),l16=st(16)-.08,a1=at(16,'నష్టం','loss'),a2=at(16,'పండగ','party'),diff=at(16,'తేడా','So'),price=at(16,'కొన్న','price'),l17=st(17)-.08,l18=st(18)-.06,ask=st(19)-.06)
K1=kn(en(5)+.16,0,.25,.5);K2=kn(en(6)+.16,0,.22,.44);K3=kn(en(9)+.16,0,.22,.44);A['K']=K1+K2+K3;A['END']=END;A['iv']=IV0;A['ive']=IV1;json.dump(A,open(f'film/anchors2_{LG}.json','w'))
def V(n,s,z=1.03,cx=.5,cy=.5,k=.95,sat=1.06,warm=1.02):return grade(crop(clip(PX+n+'.mp4').raw(s),cx,cy,z),k,warm,sat,1.06)
def dim(P,k=.17,cool=True):g=cv2.cvtColor(P,cv2.COLOR_BGR2GRAY);b=cv2.GaussianBlur(cv2.resize(g,(W//4,H//4)),(0,0),2.2);g=cv2.resize(b,(W,H));return cv2.merge([cv2.convertScaleAbs(g,alpha=k*1.15),cv2.convertScaleAbs(g,alpha=k),cv2.convertScaleAbs(g,alpha=k*.92)])
def edge(o,y,x0=0,x1=W,k=1.):                                   # the lit rim where the picture has been cut
    if 2<y<H-3:o[y-1:y+3,x0:x1]=(o[y-1:y+3,x0:x1]*(1-k)+np.array((214,238,255))*k).astype(np.uint8)
def level(P,v,bg=None,x0=0,x1=W):o=(dim(P) if bg is None else bg).copy();y=Y(v);o[max(0,y):,x0:x1]=P[max(0,y):,x0:x1];edge(o,y,x0,x1);return o
def leave(o,P,v1,v0,t,a,d):                                     # the slice between two levels slides out of the frame
    u=pr(t,a,a+.62)
    if u>=1 or u<=0:return
    y0,y1=Y(v1),Y(v0);dx=int(d*W*1.06*u*u*(3-2*u)*(1+.0));s=P[y0:y1]
    if d>0:o[y0:y1,dx:]=s[:,:W-dx] if dx<W else o[y0:y1,dx:]
    elif -dx<W:o[y0:y1,:W+dx]=s[:,-dx:]
def line(o,v,t,a,x0=0,x1=W,k=1.,col=AMB):                       # what was paid
    u=cub(pr(t,a,a+.45))
    if u<=0:return
    y=Y(v);x=int(lerp(x0,x1,u));r=o[y-3:y+4,x0:x].astype(np.float32);o[y-3:y+4,x0:x]=(r*(1-k)+np.array(col[::-1])*k).astype(np.uint8);s=o[y+4:y+16,x0:x];o[y+4:y+16,x0:x]=(s*.72).astype(np.uint8)
def tag(o,small,big,x,y,al,col=CRE,anchor='lm',px=84,sp=34):   # small words above, the figure below; y is the figure's centre
    if al<=0:return
    if small:put(o,small,sp,x+3*(anchor=='lm'),y-px*.78-8,(232,226,214),al,anchor,600)
    put(o,big,px,x,y,col,al,anchor,900)
def gap(o,va,vb,k,x0=0,x1=W):                                   # missing money: a red wash between the picture and the line
    if k<=0:return
    a,b=Y(vb)+4,Y(va)-1;r=o[a:b,x0:x1].astype(np.float32);o[a:b,x0:x1]=(r*(1-.62*k)+np.array((26,24,176))*.62*k).astype(np.uint8)
CRS=lambda n:f'₹{n} కోట్లు' if TE else f'₹{n} crore'
MON=lambda t,z=1.03:V('crowd',(t*.95)%20.5+.3,z,.5,.5)
# ---------------- a real cinema; anything can play on its screen. u=0 your seat .. u=1 inside the screen
def cinema(t,s,C,u,lit=1.):
    i=min(749,max(0,int(s*30)));a=clip(PX+'cin.mp4').raw((i+.5)/30);q=QC[i];c=q.mean(0);z=math.exp(lerp(math.log(1.03),math.log(5.5),u));tx,ty=lerp(540,540,u),lerp(c[1]-128+118,960,u);M=np.float32([[z,0,tx-c[0]*z],[0,z,ty-c[1]*z]]);o=warp(a,M);q=(q*z+[tx-c[0]*z,ty-c[1]*z]).astype(np.float32)
    o=cv2.convertScaleAbs(o,alpha=1.25);h,w=C.shape[:2];ch=min(h,int(w/2.3));C=C[(h-ch)//2:(h+ch)//2];qe=q+(q-q.mean(0))*.012;P=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,ch),(0,ch)]),qe);p=cv2.warpPerspective(C,P,(W,H),flags=cv2.INTER_LINEAR);m=cv2.warpPerspective(np.full((ch,w),255,np.uint8),P,(W,H),flags=cv2.INTER_LINEAR);hal=cv2.resize(cv2.GaussianBlur(cv2.resize(p,(W//8,H//8)),(0,0),16),(W,H));o=cv2.add(o,cv2.convertScaleAbs(hal,alpha=.34*(1-u)))
    k=(m.astype(np.float32)/255)[...,None];return (o*(1-k)+p*(lit*k)).clip(0,255).astype(np.uint8)
def land(n,s):return grade(clip(PX+n+'.mp4').raw(s),1.0,1.02,1.08,1.05)
def trail(s):a=clip(CLIPS+'03-war-2-telugu-trailer.mp4').raw(s);return a[134:946]
def trailV(s,cx=.5,k=1.):a=trail(s);h,w=a.shape[:2];cw=int(h*9/16);x=int(cl(cx*w-cw/2,0,w-cw));return grade(cv2.resize(a[:,x:x+cw],(W,H),interpolation=cv2.INTER_CUBIC),k,1.02,1.05,1.05)
def trailIn(s,v,wd_,cx,k=1.05):                                   # a trailer shot fitted into the share's own area (bottom v% of the frame, wd_ wide, centred)
    a=trail(s);h,w=a.shape[:2];hh=1920-Y(v);cw=min(w,h*wd_/hh);x=cl(cx*w-cw/2,0,w-cw);z=hh/h;P=np.zeros((H,W,3),np.uint8);b=cv2.resize(a[:,int(x):int(x+cw)],(wd_,hh),interpolation=cv2.INTER_AREA);x0=(W-wd_)//2;P[H-hh:,x0:x0+wd_]=grade(b,k,1.02,1.06,1.05);return P
low=lambda P,d=800:np.vstack([P[:d],P[:H-d]])                    # slide the crowd's faces down into a short picture
def topshade(o,k=.5,y1=620):g=1-k*np.clip((y1-np.arange(y1))/(y1*.55),0,1)[:,None,None];o[:y1]=(o[:y1]*g).astype(np.uint8);return o
def doorway(t,a,ks):
    o=crop(clip('6406024.mp4').raw(17.2+(t-a)*.5),.5,.46,1.10+.04*(t-a));k=sum(math.exp(-(t-x)*22)*math.cos((t-x)*95) for x in ks if t>=x);o=warp(o,Z(1.02+.012*abs(k),540,900,8*k,3*k));return grade(o,.72+.12*abs(k),1.06,.95,1.15)
def shake(o,t,ks):k=sum(math.exp(-(t-x)*17)*math.cos((t-x)*80) for x in ks if t>=x);return warp(o,Z(1.015+.01*abs(k),540,960,10*k,6*k)) if abs(k)>.02 else o
# ---------------- one ticket, drawn to the same scale as the frame: its top 15% is the tax
@functools.lru_cache(4)
def ticket(tax):
    w,h=1080,1920;r=np.random.default_rng(2);a=np.full((h,w,3),(206,226,238),np.float32)+cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),1.4)[...,None]*9;y=Y(100-15.25)
    if tax:a[:y]=a[:y]*.25+np.array((40,150,232))*.75
    p=Image.fromarray(a.clip(0,255).astype(np.uint8)[...,::-1].copy());d=ImageDraw.Draw(p);ink=(44,38,38)
    for x in range(20,w,44):d.line((x,y,x+24,y),fill=ink,width=6)
    d.text((w/2,y/2),TX('GST 18%   ₹18','GST 18%   ₹18'),font=font(112,900,True),fill=ink,anchor='mm')
    d.text((w/2,y+190),TX('సినిమా టికెట్','CINEMA TICKET'),font=font(TX(104,92),900),fill=ink,anchor='mm');d.line((120,y+300,w-120,y+300),fill=ink,width=6)
    d.text((w/2,y+450),TX('థియేటర్‌లో కొన్న ధర','YOU PAY AT THE COUNTER'),font=font(TX(60,54),600),fill=ink,anchor='mm');d.text((w/2,y+660),'₹118',font=font(290,900,True),fill=ink,anchor='mm');d.line((120,y+860,w-120,y+860),fill=ink,width=6);d.text((w/2,y+1000),TX('పన్ను తీసేస్తే  ₹100','BEFORE TAX  ₹100'),font=font(TX(74,66),800),fill=ink,anchor='mm')
    for i in range(90):x=170+i*8.3;d.rectangle((x,y+1180,x+r.choice([2,3,5]),y+1360),fill=ink)
    d.text((w/2,y+1440),TX('ఉదాహరణ','EXAMPLE'),font=font(44,600),fill=(120,106,100),anchor='mm');im=np.asarray(p)[...,::-1].copy();m=np.full((h,w),255,np.uint8)
    for x in range(0,w+1,60):cv2.circle(m,(x,0),17,0,-1,cv2.LINE_AA);cv2.circle(m,(x,h),17,0,-1,cv2.LINE_AA)
    for x in(0,w):cv2.circle(m,(x,y),40,0,-1,cv2.LINE_AA)
    return im,m
def lay(o,im,m,M,sh=.5):
    a=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_AREA);k=cv2.warpAffine(m,M,(W,H),flags=cv2.INTER_AREA);s=cv2.resize(cv2.GaussianBlur(cv2.resize(k,(W//4,H//4)),(0,0),9),(W,H));s=np.roll(s,26,0);o=cv2.multiply(o,cv2.merge([255-cv2.convertScaleAbs(s,alpha=sh)]*3),scale=1/255.);k=(k.astype(np.float32)/255)[...,None];return (o*(1-k)+a*k).astype(np.uint8)
# ---------------- the flex banner the crowd carries (your film, invented)
@functools.lru_cache(1)
def banner():
    w,h=1300,880;a=clip(PX+'crowd.mp4').raw(9.3);a=cv2.resize(a[700:700+int(1188*h/w)],(w,h)).astype(np.float32);g0=a.mean(2,keepdims=True);a=np.clip((g0*.6+a*.4)*np.array([.25,.50,1.1]),0,255);yy=np.linspace(0,1,h)[:,None,None];a=a*(.20+.85*yy**2.2)+np.exp(-((yy-.40)/.3)**2)*np.array([8,50,125])*.6;p=Image.fromarray(a.clip(0,255).astype(np.uint8)[...,::-1].copy());d=ImageDraw.Draw(p);d.rectangle((10,10,w-10,h-10),outline=(240,180,70),width=8)
    d.text((w/2,120),TX('మీ సినిమా','YOUR FILM'),font=font(TX(92,84),700),fill=(255,244,225),anchor='mm');d.text((w/2,370),'₹100',font=font(380,900,True),fill=(255,205,90),anchor='mm',stroke_width=3,stroke_fill=(90,30,0));d.text((w/2,610),TX('కోట్ల బ్లాక్‌బస్టర్','CRORE BLOCKBUSTER'),font=font(TX(140,112),900),fill=(255,248,232),anchor='mm',stroke_width=2,stroke_fill=(90,30,0));d.text((w/2,775),TX('ఏపీ · తెలంగాణ','ANDHRA PRADESH · TELANGANA'),font=font(TX(68,54),600),fill=(250,232,205),anchor='mm');return np.asarray(p)[...,::-1].copy()
@functools.lru_cache(1)
def drift():                                                    # how the camera moves in the drum shot, so the banner stays where it was planted
    c=cv2.VideoCapture(F+PX+'drum.mp4');P=None;o=[(0.,0.)];n=0
    while n<330:
        ok,a=c.read()
        if not ok:break
        g=cv2.cvtColor(cv2.resize(a,(594,1056)),cv2.COLOR_BGR2GRAY)[180:470]
        if P is not None:
            q=cv2.goodFeaturesToTrack(P,160,.01,8);r,s,_=cv2.calcOpticalFlowPyrLK(P,g,q,None);m=np.median((r-q)[s[:,0]==1].reshape(-1,2),0);o.append((o[-1][0]+2*float(m[0]),o[-1][1]+2*float(m[1])))
        P=g;n+=1
    return np.array(o)
def drums(t,s,ban,rise=1.):
    i=int(s*30);a=clip(PX+'drum.mp4').raw((i+.5)/30);o=grade(crop(a,.5,.5,1.1),.92,1.03,1.10,1.06)
    if ban:
        D=drift();d=(D[i]-D[int(ban*30)]);B=banner();h,w=B.shape[:2];sw=5*math.sin(t*2.1);f=760/w;cx=600+d[0]+sw;y0=250+d[1]+760*(1-cub(rise))*1.0;hh=h*f;k=np.zeros((H,W),np.uint8);q=np.float32([(cx-380,y0+sw),(cx+380,y0-sw),(cx+376,y0+hh-sw),(cx-384,y0+hh+sw)])
        for x in(cx-330,cx+330):cv2.line(o,(int(x),int(y0+hh-10)),(int(x-sw),1030),(50,74,100),15,cv2.LINE_AA);cv2.line(o,(int(x-3),int(y0+hh-10)),(int(x-sw-3),1030),(96,128,160),4,cv2.LINE_AA)
        M=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),q);b=cv2.warpPerspective(B,M,(W,H),flags=cv2.INTER_AREA);m=cv2.warpPerspective(np.full((h,w),255,np.uint8),M,(W,H),flags=cv2.INTER_AREA);base=grade(crop(a,.5,.5,1.1),.92,1.03,1.10,1.06);kk=(m.astype(np.float32)/255)[...,None];wr=(1+.05*np.sin(_x*4/70+t*3));b=b*cv2.resize(wr.astype(np.float32),(W,H))[...,None];o=(o*(1-kk)+b*kk).clip(0,255).astype(np.uint8)
        f=np.clip((np.arange(H)-985)/40,0,1)[:,None,None];o=(o*(1-f)+base*f).astype(np.uint8)   # people stand in front of it
    return o
def openup(t,a,back):                                           # the door swings in, light comes through
    u=pr(t,a,a+.70);u=u*u*(3-2*u);o=cv2.convertScaleAbs(back,alpha=1+.5*(1-u),beta=60*(1-u));d=doorway(t,a-.6,[]);x=lerp(0,1060,u);g=170*math.sin(PI*min(1,u*.8));q=np.float32([(x,-g),(W,0),(W,H),(x,H+g)]);M=cv2.getPerspectiveTransform(np.float32([(0,0),(W,0),(W,H),(0,H)]),q);p=cv2.warpPerspective(d,M,(W,H));m=cv2.warpPerspective(np.full((H,W),255,np.uint8),M,(W,H));k=(m.astype(np.float32)/255)[...,None];return (o*(1-k)+p*(1-.45*u)*k).clip(0,255).astype(np.uint8)
IVC=clip(CLIPS+'01-naga-vamsi-interview-29-42-30-13.mp4')
SUB=[(0.,1.62,TX('కొన్నది 68 కోట్లు','Bought for ₹68 crore')),(1.62,3.8,TX('35–40 కోట్లు షేర్ చేసింది','It made a ₹35–40 crore share')),(3.8,6.25,TX('18 కోట్లు వెనక్కి ఇచ్చారు','They gave back ₹18 crore'))]
cols=lambda L,R:np.hstack([L[:,270:270+537],np.full((H,6,3),12,np.uint8),R[:,270:270+537]])
def head(o,l,r,al=1.):put(o,l,TX(54,50),268,190,CRE,al,'mm',800);put(o,r,TX(54,50),812,190,CRE,al,'mm',800)
def frame(t,cap=True):
    global CAPY
    a=A
    if t<a['chair']:                                            # 100 in the air, then the cut
        P=MON(t,1.03+.03*min(1,t/a['loss']))
        if t<a['loss']-.03:o=P.copy();tag(o,None,TX('₹100 కోట్ల గ్రాస్','₹100 crore gross'),540,300,1,CRE,'mm',TX(112,104))
        else:
            u=cub(pr(t,a['loss']-.03,a['loss']+.20));v=lerp(100,58,u);o=level(P,v);line(o,70,t,a['loss']+.02);gap(o,58,70,pr(t,a['loss']+.12,a['loss']+.3));tag(o,TX('నష్టం','Loss'),CRS(12),540,430,pr(t,a['loss'],a['loss']+.1),RED,'mm',TX(132,124),44)
    elif t<a['l3']:                                             # you sit down
        u=1-cub(pr(t,a['chair'],a['chair']+1.25));C=land('crowdl',(t*.95)%20.5+.3);o=cinema(t,t-a['chair']+1,C,u+.02*pr(t,a['chair']+1.2,a['l3']))
        k=pr(t,a['chair'],a['chair']+.28);o=mix(MON(t),o,k) if k<1 else o
    elif t<a['rel']:
        b=a['l3'];u=io(pr(t,b+.35,a['rights']+.1));P=V('charv',(t-b)*.9,1.03)
        if u<1:C=land('charl',(t-b)*.9);o=mix(cinema(t,t-a['chair']+1,C,.02+.98*u),P,pr(u,.62,.97))
        else:o=P
        k=pr(t,a['rights'],a['rights']+.2)*(1-pr(t,a['paid']-.15,a['paid']+.05));o=topshade(o.copy(),.62*k,760);put(o,TX('ఆంధ్రప్రదేశ్ + తెలంగాణ','Andhra Pradesh + Telangana'),TX(78,66),540,270,CRE,k,w=800);put(o,TX('సినిమా ఆడించే హక్కులు','the right to run this film'),50,540,362,CRE,k,w=700)
        if t>=a['paid']-.05:
            k=.66*pr(t,a['paid'],a['paid']+.4);o[:576]=(o[:576]*(1-k)).astype(np.uint8);line(o,70,t,a['paid']-.05);tag(o,TX('మీరు పెట్టింది','You paid'),CRS(70),540,Y(70)-80,pr(t,a['paid'],a['paid']+.15),AMB,'mm',TX(112,112),44)
            put(o,TX('దీని పైన లాభం','above this: profit'),TX(56,54),540,Y(70)-262,(160,244,180),pr(t,a['prof3'],a['prof3']+.15),w=800);w=pr(t,a['loss3'],a['loss3']+.15);g=(.5*w*np.clip((820-np.arange(592,900))/180,0,1))[:,None,None];o[592:900]=(o[592:900]*(1-g)).astype(np.uint8);put(o,TX('దీని కింద నష్టం','below this: loss'),TX(56,54),540,Y(70)+84,(255,150,136),w,w=800)
    elif t<a['tab']:
        if t<a['rise']:o=V('charn',(t-a['rel'])+1,1.03+.03*(t-a['rel']),k=1.1);line(o,70,t,0)
        else:
            P=MON(t-a['rise']+1);u=io(pr(t,a['rise']+.15,a['hund']+.25));v=100*u;bg=V('charv',7+(t-a['rel'])*.9,1.04,k=.30);o=level(P,v,bg)
            w=pr(t,a['p30'],a['p30']+.25)
            if w>0:r=o[:572].astype(np.float32);o[:572]=(r*(1-.5*w)+np.array((30,62,36))*.5*w).clip(0,255).astype(np.uint8)
            line(o,70,t,0);put(o,TX('మీరు పెట్టింది ₹70 కోట్లు','You paid ₹70 crore'),40,60,Y(70)-38,AMB,1,'lm',700)
            tag(o,TX('టికెట్ల మీద వచ్చిన మొత్తం','Total ticket sales'),CRS(int(round(v))),60,735,pr(t,a['rise']+.1,a['rise']+.3),CRE,'lm',TX(104,104),38);tag(o,None,TX('₹30 కోట్ల లాభం?','₹30 crore profit?'),540,300,w,(170,246,186),'mm',TX(104,96))
    elif t<a['gst']:
        if t<K1[1]-.02:o=V('cash',(t-a['tab'])*1.1,1.03+.02*(t-a['tab']),k=.90);o=topshade(o,.80,720);tag(o,TX('మీ టేబుల్ మీద','On your table'),CRS(100),540,330,1,CRE,'mm',124,42);o=shake(o,t,K1)
        else:o=doorway(t,K1[1],K1)
    elif t<a['th']-.04:
        if t<a['tick']-.05:P=MON(t,1.05);o=topshade(P.copy(),.5);u=pr(t,a['gst'],a['gst']+.12);line(o,70,t,0,k=.0);tag(o,TX('తలుపు దగ్గర','At the door'),'GST',540,330,u,AMB,'mm',190,44)
        elif t<a['out']-.05:
            b=a['tick']-.05;bg=cv2.GaussianBlur(cv2.resize(MON(t,1.2),(W//4,H//4)),(0,0),5);bg=cv2.convertScaleAbs(cv2.resize(bg,(W,H)),alpha=.26);u=cub(pr(t,b,b+.5));im,m=ticket(t>=a['pct']-.03);z=.56+.012*(t-b);o=lay(bg,im,m,np.float32([[z,0,540-540*z],[0,z,760-960*z+1200*(1-u)]]))
            w=cub(pr(t,a['incl']-.05,a['incl']+.35))
            if w>0:
                x=540-540*z-34;y0,y1=760-960*z,760+960*z
                def d(c):c.set_source_rgb(1,.70,.14);c.set_line_width(7);c.move_to(x+20,y0);c.line_to(x,y0);c.line_to(x,lerp(y0,y1,w));c.stroke() if w<1 else (c.line_to(x+20,y1),c.stroke())
                paint(o,d)
        elif t<K2[1]-.02:
            b=a['out']-.05;u=io(pr(t,b,b+.75));P=MON(t,1.04)
            if u<1:im,m=ticket(True);z=lerp(.58,1.0,u);o=lay(cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(MON(t,1.2),(W//4,H//4)),(0,0),5),(W,H)),alpha=.26),im,m,np.float32([[z,0,540-540*z],[0,z,lerp(760,960,u)-960*z]]));o=mix(o,P,pr(u,.55,1))
            else:o=P.copy()
            g=a['g15']
            if t>=g:o=level(P,85);leave(o,P,100,85,t,g,1)
            line(o,70,t,b+.8);tag(o,None,TX('GST  ₹15 కోట్లు','GST  ₹15 crore'),540,180,pr(t,g+.35,g+.55),AMB,'mm',TX(72,72))
            q=pr(t,b+.7,b+.9)*(1-pr(t,g-.05,g+.1));tag(o,None,CRS(100),540,300,q,CRE,'mm',112);tag(o,None,CRS(85),540,Y(85)+120,pr(t,g+.5,g+.7),CRE,'mm',112);o=shake(o,t,K2)
        else:o=doorway(t,K2[1],K2)
    elif t<a['cnt']:
        b=a['th']-.04;g=a['t27'];P=MON(t,1.04);h1=a['dep']+.95
        o=level(P,58 if t>=g else 85) if t>=h1 else cinema(t,t-b+12,land('crowdl',(t*.95)%20.5+.3),.03+.05*(t-b))
        if t>=g:leave(o,P,85,58,t,g,-1)
        if t>=h1:line(o,70,t,0);tag(o,None,CRS(85),540,Y(85)+120,1-pr(t,g-.05,g+.05),CRE,'mm',112)
        tag(o,None,TX('GST  ₹15 కోట్లు','GST  ₹15 crore'),540,180,1 if t>=h1 else 0,(226,206,170),'mm',48);q=1-pr(t,h1-.1,h1);tag(o,TX('తలుపు దగ్గర','At the door'),TX('థియేటర్','The theatre'),540,300,pr(t,b,b+.15)*q,AMB,'mm',TX(112,104),42)
        put(o,TX('వాటా ఒప్పందాన్ని బట్టి మారుతుంది','the cut depends on the deal'),TX(46,46),540,Y(58)+70,CRE,pr(t,h1+.1,h1+.3)*(1-pr(t,g-.05,g+.05)),w=700);tag(o,TX('థియేటర్ వాటా · ఉదాహరణ','Theatre cut · our example'),CRS(27),540,466,pr(t,g+.3,g+.5),AMB,'mm',TX(92,92),38)
    elif t<K3[1]-.02:
        P=MON(t,1.04);o=level(P,58);line(o,70,t,0);n=pr(t,a['n58']-.05,a['n58']+.1)
        c0,c1=a['c0'],a['l9']-.1;f=pr(t,a['cnt'],a['cnt']+.3)*(1-pr(t,a['n58'],a['n58']+.3))
        if f>0:
            def d(c):
                for j in range(1,11):
                    on=j<=5 and t>=c0+(j-1)*(c1-c0)/5;y=Y(j*10);c.set_line_width(7 if on else 4);c.set_source_rgba(*((1,.70,.14,f) if on else (1,1,1,.38*f)));c.move_to(0,y+(2 if j==10 else 0));c.line_to(64 if on else 40,y);c.stroke()
            paint(o,d)
            for j in range(1,6):
                if t>=c0+(j-1)*(c1-c0)/5:put(o,str(j*10),42,82,Y(j*10),AMB,f,'lm',800)
        tag(o,None,TX('₹? కోట్లు','₹? crore'),540,Y(58)+120,pr(t,a['cnt']+.2,a['cnt']+.4)*(1-n),CRE,'mm',132);tag(o,None,CRS(58)+(TX(' షేర్',' share') if t>=a['share']-.03 else ''),540,Y(58)+120,n,CRE,'mm',TX(118,112))
        tag(o,None,TX('మీరు పెట్టింది ₹70 కోట్లు','You paid ₹70 crore'),540,Y(70)-62,pr(t,a['you'],a['you']+.15),AMB,'mm',TX(70,72));w=pr(t,a['n70']-.05,a['n70']+.15);gap(o,58,70,w);tag(o,None,TX('నష్టం ₹12 కోట్లు','₹12 crore loss'),540,(Y(58)+Y(70))//2,w,(255,236,230),'mm',TX(88,92));o=shake(o,t,K3)
    elif t<a['open']-.05:o=doorway(t,K3[1],K3)
    elif t<a['l12']:
        s=t-a['open']+.3
        o=openup(t,a['open']-.05,drums(t,s,0)) if t<a['open']+.66 else drums(t,s,a['post']-a['open']+.3 if t>=a['post'] else 0,pr(t,a['post'],a['post']+.55))
    elif t<a['l13']:
        b=a['l12'];L=V('count',(t-b)*.66,1.04);R=MON(t,1.04);o=cols(dim(L,.30),dim(R));u=cub(pr(t,a['pay'],a['pay']+.6));y=Y(70*u);o[y:,:537]=L[y:,270:807];edge(o,y,0,537);y=Y(58);r=pr(t,a['one']-.1,a['one']+.3);RR=cv2.addWeighted(dim(R),1-r,R,r,0);o[y:,543:]=RR[y:,270:807];edge(o,y,543,W,r);line(o,70,t,a['one'],543,W);head(o,TX('నిర్మాత','Producer'),TX('మీరు','You'))
        tag(o,TX('రిలీజ్‌కి ముందే','Before release'),CRS(70),268,Y(70)+130,pr(t,a['pay']+.3,a['pay']+.5),CRE,'mm',TX(72,74),36);tag(o,TX('షేర్','Share'),CRS(58),812,Y(58)+130,r,CRE,'mm',TX(72,74),36)
        put(o,TX('లాభం','profit'),TX(70,66),268,Y(70)-64,(160,240,178),pr(t,a['gain'],a['gain']+.15),w=800);w=pr(t,a['lose'],a['lose']+.15);gap(o,58,70,w,543,W);put(o,TX('నష్టం','loss'),TX(70,66),812,(Y(58)+Y(70))//2,(255,236,230),w,w=800)
        k=.5*pr(t,a['risk']-.1,a['risk']+.25);o[:,:537]=(o[:,:537]*(1-k)).astype(np.uint8);q=pr(t,a['sold']-.3,a['sold']-.1);put(o,TX('సినిమా అమ్మాడు','sold the film'),TX(46,46),268,300,AMB,q*(1-k),w=700);put(o,TX('రిస్క్ కొన్నారు','bought the risk'),TX(46,46),812,300,AMB,pr(t,a['risk']-.1,a['risk']+.1),w=700)
    elif t<IV0-.05:
        b=a['l13'];q=t-a['war']-1.35;s=min(94.9,91.5+(t-b)) if t<a['war']-.06 else 150.55+(t-a['war']) if q<0 else 48.55+q if q<2.1 else 124.0+(q-2.1)*.8;u=.10+.10*pr(t,b,IV0);o=cinema(t,t-b+6,trail(s),u,1.06);put(o,TX('ట్రైలర్: YRF','Trailer: YRF'),30,540,1290,(190,186,178),.9,w=500)
        if t<b+.3:o=cv2.convertScaleAbs(o,alpha=pr(t,b,b+.3))
    elif t<IV1+.02:
        s=t-IV0;f=IVC.raw(12.32+max(0,s));h,w=f.shape[:2];z=1920/h*1.02;cx=.515;o=cv2.warpAffine(f,np.float32([[z,0,540-cx*w*z],[0,z,-20]]),(W,H),flags=cv2.INTER_CUBIC);o=grade(o,.97,1.,1.05,1.05);g=np.clip((np.arange(H)-1150)/500,0,1)[:,None,None]*.72;o=(o*(1-g)).astype(np.uint8);put(o,TX('నాగవంశీ, నిర్మాత','Naga Vamsi, producer'),TX(46,44),540,1400,CRE,1,w=700);put(o,TX('ఇంటర్వ్యూ: greatandhra','Interview: greatandhra'),30,540,1455,(200,196,188),1,w=500)
        for x,y,q in SUB:
            if x<=s<y:put(o,q,TX(64,62),540,1555,AMB,pr(s,x,x+.1),w=800)
    elif t<a['l15']:                                            # 35-40, then 18 comes back, and it still does not reach
        b=IV1+.02;P=trailIn(124.3+(t-b)*.6,40,1080,.56);u=cub(pr(t,b,b+.35));v=40*u;r=io(pr(t,b+.75,b+1.35));bgW=cv2.convertScaleAbs(trailV(124.3+(t-b)*.6,.56),alpha=.16);y=Y(40*u);o=bgW.copy();o[y:]=P[Y(40):Y(40)+H-y];edge(o,y)
        if r>0:y2=Y(40+18*r);q=trailV(124.3+(t-b)*.6,.56)[y2:y].astype(np.float32);g=q.mean(2,keepdims=True);o[y2:y]=(g*.42*np.array([.70,1.0,.76])+np.array([34,58,38])).clip(0,255).astype(np.uint8);edge(o,y2);edge(o,y,k=.6)
        line(o,68,t,b);put(o,TX('కొన్న ధర ₹68 కోట్లు','Bought for ₹68 crore'),TX(56,56),540,Y(68)-52,AMB,1,w=800);put(o,TX('వార్ 2 · తెలుగు','War 2 · Telugu'),TX(60,58),540,230,CRE,1,w=800);gap(o,58,68,.8*pr(r,.9,1));tag(o,TX('షేర్','Share'),TX('₹35–40 కోట్లు','₹35–40 crore'),540,Y(40)+135,u,CRE,'mm',TX(92,92),40);put(o,TX('వెనక్కి ₹18 కోట్లు','₹18 crore returned'),TX(66,64),540,(Y(40)+Y(58))//2,(214,255,224),pr(r,.6,1),w=800)
    elif t<a['l16']:
        b=a['l15'];P=V('party',(t-b)%10,1.03+.01*(t-b),k=1.);o=None;full=1-io(pr(t,a['i15']-1.0,a['i15']-.3));u=cub(pr(t,a['i45']-.1,a['i45']+.9));o=level(P if full>0 else low(P),max(100*full if full>0 else 0,45*u),dim(P,.26));put(o,TX('ఇరుముడి · 2026','Irumudi · 2026'),TX(84,80),540,230,CRE,pr(t,a['iru']-.05,a['iru']+.15),w=900);put(o,TX('ట్రేడ్ అంచనాలు','trade estimates'),40,540,312,(226,220,208),pr(t,a['iru']+.4,a['iru']+.6),w=600)
        line(o,15,t,a['i15']-.1);tag(o,TX('తెలుగు హక్కులు','Telugu rights'),CRS(15),60,Y(15)-62,pr(t,a['i15'],a['i15']+.15),AMB,'lm',TX(72,74),36);tag(o,TX('మొదటి 5 రోజుల షేర్','First 5 days’ share'),CRS(45),540,Y(45)+150,pr(t,a['i45'],a['i45']+.2),CRE,'mm',TX(108,108),42)
        if t<b+3.7:paint(o,lambda c:CTA.draw(c,t,b+.05,PLAT,LG,720,b+3.35),500,980)
    elif t<a['l17']:
        b=a['l16'];k=(t-b)%6.6;tc,cx=(48.55+k*.95,.57) if k<2.2 else (82.55+(k-2.2)*.7,.5) if k<4.4 else (124.3+(k-4.4)*.7,.56);L=trailIn(tc,40,537,cx);LB=cv2.convertScaleAbs(trailV(tc,cx),alpha=.14);R=V('party',(t-b+2)%10,1.05,k=1.);o=cols(LB,dim(R,.26));o[Y(40):,:537]=L[Y(40):,270:807];edge(o,Y(40),0,537);o[Y(45):,543:]=low(R)[Y(45):,270:807];edge(o,Y(45),543,W);q=pr(t,a['price']-.1,a['price']+.2)
        line(o,68,t,0,0,537);line(o,15,t,0,543,W);head(o,TX('వార్ 2','War 2'),TX('ఇరుముడి','Irumudi'));e=1-.45*pr(t,a['diff'],a['diff']+.3);tag(o,TX('షేర్','Share'),TX('₹35–40 కోట్లు','₹35–40 cr'),268,Y(40)+125,e,CRE,'mm',TX(60,66),36);tag(o,TX('5 రోజుల షేర్','5-day share'),TX('₹45 కోట్లు','₹45 cr'),812,Y(45)+125,e,CRE,'mm',TX(60,66),36)
        w=pr(t,a['a1'],a['a1']+.15);gap(o,40,68,w*.9,0,537);put(o,TX('నష్టం','loss'),TX(76,74),268,(Y(40)+Y(68))//2,(255,236,230),w,w=800);put(o,TX('పండగ','party'),TX(76,74),812,Y(45)-80,(160,240,178),pr(t,a['a2'],a['a2']+.15),w=800);put(o,TX('కొన్న ధర ₹68 కోట్లు','Paid ₹68 cr'),lerp(40,46,q),268,Y(68)-46,AMB,1,w=800);put(o,TX('కొన్న ధర ₹15 కోట్లు','Paid ₹15 cr'),lerp(40,46,q),812,Y(15)-46,AMB,1,w=800)
        if 0<q:
            g=.5+.5*math.sin((t-a['price'])*9)
            for y,x0,x1 in((Y(68),0,537),(Y(15),543,W)):cv2.rectangle(o,(x0,y-3-int(5*g)),(x1,y+4+int(5*g)),AMB[::-1],-1)
    elif t<a['l18']:                                            # the poster's number, and the two it hides
        b=a['l17'];P=MON(t-b+4,1.04);o=topshade(P.copy(),.35);tag(o,None,TX('₹100 కోట్ల గ్రాస్','₹100 crore gross'),540,300,1,CRE,'mm',TX(112,104));k=pr(t,b+.9,b+1.3);s=58+16*math.sin((t-b)*1.7);p=62-20*math.sin((t-b)*1.25+.6)
        for v,n,col in((s,TX('షేర్ ?','share ?'),CRE),(p,TX('కొన్న ధర ?','price paid ?'),AMB)):line(o,v,t,b+.9,k=.9,col=col)
        tag(o,None,TX('షేర్ ?','share ?'),60,Y(s)+50,k,CRE,'lm',60);tag(o,None,TX('కొన్న ధర ?','price paid ?'),1020,Y(p)+50,k,AMB,'rm',60)
    else:                                                       # the friend's message, and back into the first frame
        b=a['l18'];z0=END-.95;u=pr(t,z0,END);u=u*u*(3-2*u);o=phone(t,min(7.3,.4+(t-b)*.95),lerp(1.92+.08*pr(t,b,z0),5.2,u**1.2),lerp(22,22,u),540,lerp(800,960,u));o=cv2.convertScaleAbs(o,alpha=1.0)
        if u>0:F0=MON(0,1.03);tag(F0,None,TX('₹100 కోట్ల గ్రాస్','₹100 crore gross'),540,300,1,CRE,'mm',TX(112,104));o=mix(o,F0,pr(t,END-.20,END-.04))
    o=cv2.multiply(o,VG,scale=1/255.)
    if cap:
        y=1380 if a['i15']-1.2<t<a['l17'] else 1650 if IV1+.02<=t<a['l15'] else 1545
        if y!=1545:
            q=np.roll(o,1545-y,0);caption(q,t);o=np.roll(q,y-1545,0)
        else:caption(o,t)
    return o
if MODE=='sheet':
    fs=[frame(float(eval(x,{'A':A,'K1':K1,'END':END}))) for x in sys.argv[4].split(';')];im=[cv2.resize(f,(378,672),interpolation=cv2.INTER_AREA) for f in fs];n=5;im+=[np.zeros_like(im[0])]*(-len(im)%n);cv2.imwrite(f'/home/claude/sheet2_{LG}{sys.argv[5] if len(sys.argv)>5 else ""}.jpg',np.vstack([np.hstack(im[i:i+n]) for i in range(0,len(im),n)]),[1,90])
else:
    t0,t1=float(sys.argv[5]),float(eval(sys.argv[6],{'END':END}));p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p',sys.argv[4]],stdin=subprocess.PIPE)
    for i in range(int(round(t0*FPS)),int(round(t1*FPS))):p.stdin.write(frame(i/FPS).tobytes())
    p.stdin.close();p.wait()

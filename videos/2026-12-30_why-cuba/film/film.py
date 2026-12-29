# python3 film/film.py te|en yt|ig sheet "t,.." | video      Why did America attack Cuba?  The whole film; the opening is film/opening.py
import sys
_a=sys.argv[1:];sys.argv=['x',_a[0],'sheet','0'];exec(open('film/opening.py').read().split("if __name__")[0]);PLAT,MODE=_a[1:3];END=J['dur'];op_frame=frame
N_=dict(te=dict(map=7,hyd=8,here=9,harb=10,y98=11,ship=12,how=13,unset=14,spain=15,cas=16,seize=17,sov=18,enemy=19,bop=20,later=21,fear=22,sc=23,photo=24,see=25,trail=26,base=27,edge=28,y15=29,emb=30,press=31,oil=32,now=33,bombs=34,reason=35,gov=37,ask=38,q1=39,a1=40,b1=41,q2=42,a2=43,dr=44,ex=45,q3=46,that=47,none=48,tp=49,cu=50,un=51,ind=52,dir=53,mk=54,no=55,oil2=56,crz=57,win=58,why=59,r1=60,w1=62,ns=63,ns2=64,cut=65,tq=66,wsj=67,few=68,fin=69,think=70,com=71,loop=72),
 en=dict(map=7,hyd=8,here=9,harb=10,nf=11,y98=12,ship=13,how=14,unset=15,spain=16,cas=17,seize=18,sov=19,enemy=20,bop=21,later=22,fear=23,sc=24,photo=25,see=26,trail=27,base=28,edge=29,back=30,y15=31,emb=32,press=33,oil=34,now=35,bombs=36,reason=37,gov=38,ask=39,q1=40,a1=41,b1=42,q2=43,a2=44,dr=45,ex=46,q3=47,that=48,none=49,tp=50,cu=51,un=52,ind=53,dir=54,mk=55,no=56,oil2=57,crz=58,win=59,why=60,r1=61,w1=62,ns=63,ns2=64,cut=65,tq=66,wsj=67,few=68,fin=69,think=70,com=71,loop=72))[LG]
a={k:S(v) for k,v in N_.items()};z_={k:E(v) for k,v in N_.items()};GY=(206,204,198);INK=(13,11,10)
def wd(k,n):return next((b for x,b in J['w'][N_[k]] if n in x),a[k])
src=lambda o,s,al=1.:text(o,s,27,540,1672,GY,al*.9)
# ---- the world, turned like a real globe
WNi=cv2.imread(GEO+'wnight.jpg').astype(np.float32);WBl=cv2.imread(GEO+'wblue.jpg').astype(np.float32)
WD=(WBl*.40*np.array((1.05,.92,.80),np.float32)+WNi*.75).clip(0,255).astype(np.uint8);WD=np.hstack([WD,WD[:,:8]]);_gb=WBl.mean(2,keepdims=True);WP=((_gb*.55+WBl*.45)*np.array((.62,.80,.95),np.float32)*.95).clip(0,255).astype(np.uint8);WP=np.hstack([WP,WP[:,:8]]);del WNi,WBl
GX,GY_=np.meshgrid(np.arange(W,dtype=np.float32)+.5,np.arange(H,dtype=np.float32)+.5);_st=np.random.default_rng(4);STAR=np.full((H,W,3),(12,9,7),np.uint8)
for q in range(260):cv2.circle(STAR,(int(_st.integers(0,W)),int(_st.integers(0,H))),1,(int(_st.integers(50,130)),)*3,-1,cv2.LINE_AA)
def globe(lon,lat,r,cx=540,cy=840,tex=None):
    tex=WD if tex is None else tex;x=(GX-cx)/r;y=-(GY_-cy)/r;q=x*x+y*y;zz=np.sqrt(np.clip(1-q,0,1));p=math.radians(lat);yy=y*math.cos(p)+zz*math.sin(p);z2=zz*math.cos(p)-y*math.sin(p)
    la=np.arcsin(np.clip(yy,-1,1));lo=np.arctan2(x,z2)+math.radians(lon);u=((np.degrees(lo)+180)%360)/360*8192;v=(90-np.degrees(la))/180*4096
    o=cv2.remap(tex,u.astype(np.float32),v.astype(np.float32),cv2.INTER_LINEAR);sh=np.clip(.35+.75*zz,0,1)[...,None];e=np.clip((1-np.sqrt(q))*r/1.6+.5,0,1)[...,None];h=(np.exp(-np.clip(np.sqrt(q)-1,0,9)*9)*(q>1))[...,None]*np.array((70,40,16),np.float32)
    return (o*sh*e+(STAR+h)*(1-e)).clip(0,255).astype(np.uint8)
def gp(lon,lat,G):                                                # screen place of a city on that globe
    L0,P0,r,cx,cy=G;l=math.radians(lon-L0);p=math.radians(lat);q=math.radians(P0);x=math.cos(p)*math.sin(l);y=math.sin(p)*math.cos(q)-math.cos(p)*math.sin(q)*math.cos(l);z=math.sin(p)*math.sin(q)+math.cos(p)*math.cos(q)*math.cos(l);return cx+x*r,cy-y*r,z
def vec(lo,la):lo,la=math.radians(lo),math.radians(la);return np.array((math.cos(la)*math.cos(lo),math.cos(la)*math.sin(lo),math.sin(la)))
def arc(o,G,A,B,u0,u1,w=6):
    va,vb=vec(*A),vec(*B);om=math.acos(float(va@vb));P=[]
    for i in range(61):
        u=u0+(u1-u0)*i/60;v=(math.sin((1-u)*om)*va+math.sin(u*om)*vb)/math.sin(om);lo,la=math.degrees(math.atan2(v[1],v[0])),math.degrees(math.asin(v[2]));x,y,z=gp(lo,la,G);k=1+.16*math.sin(PI*u);P.append((G[3]+(x-G[3])*k,G[4]+(y-G[4])*k))
    def d(c):
        for lw,al in((w+10,.16),(w,1)):c.set_line_width(lw);c.set_line_cap(1);c.set_source_rgba(1,.70,.14,al);c.move_to(*P[0]);[c.line_to(*q) for q in P[1:]];c.stroke()
        c.arc(*P[-1],10,0,7);c.set_source_rgb(1,.86,.55);c.fill()
    paint(o,d)
def dot(o,x,y,t,t0,s,px=40,dy=-50,col=CR,ping=True,dx=0):
    k=pr(t,t0,t0+.2)
    if k<=0:return
    def d(c):
        if ping:u=((t-t0)%1.5)/1.5;c.set_line_width(3);c.set_source_rgba(1,.7,.14,(1-u)*.8*k);c.arc(x,y,12+60*out(u),0,7);c.stroke()
        c.set_source_rgba(1,.70,.14,k);c.arc(x,y,9,0,7);c.fill()
    paint(o,d,max(0,int(y-80)),min(H,int(y+80)));text(o,s,px,x+dx,y+dy,col,k)
# ---- flat maps
CU=cv2.imread(GEO+'cuba.jpg');DAY=cv2.imread(GEO+'blue.jpg')
def region(img,b,cx,cy,w):
    lon=np.degrees((cx+(np.arange(W)+.5-W/2)*w/W)/R);lat=np.degrees(2*np.arctan(np.exp((cy-(np.arange(H)+.5-H/2)*w/W)/R))-PI/2);A=np.tile(((lon-b[0])/(b[2]-b[0])*img.shape[1]).astype(np.float32),(H,1));B=np.tile(((b[3]-lat)/(b[3]-b[1])*img.shape[0]).astype(np.float32)[:,None],(1,W));return cv2.remap(img,A,B,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
BC=(-86,11,-73,34.1);BD=(-84.6,20.2,-79.2,29.8);BT=(76.3,14.2,81.7,21.4);TEL=cv2.imread(GEO+'tel.jpg')
LIFT=lambda o:cv2.addWeighted(o,1.12,np.full_like(o,(16,9,5)),1,0)
_poly=None
for f in json.load(open(GEO+'coast10.geojson'))['features']:
    g=f['geometry']
    for q in (g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]):
        r_=np.array(q[0])[:,:2]
        if r_[:,0].min()<-84.5 and r_[:,0].min()>-85.5 and r_[:,0].max()<-73.9 and 19.5<r_[:,1].min()<20.1 and r_[:,1].max()<23.4:_poly=r_
CM=np.zeros(CU.shape[:2],np.uint8);cv2.fillPoly(CM,[np.stack([(_poly[:,0]+86)/13*CU.shape[1],(34.1-_poly[:,1])/23.1*CU.shape[0]],1).astype(np.int32)],255);CM=cv2.GaussianBlur(cv2.dilate(CM,np.ones((15,15),np.uint8)),(0,0),5).astype(np.float32)/255
def full(img,x0,x1,p,z0=1.,z1=1.,y=.5):                          # a slow move across a photograph that fills the frame
    h,w=img.shape[:2];z=lerp(z0,z1,p);k=H/h*z;cx=lerp(x0,x1,p);M=np.float32([[k,0,540-cx*k],[0,k,H*y-h*y*k]]);return cv2.warpAffine(img,M,(W,H),flags=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
Image.MAX_IMAGE_PIXELS=None;_r=lambda n:cv2.cvtColor(np.asarray(Image.open('/home/claude/arch/'+n).convert('RGB')),cv2.COLOR_RGB2BGR)
def old(a,s=1.):g=a.mean(2,keepdims=True)/255.;g=np.clip((g-.04)*1.04,0,1)**1.15;return (g*np.array((214,232,244),np.float32)*s).astype(np.uint8)
W1=old(_r('3c04734.tif')[752:2405,500:2030],.92);W2=old(_r('08045.tif')[70:1790,2025:3650],.95);CAS=cv2.resize(old(_r('03256.tif')[190:3780,340:3630]),None,fx=.62,fy=.62,interpolation=cv2.INTER_AREA);FLG=cv2.imread('assets/flag_havana_2015.jpg');FLG=(FLG.astype(np.float32)*np.array((.86,.93,1.0),np.float32)*.86).astype(np.uint8)
U2=cv2.imread('assets/u2_1962_b.jpg')[8:566,4:686];DR=cv2.imread('assets/drone_2026_a.jpg');WP2=cv2.imread('assets/weapon_2026_b.jpg')
def dark(o,k):return cv2.convertScaleAbs(o,alpha=k)
def back(img,k=.26):s=cv2.resize(img,(60,107),interpolation=cv2.INTER_AREA);return dark(cv2.resize(cv2.GaussianBlur(s,(0,0),3),(W,H),interpolation=cv2.INTER_CUBIC),k)
BU,BDR=back(U2,.30),back(DR,.26)
def pic(o,img,x,y,w,k=1.,edge=10):                               # a print, straight, thin white edge
    if k<=0:return
    h=int(img.shape[0]*w/img.shape[1]);v=cv2.resize(img,(int(w),h),interpolation=cv2.INTER_AREA if w<img.shape[1] else cv2.INTER_CUBIC);v=cv2.copyMakeBorder(v,edge,edge,edge,edge,cv2.BORDER_CONSTANT,value=(232,238,242));h,w=v.shape[:2];x0,y0=int(x-w/2),int(y-h/2)
    s=np.zeros((h//8+20,w//8+20),np.float32);s[10:-10,10:-10]=1;s=cv2.resize(cv2.GaussianBlur(s,(0,0),4),(w+160,h+160))[...,None]*.6*k
    ya,yb,xa,xb=max(0,y0-60),min(H,y0+h+100),max(0,x0-80),min(W,x0+w+80);q=o[ya:yb,xa:xb].astype(np.float32);o[ya:yb,xa:xb]=(q*(1-s[ya-y0+60:yb-y0+60,xa-x0+80:xb-x0+80])).astype(np.uint8)
    xa,xb=max(0,x0),min(W,x0+w);r=o[y0:y0+h,xa:xb].astype(np.float32);o[y0:y0+h,xa:xb]=(r*(1-k)+v[:,xa-x0:xb-x0]*k).astype(np.uint8)
def panel(o,x,y,w,h,al=.86,col=(.055,.058,.068),line=0.,r=22):
    if al<=0:return
    def d(c):
        c.set_source_rgba(*col,al);CTA.rrect(c,x,y,w,h,r);c.fill()
        if line>0:c.set_source_rgba(1,.70,.14,line);c.set_line_width(4);CTA.rrect(c,x,y,w,h,r);c.stroke()
    paint(o,d,max(0,int(y-8)),min(H,int(y+h+8)))
def fitx(s,px,w):
    while lab(s,px,CR)[3]>w:px-=2
    return px
def pod(o_s,cx,h,y0=2):return podium(o_s,cx,h,y0)
WHL=lambda o:text(o,TX('వైట్ హౌస్ ప్రెస్ కాన్ఫరెన్స్ · డిసెంబర్ 28, 2026','White House press conference · December 28, 2026'),31,540,1665,GY,.9)
def harbour(w=11.5e3,dy=900):return sat(HB[0],HB[1]+dy,w)
# ================================================================ scenes: each takes film time
def s_strait(t):                                                  # how close the two are
    b=S(N_['map'])-.12;p=io(pr(t,b,b+.7));w=lerp(420e3,300e3,p);c=aim(w,lerp(455,330,p),1210);u=out(pr(t,wd('map',TX('నూట','hundred'))-.35,wd('map',TX('నూట','hundred'))+1.0));h=pr(t,a['hyd']-.1,a['hyd']+.35)*(LG=='te');h=io(h)
    P,Q=(mx(-81.80),my(24.555)),(mx(-82.0332),my(23.2005))
    if h>0:                                                       # the same scale, a road everyone at home knows
        w2=w;o=night(c[0],c[1]-(960-560)*0*w/W,w);T=region(TEL,BT,mx(79.05),my(17.70),w*math.cos(math.radians(17.7))**-1*math.cos(math.radians(23.9)))
        cy=int(lerp(1920,1000,h));o2=np.zeros_like(o);c2=(c[0],c[1]-lerp(0,430,h)*w/W);o=night(*c2,w);o[cy:]=LIFT(T)[770:770+H-cy]
        cv2.line(o,(0,cy),(W,cy),(36,178,255),3);c=c2
    else:o=night(*c,w)
    x0,y0=at(P,c,w);x1,y1=at(Q,c,w);xe,ye=x0+(x1-x0)*u,y0+(y1-y0)*u
    def d(q):
        q.set_line_cap(1);q.set_line_width(7);q.set_source_rgb(1,.70,.14);q.move_to(x0,y0);q.line_to(xe,ye);q.stroke();q.arc(x0,y0,11,0,7);q.fill();q.arc(xe,ye,11,0,7);q.fill()
    if u>0:paint(o,d,max(0,int(min(y0,y1)-40)),int(max(y0,y1)+40))
    if LG=='en' and t>a['hyd']-.1:                                # a road that is not there
        k=pr(t,a['hyd']-.1,a['hyd']+.4);e=io(pr(t,a['hyd']+.2,z_['hyd']+.1));L=math.hypot(x1-x0,y1-y0);an=math.atan2(y1-y0,x1-x0)
        def d2(q):
            q.save();q.translate(x0,y0);q.rotate(an);q.set_source_rgba(.17,.18,.21,k);q.rectangle(0,-30,L,60);q.fill();q.set_source_rgba(.9,.9,.88,k);q.set_line_width(3);[ (q.move_to(0,s),q.line_to(L,s),q.stroke()) for s in(-25,25)];q.set_dash([22,18]);q.set_source_rgba(1,.70,.14,k);q.move_to(0,0);q.line_to(L,0);q.stroke();q.set_dash([])
            x=e*L*.96;g=cairo.LinearGradient(x+20,0,x+120,0);g.add_color_stop_rgba(0,1,.95,.75,.75*k);g.add_color_stop_rgba(1,1,.95,.75,0);q.set_source(g);q.move_to(x+20,8);q.line_to(x+120,-8);q.line_to(x+120,34);q.line_to(x+20,18);q.fill();q.set_source_rgba(.95,.95,.93,k);CTA.rrect(q,x-22,4,46,20,7);q.fill();q.set_source_rgba(.1,.12,.16,k);CTA.rrect(q,x-6,7,16,14,4);q.fill();q.restore()
        paint(o,d2,max(0,int(y0-80)),int(y1+80));text(o,'about 2 hours',52,(x0+x1)/2+230,(y0+y1)/2,CR,pr(t,wd('hyd','two')-.1,wd('hyd','two')+.1))
    k=pr(t,b+.5,b+.7);n=int(145*io(pr(t,wd('map',TX('నూట','hundred'))-.3,wd('map',TX('నూట','hundred'))+.9)))
    if u>0 and not(LG=='en' and t>a['hyd']-.1):text(o,TX(f'దాదాపు {n} కి.మీ',f'about {n} km'),62,(x0+x1)/2+lerp(255,255,h),(y0+y1)/2,AM,pr(t,wd('map',TX('నూట','hundred'))-.3,wd('map',TX('నూట','hundred'))-.1))
    text(o,TX('ఫ్లోరిడా (అమెరికా)','FLORIDA (USA)'),42,x0-10,y0-60,CR,k);text(o,TX('క్యూబా','CUBA'),46,x1-20,y1+90,CR,k)
    if h>0:
        kx=lambda lo,la:(540+(mx(lo)-mx(79.05))*W/(w*math.cos(math.radians(23.9))/math.cos(math.radians(17.7))),960-(my(la)-my(17.70))*W/(w*math.cos(math.radians(23.9))/math.cos(math.radians(17.7)))+ (cy-770))
        A,B=kx(78.4867,17.385),kx(79.5941,17.9689);g=out(pr(t,a['hyd']+.4,a['hyd']+1.2))
        def d3(q):q.set_line_cap(1);q.set_line_width(7);q.set_source_rgb(1,.70,.14);q.move_to(*A);q.line_to(A[0]+(B[0]-A[0])*g,A[1]+(B[1]-A[1])*g);q.stroke();[ (q.arc(*z,11,0,7),q.fill()) for z in((A,) if g<1 else (A,B))]
        if h>.9:paint(o,d3,int(cy),H);text(o,'హైదరాబాద్',46,A[0]-20,A[1]+62,CR,pr(t,a['hyd']+.35,a['hyd']+.5));text(o,'వరంగల్',46,B[0]+10,B[1]-58,CR,pr(t,a['hyd']+1.0,a['hyd']+1.2))
    src(o,'NASA Black Marble');return o
def s_dive(t):
    b=a['here']-.12;p=io(pr(t,b,b+1.25));w=math.exp(lerp(math.log(300e3),math.log(11.5e3),p))*(1-.10*pr(t,b+1.25,a['y98']+3));f=lambda s:aim(math.exp(lerp(math.log(300e3),math.log(11.5e3),s)),lerp(330,560,s),lerp(1210,1010,s))
    c=aim(w,lerp(330,560,p),lerp(1210,1010,p));o=sat(*c,w)
    if 0<p<1:o=np.mean([sat(*aim(w*(1+j*.012),lerp(330,560,p),lerp(1210,1010,p)),w*(1+j*.012)).astype(np.float32) for j in(-2,-1,0,1,2)],0).astype(np.uint8)
    x,y=at(HB,c,w);ring(o,x,y,t,a['here']+1.0);k=pr(t,a['harb']-.1,a['harb']+.1);text(o,TX('హవానా హార్బర్','Havana harbour'),60,540,430,CR,k*(1-pr(t,(a['y98']-.4 if LG=='te' else a['nf']+.35),(a['y98']-.25 if LG=='te' else a['nf']+.5))))
    y0=a['y98']-.35 if LG=='te' else a['nf']+.5;q=pr(t,y0,y0+.4)
    if q>0:                                                       # the years run back, and the colour goes with them
        g=cv2.cvtColor(o,cv2.COLOR_BGR2GRAY);sp=np.stack([g*.80,g*.92,g*1.0],2);o=(o*(1-q)+sp*q).clip(0,255).astype(np.uint8);n=int(round(lerp(2026,1898,io(pr(t,y0+.1,wd('y98',TX('ఎనిమిది.','ninety'))+.05)))));put(o,str(n),200,540,520,AM if n==1898 else CR,q,ARC)
    src(o,'Copernicus Sentinel-2, 2026',1-q);return o
def s_ship(t):
    b=a['ship']-.12;c=a['how']-.1
    if t<c:o=full(W1,480,820,pr(t,b,c),1.0,1.06,.45);k=pr(t,b+.35,b+.6);put(o,'1898',92,540,330,CR,k,ARC);text(o,TX('USS Maine, హవానా హార్బర్','USS Maine, Havana harbour'),44,540,425,CR,k)
    else:
        p=pr(t,c,a['spain']);o=full(W2,1150,900,p,1.04,1.16,.62);k=pr(t,c+.05,c+.2);put(o,TX('ఎలా పేలింది?','How?'),TX(96,150),540,TX(400,400),AM,k);text(o,TX('ఈరోజుకీ తేలలేదు','still not settled'),50,540,TX(520,530),CR,pr(t,a['unset'],a['unset']+.15))
    src(o,'Library of Congress · Keystone View Company, 1898');return o
def s_spain(t):                                                   # one power leaves, another stays
    b=a['spain']-.12;p=pr(t,b,a['cas']);G=(lerp(-52,-60,p),28,lerp(690,730,p),540,820);o=globe(*G,tex=WP);HV_,MD,DC=(-82.35,23.13),(-3.7,40.4),(-77.0,38.9);g=wd('spain',TX('పంపేసింది','drove'));u=io(pr(t,g-.35,g+.75));m=wd('spain',TX('అమెరికా','America'))
    arc(o,G,HV_,MD,u*.985,1.,7);v=io(pr(t,m,m+.7))
    x,y,_z=gp(*MD,G);dot(o,x,y,t,b+.1,TX('స్పెయిన్','SPAIN'),46);x,y,_z=gp(*HV_,G);dot(o,x,y,t,b+.1,TX('క్యూబా','CUBA'),46,64)
    if v>0:arc(o,G,DC,HV_,0,max(.02,v),7);x,y,_z=gp(*DC,G);dot(o,x,y,t,m-.05,TX('అమెరికా','AMERICA'),46,-54,dx=-60)
    put(o,'1898',92,540,300,CR,pr(t,b,b+.2),ARC);src(o,'NASA Blue Marble');return o
def s_castro(t):
    b=a['cas']-.12;e=a['seize']-.1;o=full(CAS,960,960,pr(t,b,a['sov']),1.0,1.12,.22)
    if t<e:k=pr(t,b+.4,b+.6);text(o,TX('ఫిడెల్ కాస్ట్రో','Fidel Castro'),64,540,1275,CR,k);put(o,'1959',84,540,1380,AM,k,ARC)
    else:
        q=pr(t,e,e+.25);o=mix_(o,dark(cv2.GaussianBlur(o,(0,0),9),.42),q);text(o,TX('1960: క్యూబాలో అమెరికా ఆస్తులు','1960: US property in Cuba'),46,540,470,CR,q)
        for i,(l,ic) in enumerate((TX('చక్కెర మిల్లులు','Sugar mills'),0) if j==0 else (TX('ఆయిల్ రిఫైనరీలు','Oil refineries'),1) if j==1 else (TX('బ్యాంకులు','Banks'),2) for j in range(3)):
            y=560+i*200;k=out(pr(t,e+.12*i,e+.12*i+.3));panel(o,130-60*(1-k),y,820,164,.88*k);text(o,l,54,190-60*(1-k),y+82,CR,k,-1);m=e+.85+.32*i;u=pr(t,m,m+.14)
            if u>0:
                s=TX('స్వాధీనం','SEIZED');w=lab(s,42,AM)[3]+44;x=915-w
                def d(c):c.save();c.translate(x+w/2,y+82);c.scale(1.5-.5*u,1.5-.5*u);c.rotate(-.05);c.set_source_rgba(1,.70,.14,u);c.set_line_width(5);CTA.rrect(c,-w/2,-40,w,80,8);c.stroke();c.restore()
                paint(o,d,y-20,y+190);text(o,s,42,x+w/2,y+82,AM,u)
    src(o,TX('ఫోటో: Warren K. Leffler, 1959 · Library of Congress','Photo: Warren K. Leffler, 1959 · Library of Congress'));return o
def s_soviet(t):
    b=a['sov']-.12;p=io(pr(t,b,a['bop']));G=(lerp(-40,-24,p),46,lerp(610,570,p),540,850);o=globe(*G);H_,M_=(-82.35,23.13),(37.6,55.75);u=io(pr(t,b+.35,wd('sov',TX('చేతులు','Soviet'))+.4));arc(o,G,H_,M_,0,max(.01,u),7);x,y,_z=gp(*H_,G);dot(o,x,y,t,b+.05,TX('హవానా','HAVANA'),44,62,dx=30);x,y,_z=gp(*M_,G);dot(o,x,y,t,b+.35+1.0,TX('మాస్కో','MOSCOW'),44,-54)
    k=pr(t,a['enemy']-.05,a['enemy']+.15);put(o,TX('శత్రుత్వం మొదలు','Enemies'),TX(84,120),540,330,AM,k);text(o,TX('1960: సోవియట్ యూనియన్‌తో ఒప్పందాలు','1960: trade deals with the Soviet Union'),42,540,330,CR,pr(t,b+.9,b+1.1)*(1-pr(t,a['enemy']-.2,a['enemy']-.05)));src(o,'NASA Black Marble');return o
def s_pigs(t):                                                    # the landing in the south, then the camera goes west
    b=a['bop']-.12;f=a['fear']-.25;p=io(pr(t,f,a['sc']+.2));w=lerp(250e3,190e3,p);c=(lerp(mx(-81.25),mx(-83.0),p),lerp(my(22.33),my(22.55),p));o=region(DAY,BD,*c,w);g=o.astype(np.float32);o=((g*.6+g.mean(2,keepdims=True)*.4)*.80).astype(np.uint8);BP=(mx(-81.14),my(22.07));x,y=at(BP,c,w);u=out(pr(t,b+.3,b+1.5));fl=wd('bop',TX('విఫలమైంది','failed'));v=pr(t,fl-.05,fl+.45);fo=1-pr(t,f,f+.4)
    if fo>0:
        x0,y0=x-150,y+500;n=int(40*u);P=[(x0+(x-x0)*i/40-70*math.sin(PI*i/40),y0+(y-y0)*i/40) for i in range(n+1)]
        def d(q):
            q.set_line_width(12);q.set_line_cap(1);q.set_source_rgba(1,.70,.14,fo*(1-.75*v));q.move_to(*P[0]);[q.line_to(*z) for z in P[1:]];q.stroke()
            if n>2:an=math.atan2(P[-1][1]-P[-2][1],P[-1][0]-P[-2][0]);q.save();q.translate(*P[-1]);q.rotate(an);q.move_to(34,0);q.line_to(-16,-26);q.line_to(-16,26);q.fill();q.restore()
            if v>0:q.set_source_rgba(.96,.94,.9,v*fo);q.set_line_width(12);[ (q.move_to(x-34*s,y+30-34),q.line_to(x+34*s,y+30+34),q.stroke()) for s in(1,-1)]
        if n>0:paint(o,d)
        text(o,TX('బే ఆఫ్ పిగ్స్','Bay of Pigs'),56,x+30,y-150,CR,pr(t,b+.2,b+.4)*fo);text(o,TX('ఏప్రిల్ 1961','April 1961'),44,x+30,y-85,AM,pr(t,b+.2,b+.4)*fo)
        d0=wd('bop',TX('మూడు','three'))
        for i in range(3):
            k=pr(t,d0-.2+.17*i,d0-.05+.17*i)*(1-pr(t,a['later']-.15,a['later']))
            if k>0:panel(o,245+i*205,350,180,120,.85*k);text(o,TX(f'రోజు {i+1}',f'Day {i+1}'),44,335+i*205,410,CR,k)
        k=pr(t,a['later']-.05,a['later']+.1)*fo
        if k>0:
            q=pr(t,a['later'],z_['later']);n=int(round(18*q));m=(3+n)%12;yv=1961+(3+n)//12;MN=TX(['జనవరి','ఫిబ్రవరి','మార్చి','ఏప్రిల్','మే','జూన్','జులై','ఆగస్టు','సెప్టెంబర్','అక్టోబర్','నవంబర్','డిసెంబర్'],['January','February','March','April','May','June','July','August','September','October','November','December']);text(o,f'{MN[m]} {yv}',84,540,410,CR,k)
    X,Y=at((mx(-83.05),my(22.72)),c,w);k=pr(t,a['fear']+.3,a['fear']+.5);ring(o,X,Y,t,a['fear']+.4) if k>0 else None;text(o,TX('శాన్ క్రిస్టోబాల్','San Cristóbal'),60,X,Y-100,CR,pr(t,a['sc']-.1,a['sc']+.1));text(o,TX('అక్టోబర్ 14, 1962','October 14, 1962'),42,X,Y-170,AM,pr(t,a['sc']+.2,a['sc']+.4));src(o,'NASA Blue Marble');return o
PW=1010;PK=PW/690;PY=860;_ph=int(U2.shape[0]*PW/U2.shape[1]);uv=lambda x,y:(540-PW/2+(x/2.2-4)*PK*690/682,PY-_ph/2+(y/2.2-8)*PK*690/682)
MASK=[(306,172,250,96),(514,560,118,24),(331,764,118,24),(557,776,76,24),(871,646,46,24),(1059,582,52,24),(1424,894,56,24)]
def s_u2(t):                                                      # look first; the labels stay covered until the answer
    b=a['photo']-.12;r=a['trail']-.05;o=BU.copy();z=1+.03*pr(t,b,a['edge']);pic(o,U2,540,PY,PW,1.)
    for i,(x,y,hw,hh) in enumerate(MASK):
        X,Y=uv(x,y);k=1-pr(t,(r if i in(3,) else r+.35 if i<3 and i>0 else wd('base',TX('స్థావరం','base'))-.15),(r+.2 if i==3 else r+.6 if 0<i<3 else wd('base',TX('స్థావరం','base'))+.1));sx,sy=hw/2.2*PK+7,hh/2.2*PK+5
        if k>0:
            ov=o.copy();cv2.rectangle(ov,(int(X-sx),int(Y-sy)),(int(X+sx),int(Y+sy)),(36,178,255),-1,cv2.LINE_AA);o=mix_(o,ov,k)
            if k>.6:f=big('?',int(min(60,sy*1.7)),ARC);h,w=f.shape;x0,y0=int(X-w/2),int(Y-h/2);o[y0:y0+h,x0:x0+w]=(o[y0:y0+h,x0:x0+w]*(1-f[...,None])+np.array((14,16,18))*f[...,None]).astype(np.uint8)
    text(o,TX('U-2 గూఢచారి విమానం తీసిన ఫోటో','Taken from a U-2 spy plane'),46,540,PY-_ph/2-70,CR,pr(t,b+.2,b+.4))
    if t>=r:
        x,y=uv(415,925)
        def d(c):
            k=io(pr(t,r,r+.3));s=lerp(150,64,k);c.set_source_rgb(1,.70,.14);c.set_line_width(6)
            for sx in(-1,1):
                for sy in(-1,1):c.move_to(x+sx*s,y+sy*(s-26));c.line_to(x+sx*s,y+sy*s);c.line_to(x+sx*(s-26),y+sy*s);c.stroke()
        paint(o,d,int(y-170),int(y+170));k=pr(t,r+.15,r+.35);text(o,TX('మిస్సైల్ ట్రైలర్లు','missile trailers'),56,540,PY+_ph/2+85,AM,k)
        k=pr(t,wd('base',TX('స్థావరం','base'))-.1,wd('base',TX('స్థావరం','base'))+.1);text(o,TX('మీడియం రేంజ్ మిస్సైల్ ప్రయోగ స్థావరం','medium-range missile launch site'),42,540,PY+_ph/2+160,CR,k)
    pill(o,t,a['base']+.25,a['edge']+.1,235,TX('కనిపెట్టారా? లైక్ కొట్టండి','Spotted them? Tap like'),heart)
    src(o,'US National Archives');return o
def s_edge(t):                                                    # how far those missiles could reach
    b=a['edge']-.12;e=a['y15'];p=io(pr(t,b,e));G=(-81,lerp(27,31,p),lerp(1150,1050,p),540,870);o=globe(*G);C_=(-83.05,22.72);bk=(z_['edge']-.55 if LG=='te' else a['back']-.1);u=out(pr(t,b+.15,b+1.5))*(1-io(pr(t,bk,bk+.6)));an=math.radians(1889/111.19)*u;v=vec(*C_);n1=np.cross(v,(0,0,1));n1/=np.linalg.norm(n1);n2=np.cross(v,n1);P=[]
    for i in range(121):
        q=2*PI*i/120;w=v*math.cos(an)+(n1*math.cos(q)+n2*math.sin(q))*math.sin(an);P.append(gp(math.degrees(math.atan2(w[1],w[0])),math.degrees(math.asin(w[2])),G)[:2])
    def d(c):c.move_to(*P[0]);[c.line_to(*q) for q in P[1:]];c.close_path();c.set_source_rgba(1,.70,.14,.17);c.fill_preserve();c.set_source_rgba(1,.70,.14,.95);c.set_line_width(5);c.stroke()
    if u>.01:paint(o,d)
    x,y,_z=gp(*C_,G);dot(o,x,y,t,b,TX('మిస్సైళ్లు','missiles'),40,58);x,y,_z=gp(-77.04,38.9,G);dot(o,x,y,t,b+1.2,TX('వాషింగ్టన్','WASHINGTON'),42,-48);text(o,TX('మిస్సైల్ చేరే దూరం: 1,020 నాటికల్ మైళ్లు','missile range: 1,020 nautical miles'),42,540,300,CR,pr(t,b+.6,b+.8));src(o,'NASA Black Marble · FRUS, US State Department');return o
def s_flag(t):
    b=a['y15']-.12;p=pr(t,b,a['press']);o=full(FLG,1180,760,p,1.02,1.10,.4);k=pr(t,b+.3,b+.5);o=mix_(o,dark(o,.80),1.);put(o,'2015',150,540,330,AM,k,ARC);text(o,TX('హవానాలో అమెరికా ఎంబసీ తెరిచినప్పుడు','This flag flew when the US embassy'),44,540,1320,CR,pr(t,a['emb']-.5,a['emb']-.3));text(o,TX('ఎగరేసిన జెండా ఇదే','in Havana reopened'),44,540,1385,CR,pr(t,a['emb']-.5,a['emb']-.3));src(o,'National Museum of American Diplomacy');return o
def s_oil(t):                                                     # ships turned away, and the lights
    b=a['press']-.12;w=1330e3*(1-.05*pr(t,b,a['now']));c=(mx(-79.4),my(21.2));k=io(pr(t,wd('oil',TX('చమురు','cut'))-.4,z_['oil']+.1));im=CU
    if k>0:im=(CU*(1-CM[...,None]*k*.80)).astype(np.uint8)
    o=LIFT(region(im,BC,*c,w));s0=a['press']+.7;st=wd('oil',TX('ట్యాంకర్లని','stopping'))
    for j,(A,B) in enumerate((((-74.6,13.6),(-76.2,18.4)),((-85.6,18.0),(-82.9,21.0)),((-85.2,25.6),(-83.2,23.6)))):
        p=out(pr(t,s0+.18*j,st+.1*j));q=pr(t,st+.12*j,st+.12*j+.2);x0,y0=at((mx(A[0]),my(A[1])),c,w);x1,y1=at((mx(B[0]),my(B[1])),c,w);xe,ye=x0+(x1-x0)*p,y0+(y1-y0)*p;an=math.atan2(y1-y0,x1-x0)
        def d(z):
            z.set_line_width(5);z.set_dash([12,12]);z.set_source_rgba(.9,.9,.86,.55);z.move_to(x0,y0);z.line_to(xe,ye);z.stroke();z.set_dash([]);z.save();z.translate(xe,ye);z.rotate(an);z.set_source_rgb(.93,.92,.88);z.move_to(-34,-12);z.line_to(20,-12);z.line_to(38,0);z.line_to(20,12);z.line_to(-34,12);z.close_path();z.fill();z.set_source_rgb(.30,.31,.34);z.rectangle(-30,-8,12,16);z.fill();z.restore()
            if q>0:n=an+PI/2;m=62;cx_,cy_=xe+m*math.cos(an),ye+m*math.sin(an);z.set_source_rgba(1,.70,.14,q);z.set_line_width(12);z.set_line_cap(1);z.move_to(cx_-46*q*math.cos(n),cy_-46*q*math.sin(n));z.line_to(cx_+46*q*math.cos(n),cy_+46*q*math.sin(n));z.stroke()
        paint(o,d)
    x,y=at((mx(-79.5),my(22.0)),c,w);text(o,TX('క్యూబా','CUBA'),54,x,y-120,CR,pr(t,b+.1,b+.3));put(o,'2026',120,540,330,AM,pr(t,b,b+.2),ARC);text(o,TX('ఆంక్షలు','sanctions'),52,540,450,CR,pr(t,wd('oil',TX('ఆంక్షలు','sanctions'))-.05,wd('oil',TX('ఆంక్షలు','sanctions'))+.1));src(o,TX('NASA Black Marble · నౌకలు, చీకటి: వివరణ కోసం','NASA Black Marble · ships and darkness are illustrative'));return o
def s_now(t):
    b=a['now']-.12;o=dark(harbour(11.5e3*(1-.05*pr(t,b,a['reason']))),lerp(.45,1.,pr(t,a['bombs']-.05,a['bombs']+.1)));c=(HB[0],HB[1]+900);w=11.5e3*(1-.05*pr(t,b,a['reason']));x,y=at(HB,c,w);ring(o,x,y,t,a['bombs']-.05);src(o,'Copernicus Sentinel-2, 2026');return o
def s_reason(t):
    b=a['reason']-.12;p=io(pr(t,b+.55,b+2.2));o=pod(3.6+t-b,lerp(330,985,p),lerp(850,800,p),lerp(2,40,p));m=wd('reason',TX('డ్రోన్లు','drones'));put(o,TX('డ్రోన్లు','drones'),TX(84,92),TX(330,300),1370,AM,pr(t,m-.05,m+.1));m=wd('reason',TX('మిస్సైళ్లు','missiles'));put(o,TX('మిస్సైళ్లు','missiles'),TX(84,92),TX(760,745),1370,AM,pr(t,m-.05,m+.1));WHL(o);return o
def s_gov(t):
    b=a['gov']-.12;e=a['ask']-.12;o=BDR.copy();
    if t<e:p=pr(t,b,e);pic(o,DR,540,800,lerp(960,1000,p));text(o,TX('అమెరికా విడుదల చేసిన ఫోటో','Photo released by the US'),46,540,360,CR,pr(t,b+.2,b+.4));tag(o,'2026',850,455,pr(t,b+.1,b+.25))
    else:
        k=out(pr(t,e,e+.35));pic(o,U2,540-200*(1-k),580,640,min(1,k*1.3));pic(o,DR,540+0*(1-k),1130,lerp(960,640,k));tag(o,'1962',300,330,k);tag(o,'2026',780,920,k);n=wd('ask',TX('మూడు','three'));put(o,'? ? ?',110,540,1440,AM,pr(t,n-.05,n+.1),ARC)
    src(o,'US National Archives · US Southern Command / DVIDS');return o
ROW=[('q1','a1','b1',TX('ఏం కనిపిస్తోంది?','What do we see?'),TX('మిస్సైల్ స్థావరం','a missile base'),TX('డ్రోన్లు','drones')),('q2','a2','ex',TX('అమెరికాని చేరగలవా?','Could they reach America?'),TX('చేరగలదు','yes'),TX('ఫోటోతో చెప్పలేం','photos can’t tell')),('q3','none','none',TX('వెంటనే దాడి చేయబోతున్నారా?','About to attack?'),TX('ఫోటో చెప్పదు','no photo can show'),TX('ఫోటో చెప్పదు','no photo can show'))]
def s_table(t):                                                   # the scene the film is built around
    b=a['q1']-.12;o=mix_(BU,BDR,.5);o=dark(o,.8);UC=U2[70:558,60:682];act=0 if t<a['q2']-.1 else 1 if t<a['q3']-.1 else 2
    lf=(act==0 and a['a1']-.05<=t<a['b1']-.1) or (act==1 and t<a['dr']-.1);rt=(act==0 and t>=a['b1']-.1) or (act==1 and t>=a['dr']-.1)
    ah=UC.shape[0]/UC.shape[1];dw=int(min(DR.shape[1],DR.shape[0]/ah));dh=int(dw*ah);dx=(DR.shape[1]-dw)//2;pic(o,UC,290,430,452);pic(o,DR[(DR.shape[0]-dh)//2:][:dh,dx:dx+dw],790,430,452)
    for on,x in((lf,290),(rt,790)):
        if on:paint(o,lambda c:(c.set_source_rgb(1,.70,.14),c.set_line_width(8),CTA.rrect(c,x-238,430-189,476,378,6),c.stroke()),200,660)
    tag(o,'1962',150,250,1.);tag(o,'2026',930,250,1.)
    for i,(q,l,r,h,A,B) in enumerate(ROW):
        k=out(pr(t,a[q]-.1,a[q]+.15))
        if k<=0:continue
        y=690+i*262;f=1. if i==act else .55;panel(o,54,y,972,236,.90*k,line=.9*k*(i==act));px=fitx(f'{i+1}. {h}',50,900);text(o,f'{i+1}. {h}',px,540,y+58,CR,k*f)
        for key,x,s in((l,290,A),(r,790,B)):
            tm=a[key] if key not in('a2','ex','none') else wd(key,TX({'a2':'చేరగలదు','ex':'చెప్పలేమంటున్నారు','none':'కనిపించదు'}[key],{'a2':'could','ex':"can't",'none':'show'}[key]));u=pr(t,tm-.05,tm+.12)
            text(o,s,fitx(s,50,440),x,y+158,AM,u*f)
        paint(o,lambda c:(c.set_source_rgba(1,1,1,.16*k),c.set_line_width(3),c.move_to(540,y+108),c.line_to(540,y+206),c.stroke()),y,y+236)
    src(o,TX('National Archives · ASPRS 1963 · FRUS · DVIDS · Reuters','National Archives · ASPRS 1963 · FRUS · DVIDS · Reuters'));return o
def s_sides(t):
    b=a['tp']-.75;e=a['cu']-.12
    if t<e:
        o=pod(56.4+t-b,lerp(985,430,io(pr(t,a['tp']+.2,z_['tp']))),810,30);text(o,TX('ట్రంప్:','Trump:'),42,540,1262,GY,pr(t,a['tp']-.1,a['tp']+.05));k=pr(t,a['tp'],a['tp']+.2);text(o,'“pictures that you’ll never have”',52,540,1345,AM,k);WHL(o);pill(o,t,b+.05,a['tp']+1.75,190,TX('ఎవరైనా అడిగితే ఇది పంపండి','Know someone asking why? Send this'),plane,40)
    else:
        o=dark(harbour(11.5e3*(1-.06*pr(t,e,a['un']))),.55);k=pr(t,e+.1,e+.3);panel(o,90,560,900,660,.80*k);text(o,TX('క్యూబా ప్రభుత్వం:','Cuba’s government:'),46,540,640,GY,k)
        L=TX([('అమెరికాపై దాడి చేసే','దాడి'),('ఆయుధాలు','ఆయుధాలు'),('కొనలేదు,','కొనలేదు'),('తయారు చేయలేదు','తయారు')],[('We never bought','never'),('or built','built'),('weapons to','weapons'),('attack America','attack')])
        for i,(s,n) in enumerate(L):m=wd('cu',n);text(o,s,64,540,745+i*96,AM if i in TX((2,3),(0,1)) else CR,pr(t,m-.08,m+.08))
        text(o,TX('అధ్యక్షుడు డియాస్-కానెల్ ప్రకటన సారాంశం, డిసెంబర్ 28','Summary of President Díaz-Canel’s statement, December 28'),TX(30,29),540,1190,GY,k);src(o,'Al Jazeera · ABC News Australia')
    return o
def s_world(t):                                                   # who said what
    b=a['un']-.12;p=io(pr(t,a['ind']-.55,a['ind']+.45));q=pr(t,b,a['ind']);G=(lerp(lerp(-66,-22,io(q)),72,p),lerp(34,24,p),760,540,850);o=globe(*G)
    for nm,lo,la,t0,s in ((TX('ఐక్యరాజ్యసమితి','UNITED NATIONS'),-74,40.75,b+.15,0),(TX('రష్యా','RUSSIA'),37.6,55.75,a['un']+2.0,1),(TX('చైనా','CHINA'),116.4,39.9,a['ind']-.05,1),(TX('ఇండియా','INDIA'),77.2,28.6,wd('ind',TX('ఇండియా','India'))-.05,2)):
        x,y,zz=gp(lo,la,G)
        f=1-pr(t,a['dir']-.35,a['dir']-.05) if s==1 else 1   # Russia and China leave before the line about India
        if zz>.12 and f>0:
            h=o.copy() if f<1 else o;dot(h,x,y,t,t0,nm,42)
            if f<1:o=cv2.addWeighted(h,f,o,1-f,0)
    k=pr(t,wd('un',TX('ఉల్లంఘన','violation'))-.1,wd('un',TX('ఉల్లంఘన','violation'))+.1)*(1-pr(t,a['ind']-.45,a['ind']-.25));text(o,TX('“అంతర్జాతీయ చట్టాల ఉల్లంఘన”','“violation of international law”'),50,540,290,AM,k);text(o,TX('చైనా, రష్యా కూడా ఖండించాయి','China and Russia condemned it too'),40,540,1385,CR,pr(t,a['un']+2.2,a['un']+2.4)*(1-pr(t,a['ind']-.45,a['ind']-.25)))
    m=wd('ind',TX('ఆందోళన','concerned'));text(o,TX('తీవ్ర ఆందోళన','“deeply concerned”'),62,540,280,AM,pr(t,m-.1,m+.1));m=wd('dir',TX('ఖండించలేదు','condemn'));text(o,TX('నేరుగా ఖండించలేదు','no direct condemnation'),54,540,375,CR,pr(t,m-.1,m+.1));src(o,'NASA Black Marble · NPR · The Wire');return o
MK=[(TX('అమెరికా మార్కెట్ (S&P 500)','US market (S&P 500)'),.16,'−0.16%','mk'),(TX('ముడిచమురు (బ్రెంట్)','Oil (Brent crude)'),.70,'−0.7%','oil2'),(TX('క్రూయిజ్ కంపెనీల షేర్లు','Cruise company shares'),3.,TX('−2% నుంచి −3%','−2% to −3%'),'crz')]
def s_market(t):
    b=a['mk']-.12;e=a['win']-.12
    if t<e:
        o=dark(harbour(16e3),.24);text(o,TX('డిసెంబర్ 28, మార్కెట్ ముగిసేసరికి','December 28, at the close'),46,540,330,CR,pr(t,b+.05,b+.25))
        for i,(n,v,s,k_) in enumerate(MK):
            t0=a['no']-.05 if i==0 else a[k_]+(.1 if i==1 else wd('crz',TX('షేర్లు','shares'))-a[k_]);y=450+i*330;k=pr(t,b+.1+.1*i,b+.3+.1*i);text(o,n,46,90,y+20,CR,k,-1);panel(o,90,y+70,900,96,.75*k,r=12);u=out(pr(t,t0,t0+.6))
            if u>0:
                w=max(10,900*v/3.2*u);paint(o,lambda c:(c.set_source_rgb(1,.70,.14) if i==2 else c.set_source_rgb(.78,.77,.73),CTA.rrect(c,90,y+70,w,96,min(12,w/2)),c.fill()),y+60,y+180);text(o,s,60,min(980,90+w+26) if i<2 else 90,y+118 if i<2 else y+218,AM if i==2 else CR,pr(t,t0+.2,t0+.4),-1)
        src(o,TX('AP, CNBC · ఆ రోజు ఇతర కారణాలూ ఉన్నాయి','AP, CNBC · other news moved markets that day too'))
    else:
        w=2000e3;G=(-74,lerp(19.5,18.5,pr(t,e,a['why'])),2300,540,930);o=globe(*G)
        for j,(A,B) in enumerate((((-80.1,25.7),(-77.5,18.6)),((-80.1,25.7),(-66.2,18.6)),((-80.1,25.7),(-86.9,20.4)),((-66.2,18.6),(-61.8,13.5)))):
            u=.30+.62*pr(t,e,e+3.4);va,vb=vec(*A),vec(*B);v=va*(1-u)+vb*u;v/=np.linalg.norm(v);x,y,_z=gp(math.degrees(math.atan2(v[1],v[0])),math.degrees(math.asin(v[2])),G);xs,ys,_z=gp(*A,G);an=1 if x>=xs else -1
            def d(c):c.set_source_rgba(.95,.95,.92,.45);c.set_line_width(4);c.move_to(xs,ys);c.line_to(x,y);c.stroke();c.save();c.translate(x,y);c.scale(an*1.5,1.5);c.set_source_rgb(.96,.95,.92);c.move_to(-34,0);c.line_to(38,0);c.line_to(28,13);c.line_to(-28,13);c.close_path();c.fill();c.rectangle(-24,-9,44,9);c.fill();c.rectangle(-18,-17,30,8);c.fill();c.set_source_rgb(1,.70,.14);c.rectangle(-6,-28,9,11);c.fill();c.restore()
            paint(o,d)
        text(o,TX('కరేబియన్ సముద్రం','CARIBBEAN SEA'),54,540,1240,CR,pr(t,e+.2,e+.4));src(o,TX('NASA Black Marble · నౌకల దారులు: వివరణ కోసం','NASA Black Marble · ship routes are illustrative'))
    return o
CTA0=a['win']-.05;CTA1=a['r1']+.9
def s_why(t):
    b=a['why']-.12;o=cv2.GaussianBlur(dark(harbour(11.5e3),.34),(0,0),4);R_=[('r1',TX('చెప్పిన కారణం','The reason he gives'),TX('డ్రోన్లు, మిస్సైళ్లు','drones and missiles'),TX('డ్రోన్లు' if False else 'కారణం','drones')),('w1',TX('కావాలంటున్నది','What he says he wants'),TX('“స్వేచ్ఛా క్యూబా”','a “free Cuba”'),TX('స్వేచ్ఛా','free')),('ns',TX('ఇంకా చూపించనిది','What we haven’t been shown'),TX('వెంటనే ముప్పు ఉందనే రుజువు','proof of an immediate threat'),None)]
    k=pr(t,b,b+.15)*(1-pr(t,a['r1']-.2,a['r1']-.05));put(o,TX('ఎందుకు?','Why?'),170,540,900,AM,k)
    for i,(key,h,s,n) in enumerate(R_):
        k=out(pr(t,a[key]-.08,a[key]+.2))
        if k<=0:continue
        y=560+i*300;panel(o,70,y+30*(1-k),940,262,.90*k,line=.95*pr(t,a['ns2'],a['ns2']+.2) if i==2 else 0);text(o,h,44,540,y+72+30*(1-k),GY,k);m=(a['ns2'] if i==2 else S(61) if (LG=='te' and i==0) else wd(key,n));text(o,s,fitx(s,66,880),540,y+170,AM if i==2 else CR,pr(t,m-.06,m+.12))
    src(o,'White House, December 28, 2026');return o
def s_shut(t):                                                    # the same flag, the door closing
    b=a['cut']-.12;e=a['tq']-.12
    if t<e:
        p=pr(t,b,e);k=io(pr(t,b+.3,wd('cut',TX('తెంచుకుంది','ties'))+.35));o=dark(full(FLG,760,1000,p,1.10,1.04,.4),lerp(.80,.30,k));put(o,'2015',150,540,330,CR,1-pr(t,b+.7,b+.9),ARC);m=wd('cut',TX('తెంచుకుంది','cut' if False else 'ties'));put(o,TX('సంబంధాలు తెగిపోయాయి','Ties cut'),TX(74,130),540,820,AM,pr(t,m-.1,m+.1));text(o,TX('డిసెంబర్ 28, 2026','December 28, 2026'),48,540,TX(930,950),CR,pr(t,m,m+.2));src(o,'National Museum of American Diplomacy · Al Jazeera');return o
    n=a['few']-.1;w=11.5e3*(1-.10*pr(t,e,a['fin']));l=lerp(.38,.62,pr(t,n,n+.7));o=dark(harbour(w),l);k=pr(t,e+.1,e+.3)*(1-pr(t,n-.05,n+.1));text(o,TX('తెల్లవారుజామున, దాడి తర్వాత','Early morning, after the strike'),44,540,430,GY,k);text(o,TX('Wall Street Journalతో ట్రంప్:','Trump to the Wall Street Journal:'),44,540,500,GY,k);m=wd('wsj',TX('ఇంకో','looking'));text(o,TX('ఇంకో దాడి కోసం','not looking for'),76,540,800,CR,pr(t,m-.1,m+.1)*k);text(o,TX('చూడటం లేదు','another strike'),76,540,905,CR,pr(t,m-.1,m+.1)*k);m=wd('wsj',TX('కొడితే','unless'));text(o,TX('క్యూబా తిరిగి కొడితే తప్ప','unless Cuba hits back'),56,540,1060,AM,pr(t,m-.1,m+.1)*k)
    q=pr(t,n,n+.2);put(o,TX('కొన్ని గంటల తర్వాత...','A few hours later...'),TX(84,86),540,860,CR,q);src(o,'Wall Street Journal · Copernicus Sentinel-2');return o
B0=62.08;BS=E(N_['few'])+.12
def s_clipb(t):
    s=B0+t-BS;s=min(s,67.0);o=podium(s,1085,820-14*pr(t,BS,BS+5),30);WHL(o);en=LG=='en';text(o,TX('క్యూబా నాయకులతో మాట్లాడతామన్న తర్వాత:','After saying he would talk to Cuba’s leaders:'),36,540,1212,GY,1.)
    karaoke(o,s,QB,58 if en else 50,1290 if en else 1272,84 if en else 64)
    if not en:
        text(o,'ఏం జరుగుతుందో చూద్దాం.',40,540,1535,(222,219,212),pr(s,62.2,62.35)*(1-pr(s,63.25,63.4)));text(o,'మాకు నచ్చినట్టు జరగకపోతే,',40,540,1535,(222,219,212),pr(s,63.42,63.55)*(1-pr(s,65.4,65.55)));text(o,'మా పని ఇంకా అయిపోలేదు.',44,540,1535,CR,pr(s,65.6,65.75))
    return o
def s_end(t):
    b=a['fin']-.12;e=a['loop']-.12
    if t<e:
        o=dark(mix_(BU,BDR,.5),.85);p=pr(t,b,e);k=out(pr(t,b,b+.35));lay_print(o,P1,505-160*(1-k),570,cl(k*1.4));k2=out(pr(t,b+.2,b+.55));lay_print(o,P2,560+180*(1-k2),1145,cl(k2*1.4));tag(o,'1962',215,300,k);tag(o,'2026',860,890,k2);pill(o,t,a['com']-.1,e+.1,200,TX('సరిపోతాయా? ఎందుకు?','Enough? Why?'),bubble);src(o,'US National Archives · US Southern Command / DVIDS');return o
    p=1-io(pr(t,e+.25,END-.02))**1.0;w=math.exp(lerp(math.log(WA),math.log(WB),p));f=lambda v_:sat(*aim(v_,lerp(455,560,p),lerp(1290,1010,p)),v_);d=abs(math.log(math.exp(lerp(math.log(WA),math.log(WB),1-io(pr(t+.02,e+.25,END-.02))))/w))
    o=np.mean([f(w*(1+j*d*.25)).astype(np.float32) for j in(-2,-1,0,1,2)],0).astype(np.uint8) if d>.012 else f(w);c=aim(w,lerp(455,560,p),lerp(1290,1010,p));k=pr(t,END-.22,END-.04)
    if k>0:text(o,TX('అమెరికా','AMERICA'),50,at((mx(-81.6),0),c,w)[0],at((0,my(27.4)),c,w)[1],CR,k);text(o,TX('క్యూబా','CUBA'),50,at((mx(-81.3),0),c,w)[0],at((0,my(21.9)),c,w)[1],CR,k)
    small(o,'NASA Black Marble · Copernicus Sentinel-2, 2026',1.,1690);return o
SC=[(S(7)-.12,s_strait),(a['here']-.12,s_dive),(a['ship']-.12,s_ship),(a['spain']-.12,s_spain),(a['cas']-.12,s_castro),(a['sov']-.12,s_soviet),(a['bop']-.12,s_pigs),(a['photo']-.12,s_u2),(a['edge']-.12,s_edge),(a['y15']-.12,s_flag),(a['press']-.12,s_oil),(a['now']-.12,s_now),(a['reason']-.12,s_reason),(a['gov']-.12,s_gov),(a['q1']-.12,s_table),(a['tp']-.75,s_sides),(a['un']-.12,s_world),(a['mk']-.12,s_market),(a['why']-.12,s_why),(a['cut']-.12,s_shut),(BS,s_clipb),(a['fin']-.12,s_end)]
CUT={s_reason,s_clipb,s_now};NOCAP=lambda t:BS-.02<=t<a['fin']-.15 or t>END-.24
def frame(t):
    if t<SC[0][0]:return op_frame(t)
    i=max(j for j,(b,_) in enumerate(SC) if t>=b);b,f=SC[i];o=f(t)
    if i and f not in CUT and t-b<.16:o=mix_(SC[i-1][1](t),o,(t-b)/.16)
    if CTA0<=t<CTA1:paint(o,lambda c:CTA.draw(c,t,CTA0,PLAT,LG,300,CTA1-.35),130,760)
    if not NOCAP(t):caption(o,t)
    o=cv2.multiply(o,VG,scale=1/255.);return cv2.addWeighted(o,1,GR[int(t*FPS)%6],1,-128)
if __name__=='__main__':
    if MODE=='sheet':
        T=[float(x) for x in _a[3].split(',')];I=[cv2.resize(frame(t),(360,640),interpolation=cv2.INTER_AREA) for t in T];n=7
        while len(I)%n:I.append(np.zeros_like(I[0]))
        cv2.imwrite(f'/tmp/f_{LG}.jpg',np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]),[1,90]);print('ok',END)
    elif MODE=='marks':json.dump(dict(a=a,z=z_,BS=BS,END=END,CTA0=CTA0,w={k:[x for x in J['w'][v]] for k,v in N_.items()}),open(f'/tmp/cuba/marks_{LG}.json','w'),ensure_ascii=False)
    else:                                                         # part k of n: python3 film/film.py te yt video k n
        k,n=int(_a[3]),int(_a[4]);F=int(END*FPS);q0,q1=F*k//n,F*(k+1)//n;p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv420p',f'/tmp/cuba/{LG}_{PLAT}_{k}.mp4'],stdin=subprocess.PIPE)
        for i in range(q0,q1):p.stdin.write(frame(i/FPS).tobytes())
        p.stdin.close();p.wait();print('part',k,q1-q0)

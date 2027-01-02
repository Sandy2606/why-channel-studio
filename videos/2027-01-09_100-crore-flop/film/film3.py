# python3 film/film3.py te|en yt|ig sheet "t;t" name | video out.mp4 t0 t1     FINAL: interview first. The films play on a real cinema screen; one money meter does the sums below it.
import json,math,functools,numpy as np
src=open('film/film.py').read().split('# ---------------------------------------------------------------- the desk')[0].replace("film/time_{LG}.json","film/time3_{LG}.json")
exec(src)
if LG=='en':                                                     # "a hundred and ten" came back as one token
    w=LN[13]['words'];i=next(k for k,v in enumerate(w) if v[0]=='ten!')
    for k,d in((i,.62),(i-1,.45),(i-2,.05)):w[k][1]=round(w[i-3][1]+d,2)
TE=LG=='te';PX='px/';CL='../clips/';QC=np.array(json.load(open(F+'px/cin.json')));INK=(13,13,16)
GST=(96,206,196);THE=(158,146,240);RED=(255,98,82);GRN=(132,226,150);cub=lambda p:1-(1-p)**3
def at(l,te,en_,k=0):return [t for w,t in LN[l]['words'] if w.lower().startswith((te if TE else en_).lower())][k]
IV=6.25;END=en(16)+.42
A=dict(s2=st(2),n35=at(2,'ముప్పై','thirty'),but=at(2,'కానీ','But')-.08,n43=at(2,'నలభై','forty-three',1 if TE else 0),s3=st(3)-.05,tick=at(3,'మీ','follow')-.1,s4=st(4)-.08,n64=at(4,'అరవై','sixty'),gross=at(4,'గ్రాస్','gross'),s5=st(5),gst=at(5,'జీఎస్టీ','GST'),n10=at(5,'పది','ten'),net=at(5,'నెట్','net'),s6=st(6),the=at(6,'థియేటర్ల','theatres'),buy=at(6,'వచ్చేది','buyer'),share=at(6,'షేర్','share'),
 s7=st(7)-.05,small=at(7,'చిన్న','small'),inc=at(7,'జీఎస్టీతో','including'),incg=at(7,'కలిపి','GST'),pct=at(7,'పద్దెని','eighteen'),out=at(7,'తీసేస్తే','take'),n36=at(7,'ముప్పై','thirty'),so=at(7,'అంటే','Right'),rng=at(7,'రేంజ్','range'),
 s8=st(8)-.05,n68=at(8,'అరవై','sixty'),n18=at(8,'పద్దెని','eighteen'),gap=at(8,'పది','ten'),s9=st(9)-.05,ret=at(9,'తిరిగిచ్చాక','refund'),n50=at(9,'యాభై','fifty'),inc2=at(9,'ఆదాయం','income'),pro=at(9,'లాభం','not'),
 s10=st(10)-.05,film=at(10,'రాజాసాబ్','The')-.08,g123=at(10,'నూట','hundred'),hit=at(10,'హిట్టా','Hit'),flop=at(10,'ఫ్లాపా','flop'),s11=st(11)-.03,sh70=at(11,'షేర్','about'),n70=at(11,'డెబ్బై','seventy'),b126=at(11,'నూట','hundred'),s12=st(12)-.05,val=at(12,'బిజినెస్','Valued'),n100=at(12,'వంద','hundred'),sh127=at(12,'షేర్','Share'),n127=at(12,'నూట','hundred',0 if TE else 1),
 s13=st(13)-.05,rts=at(13,'రైట్స్','Rights'),n15=at(13,'పదిహేను','fifteen'),sh110=at(13,'షేర్','Share'),n110=at(13,'నూట','hundred'),x7=at(13,'ఏడు','Seven'),s14=st(14)-.10,q100=at(14,'వంద','hundred'),isit=at(14,'హిట్టేనా','hit'),s15=st(15)-.05,post=at(15,'పోస్టర్','poster'),vid=at(15,'వీడియో','video'),q1=at(15,'ఎంతకి','What'),q2=at(15,'ఎంత',"What",1),s16=st(16),END=END,iv=IV)
A['q2']=[t for w,t in LN[15]['words'] if w in(('ఎంత',) if TE else ('What',))][-1];A['card0']=A['s12']+.06;A['card1']=max(A['val']+.30,A['card0']+3.0);json.dump(A,open(f'film/anchors3_{LG}.json','w'))
CRS=lambda n:f'₹{n} కోట్లు' if TE else f'₹{n} crore'
W2=CL+'03-war-2-telugu-trailer.mp4';RS=CL+'new/01-the-raja-saab-trailer.mp4';MS=CL+'new/02-mana-shankara-vara-prasad-garu-trailer.mp4';IR=CL+'new/03-irumudi-trailer.mp4';IVF=CL+'01-naga-vamsi-interview-29-42-30-13.mp4'
BOX={W2:(134,946),RS:(134,946),IR:(134,946),MS:(0,1012)}
def shot(f,s):y0,y1=BOX[f];return clip(f).raw(s)[y0:y1]
def cuts(f,lst,t):                                               # lst = (film time, source second, rate)
    c=lst[0]
    for x in lst:
        if t>=x[0]:c=x
    return shot(f,c[1]+(t-c[0])*c[2])
def cine(C,s,z,cy,lit=1.):                                       # a real hall; C plays on its screen. z 1.42 = your seat, 5.5 = inside the picture
    i=min(749,max(0,int(s*30)));a=clip(PX+'cin.mp4').raw((i+.5)/30);q=QC[i];c=q.mean(0);M=np.float32([[z,0,540-c[0]*z],[0,z,cy-c[1]*z]]);o=cv2.convertScaleAbs(warp(a,M),alpha=1.2);q=(q*z+[540-c[0]*z,cy-c[1]*z]).astype(np.float32);h,w=C.shape[:2];cw=min(w,int(h*2.3));ch=min(h,int(cw/2.3));C=C[(h-ch)//2:(h-ch)//2+ch,(w-cw)//2:(w-cw)//2+cw]
    P=cv2.getPerspectiveTransform(np.float32([(0,0),(cw,0),(cw,ch),(0,ch)]),q+(q-q.mean(0))*.012);p=cv2.warpPerspective(C,P,(W,H),flags=cv2.INTER_LINEAR if z<3 else cv2.INTER_CUBIC);m=cv2.warpPerspective(np.full((ch,cw),255,np.uint8),P,(W,H));hal=cv2.resize(cv2.GaussianBlur(cv2.resize(p,(W//8,H//8)),(0,0),18),(W,H));o=cv2.add(o,cv2.convertScaleAbs(hal,alpha=.42*max(0,1-(z-1.42)/2)))
    k=(m.astype(np.float32)/255)[...,None];return (o*(1-k)+grade(p,1.02*lit,1.02,1.07,1.05)*k).clip(0,255).astype(np.uint8)
SEAT,CYS=1.44,610
def seat(C,t,t0=None,fr=5.4,d=1.15,lit=1.):                       # starts inside the film, pulls back to your seat
    if t0 is None:return cine(C,(t*.9)%24,SEAT+.0,CYS,lit)
    u=cub(pr(t,t0,t0+d));u=u*u*(3-2*u);z=math.exp(lerp(math.log(fr),math.log(SEAT),u));return cine(C,(t*.9)%24,z,lerp(960,CYS,u),lit)
_fl=np.clip((np.arange(H)-850)/260,0,1)*np.clip((1560-np.arange(H))/200,0,1)
def floor(o,k=1.):return (o*(1-.72*k*_fl)[:,None,None]).astype(np.uint8)
def shade(o,k,y0,y1):g=np.zeros(H);g[:]=np.clip((np.arange(H)-y0)/120,0,1)*np.clip((y1-np.arange(H))/120,0,1);return (o*(1-k*g)[:,None,None]).astype(np.uint8)
# ---------------- the money meter
X0,BW,BY,BH=90,900,1100,92
def rr(c,x,y,w,h,r):
    if w<=0:return
    CTA.rrect(c,x,y,w,h,min(r,w/2,h/2))
def meter(o,mx,segs,al=1.,line=None,gap=None,ticks=None):         # segs (from,to,colour,dy,alpha)   line (value, progress)   gap (from,to,alpha)
    s=BW/mx
    def d(c):
        c.set_source_rgba(0,0,0,.45);rr(c,X0-10,BY-4,BW+20,BH+16,30);c.fill();c.set_source_rgb(.10,.10,.12);rr(c,X0-6,BY-6,BW+12,BH+12,28);c.fill();c.set_source_rgba(1,1,1,.16);c.set_line_width(2);rr(c,X0-6,BY-6,BW+12,BH+12,28);c.stroke()
        if gap and gap[2]>0:
            x0,x1=X0+gap[0]*s,X0+gap[1]*s;c.save();c.rectangle(x0,BY,x1-x0,BH);c.clip();c.set_source_rgba(*(v/255 for v in RED),.30*gap[2]);c.paint();c.set_source_rgba(*(v/255 for v in RED),.9*gap[2]);c.set_line_width(7)
            for x in range(int(x0)-BH,int(x1)+BH,26):c.move_to(x,BY+BH);c.line_to(x+BH,BY)
            c.stroke();c.restore()
        for a,b,col,dy,k in segs:
            if b-a<=0 or k<=0:continue
            x=X0+a*s;w=(b-a)*s;r,g,bl=(v/255 for v in col);c.save();c.translate(x+w/2,BY+BH/2+dy);c.rotate(-.0012*dy);c.translate(-(x+w/2),-(BY+BH/2))
            gr=cairo.LinearGradient(0,BY,0,BY+BH);gr.add_color_stop_rgba(0,min(1,r*1.12),min(1,g*1.12),min(1,bl*1.12),k);gr.add_color_stop_rgba(1,r*.80,g*.80,bl*.80,k);c.set_source(gr);rr(c,x+1,BY,w-2,BH,20);c.fill();c.set_source_rgba(1,1,1,.30*k);rr(c,x+10,BY+8,w-20,7,4);c.fill();c.restore()
        if line and line[1]>0:
            x=X0+line[0]*s;u=line[1];c.set_source_rgba(0,0,0,.6*u);c.rectangle(x-6,BY-30-60*(1-u),12,BH+74);c.fill();c.set_source_rgba(1,1,1,u);c.rectangle(x-3.5,BY-30-60*(1-u),7,BH+72);c.fill();c.move_to(x-18,BY-34-60*(1-u));c.line_to(x+18,BY-34-60*(1-u));c.line_to(x,BY-12-60*(1-u));c.close_path();c.fill()
    paint(o,d,880,1480,al)
def num(o,name,val,al=1.,col=CRE,right=None):                    # what the bar is now
    put(o,name,46,X0,BY-172,(226,220,208),al,'lm',700);put(o,val,TX(104,104),X0-2,BY-82,col,al,'lm',900)
def flag(o,mx,v,txt,al,col=CRE):
    x=X0+v*BW/mx;s=_w(txt,46);x=cl(x,X0+s/2,X0+BW-s/2);put(o,txt,46,x,BY+BH+78,col,al,'mm',800)
@functools.lru_cache(200)
def _w(s,px,w=800):b=font(px,w).getbbox(s);return b[2]-b[0]
def est(o,al=1.):put(o,TX('ట్రేడ్ అంచనాలు','Trade estimates'),30,540,1462,(190,186,178),.9*al,'mm',500)
def drop(t,a):u=pr(t,a,a+.75);return 210*u*u,1-pr(t,a+.35,a+.75)   # a slice falls out of the bar
def title(o,t,a,name,yr):
    k=pr(t,a,a+.12);x=cub(pr(t,a,a+.5));put(o,name,min(TX(92,88),int(TX(92,88)*960/max(960,_w(name,TX(92,88),900)))),540,230+30*(1-x),CRE,k,'mm',900);put(o,yr,42,540,312+30*(1-x),(232,226,214),k,'mm',600)
def chip(o,x,y,a,b,col,al=1.,hot=0.):
    wa,wb=_w(a,36,600),_w(b,46,900);w=wa+wb+74
    def d(c):c.set_source_rgba(.05,.05,.06,.86);rr(c,x-w/2,y-42,w,84,42);c.fill();c.set_source_rgba(*(v/255 for v in col),.55+.45*hot);c.set_line_width(3);rr(c,x-w/2,y-42,w,84,42);c.stroke()
    paint(o,d,int(y-50),int(y+50),al);put(o,a,36,x-w/2+28,y,(226,220,208),al,'lm',600,0);put(o,b,46,x+w/2-28,y,col,al,'rm',900,0)
def chips(o,t,al=1.):chip(o,285,150,TX('నాగవంశీ','Naga Vamsi'),'35–40',AMB,al);chip(o,815,150,TX('రిపోర్ట్','Report'),'43',CRE,al)
def button(o,x,y,txt,col,al,on=0.,sc=1.):
    w,h=max(390*sc,_w(txt,int(64*sc),900)+110*sc),126*sc
    def d(c):
        r,g,b=(v/255 for v in col);c.set_source_rgba(0,0,0,.45);rr(c,x-w/2+4,y-h/2+10,w,h,h/2);c.fill();c.set_source_rgba(.07+(r-.07)*on,.07+(g-.07)*on,.08+(b-.08)*on,.96);rr(c,x-w/2,y-h/2,w,h,h/2);c.fill();c.set_source_rgba(r,g,b,1);c.set_line_width(5);rr(c,x-w/2,y-h/2,w,h,h/2);c.stroke()
    paint(o,d,int(y-90),int(y+90),al);put(o,txt,int(64*sc),x,y-2,tuple(int(lerp(v,18,on)) for v in col),al,'mm',900,.0 if on else .5)
def tick(c,x,y,s,ok,k=1.):
    c.set_line_width(7*s);c.set_line_cap(1);c.set_line_join(1)
    if ok:c.set_source_rgba(*(v/255 for v in GRN),k);c.move_to(x-15*s,y);c.line_to(x-4*s,y+12*s);c.line_to(x+17*s,y-13*s)
    else:c.set_source_rgba(*(v/255 for v in RED),k);c.move_to(x-13*s,y-13*s);c.line_to(x+13*s,y+13*s);c.move_to(x+13*s,y-13*s);c.line_to(x-13*s,y+13*s)
    c.stroke()
# ---------------- the interview
IVC=clip(IVF)
def talk(s,z=1.,hold=False):
    f=IVC.raw(min(18.14,max(12.42,12.32+s)));h,w=f.shape[:2];k=1920/h*1.02*z;cx=.515;o=cv2.warpAffine(f,np.float32([[k,0,540-cx*w*k],[0,k,-20-380*(z-1)]]),(W,H),flags=cv2.INTER_CUBIC);o=cv2.addWeighted(o,1.35,cv2.GaussianBlur(o,(0,0),3),-.35,0);return grade(o,.98,1.,1.06,1.06)
def wide(s,x=760,z=.74):                                         # the same moment, wide enough to see all of him
    f=IVC.raw(min(18.14,max(12.42,12.32+s)));h,w=f.shape[:2];o=cv2.warpAffine(f,np.float32([[z,0,x-.515*w*z],[0,z,-58]]),(W,760),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE);return grade(o,.98,1.,1.06,1.06)
SUB=[(0.,1.62,TX('కొన్నది 68 కోట్లు','Bought for ₹68 crore')),(1.62,3.8,TX('35–40 కోట్లు షేర్ చేసింది','It made a ₹35–40 crore share')),(3.8,6.25,TX('18 కోట్లు వెనక్కి ఇచ్చారు','They gave back ₹18 crore'))]
def interview(t):
    z=1+.035*pr(t,0,1.62)+(.07 if t>=1.9 else 0)+.02*pr(t,1.9,3.8)-(.05 if t>=4.7 else 0);o=talk(t,z);o=shade(o,.62,1180,2200);o=shade(o,.35,-400,330)
    put(o,TX('వార్ 2 గురించి నాగవంశీ','Naga Vamsi on War 2'),TX(60,58),540,190,CRE,1,'mm',900);put(o,TX('ఇంటర్వ్యూ: greatandhra','Interview: greatandhra'),30,540,256,(206,202,194),1,'mm',500)
    for x,y,q in SUB:
        if x<=t<y:put(o,q,TX(76,70),540,1500,AMB,1 if x==0 else pr(t,x,x+.1),'mm',900)
    return o
# ---------------- ticket
exec(open('film/film2.py').read().split('# ---------------- one ticket')[1].split('\n',1)[1].split('# ---------------- the flex banner')[0].replace('Y(100-15.25)','int(1920*.1525)'))
# ---------------- THE REVEAL: 43 loses its GST
BF=lambda px:font(px,900,True)
@functools.lru_cache(400)
def big(s,px):
    f=BF(px);b=f.getbbox(s);m=Image.new('L',(b[2]-b[0]+40,b[3]-b[1]+40));ImageDraw.Draw(m).text((20-b[0],20-b[1]),s,font=f,fill=255);return np.asarray(m,np.float32)/255
@functools.lru_cache(2)
def paper():                                                    # one line of the report, as printed on the site, with its small print
    w,h=1000,420;r=np.random.default_rng(5);a=np.full((h,w,3),(232,240,244),np.float32)+cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),1.1)[...,None]*6;k=3;p=Image.fromarray(cv2.resize(a.clip(0,255).astype(np.uint8),(w*k,h*k))[...,::-1].copy());d=ImageDraw.Draw(p);ink=(34,32,36)
    d.text((60*k,80*k),'T2BLive  ·  War 2',font=font(34*k,600,True),fill=(120,112,106),anchor='lm');d.line((60*k,125*k,940*k,125*k),fill=(180,174,166),width=2*k);d.text((60*k,210*k),'AP-TG Total',font=font(52*k,700,True),fill=ink,anchor='lm');d.text((940*k,210*k),'₹43.00 Cr',font=font(72*k,900,True),fill=ink,anchor='rm');d.text((940*k,300*k),'(INC GST)',font=font(26*k,600,True),fill=(96,90,88),anchor='rm');return np.asarray(p)[...,::-1].copy()
RNG=np.random.default_rng(11);PV=RNG.normal(0,1,(2600,4)).astype(np.float32)
def stamp_(o,m,x,y,col,al=1.,glow=0.):                            # a mask drawn in a colour, centred at x,y
    h,w=m.shape;x0,y0=int(x-w/2),int(y-h/2);a,b,c,d=max(0,y0),min(H,y0+h),max(0,x0),min(W,x0+w)
    if b<=a or d<=c:return
    k=m[a-y0:b-y0,c-x0:d-x0][...,None]*al;r=o[a:b,c:d].astype(np.float32);o[a:b,c:d]=(r*(1-k)+np.array(col[::-1],np.float32)*k).astype(np.uint8)
def halo(o,x,y,rx,ry,k,col):glow(o,x,y,rx,ry,k,tuple(col[::-1]))
def reveal(t):
    a=A;yy=760;PXN=560
    b=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(cuts(W2,[(a['s7'],124.3,.35)],min(t,a['s7']+4)),(W//4,H//4)),(0,0),9),(W,H)),alpha=.13);o=b
    u=cub(pr(t,a['s7'],a['s7']+.55));z=io(pr(t,a['small']-.45,a['small']+.15));back=cub(pr(t,a['incg']+.45,a['incg']+.95))
    if t<a['incg']+.95 and z>0:                                  # the small print
        zz=io(pr(t,a['small']+.05,a['inc']-.10));sc=lerp(1.0,3.0,zz)*lerp(1,1.02,pr(t,a['inc'],a['incg']+.5));P=paper();k=3;fx,fy=lerp(500,862,zz),lerp(210,300,zz);M=np.float32([[sc/k,0,540-fx*sc],[0,sc/k,yy-fy*sc+700*(1-cub(z))]]);al=1-back
        im=cv2.warpAffine(P,M,(W,H),flags=cv2.INTER_AREA);m=cv2.warpAffine(np.full(P.shape[:2],255,np.uint8),M,(W,H));hp=pr(t,a['inc']-.02,a['inc']+.42)
        if hp>0:                                                  # a marker stroke under the three letters that matter
            x0,x1=(812-fx)*sc+540,(948-fx)*sc+540;y0,y1=(281-fy)*sc+yy,(319-fy)*sc+yy;xe=int(lerp(x0,x1,cub(hp)));r=im[int(y0):int(y1),int(x0):xe].astype(np.float32);im[int(y0):int(y1),int(x0):xe]=(r*np.array((40,178,255))/255).astype(np.uint8)
        kk=(m.astype(np.float32)/255*al)[...,None];sh=cv2.resize(cv2.GaussianBlur(cv2.resize(m,(W//4,H//4)),(0,0),10),(W,H)).astype(np.float32)/255*.5*al;o=(o*(1-sh[...,None])*(1-kk)+im*kk).astype(np.uint8);put(o,TX('చిన్న అక్షరాల్లో...','in the small print...'),48,540,360,CRE,z*al*(1-zz),'mm',700)
    if t<a['small']+.15 or t>=a['incg']+.45:
        so=cub(pr(t,a['so'],a['so']+.55));roll=pr(t,a['n36']-.62,a['n36']+.12);roll=roll*roll*(3-2*roll);v=lerp(43,36.44,roll);p=int(lerp(lerp(PXN,400,min(1,roll*8)*min(1,(1-roll)*8)),300,so));cy=lerp(yy,560,so);al=(1-z) if t<a['small']+.2 else back
        cx=540;sc=lerp(.35,1,u);p=max(40,int(p*sc)//4*4);cx=lerp(815,540,u);cy=lerp(150,cy,u) if t<a['small']+.2 else cy
        s='43' if roll<=0 else (f'{v:.1f}' if roll<1 else '36');hot=pr(t,a['n36']+.08,a['n36']+.20);col=tuple(int(lerp(x,y,hot)) for x,y in zip(CRE,AMB));m=big(s,p);cut=pr(t,a['pct']-.05,a['pct']+.35)
        if hot>0:halo(o,540,cy,520,300,.50*hot*(1-.5*pr(t,a['n36']+.2,a['n36']+.9)),AMB)
        stamp_(o,m,cx,cy,col,al)
        H0=m.shape[0]-40;top=int(20+H0*.1525)
        if t>=a['incg']+.45 and roll<=0 and cut>0:                # 18 parts in every 118 are tax: the top slice of the number turns
            n=m.copy();lv=int(lerp(20,top,cut));n[lv:]=0;stamp_(o,n,cx,cy,GST,1);put(o,TX('GST 18% అనుకుంటే','if GST is 18%'),TX(58,54),540,cy-H0/2-90,GST,cut,'mm',800)
        w=pr(t,a['n36']-.62,a['n36']+.75)
        if 0<w<1:                                                 # and leaves as sparks
            n=big('43',PXN);hh=n.shape[0]-40;ys,xs=np.where(n[:int(20+hh*.1525)]>.5);i=(np.abs(PV[:,0])*99991).astype(int)%len(xs);x=540-n.shape[1]/2+xs[i]+w*w*(260+PV[:,1]*330);y=yy-n.shape[0]/2+ys[i]-w*(210+np.abs(PV[:,2])*300)+w*w*170+PV[:,3]*26*w;q=np.zeros((H//2,W//2),np.float32)
            xi=(x/2).astype(int);yi=(y/2).astype(int);ok=(xi>1)&(xi<W//2-2)&(yi>1)&(yi<H//2-2);np.add.at(q,(yi[ok],xi[ok]),1.5);q=cv2.GaussianBlur(q,(0,0),1.1)*2.2+cv2.GaussianBlur(q,(0,0),5)*2.4;q=np.clip(q*(1-w)**1.1,0,1);q=cv2.resize(q,(W,H))[...,None];o=(o*(1-q)+np.array(GST[::-1])*q).clip(0,255).astype(np.uint8);put(o,TX('GST  ₹6.6 కోట్లు','GST  ₹6.6 crore'),TX(64,62),lerp(540,620,w),yy-380-130*w,GST,1-pr(t,a['n36']+.15,a['n36']+.7),'mm',900)
        if t>=a['n36']+.05:put(o,TX('మా అంచనా:  43 ÷ 1.18 = 36.4','Our estimate:  43 ÷ 1.18 = 36.4'),TX(46,44),540,cy+p*.36+88,(232,226,214),pr(t,a['n36']+.1,a['n36']+.3),'mm',700)
        elif t<a['small']+.2 or t<a['pct']:put(o,TX('ట్రేడ్ రిపోర్ట్' if t<a['small']+.2 else 'GSTతో కలిపి','trade report' if t<a['small']+.2 else 'including GST'),54,540,cy+p*.36+96,(232,226,214),al*u,'mm',700)
        if so>0:                                                  # does it fall inside what he said?
            lo,hi=32.,45.;X=lambda q:110+860*(q-lo)/(hi-lo);ry=1120;lk=pr(t,a['rng']-.05,a['rng']+.12);mv=io(pr(t,a['so']+.15,a['rng']));px_=X(lerp(43,36.44,mv))
            def d(c):
                c.set_source_rgba(1,1,1,.16*so);rr(c,110,ry-10,860,20,10);c.fill();r,g,bb=(q/255 for q in AMB);c.set_source_rgba(r,g,bb,(.30+.55*lk)*so);rr(c,X(35),ry-46,X(40)-X(35),92,22);c.fill();c.set_source_rgba(r,g,bb,so);c.set_line_width(4);rr(c,X(35),ry-46,X(40)-X(35),92,22);c.stroke()
                c.set_source_rgba(0,0,0,.5*so);c.arc(px_,ry+4,30,0,7);c.fill();c.set_source_rgba(1,1,1,so);c.arc(px_,ry,26+10*math.sin(PI*lk),0,7);c.fill();c.set_source_rgba(.05,.05,.06,so);c.arc(px_,ry,9,0,7);c.fill()
                c.set_source_rgba(1,1,1,.5*so);c.set_line_width(3);c.set_dash([8,8]);c.move_to(X(43),ry-40);c.line_to(X(43),ry+40);c.stroke()
            if lk>0:halo(o,X(37.5),ry,420,170,.55*math.exp(-(t-a['rng'])*1.6),AMB)
            paint(o,d,ry-120,ry+120);put(o,'35',48,X(35),ry-88,AMB,so,'mm',900);put(o,'40',48,X(40),ry-88,AMB,so,'mm',900);put(o,'43',44,X(43),ry-88,(206,200,190),so,'mm',800);put(o,TX('నాగవంశీ చెప్పిన రేంజ్','the range Naga Vamsi gave'),TX(52,48),540,ry+112,AMB if lk>0 else CRE,so,'mm',800)
    return o
# ---------------- a chat on a real phone
POS=[(50,235,470,610),(540,880,310,551),(250,1460,600,118),(250,1600,600,118)]
@functools.lru_cache(8)
def ui(n):
    w,h=900,1950;p=Image.new('RGB',(w,h),(18,24,28));d=ImageDraw.Draw(p);d.rectangle((0,0,w,196),fill=(30,40,46));d.ellipse((40,98,120,178),fill=(214,140,34));d.text((80,137),TX('ఫ్రెం','F'),font=font(TX(30,50),800),fill=(20,20,22),anchor='mm');d.text((142,139),TX('ఫ్రెండ్','Friend'),font=font(50,700),fill=(240,238,232),anchor='lm')
    def im(b,a,c):
        x,y,ww,hh=b;m=Image.new('L',(ww,hh));ImageDraw.Draw(m).rounded_rectangle((0,0,ww-1,hh-1),30,fill=255);d.rounded_rectangle((x-12,y-12,x+ww+12,y+hh+12),38,fill=c);p.paste(Image.fromarray(a[...,::-1].copy()),(x,y),m)
    if n>=1:P=poster();x,y,ww,hh=POS[0];k=900/ww;im(POS[0],cv2.resize(P[250:250+int(hh*k)],(ww,hh),interpolation=cv2.INTER_AREA),(40,52,58))
    if n>=2:
        x,y,ww,hh=POS[1];im(POS[1],cv2.resize(interview(0.),(ww,hh),interpolation=cv2.INTER_AREA),(22,92,74));d=ImageDraw.Draw(p)
    for i,q in enumerate((TX('ఎంతకి కొన్నారు?','What did they pay?'),TX('ఎంత షేర్ వచ్చింది?','What share came back?'))):
        if n>=3+i:x,y,ww,hh=POS[2+i];d.rounded_rectangle((x,y,x+ww,y+hh),36,fill=(22,92,74));d.text((x+ww/2,y+hh/2-2),q,font=font(TX(56,52),800),fill=(250,248,242),anchor='mm')
    return np.asarray(p)[...,::-1].copy()
def phone2(t,s,U,z,cx,cy,end=0.):
    n=int(s*50);Q=np.mean([quad(max(0,min(395,n+k))) for k in(-6,-3,0,3,6)],0);a=clip('7657446.mp4').raw((n+.5)/50);e=Q[1]-Q[0]+Q[2]-Q[3];ang=math.degrees(math.atan2(e[1],e[0]));c=Q.mean(0);tw=np.linalg.norm(Q[1]-Q[0])/900
    if end>0:                                                    # fly into the video that was just sent: it is this video's first frame
        x,y,ww,hh=POS[1];PT=cv2.getPerspectiveTransform(np.float32([(0,0),(900,0),(900,1950),(0,1950)]),Q.astype(np.float32));q=PT@np.array([x+ww/2,y+hh/2,1]);q=q[:2]/q[2];zE=1080/(ww*tw)*1.0;z=math.exp(lerp(math.log(z),math.log(zE),end));c0=c;r=math.radians(-ang);R0=lambda v:np.array([math.cos(-r)*0+math.cos(r)*v[0]-math.sin(r)*v[1],math.sin(r)*v[0]+math.cos(r)*v[1]])
        off=R0(q-c)*z;k=end**.55;tgt=np.array([lerp(cx+off[0],540,k),lerp(cy+off[1],960,k)]);cx,cy=tgt-off
    R=cv2.getRotationMatrix2D((float(c[0]),float(c[1])),ang,z);R[:,2]+=(cx-c[0],cy-c[1]);o=cv2.warpAffine(a,R,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT);b=o.astype(np.float32);k=np.clip((b[...,1]-np.maximum(b[...,0],b[...,2])-8)/34,0,1);k=cv2.GaussianBlur(k,(0,0),1.1)[...,None];q=(np.c_[Q,np.ones(4)]@R.T).astype(np.float32);HM=cv2.getPerspectiveTransform(np.float32([(0,0),(900,0),(900,1950),(0,1950)]),q);p=cv2.warpPerspective(U,HM,(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
    if end>0:
        x,y,ww,hh=POS[1];v=HM@np.array([(x,x+ww,x+ww,x),(y,y,y+hh,y+hh),(1,1,1,1)],float);v=(v[:2]/v[2]).T.astype(np.float32);tg=np.float32([(0,0),(W,0),(W,H),(0,H)]);e3=max(0,(end-.7)/.3);v=v*(1-e3)+tg*e3;F0=interview(0.);f=cv2.warpPerspective(F0,cv2.getPerspectiveTransform(tg,v),(W,H),flags=cv2.INTER_LINEAR);mm=cv2.warpPerspective(np.full((H,W),255,np.uint8),cv2.getPerspectiveTransform(tg,v),(W,H));mm=(mm.astype(np.float32)/255)[...,None];p=p*(1-mm)+f*mm;k=np.maximum(k,mm*pr(end,.25,.5)) if end<.999 else np.ones_like(k)
        if end>=.999:return F0
    b[...,1]=np.minimum(b[...,1],np.maximum(b[...,0],b[...,2])+6);b=b*np.array([.46,.48,.54]);r=np.hypot((_x/(W/4)-.5),(_y/(H/4)-.42)*1.4);gl=cv2.resize(.30+.85*np.exp(-(r/.42)**2),(W,H))[...,None];return (b*gl*(1-k)+p*k).clip(0,255).astype(np.uint8)
# ---------------- four films on one page
ROWS=[(W2,49.6,TX('వార్ 2','War 2'),64,36,68),(RS,25.3,TX('రాజాసాబ్','The Raja Saab'),123,70,126),(MS,31.1,TX('మన శంకర వరప్రసాద్ గారు','Mana Shankara Vara Prasad Garu'),231,127,100),(IR,115.4,TX('ఇరుముడి','Irumudi'),208,110,15)]
@functools.lru_cache(1)
def thumbs():return [cv2.resize(shot(f,s)[:,(400 if f!=W2 else 700):(400 if f!=W2 else 700)+1080],(296,222),interpolation=cv2.INTER_AREA) if 0 else cv2.resize(shot(f,s)[:,480:1440] if f!=W2 else shot(f,s)[:,620:1580],(262,222),interpolation=cv2.INTER_AREA) for f,s,*_ in ROWS]
def board(t,t0):
    o=np.zeros((H,W,3),np.uint8);o[:]=(20,16,15);halo(o,540,300,700,420,.10,AMB);a=A;put(o,TX('₹100 కోట్లు = హిట్?','₹100 crore = hit?'),TX(104,104),540,235,AMB,pr(t,t0,t0+.12),'mm',900)
    for i,(f,s,nm,g,sh,pc) in enumerate(ROWS):
        k=cub(pr(t,t0+.10+i*.13,t0+.45+i*.13))
        if k<=0:continue
        y=int(400+i*262+60*(1-k));im=thumbs()[i];r=o[y:y+222,60:322].astype(np.float32);m=np.zeros((222,262),np.uint8);cv2.rectangle(m,(16,0),(245,221),255,-1);cv2.rectangle(m,(0,16),(261,205),255,-1);[cv2.circle(m,c,16,255,-1,cv2.LINE_AA) for c in((16,16),(245,16),(16,205),(245,205))];m=(m/255.*k)[...,None];o[y:y+222,60:322]=(r*(1-m)+im*m).astype(np.uint8)
        s_=640/135.;ok=sh>=pc;fs=TX(46,46) if _w(nm,46)<620 else 36;put(o,nm,fs,356,y+30,CRE,k,'lm',800,0);put(o,TX(f'గ్రాస్ ₹{g}',f'Gross ₹{g}'),36,356,y+84,(206,200,190),k,'lm',600,0);put(o,TX(f'షేర్ ₹{sh}',f'Share ₹{sh}'),40,1010,y+84,GRN if ok else RED,k,'rm',900,0)
        def d(c):
            c.set_source_rgba(1,1,1,.10);rr(c,356,y+122,654,50,14);c.fill();c.set_source_rgb(*(v/255 for v in (GRN if ok else RED)));rr(c,356,y+122,sh*s_*cub(pr(t,t0+.35+i*.13,t0+.95+i*.13)),50,14);c.fill();c.set_source_rgb(1,1,1);c.rectangle(356+pc*s_-3,y+110,6,74);c.fill()
        paint(o,d,y+100,y+200,k);tx=TX(f'ధర ₹{pc}',f'Price ₹{pc}');hw=_w(tx,30,600)/2;put(o,tx,30,cl(356+pc*s_,356+hw,1010-hw),y+204,(226,222,214),k,'mm',600,0)
    put(o,TX('ట్రేడ్ అంచనాలు. షేర్: GST తీసేసి మా లెక్క.','Trade estimates. Share: our sum, GST removed.'),30,540,1448,(176,172,166),1,'mm',500,0);return o
# ---------------- the film
def frame(t,cap=True):
    a=A
    if t<IV+.02:o=interview(t)
    elif t<a['s4']:
        s=IV-.03;z=1.0+.05*pr(t,IV,a['but'])
        if t<a['but']:
            o=shade(talk(s,z*1.03),.70,900,2200);put(o,TX('నాగవంశీ లెక్క','Naga Vamsi says'),54,540,1120,CRE,pr(t,IV+.1,IV+.3),'mm',700);put(o,'35–40',230,540,1290,AMB,pr(t,a['n35']-.05,a['n35']+.12),'mm',900);put(o,TX('కోట్ల షేర్','crore share'),50,540,1430,CRE,pr(t,a['n35']+.1,a['n35']+.3),'mm',700)
        else:
            u=cub(pr(t,a['but'],a['but']+.35));T0=talk(s,1.0);o=T0.copy();yb=int(lerp(1920,760,u));o[:760]=mix(shade(talk(s,z*1.03),.70,900,2200)[:760],wide(s,760+12*(t-a['but'])),u);B=cuts(W2,[(a['but'],92.2,.8),(a['but']+1.9,82.6,.6),(a['but']+4.6,124.4,.5)],t);B=grade(cv2.resize(B[:,500:1300] if 0 else B[:,420:1184],(1080,1160),interpolation=cv2.INTER_CUBIC),.42,1.02,.9,1.05);o[yb:]=B[:1920-yb];o[yb-4:yb+4]=(200,220,240)
            g=np.clip((np.arange(760)-360)/330,0,1)[:,None,None]*.60*u;o[:760]=(o[:760]*(1-g)).astype(np.uint8);h1=.5+.5*math.sin((t-a['s3'])*9) if t>=a['s3'] and t<a['tick'] else 0
            put(o,TX('నాగవంశీ','Naga Vamsi'),46,70,505,CRE,u,'lm',700);put(o,'35–40',TX(170,170),64,612,AMB,u,'lm',900);k=pr(t,a['n43']-.04,a['n43']+.08);put(o,TX('ట్రేడ్ రిపోర్ట్','Trade report'),54,540,930,CRE,pr(t,a['but']+.25,a['but']+.45),'mm',700)
            if k>0:sc=1+.5*(1-cub(pr(t,a['n43']-.04,a['n43']+.25)));halo(o,540,1130,420,240,.35*math.exp(-(t-a['n43'])*3),(255,255,255));stamp_(o,big('43',int(330*sc)//4*4),540,1130,CRE,k)
            put(o,TX('కోట్లు','crore'),54,540,1330,CRE,k,'mm',700)
            if t>=a['s3']:o=(o*(1-.25*(1-h1)*(t<a['tick']))).astype(np.uint8) if 0 else o;button(o,540,760,TX('ఎవరిది కరెక్ట్?','Who is right?'),(246,243,236),pr(t,a['s3'],a['s3']+.15)*(1-pr(t,a['tick'],a['tick']+.1)),1,TX(.92,.92))
            if t>=a['tick']:                                      # your ticket
                v=cub(pr(t,a['tick'],a['tick']+.5));bg=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(o,(W//4,H//4)),(0,0),5),(W,H)),alpha=.35);o=mix(o,bg,pr(t,a['tick'],a['tick']+.3));im,m=ticket(False);e=pr(t,a['s4']-.42,a['s4']);e=e*e;z2=(.50+.02*(t-a['tick']))*(1+4.2*e);an=math.radians(lerp(-24,-5,v));c_,s_=math.cos(an)*z2,math.sin(an)*z2;fx,fy=540,lerp(960,1010,e);M=np.float32([[c_,-s_,540-c_*fx+s_*fy],[s_,c_,lerp(1700,720,v)-s_*fx-c_*fy]]);o=lay(o,im,m,M)
    elif t<a['s7']:
        C=cuts(W2,[(a['s4'],91.0,.9),(a['s4']+2.,93.0,.9),(a['s4']+3.9,48.55,.8),(a['gst']-.1,97.7,.5),(a['gst']+.9,82.5,.7),(a['s6'],124.3,.55),(a['the']+1.6,143.1,.3),(a['buy']-.1,49.4,.45)],t);o=floor(seat(C,t,a['s4'],5.0,1.0));k=pr(t,a['s4']+.75,a['s4']+1.0);chips(o,t,k);mx=72
        v=64*io(pr(t,a['s4']+.9,a['n64']+.25));g=a['n10']-.12;th=a['the']+.05;S_=[]
        if t<a['gst']:S_=[(0,v,CRE,0,1)];num(o,TX('గ్రాస్','Gross') if t>=a['gross']-.05 else TX('టికెట్ల మీద వచ్చింది','Ticket sales'),CRS(int(round(v))),k)
        else:
            dy,da=drop(t,g);S_=[(0,54,CRE,0,1),(54,64,GST,dy if t>=g else 0,da)];nt=t>=a['net']-.04
            if t<th:num(o,TX('నెట్','Net') if nt else TX('GST పోయాక','After GST') if t>=g+.3 else TX('గ్రాస్','Gross'),CRS(54 if t>=g+.3 else 64));put(o,TX('GST ₹10 కోట్లు','GST ₹10 crore') if t>=g else 'GST',52,990,BY+BH+84,GST,pr(t,a['gst'],a['gst']+.12)*(1-pr(t,th-.2,th)),'rm',900)
            else:
                dy,da=drop(t,th+.45);f=pr(t,a['buy'],a['share']);w=.55+.45*math.sin(t*7);S_=[(0,36,tuple(int(lerp(x,y,f)) for x,y in zip(CRE,AMB)),0,1)]+([(36,54,THE,dy,da)] if t<th+1.25 else [])+([(36,43,AMB,0,.22+.3*w)] if t>=th+.9 else []);num(o,TX('షేర్','Share') if t>=a['share']-.05 else TX('నెట్','Net') if t<th+.5 else TX('కొన్నవాళ్లకి వచ్చేది','Reaches the buyer'),CRS(54) if t<th+.5 else '₹ ?',1,AMB if t>=a['share']-.05 else CRE);put(o,TX('థియేటర్ల వాటా','Theatres’ cut'),52,990,BY+BH+84,THE,pr(t,th,th+.12)*(1-pr(t,a['buy']-.2,a['buy'])),'rm',900)
        meter(o,mx,S_,k);est(o,k)
    elif t<a['s8']:
        o=reveal(t);k=pr(t,a['s7'],a['s7']+.18)
        if k<1:
            C=cuts(W2,[(a['buy']-.1,49.4,.45)],t);o=mix(floor(seat(C,t)),o,k)
        if t>a['s8']-.15:o=cv2.convertScaleAbs(o,alpha=1-.6*pr(t,a['s8']-.15,a['s8']))
    elif t<a['s10']:
        mx=72;lx=pr(t,a['n68']-.1,a['n68']+.12)
        if t<a['s9']:
            C=cuts(W2,[(a['s8'],48.55,.55),(a['n68']+.5,82.6,.55),(a['gap']-1.2,124.4,.5)],t);o=floor(seat(C,t));f=35*cub(pr(t,a['s8'],a['s8']+.5));r=io(pr(t,a['n18']+.25,a['n18']+.9));num(o,TX('వార్ 2 షేర్','War 2 share') if t<a['gap']-.1 else TX('ఈ లెక్కల ప్రకారం తేడా','Gap, by these figures'),TX('₹35–40 కోట్లు','₹35–40 crore') if t<a['gap']-.1 else TX('₹10–15 కోట్లు','₹10–15 crore'),1,AMB if t<a['gap']-.1 else RED)
            meter(o,mx,[(0,f,AMB,0,1),(f,f*40/35,AMB,0,.45),(40*f/35,40*f/35+18*r,GRN,0,1)],1,(68,lx),(58,68,pr(t,a['gap']-.15,a['gap']+.1)));flag(o,mx,68,TX('కొన్న ధర ₹68','Paid ₹68'),lx);put(o,TX('వెనక్కి ₹18','Returned ₹18'),46,X0+440,BY+BH+78,GRN,pr(t,a['n18']+.3,a['n18']+.5),'mm',800)
        else:
            b=a['s9'];C=cuts(W2,[(b,.5,.30),(a['ret'],151.0,.35),(a['inc2']-.3,151.9,.05)],t);o=floor(seat(C,t));r=a['ret']+.25;dy,da=drop(t,r+.2);f=68*cub(pr(t,b+.1,b+.7));num(o,TX('నిర్మాతకి · తెలుగు హక్కులు','To the producer · Telugu rights'),CRS(50 if t>=r+.45 else 68));meter(o,mx,[(0,min(f,50),CRE,0,1),(50,f,GRN if t>=r else CRE,dy if t>=r+.2 else 0,da if t>=r+.2 else 1)]);put(o,TX('తిరిగిచ్చింది ₹18','Given back ₹18'),48,990,BY+BH+84,GRN,pr(t,r,r+.15)*(1-pr(t,a['n50']-.1,a['n50']+.1)),'rm',800)
            for q,x,tx,ok in((a['inc2'],290,TX('ఆదాయం','Income'),True),(a['pro'],770,TX('లాభం','Profit'),False)):
                k=pr(t,q-.04,q+.1)
                if k>0:
                    put(o,tx,64,x,BY+BH+104,CRE if ok else (200,194,186),k,'mm',900);paint(o,lambda c:tick(c,x-_w(tx,64,900)/2-48,BY+BH+104,1.5,ok,k),BY+BH+40,BY+BH+170)
        est(o)
    elif t<a['s12']:
        b=a['s10'];mx=240
        if t<a['film']:C=cuts(W2,[(a['s9'],151.9,.05)],t);o=seat(C,t,lit=1-.7*pr(t,b,b+.4));put(o,TX('ఇప్పుడు మీ వంతు','Your turn'),TX(112,112),540,1060,AMB,pr(t,b,b+.15),'mm',900)
        else:
            sl=a['flop']+.35;C=cuts(RS,[(a['film'],17.6,.5),(a['film']+.7,24.6,.6),(a['g123']-.1,125.0,.55),(a['hit']-.05,149.3,.25),(a['s11'],27.0,.6),(a['sh70']+.3,139.7,.5),(a['b126']-.05,183.0,.25)],t);o=floor(seat(C,t,a['film'],5.4,1.1));title(o,t,a['film']+.10,TX('రాజాసాబ్','The Raja Saab'),TX('సంక్రాంతి 2026','Sankranti 2026'));k=pr(t,a['film']+.75,a['film']+1.);v=123.55*io(pr(t,a['film']+.8,a['g123']+.6))
            if t<a['s11']:
                num(o,TX('గ్రాస్ · తెలుగు రాష్ట్రాలు','Gross · Telugu states'),CRS(f'{int(v)}'+('+' if v>=123.4 else '')),k);meter(o,mx,[(0,v,CRE,0,1)],k);p=pr(t,a['hit']-.05,a['hit']+.1);q=pr(t,a['flop']-.05,a['flop']+.1);w=.5+.5*math.sin((t-a['flop'])*6.5);button(o,282,1318,TX('హిట్','HIT'),GRN,p,0,1+.03*w*(t>sl));button(o,798,1318,TX('ఫ్లాప్','FLOP'),RED,q,0,1+.03*(1-w)*(t>sl))
                if t>=sl:
                    u=pr(t,sl,a['s11']-.05)
                    def d(c):c.set_line_width(12);c.set_source_rgba(1,1,1,.18);c.arc(540,1318,46,0,7);c.stroke();c.set_source_rgb(1,.70,.14);c.arc(540,1318,46,-PI/2,-PI/2+2*PI*(1-u));c.stroke()
                    paint(o,d,1250,1390);put(o,str(2-int(min(1.99,(t-sl)/max(.1,(a['s11']-.05-sl))*2))),50,540,1317,CRE,1,'mm',900)
            else:
                g=a['s11']+.30;th=a['sh70']-.05;d1,a1=drop(t,g);d2,a2=drop(t,th);done=t>=a['n70']-.35;S_=[(0,70,AMB if done else CRE,0,1),(70,104.7,THE if t>=th-.15 else CRE,d2 if t>=th else 0,a2),(104.7,123.55,GST,d1 if t>=g else 0,a1)];lk=pr(t,a['b126']-.05,a['b126']+.18);gp=pr(t,a['b126']+.35,a['b126']+.6)
                num(o,TX('షేర్ · మా అంచనా','Share · our estimate') if done else TX('గ్రాస్','Gross') if t<g+.3 else TX('నెట్','Net'),CRS('70') if done else CRS(123 if t<g+.3 else 105),1,AMB if done else CRE);meter(o,mx,S_,1,(126,lk),(70,126,gp));put(o,'GST',52,X0+430,BY+BH+84,GST,pr(t,g,g+.1)*(1-pr(t,th,th+.15)),'mm',900);put(o,TX('థియేటర్లు','Theatres'),52,X0+350,BY+BH+84,THE,pr(t,th,th+.1)*(1-pr(t,th+.7,th+.9)),'mm',900);flag(o,mx,126,TX('బిజినెస్ అంచనా ₹126','Rights value ₹126'),lk);k=pr(t,a['b126']+.45,a['b126']+.6);button(o,540,1372,TX('ఫ్లాప్','FLOP'),RED,k,1,.78);est(o)
            if t<a['s11']:est(o,k*(1-pr(t,a['hit'],a['hit']+.1))*0)
    elif t<a['s13']:
        b=a['s12'];mx=240;C=cuts(MS,[(b,30.6,.6),(b+1.1,50.4,.5),(b+2.2,135.2,.6),(a['val']+.3,130.6,.5),(a['sh127']-.05,144.9,.55)],t);o=floor(seat(C,t,b,5.2,1.2),pr(t,a['card1']-.2,a['card1']+.1));title(o,t,b+.10,TX('మన శంకర వరప్రసాద్ గారు','Mana Shankara Vara Prasad Garu') if TE else 'Mana Shankara Vara',TX('అదే సంక్రాంతి','Prasad Garu · same Sankranti'))
        if t<a['card1']+.05:paint(o,lambda c:CTA.draw(c,t,a['card0'],PLAT,LG,1130,a['card1']-.28),900,1420)
        else:
            k=pr(t,a['card1'],a['card1']+.15);lk=pr(t,a['n100']-.3,a['n100']);v=127*cub(pr(t,a['sh127'],a['n127']+.55));num(o,TX('షేర్ · మా అంచనా','Share · our estimate') if v>0 else TX('బిజినెస్ అంచనా','Rights value, estimated'),CRS(f'{int(round(v))}') if v>0 else CRS(100),k,AMB if v>0 else CRE);meter(o,mx,[(0,min(v,100),AMB,0,1),(100,v,GRN,0,1)],k,(100,lk));flag(o,mx,100,TX('బిజినెస్ ₹100','Value ₹100'),lk if v>0 else 0);est(o,k)
            if v>=100:button(o,540,1372,TX('దాటింది','CLEARED'),GRN,pr(t,a['n127']+.55,a['n127']+.7),1,.78)
    elif t<a['s14']:
        b=a['s13'];mx=132;C=cuts(IR,[(b,159.7,.5),(b+.85,162.3,.5),(a['n15']-.05,137.6,.5),(a['sh110']-.05,153.1,.45)],t);o=floor(seat(C,t,b,5.2,1.0));title(o,t,b+.3,TX('ఇరుముడి','Irumudi'),'2026');k=pr(t,a['rts']-.1,a['rts']+.1);lk=pr(t,a['n15']-.1,a['n15']+.12);v=110*cub(pr(t,a['sh110'],a['n110']+.55));x7=a['x7']
        if v<=0:num(o,TX('రైట్స్ అంచనా','Rights, by estimate'),CRS(15) if lk>0 else '₹ ?',k)
        elif t<x7-.05:num(o,TX('షేర్ · మా అంచనా','Share · our estimate'),CRS(f'{int(round(v))}'),1,AMB)
        n=0 if t<x7-.05 else min(7,1+int((t-x7+.05)/.085));S_=[(0,v,AMB,0,1)]
        if n:S_=[(0,110,AMB,0,.25)]+[(15*i,15*i+15,GRN if i<n else AMB,0,1 if i<n else 0) for i in range(7)];put(o,TX(f'{n} రెట్లు!',f'{n}× over!') if n==7 else f'{n}×',TX(190,180),540,BY-130,GRN,1,'mm',900);halo(o,540,BY-130,520,200,.30*math.exp(-max(0,t-x7-.55)*2),GRN)
        meter(o,mx,S_,k,(15,lk));flag(o,mx,15,TX('కొన్న ధర ₹15','Price ₹15'),lk if v>0 else 0);est(o,k)
    elif t<a['s15']:
        o=board(t,a['s14']);k=pr(t,a['s14'],a['s14']+.1)
    else:
        b=a['s15'];n=0+(t>=a['post']-.35)+(t>=a['vid'])+(t>=a['q1'])+(t>=a['q2']);e=pr(t,END-.95,END-.05);e=e*e*(3-2*e);o=phone2(t,5.45+min(2.1,(t-b)*.20),ui(n),2.48+.10*pr(t,b,END-1),540,765,e)
        if t<b+.15:o=mix(board(t,a['s14']),o,pr(t,b,b+.15))
    if not(t<IV+.02) and t<END-.06:
        o=cv2.multiply(o,mix(np.full_like(VG,255),VG,1-pr(t,END-.5,END-.07)) if t>END-.6 else VG,scale=1/255.)
        if cap and t<END-.55:
            y=1545 if t<a['s15'] else 1610
            if t>=END-1.:pass
            if y==1545:caption(o,t)
            else:q=np.roll(o,1545-y,0);caption(q,t);o=np.roll(q,y-1545,0)
    return o
if MODE=='sheet':
    fs=[]
    for x in sys.argv[4].split(';'):
        t=float(eval(x,{**A,'A':A}));f=cv2.resize(frame(t),(360,640),interpolation=cv2.INTER_AREA);cv2.putText(f,f'{t:.1f}',(4,16),0,.5,(0,255,255),1);fs.append(f)
    n=6;fs+=[np.zeros_like(fs[0])]*(-len(fs)%n);cv2.imwrite(f'/home/claude/s3_{LG}{sys.argv[5]}.jpg',np.vstack([np.hstack(fs[i:i+n]) for i in range(0,len(fs),n)]),[1,90])
elif MODE=='video':
    t0,t1=float(sys.argv[5]),float(sys.argv[6]);p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p','-g','60',sys.argv[4]],stdin=subprocess.PIPE)
    for i in range(int(round(t0*FPS)),int(round(t1*FPS))):p.stdin.write(frame(i/FPS).tobytes())
    p.stdin.close();p.wait()

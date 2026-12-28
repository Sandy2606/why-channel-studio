from kit import *
import random
P=paper;which=sys.argv[1];w=int(sys.argv[2]);spp=int(sys.argv[3]);reset();r=random.Random(3)
def hand(x,z,y,q,skin,sleeve,k0=0):                               # hand entering from the side q holding an edge at x,z
    card(cap([(x+q*3.2,z-1.5),(x+q*1.7,z-.75),(x+q*.7,z-.2)],1.25,.95),y+.45,P(skin,trans=.05),.05,.35,.5,d=.05);card(cap([(x+q*5,z-2.4),(x+q*2.3,z-1.05)],2.1,1.7),y+.3,P(sleeve),.06,.5,.8,d=.06)
    card(sm([(x+q*1.2,z-.9),(x+q*.1,z-.55),(x+q*.05,z+.45),(x+q*.8,z+.75),(x+q*1.5,z+.1)]),y+.4,P(skin,trans=.05),.05,.35,.5,d=.05)
    for k in range(4):a=(x+q*.55,z-.55+k*.36);b=(x-q*(.55+.07*math.sin(k*1.3+.4)),z-.42+k*.34);card(cap([a,((a[0]+b[0])/2,(a[1]+b[1])/2+.05),b],.38,.31),y-.35,P(skin,trans=.05),.03,.16,.18,d=.04)
if which=='raju':
    SK=P('c08a5e',trans=.05);SKD=P('9c6842',trans=.05);SH=P('7a4f96');SHD=P('5f3a7a');HR=P('231d24');MET=P('5d6b78');METD=P('3b4651');ST=simple('st','aab4bc',.25,1);BLK=simple('bk','120f12',.35)
    box(0,5.4,0,18,.2,26,P('2f3f66'));box(-3.1,5.2,5.2,3.6,.15,4.6,P('17213c'))
    for k in range(3):box(-3.1,5.05,3.2+k*2,3.7,.12,.14,P('8f5a33'))
    box(-3.1,5.05,5.2,.14,.12,4.6,P('8f5a33'));card(sm([(-2.2+math.cos(a)*.55,6.3+math.sin(a)*.55) for a in np.linspace(0,2*PI,12)[:-1]]),5.0,simple('moon','ffe9b8',.6,0,1.2),.02)
    for x,n in((3.6,16),(5.0,24),(-5.2,12)):
        for k in range(n):box(x+r.uniform(-.09,.09),3.6,-3.2+k*.17,1.5,1.,.13,P(r.choice(['e9dfc6','dcd2b8','f1e8d0'])),(0,0,r.uniform(-.08,.08)),.01)
    y=.9;L=(.25,2.55);T=lambda p:[(a/100*1.12,-b/100*1.12) for a,b in p]
    card(sm(T([(-300,900),(-280,420),(-200,300),(-80,250),(80,250),(200,300),(280,420),(300,900)])),y+.5,SH,.06,.65,1.3,loc=L,d=.07)
    card(sm(T([(-55,140),(-60,270),(0,320),(60,270),(55,140)])),y,SKD,.05,.25,.5,loc=L)
    for q in(-1,1):card(sm(T([(q*50,232),(q*140,262),(q*96,400),(q*6,330)]),8),y-.3,SHD,.05,.1,.3,loc=L)
    hy=y-.5;f=hy-.6
    for q in(-1,1):card(sm(T([(q*140,-60),(q*182,-96),(q*192,-40),(q*176,20),(q*146,30)])),hy+.25,SK,.05,.18,.25,loc=L)
    card(sm(T([(-148,-120),(-156,0),(-134,90),(-86,170),(-30,214),(10,222),(48,206),(98,160),(136,84),(154,0),(148,-120),(80,-205),(0,-220),(-80,-205)])),hy,SK,.05,.62,1.4,loc=L,d=.06)
    for q in(-1,1):
        ex=q*62;card(sm(T([(ex-42,-26),(ex-18,-46),(ex+20,-46),(ex+42,-24),(ex+20,-6),(ex-20,-6)])),f+.03,P('f6efe0'),.03,.1,.3,loc=L,d=.05)
        card(sm(T([(ex-14+math.cos(a)*18,-25+math.sin(a)*18) for a in np.linspace(0,2*PI,10)[:-1]])),f-.10,simple('iris','1c120e',.12,0,0,1),.02,.03,.12,loc=L,d=.05)
        card(sm(T([(ex-48,-24),(ex-24,-62),(ex+24,-62),(ex+48,-24),(ex+22,-35),(ex-22,-35)])),f-.1,SKD,.03,.04,.1,loc=L,d=.05)
        up=-46 if q>0 else 0;card(sm(T([(ex-52*q,-66+up),(ex,-92+up),(ex+58*q,-100+up),(ex+54*q,-82+up),(ex,-70+up),(ex-48*q,-48+up)])),f-.05,HR,.04,.07,.1,loc=L,d=.05)
        card(sm(T([(q*70,46),(q*112,34),(q*120,80),(q*84,104)])),f+.12,P('c9946a',trans=.05),.03,.16,.3,loc=L)
    card(sm(T([(-13,-36),(13,-36),(20,30),(38,58),(18,76),(0,72),(-18,76),(-38,58),(-20,30)])),f+.02,P('c8946a',trans=.05),.04,.44,.4,loc=L,d=.05)
    for q in(-1,1):card(sm(T([(0,92),(q*40,82),(q*84,96),(q*112,74),(q*116,46),(q*132,60),(q*124,98),(q*84,122),(q*36,112),(0,108)])),f-.1,HR,.05,.1,.16,loc=L,d=.045)
    card(sm(T([(-46,128),(0,136),(72,104),(60,148),(16,172),(-26,160)])),f+.0,P('7a2f2c'),.03,.03,.1,loc=L,d=.05);card(sm(T([(-34,133),(0,140),(62,114),(54,132),(4,154),(-24,148)])),f-.06,P('f6efe0'),.02,.03,.1,loc=L,d=.05)
    card(sm(T([(-164,-60),(-176,-170),(-120,-250),(-10,-280),(110,-262),(174,-180),(162,-60),(140,-140),(60,-176),(-40,-160),(-130,-130)])),hy-.12,HR,.06,.4,.6,loc=L,d=.06)
    for k in range(6):card(sm(T([(-110+k*36,-214),(-90+k*40,-300-12*k),(-10+k*42,-338-10*k),(66+k*30,-300-8*k),(20+k*32,-262),(-50+k*36,-206)])),hy-.45+.05*k,HR if k%2 else P('38303a'),.04,.12,.25,loc=L,d=.06)
    tube([(L[0]+1.75,hy-.1,L[1]+.7),(L[0]+1.95,f-.1,L[1]+.86),(L[0]+1.5,f-.25,L[1]+.92)],.045,simple('pc','ffb224',.4))
    # the machine
    box(0,-1.6,-4.2,9.2,4.0,3.6,MET,bev=.18);box(0,-1.7,-2.28,8.7,3.7,.24,simple('glass','eaffff',.2,0,7),bev=.05);box(0,-.2,-1.55,8.9,1.4,1.1,METD,(.32,0,0),.12)
    box(0,-3.72,-4.1,7.6,.5,1.1,simple('slot','0b0d10',.7),bev=.05)
    for z in(-3.72,-4.5):cyl(0,-3.95,z,.2,7.2,ST,(0,PI/2,0))
    for q in(-1,1):torus(q*3.95,-3.8,-4.1,.42,.1,simple('gear','c9973d',.3,1));cyl(q*3.95,-3.8,-4.1,.34,.18,METD,(PI/2,0,0))
    for k,c in enumerate(('ffb224','1f9a5a','b8503a')):cyl(2.6+k*.5,-3.75,-5.45,.17,.2,simple('bt'+c,c,.3,0,.7),(PI/2,0,0))
    for q in(-1,1):
        arm=[(q*2.6+L[0],-.9),(q*4.5,-1.6),(q*3.5,-2.2)];card(cap(arm[:2],1.5,1.1),y-.9,SH,.06,.42,.6,d=.06);card(cap(arm[1:],.95,.7),y-2.6,SH,.05,.32,.45,d=.05)
        for k in range(4):card(cap([(q*(3.2-k*.02)-q*k*.3,-2.05),(q*3.1-q*k*.32,-2.55)],.32,.28),-3.75,SK,.03,.15,.16,d=.04)
    note_tex('plain',());curl=lambda x,z:.06*np.sin(x)+.16*np.clip(1.6-z,0,9)**1.35-.55
    for q in(-1,1):note(q*2.22,-4.3,-6.1,.46,-q*.07,'plain',real=True,thread=False,bend=curl)
    light('SPOT',(-7,-13,8),4200,'cfd8ff',1.6,(0,0,1)).data.spot_size=1.1;light('AREA',(0,-1.6,-1.6),420,'a9f4ff',5,(0,-.6,4));light('AREA',(8,-3,4),900,'ff9a5a',3,(0,0,1));light('AREA',(0,-15,-6),330,'ffe2c0',7,(0,0,-4));light('AREA',(-3,4,9),500,'6f8cff',4,(0,1,0))
    cam((0,-27,-.2),(0,0,-.5),50,25.6,1.1);render(f'{HERE}/A_raju.png',w,w*16//9,spp,ws=.4,world='1a2440',exp=.35)
if which=='tilt':
    for i in range(6):
        R=14-i*2.2;card(sm([(math.cos(a)*R*(1+.02*math.sin(5*a+i)),math.sin(a)*R*1.12) for a in np.linspace(0,2*PI,26)[:-1]]),7.5-i*.5,P(['123f45','174c50','1c5a5c','226a69','2a7a76','338a83'][i]),.12)
    B=lambda x,z:.42*np.sin(x*.42+1.2)+.10*z
    for tag in('real','fake_open'):ip,tp=note_tex(tag,('wm','thread','lines'));im=cv2.imread(tp).astype(float);cv2.imwrite(tp,(66+(im-87)*.10).clip(0,255).astype(np.uint8))
    for z,real in((4.25,True),(-1.75,False)):
        note(-.35,0,z,1.0,-.10,'real' if real else 'fake_open',bend=B,real=real,rz=.42,rx=-.16);hand(3.9,z-.55,-1.7,1,'9a6642' if real else 'c08a5e','efe4c8' if real else '7a4f96')
    light('AREA',(-7,-14,9),3600,'fff0d8',3,(0,0,1));light('AREA',(7,-14,-4),1700,'bfe4e8',5,(0,0,0));light('AREA',(0,3,12),1400,'9ff0e0',5,(0,2,0))
    cam((0,-27,1.3),(0,0,-.2),50,26.6,1.3);render(f'{HERE}/A_tilt.png',w,w*16//9,spp,ws=.4,world='1a3a40',exp=.45)
if which=='light':
    ip,tp=f'{TMP}/big_ink.png',f'{TMP}/big_t.png';W,H=1300,2200;a=np.full((H,W,3),(200,226,236),np.uint8);cv2.imwrite(ip,a)
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(s);c.set_source_rgb(.30,.30,.30);c.paint();q=np.random.default_rng(3)
    c.save();c.translate(630,900);c.scale(3.1,3.1);c.translate(-100,-164);c.set_line_cap(1);c.set_line_join(1)
    for wd,v,al in((104,.12,.5),(86,.08,.85),(58,.95,1)):
        c.new_path();c.move_to(100,200);c.line_to(100,175);c.curve_to(100,155,126.7,151.6,146,128.6);c.arc_negative(100,90,60,math.atan2(38.6,46),math.atan2(5.23,-59.77)-2*PI);c.set_line_width(wd);c.set_source_rgba(v,v,v,al);c.stroke();c.arc(100,290,wd*.62,0,2*PI);c.set_source_rgba(v,v,v,al);c.fill()
    c.restore()
    for k in range(9000):
        x,y,an,l=q.uniform(0,W),q.uniform(0,H),q.uniform(0,6.3),q.uniform(30,120);v=q.choice([.05,.9],p=[.7,.3]);c.set_line_width(q.uniform(1,3.5));c.move_to(x,y);c.curve_to(x+math.cos(an+.4)*l*.3,y+math.sin(an+.4)*l*.3,x+math.cos(an-.3)*l*.7,y+math.sin(an-.3)*l*.7,x+math.cos(an)*l,y+math.sin(an)*l);c.set_source_rgba(v,v,v,.16);c.stroke()
    s.flush();a=np.ndarray((H,W,4),np.uint8,s.get_data())[...,:3].copy();a=cv2.GaussianBlur(a,(0,0),1.6);cv2.imwrite(tp,a)
    bend=lambda x,z:.28*np.sin(x*.55+z*.18)
    card([(-6.5,-11),(6.5,-11),(6.5,11),(-6.5,11)],0,P('ecdfc0',img=ip,tmap=tp,bump=.8,scale=.55),0,0,d=.16,uvbox=(-6.5,-11,6.5,11),bend=bend)
    card([(4.55,-11),(5.0,-11),(5.0,11),(4.55,11)],.12,simple('thd','0f3a26',.5),0,0,d=.16,bend=bend)
    FB=simple('fb','ffc060',.6,0,.9)
    for k in range(84):                                              # loose fibres, big as ropes near the lens
        x,z,an,l=r.uniform(-6.5,6.5),r.uniform(-10.5,10.5),r.uniform(0,6.3),r.uniform(1.,3.4);y=-r.uniform(.05,.5) if k>-1 else 0
        if k<0:x*=.75 if abs(x)>2.5 else 2;x=max(-4,min(4,x));z=r.choice([-1,1])*r.uniform(3.6,6.5)
        pt=[(x+math.cos(an)*l*(t-.5)+r.uniform(-.25,.25),y+r.uniform(-.12,.12),z+math.sin(an)*l*(t-.5)+r.uniform(-.25,.25)) for t in(0,.3,.6,1)];tube(pt,r.uniform(.006,.014),FB)
    light('AREA',(0,7,1),9500,'ff9a35',5,(0,0,.6));light('POINT',(-.2,3.2,1.6),2600,'ffc766',.6);light('AREA',(-6,-12,6),120,'ffdcb0',5,(0,0,0))
    cam((0,-27,.4),(0,0,-.2),50,26.9,.9);render(f'{HERE}/A_light.png',w,w*16//9,spp,ws=.15,exp=-.45)

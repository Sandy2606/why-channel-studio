# The shop: static set once, then pose(). python3 film/shop.py is not run directly; see shots.py
from kit import *
import random
P=paper;SK=SKD=SHB=SHB2=HR=None
def static():
    global SK,SKD,SHB,SHB2,HR,HEAD,IRIS,LID,BROW,R
    reset();r=random.Random(7)
    WALL=P('9a5a40');WOOD=P('8f5a33');WOODD=P('6b4024');SK=P('b97f55',trans=.05);SKD=P('9a6440',trans=.05);SHB=P('6fa3a8');SHB2=P('5b8f95');HR=P('2a2628');HRG=P('6d6866');BLK=simple('blk','17130f',.35)
    box(0,5.6,0,16,.2,26,WALL)
    cols=['c98a3c','2f7f7c','b8503a','d8c79a','5b6f3e','8a4b62','d0a040','3a5f86']
    for z in(3.3,.3,-2.7,-5.7):
        box(0,4.6,z,14,1.9,.22,WOOD);x=-6.4
        while x<6.3:
            w=r.uniform(.42,.62);h=r.uniform(1.2,1.9);c=r.choice(cols)
            if r.random()<.62:cyl(x+w,4.4+r.uniform(-.2,.2),z+.11+h/2,w,h,P(c));cyl(x+w,4.4,z+.11+h+.1,w*.9,.22,P(r.choice(['2b1c1a','c9b48a'])));box(x+w,4.4-w-.005,z+.11+h*.45,w*1.05,.03,h*.4,P('efe4c8'),bev=.01)
            else:box(x+w,4.3,z+.11+h/2,w*1.7,.7,h,P(c),(0,0,r.uniform(-.12,.12)));box(x+w,3.93,z+.11+h*.55,w*1.2,.03,h*.35,P('efe4c8'),bev=.01)
            x+=2*w+r.uniform(.12,.3)
    for sx in(-4.9,-4.1,4.15,4.95):
        c=r.choice(cols);c2=r.choice(cols);y=1.9 if abs(sx)>4.5 else 2.5
        for k in range(8):
            z=9.2-k*.86;a=r.uniform(-.25,.25);box(sx+.05*math.sin(k),y,z,.68,.05,.80,P(c if k%2 else c2),(0,0,a),.02);box(sx+.05*math.sin(k),y-.035,z,.4,.03,.34,P('f1e8d0'),(0,0,a),.01)
    box(0,-2.0,-8.6,13,3.0,2.6,WOOD);box(0,-2.15,-7.25,13.4,3.5,.2,WOODD)
    for x,c in((-3.9,'b8503a'),(3.75,'d0a040')):
        for i in range(26):ball(x+r.uniform(-.5,.5),-1.9+r.uniform(-.45,.45),-6.95+r.uniform(0,1.2),.17,P(r.choice(cols)))
        cyl(x,-1.9,-6.4,.78,1.5,lens_mat());cyl(x,-1.9,-5.55,.7,.24,P(c))
    y=.6;cy=1010;S=.92;T=lambda p:[(q[0]*S,q[1]*S) for q in px(p)];L=(0,(960-cy)/100)
    card(sm(T([(-430,1100),(-400,760),(-330,440),(-250,330),(-110,268),(0,256),(110,268),(250,330),(330,440),(400,760),(430,1100)])),y+.5,SHB,.06,.7,1.6,loc=L,d=.07)
    card(sm(T([(-70,100),(-80,250),(0,330),(80,250),(70,100)])),y-.05,SKD,.05,.25,.5,loc=L)
    for q in(-1,1):card(sm(T([(q*58,218),(q*142,246),(q*112,372),(q*8,322)]),8),y-.32,SHB2,.05,.08,.3,loc=L)
    card(sm(T([(-20,330),(20,330),(22,900),(-22,900)]),6),y-.28,P('649aa0'),.04,.02,.2,loc=L)
    for k in range(4):cyl(0,y-.36,L[1]-3.6-k*1.15,.07,.05,P('efe4c8'),(PI/2,0,0))
    card(sm(T([(120,470),(250,470),(244,600),(186,624),(126,600)]),6),y-.28,P('649aa0'),.04,.05,.3,loc=L)
    HL=(0,0);hy=y-.45;f=hy-.6;pre=set(bpy.data.objects)                  # the head is built round its own origin, then hung on an empty
    IRIS=[];LID=[];BROW=[]
    for q in(-1,1):
        card(sm(T([(q*160,-60),(q*196,-84),(q*216,-40),(q*204,20),(q*172,52),(q*152,20)])),hy+.25,SK,.05,.18,.25,loc=HL);card(sm(T([(q*170,-40),(q*192,-54),(q*200,-22),(q*188,12),(q*172,20)])),hy+.06,SKD,.02,.03,.2,loc=HL)
    card(sm(T([(-166,-120),(-174,0),(-156,96),(-112,170),(-50,212),(0,220),(50,212),(112,170),(156,96),(174,0),(166,-120),(100,-215),(0,-235),(-100,-215)])),hy,SK,.05,.62,1.5,d=.07,loc=HL)
    IR=simple('iris','2a1a12',.15,0,0,1)
    for q in(-1,1):
        card(sm(T([(q*62,40),(q*120,20),(q*138,70),(q*100,112),(q*60,92)])),f+.1,P('c08a60',trans=.05),.03,.14,.35,loc=HL);ex=q*68
        card(sm(T([(ex-44,-34),(ex-22,-60),(ex+20,-61),(ex+44,-36),(ex+22,-10),(ex-20,-9)])),f+.03,P('f6efe0'),.03,.1,.3,loc=HL,d=.05)
        IRIS.append(card(sm(T([(ex+math.cos(a)*17,-36+math.sin(a)*17) for a in np.linspace(0,2*PI,10)[:-1]])),f-.10,IR,.02,.03,.12,loc=HL,d=.05))
        LID.append(card(sm(T([(ex-50,-36),(ex-28,-70),(ex+26,-71),(ex+50,-38),(ex+24,-56),(ex-24,-55)])),f-.13,SKD,.03,.04,.1,loc=HL,d=.05))
        card(sm(T([(ex-48,-2),(ex,14),(ex+46,-4),(ex+30,16),(ex-26,18)])),f-.02,SKD,.02,.04,.1,loc=HL,d=.05)
        BROW.append(card(sm(T([(ex-56,-104+(8 if q<0 else -6)),(ex-10,-126),(ex+52,-112+(-6 if q<0 else 8)),(ex+48,-94),(ex,-104),(ex-48,-88)])),f-.05,HR,.04,.06,.1,loc=HL,d=.05))
    for k in range(3):card(sm(T([(-90+k*8,-152-k*19),(0,-162-k*19),(90-k*8,-152-k*19),(0,-156-k*19)]),6),f+.12,SKD,.02,.02,.1,loc=HL,d=.05)
    card(sm(T([(-16,-44),(16,-44),(26,30),(46,56),(26,78),(0,72),(-26,78),(-46,56),(-26,30)])),f+.02,P('c38c61',trans=.05),.04,.42,.42,loc=HL,d=.05)
    for q in(-1,1):card(sm(T([(0,84),(q*44,78),(q*88,100),(q*112,132),(q*70,126),(q*30,128),(0,118)])),f-.12,HR,.05,.14,.25,loc=HL,d=.05)
    card(sm(T([(-40,140),(0,146),(40,140),(22,162),(0,166),(-22,162)])),f,P('8a4a3c'),.03,.06,.1,loc=HL,d=.05)
    card(sm(T([(-184,-50),(-206,-160),(-170,-252),(-70,-306),(60,-306),(172,-250),(206,-150),(184,-50),(166,-130),(120,-172),(30,-186),(-60,-184),(-140,-150)])),hy-.12,HR,.06,.42,.7,loc=HL,d=.07)
    for q in(-1,1):
        for k in range(4):card(sm(T([(q*(30+k*38),-292+k*14),(q*(70+k*36),-262+k*22),(q*(86+k*34),-190+k*24),(q*(60+k*36),-214+k*20)])),hy-.42+.04*k,HRG if k==2 else HR,.04,.07,.2,loc=HL,d=.06)
        card(sm(T([(q*168,-130),(q*190,-120),(q*186,-30),(q*170,-34)])),hy-.2,HRG,.04,.06,.1,loc=HL,d=.05)
        torus(q*.63,f-.30,.30,.52,.038,BLK,s=(1,.92,1));cyl(q*.63,f-.30,.30,.5,.02,lens_mat(),(PI/2-.18,0,0));tube([(q*1.13,f-.30,.36),(q*1.5,f+.1,.4),(q*1.72,hy+.1,.35)],.03,BLK)
    tube([(-.13,f-.30,.36),(0,f-.42,.42),(.13,f-.30,.36)],.035,BLK)
    HEAD=bpy.data.objects.new('HEAD',None);bpy.context.collection.objects.link(HEAD);new=[o for o in bpy.data.objects if o not in pre and o is not HEAD]
    for o in new:o.location.z+=2.0;o.parent=HEAD                              # pivot at the neck, 2 units below the face centre
    HEAD['base']=L[1]-2.0
    bx,by,bz=-1.35,1.35,5.7
    ball(bx,by,bz,.5,simple('bulb','ffd9a0',.3,0,30),(1,1,1.12));cyl(bx,by,bz+.72,.26,.5,simple('sock','2a1d16',.5));tube([(bx,by,11),(bx,by,8),(bx,by,bz+.9)],.035,simple('wire','120e0c',.5))
    light('POINT',(bx,by-.1,bz-.1),2600,'ffb469',.45);light('SPOT',(-7,-13,7),5200,'ffdcb4',1.6,(0,0,-1)).data.spot_size=1.1;light('AREA',(8,-5,5),900,'86acd8',4,(0,0,0));light('AREA',(0,1.2,9.5),900,'ffa860',5,(0,5,0));light('AREA',(0,-14,-3),260,'ffcf9f',8,(0,0,0))
    note_tex('fake_open',('drawnwm','thread','lines'),front=True);R=dict(BR=simple('brass','c9973d',.3,1))
LIVE=[]
def clear():
    for o in LIVE:
        m=o.data if o.type=='MESH' else None;bpy.data.objects.remove(o,do_unlink=True)
        if m:bpy.data.meshes.remove(m)
    LIVE.clear()
def pose(nx=0,ny=-1.35,nz=3.45,rot=-.045,rz=0.,rx=0.,bow=.18,look=(0,1),lid=0.,brow=(0,0),hd=(0,0,0),offer=0.,hold=1,tag='fake_open',thr=1,thumb=None):
    clear();pre=set(bpy.data.objects);h=HEAD;h.location=(hd[0],0,h['base']+hd[1]);h.rotation_euler=(0,hd[2],0)
    for o in IRIS:o.location=(look[0]*.17,0,2.0+look[1]*.12)
    for o in LID:o.location=(0,0,2.0-.22*lid)
    for o,b in zip(BROW,brow):o.location=(0,0,2.0+b*.14)
    E=bpy.data.objects.new('RIG',None);bpy.context.collection.objects.link(E)
    n=note(0,0,0,.82,0,tag,real=False,thread=bool(thr),bend=lambda x,z:bow*np.sin(x*.7+.6)+.05*z);n.parent=E
    H=set(bpy.data.objects)
    for q in(-1,1):                                                              # hands ride on the note
        wr=(q*3.55,-1.55)
        card(sm([(wr[0]-.42,wr[1]-.2),(wr[0]+.42,wr[1]-.2),(wr[0]+.5,wr[1]+.55),(wr[0]+.2,wr[1]+1.05),(wr[0]-.3,wr[1]+1.05),(wr[0]-.52,wr[1]+.5)]),.5,SK,.05,.25,.4)
        for k in range(4):
            a=(wr[0]+q*(.38-.02*k),wr[1]+.42+k*.27);b=(wr[0]-q*(.42+.06*math.sin(k*1.2)),wr[1]+.50+k*.255);card(cap([a,((a[0]+b[0])/2,(a[1]+b[1])/2+.05),b],.29,.25),-.18-.12*bow,SK,.03,.13,.14,d=.05)
    if thumb is not None:card(cap([(3.35,-1.9+thumb),(3.0,-1.05+thumb),(2.92,-.25+thumb)],.62,.46),-.42,SK,.04,.24,.25,d=.035);card(cap([(2.93,-.42+thumb),(2.92,-.28+thumb)],.26,.27),-.66,P('dba57e',trans=.05),.02,.04,.12,d=.03)
    for o in set(bpy.data.objects)-H:o.parent=E
    E.location=(nx,ny,nz);E.rotation_euler=(rx,rot,rz);bpy.context.view_layer.update()
    if hold:
        for q in(-1,1):
            w=E.matrix_world@Vector((q*3.55,.75,-1.55));wx,wy,wz=w;s0=np.array((q*2.55,-4.6));v=np.array((wx,wz))-s0;D=np.hypot(*v);a,b=3.45,3.75;D2=min(D,a+b-.02);ca=(a*a+D2*D2-b*b)/(2*a*D2);an=math.atan2(v[1],v[0]);ex=max(-1,min(1,ca));e=max((s0+a*np.array([math.cos(an+k*math.acos(ex)),math.sin(an+k*math.acos(ex))]) for k in(-1,1)),key=lambda u:q*u[0]-(.25 if wz>-1.6 else 3.)*u[1])
            if abs(D-D2)>0:e=s0+v*(a/(a+b))
            yf=min(-.45,wy+.1);u=np.array((wx,wz))-e;u/=np.hypot(*u)
            card(cap([(wx,wz),((wx+e[0])/2+q*.08,(wz+e[1])/2),tuple(e)],.62,.82),yf,SK,.05,.3,.4,d=.05)
            card(cap([tuple(e),((s0[0]+e[0])/2+q*.05,(s0[1]+e[1])/2),tuple(s0)],1.15,1.7),-.15,SHB,.06,.42,.75,d=.06)
            card(cap([tuple(e+u*.55),tuple(e-u*.3)],1.12,1.2),min(yf-.07,-.62),SHB2,.05,.3,.5,d=.05);cyl(e[0],min(yf-.07,-.62)-.38,e[1]-.1,.13,.1,R['BR'],(PI/2,0,0))
    if offer>0:                                                                  # the viewer's hand, handing the note over
        x,z=nx+.55,nz-1.55-4.2*(1-offer);H_=P('8f5c3b',trans=.05);HD=P('7c4e31',trans=.05);y=-4.25       # back of the viewer's own hand, in front of the counter
        card(cap([(x+4.3,z-6.6),(x+2.75,z-3.3)],3.0,2.6),y-.1,P('efe4c8'),.06,.55,.9,d=.06);card(cap([(x+2.8,z-3.5),(x+2.0,z-1.7)],1.75,2.15),y+.05,H_,.05,.5,.8,d=.05)
        for k in range(3):card(cap([(x+2.75-.1*k,z-1.35+.1*k),(x+2.1-.42*k,z-.45+.02*k),(x+1.75-.5*k,z-.62-.05*k)],.66,.52),y-.12-.04*k,HD if k%2 else H_,.04,.27,.28,d=.04)
        card(cap([(x+1.5,z-2.2),(x+.45,z-1.05),(x+.02,z+.25)],.95,.6),y-.35,H_,.05,.34,.34,d=.035);card(cap([(x+.10,z+.03),(x+.02,z+.22)],.33,.35),y-.68,P('d9a98a',trans=.05),.02,.05,.15,d=.03)
    LIVE.extend(o for o in bpy.data.objects if o not in pre)

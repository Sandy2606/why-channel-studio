# bank facade, desk (seen from above), the house opposite, Raju's room
from kit import *
import random
from PIL import Image,ImageDraw,ImageFont
P=paper;G={}
def sign(txt,name,w=1400,h=360,bg=(238,226,196),fg=(29,79,80)):
    B='/home/claude/why-channel-studio/pipeline/why_engine/engine/fonts/WhyTeluguBlack.ttf' if any(ord(c)>3000 for c in txt) else '/home/claude/why-channel-studio/brand/fonts/ArchivoBlack-Regular.ttf'
    im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);z=230
    while d.textlength(txt,font=ImageFont.truetype(B,z,layout_engine=ImageFont.Layout.RAQM))>w*.86:z-=6
    d.text((w/2,h/2),txt,font=ImageFont.truetype(B,z,layout_engine=ImageFont.Layout.RAQM),fill=fg,anchor='mm');im.save(f'{TMP}/{name}.png');return f'{TMP}/{name}.png'
def whymark(x,y,z,s,lit=1):
    a=[(100,200),(100,175),(112,155),(135,140),(146,128.6)]+[(100+60*math.cos(t),90+60*math.sin(t)) for t in np.linspace(math.atan2(38.6,46),math.atan2(5.23,-59.77)-2*PI,18)[1:]]
    tube([(x+(u-100)*s,y,z-(v-164)*s) for u,v in a],27*s,P('f4f1ea',trans=.02));ball(x,y,z-(290-164)*s,37*s,simple('amber','ffb224',.4,0,1.6*lit))
def prism(hw,h,y0,y1,z,mat):
    m=bpy.data.meshes.new('pr');m.from_pydata([(-hw,y0,z),(hw,y0,z),(0,y0,z+h),(-hw,y1,z),(hw,y1,z),(0,y1,z+h)],[],[(0,1,2),(5,4,3),(0,3,4,1),(1,4,5,2),(2,5,3,0)]);o=bpy.data.objects.new('pr',m);bpy.context.collection.objects.link(o);m.materials.append(mat);b=o.modifiers.new('b','BEVEL');b.width=.05;b.segments=2;return o
def bank(txt='మీ బ్యాంక్'):
    reset();r=random.Random(5);ST=P('e6d6b2');ST2=P('d3bf94');BL=P('2c4a63');BL2=P('223a50')
    box(0,7,0,30,.2,30,P('20324c'))
    for x,h,w in((-6.2,8,2.6),(6.3,9.5,2.8),(-4.4,5.6,2.2),(4.9,6.4,2.0)):
        box(x,5+abs(x)*.1,-7+h/2,w,.8,h,BL if h>7 else BL2)
        for a in range(2):
            for b in range(int(h/1.3)):
                if r.random()<.55:box(x-.5+a,4.55+abs(x)*.1,-6+b*1.25,.42,.08,.62,simple(f'w{x}{a}{b}','ffcf7a',.6,0,1.4),bev=.01)
    for k,(x,z) in enumerate(((-4,8.4),(3.2,8.9),(4.6,7.2),(-1.8,9.2))):ball(x,6.6,z,.09,simple(f's{k}','fff3cf',.5,0,3))
    box(0,1.2,-7.9,22,8,.5,P('4a4a52'))
    for k in range(4):box(0,.2+k*.45,-7.4+k*.42,9.4-k*.55,2.6,.42,ST2 if k%2 else ST)
    box(0,2.7,-2.0,7.6,1.4,8.2,ST);box(0,1.95,-3.4,1.9,.3,4.2,P('6b4024'));card([(math.cos(a)*.95,math.sin(a)*.95) for a in np.linspace(0,PI,20)],1.8,P('8f5a33'),.1,loc=(0,-1.3));ball(.6,1.7,-3.6,.12,simple('kn','c9973d',.3,1))
    for q in(-1,1):
        for x in(1.75,3.25):cyl(q*x,1.05,-1.95,.46,7.4,ST2);cyl(q*x,1.05,-5.5,.62,.35,ST);cyl(q*x,1.05,1.65,.62,.35,ST)
        for z in(-3.2,-.6):box(q*2.5,1.95,z,.7,.1,1.3,simple('wn%d%d'%(q,z*10),'ffcf7a',.5,0,1.8))
    box(0,1.3,2.25,8.6,2.2,.85,ST);card([(-3.35,-.42),(3.35,-.42),(3.35,.42),(-3.35,.42)],.12,P('eee2c4',img=sign(txt,'bank_sign'),trans=.02),.05,uvbox=(-3.35,1.85,3.35,2.69),loc=(0,2.27))
    prism(4.6,3.5,.1,2.3,2.7,ST2);prism(3.55,2.6,-.02,.2,3.02,P('b99f6a'));whymark(0,-.25,4.1,.0066)
    for q in(-1,1):cyl(q*4.75,-.6,-5.4,.09,4.6,simple('pole%d'%q,'1a1c22',.5));ball(q*4.75,-.6,-2.9,.36,simple('lamp%d'%q,'ffd9a0',.4,0,9));light('POINT',(q*4.4,-1.1,-2.9),420,'ffb469',.4);card(sm([(q*5.9+math.cos(a)*1.0*(1+.12*math.sin(5*a)),-5.6+math.sin(a)*1.1) for a in np.linspace(0,2*PI,14)[:-1]]),-.2,P('3f6b4a'),.08,.3,.6)
    light('SPOT',(-7,-14,9),6200,'ffe6c4',1.6,(0,0,-.5)).data.spot_size=1.0;light('AREA',(8,-6,6),900,'7fa6e8',5,(0,0,0));light('AREA',(0,-15,-6),260,'ffd2a0',7,(0,0,-2))
    cam((0,-27,-1.2),(0,0,-.6),50,26,1.6)
def desk():
    reset();r=random.Random(9)
    for k in range(9):box(-9+k*2.25,2.2,0,2.2,.4,24,P(['8a5633','7d4c2c','935d38'][k%3]),bev=.04)
    for a,b,c in((-4.2,6.6,'2f7f7c'),(-3.5,6.9,'b8503a')):cyl(a+(.9 if c=='b8503a' else 0),1.2,b,.62,1.3,P(c),(PI/2,0,0));cyl(a+(.9 if c=='b8503a' else 0),.52,b,.48,.06,simple('ink'+c,c,.08,0,0,1),(PI/2,0,0))
    for k,c in enumerate(('d0a040','b8503a','2f7f7c','8a4b62')):
        x=3.0+k*.62;cyl(x,1.6,6.4+.15*(k%2),.2,3.6,P(c),(0,.05*(k-1),0));bpy.ops.mesh.primitive_cone_add(radius1=.2,depth=.5,location=(x-.05*(k-1)*2.0,1.6,4.35+.15*(k%2)),rotation=(PI,0,0));bpy.context.object.data.materials.append(P('e8cfa0'))
    for k in range(5):box(-3.4+.06*k,1.9-.1*k,-7.2,3.4,.08,2.4,P('efe6cf'),(0,.12-.03*k,0),.01)
    light('SPOT',(-7,-12,9),9500,'ffe0b4',1.4,(0,0,0)).data.spot_size=1.0;light('AREA',(7,-10,-3),900,'9fc4e8',5,(0,0,0));light('AREA',(0,-14,-8),260,'ffcf9f',6,(0,0,0))
    cam((0,-27,-.6),(0,0,-.2),50,26,1.6)
    G['live']=[]
def desk_pose(tag,lift=0.,rot=0.,pen=None,stamp=None,hand=True):
    for o in G['live']:bpy.data.objects.remove(o,do_unlink=True)
    pre=set(bpy.data.objects);H=P('8f5c3b',trans=.05);HD=P('7c4e31',trans=.05);SL=P('efe4c8')
    note(0,1.2-lift*3,.4+lift*1.4,1.06,rot-.03,tag,thread=False,bend=lambda x,z:.05*np.sin(x*.8+.5)+lift*.5*np.sin(x*.6),real=True)
    if hand:                                                                      # left hand keeps the paper still
        card(cap([(-6.6,-8.4),(-4.7,-4.0)],2.8,2.3),.3,SL,.06,.5,.9,d=.07);card(cap([(-4.9,-4.4),(-3.7,-2.3)],1.7,1.75),.15,H,.05,.45,.7,d=.06)
        for k in range(4):a=(-4.3+k*.42,-2.6+.1*k);b=(-3.9+k*.52,-.75+[0,.28,.22,-.1][k]);card(cap([a,((a[0]+b[0])/2-.06,(a[1]+b[1])/2),b],.52,.42),-.1,H if k%2 else HD,.04,.2,.22,d=.05)
    if pen:
        x,z=pen;card(cap([(x+4.6,z-7.6),(x+2.6,z-3.2)],2.8,2.3),-.6,SL,.06,.5,.9,d=.07);card(cap([(x+2.7,z-3.5),(x+1.5,z-1.5)],1.6,1.6),-.8,H,.05,.45,.7,d=.06)
        o=cyl(x+.72,-.9,z+.95,.13,3.4,P('1d4f50'),(0,.62,0));bpy.ops.mesh.primitive_cone_add(radius1=.13,depth=.5,location=(x-.42,-.55,z-.65),rotation=(PI,.62,0));bpy.context.object.data.materials.append(P('e8cfa0'))
        for k in range(3):card(cap([(x+1.9-.1*k,z-1.6+.45*k),(x+1.0,z-.5+.42*k),(x+.35+.12*k,z+.05+.42*k)],.5,.42),-1.15-.05*k,H if k%2 else HD,.04,.2,.22,d=.05)
    if stamp:
        x,z,h=stamp;y=.9-h*3.;box(x,y-.45,z,3.7,.9,1.9,P('8f5a33'),bev=.12);box(x,y-.02,z,3.5,.1,1.7,P('3b2a22'));cyl(x,y-1.6,z,.62,1.6,P('b8503a'),(PI/2,0,0));ball(x,y-2.5,z,.82,P('b8503a'))
        card(cap([(x+4.6,z-7.6),(x+2.6,z-3.0)],2.9,2.4),y-1.9,SL,.06,.5,.9,d=.07);card(cap([(x+2.7,z-3.2),(x+.9,z-.9)],1.7,1.9),y-2.4,H,.05,.5,.8,d=.06)
        for k in range(4):card(cap([(x+1.0-.35*k,z-1.0+.12*k),(x+.55-.42*k,z+.25+.1*k),(x+.1-.4*k,z+.85-.12*k)],.55,.45),y-3.0,H if k%2 else HD,.04,.22,.24,d=.05)
    G['live']=[o for o in bpy.data.objects if o not in pre]
def opposite():
    reset();r=random.Random(4);W1=P('5a4a86');W2=P('4a3c70');RF=P('9a4a3a')
    box(0,7,0,30,.2,30,P('36507f'))
    for k in range(9):ball(r.uniform(-5,5),6.7,r.uniform(5,9.3),r.uniform(.05,.1),simple(f's{k}','fff3cf',.5,0,3))
    card(sm([(-3.6+math.cos(a)*.85,7.4+math.sin(a)*.85) for a in np.linspace(0,2*PI,14)[:-1]]),6.6,simple('moon','ffe9b8',.6,0,1.6),.03)
    box(0,3,-3.0,8.2,2,12.6,W1);[box(x,5.6,-9+hh/2,2.6,.6,hh,P('22335a'),bev=.02) for x,hh in((-6.0,9.5),(6.2,11.5))]
    for k in range(5):
        for j in range(9-k):card(sm([(-.52,.0),(.52,0),(.5,-.75),(0,-.98),(-.5,-.75)],6),1.75-.0*k-.06*k,RF if (j+k)%2 else P('b05a45'),.06,.08,.3,loc=(-4.3+.55*k+j*1.06,4.0+k*.62))
    box(2.4,1.95,-5.7,1.9,.2,3.9,P('6b4024'));box(-2.2,1.95,-5.6,2.0,.2,2.2,W2)
    box(0,1.9,.6,4.5,.35,4.3,P('e6d6b2'));box(0,1.75,.6,3.9,.35,3.7,simple('room','ffbe6a',.8,0,.9),bev=.01)
    for k in(-1,1):card(sm([(0,-1.9),(.5,-1.85),(.34,0),(.55,1.9),(0,1.9)],8),1.45,P('8a3f52'),.05,.12,.3,loc=(-2.05 if k<0 else 1.55,.6))
    G['sil']=simple('sil','120d18',.9);G['bars']=[box(x,1.2,.6,.1,.12,3.8,P('6b4024')) for x in(0,)]+[box(0,1.2,.6,3.9,.12,.1,P('6b4024'))]
    box(0,-3,-9.0,20,14,.4,P('3a3d4a'))
    for k in range(6):box(-6+k*2.4,-1.4,-8.75,1.2,.35,.03,P('d8c79a'))
    G['flash']=light('AREA',(0,1.0,.4),0,'9ff0ff',2.5,(0,-10,0));light('AREA',(0,1.0,.6),260,'ffbe6a',2.5,(0,-10,-2));light('SPOT',(-7,-14,9),9000,'b9c8ff',1.6,(0,0,0)).data.spot_size=1.0;light('AREA',(8,-8,-3),1300,'ffb070',4,(0,0,-1));cam((0,-27,-.4),(0,0,-.1),50,26,1.8);G['live']=[]
def opp_pose(x=0.,tilt=0.,flash=0.):
    for o in G['live']:bpy.data.objects.remove(o,do_unlink=True)
    pre=set(bpy.data.objects);S=G['sil'];T=lambda p:[(a/100*.56,-b/100*.56) for a,b in p];L=(x,.42)
    for p in([(-148,-120),(-156,0),(-134,90),(-86,170),(-40,250),(40,250),(98,160),(136,84),(154,0),(148,-120),(80,-205),(-80,-205)],[(-164,-60),(-176,-170),(-120,-250),(0,-330),(130,-370),(230,-330),(170,-250),(162,-60)],[(-250,300),(-215,262),(-90,232),(90,232),(215,262),(250,300)],[(0,70),(60,60),(130,40),(215,-45),(205,45),(120,118),(0,104),(-120,118),(-205,45),(-215,-45),(-130,40),(-60,60)]):card(sm(T(p)),1.42,S,.03,loc=L,rot=tilt)
    G['live']=[o for o in bpy.data.objects if o not in pre];G['flash'].data.energy=900*flash;m=bpy.data.materials['room'].node_tree.nodes['Principled BSDF'];m.inputs['Emission Color'].default_value=lin('ffbe6a') if flash<.3 else lin('c4f6ff');m.inputs['Emission Strength'].default_value=.9+2.2*flash
def raju():
    reset();r=random.Random(3)
    SK=P('c08a5e',trans=.05);SKD=P('9c6842',trans=.05);SH=P('7a4f96');SHD=P('5f3a7a');HR=P('231d24');MET=P('5d6b78');METD=P('3b4651');ST=simple('st','aab4bc',.25,1);BLK=simple('bk','120f12',.35)
    box(0,5.4,0,18,.2,26,P('2f3f66'));box(-3.1,5.2,5.2,3.6,.15,4.6,P('17213c'))
    for k in range(3):box(-3.1,5.05,3.2+k*2,3.7,.12,.14,P('8f5a33'))
    box(-3.1,5.05,5.2,.14,.12,4.6,P('8f5a33'));card(sm([(-2.2+math.cos(a)*.55,6.3+math.sin(a)*.55) for a in np.linspace(0,2*PI,12)[:-1]]),5.0,simple('moon','ffe9b8',.6,0,1.2),.02)
    for x,n in((3.6,16),(5.0,24),(-5.2,12)):
        for k in range(n):box(x+r.uniform(-.09,.09),3.6,-3.2+k*.17,1.5,1.,.13,P(r.choice(['e9dfc6','dcd2b8','f1e8d0'])),(0,0,r.uniform(-.08,.08)),.01)
    pre=set(bpy.data.objects)
    y=.9;L=(.25,2.55);T=lambda p:[(a/100*1.12,-b/100*1.12) for a,b in p]
    card(sm(T([(-300,900),(-280,420),(-200,300),(-80,250),(80,250),(200,300),(280,420),(300,900)])),y+.5,SH,.06,.65,1.3,loc=L,d=.07)
    card(sm(T([(-55,140),(-60,270),(0,320),(60,270),(55,140)])),y,SKD,.05,.25,.5,loc=L)
    for q in(-1,1):card(sm(T([(q*50,232),(q*140,262),(q*96,400),(q*6,330)]),8),y-.3,SHD,.05,.1,.3,loc=L)
    NB=set(bpy.data.objects);IR=[];BR=[];LD=[]
    hy=y-.5;f=hy-.6
    for q in(-1,1):card(sm(T([(q*140,-60),(q*182,-96),(q*192,-40),(q*176,20),(q*146,30)])),hy+.25,SK,.05,.18,.25,loc=L)
    card(sm(T([(-148,-120),(-156,0),(-134,90),(-86,170),(-30,214),(10,222),(48,206),(98,160),(136,84),(154,0),(148,-120),(80,-205),(0,-220),(-80,-205)])),hy,SK,.05,.62,1.4,loc=L,d=.06)
    for q in(-1,1):
        ex=q*62;card(sm(T([(ex-42,-26),(ex-18,-46),(ex+20,-46),(ex+42,-24),(ex+20,-6),(ex-20,-6)])),f+.03,P('f6efe0'),.03,.1,.3,loc=L,d=.05)
        IR.append(card(sm(T([(ex-0+math.cos(a)*18,-25+math.sin(a)*18) for a in np.linspace(0,2*PI,10)[:-1]])),f-.10,simple('iris','1c120e',.12,0,0,1),.02,.03,.12,loc=L,d=.05))
        LD.append(card(sm(T([(ex-48,-24),(ex-24,-62),(ex+24,-62),(ex+48,-24),(ex+22,-35),(ex-22,-35)])),f-.1,SKD,.03,.04,.1,loc=L,d=.05))
        up=-46 if q>0 else 0;BR.append(card(sm(T([(ex-52*q,-66+up),(ex,-92+up),(ex+58*q,-100+up),(ex+54*q,-82+up),(ex,-70+up),(ex-48*q,-48+up)])),f-.05,HR,.04,.07,.1,loc=L,d=.05))
        card(sm(T([(q*70,46),(q*112,34),(q*120,80),(q*84,104)])),f+.12,P('c9946a',trans=.05),.03,.16,.3,loc=L)
    card(sm(T([(-13,-36),(13,-36),(20,30),(38,58),(18,76),(0,72),(-18,76),(-38,58),(-20,30)])),f+.02,P('c8946a',trans=.05),.04,.44,.4,loc=L,d=.05)
    for q in(-1,1):card(sm(T([(0,92),(q*40,82),(q*84,96),(q*112,74),(q*116,46),(q*132,60),(q*124,98),(q*84,122),(q*36,112),(0,108)])),f-.1,HR,.05,.1,.16,loc=L,d=.045)
    card(sm(T([(-46,128),(0,136),(72,104),(60,148),(16,172),(-26,160)])),f+.0,P('7a2f2c'),.03,.03,.1,loc=L,d=.05);card(sm(T([(-34,133),(0,140),(62,114),(54,132),(4,154),(-24,148)])),f-.06,P('f6efe0'),.02,.03,.1,loc=L,d=.05)
    card(sm(T([(-164,-60),(-176,-170),(-120,-250),(-10,-280),(110,-262),(174,-180),(162,-60),(140,-140),(60,-176),(-40,-160),(-130,-130)])),hy-.12,HR,.06,.4,.6,loc=L,d=.06)
    for k in range(6):card(sm(T([(-110+k*36,-214),(-90+k*40,-300-12*k),(-10+k*42,-338-10*k),(66+k*30,-300-8*k),(20+k*32,-262),(-50+k*36,-206)])),hy-.45+.05*k,HR if k%2 else P('38303a'),.04,.12,.25,loc=L,d=.06)
    tube([(L[0]+1.75,hy-.1,L[1]+.7),(L[0]+1.95,f-.1,L[1]+.86),(L[0]+1.5,f-.25,L[1]+.92)],.045,simple('pc','ffb224',.4))
    G['head']=[q for q in bpy.data.objects if q not in NB];G['body']=[q for q in NB if q not in pre]
    # the machine
    box(0,-1.6,-4.2,9.2,4.0,3.6,MET,bev=.18);box(0,-1.7,-2.28,8.7,3.7,.24,simple('glass','c8fbff',.2,0,1),bev=.05);box(0,-.2,-1.55,8.9,1.4,1.1,METD,(.32,0,0),.12)
    box(0,-3.72,-4.1,7.6,.5,1.1,simple('slot','0b0d10',.7),bev=.05)
    for z in(-3.72,-4.5):cyl(0,-3.95,z,.2,7.2,ST,(0,PI/2,0))
    for q in(-1,1):torus(q*3.95,-3.8,-4.1,.42,.1,simple('gear','c9973d',.3,1));cyl(q*3.95,-3.8,-4.1,.34,.18,METD,(PI/2,0,0))
    for k,c in enumerate(('ffb224','1f9a5a','b8503a')):cyl(2.6+k*.5,-3.75,-5.45,.17,.2,simple('bt'+c,c,.3,0,.7),(PI/2,0,0))
    for q in(-1,1):
        ab=set(bpy.data.objects);arm=[(q*2.6+L[0],-.9),(q*4.5,-1.6),(q*3.5,-2.2)];card(cap(arm[:2],1.5,1.1),y-.9,SH,.06,.42,.6,d=.06);card(cap(arm[1:],.95,.7),y-2.6,SH,.05,.32,.45,d=.05)
        G.setdefault('arms',[]).extend(q_ for q_ in bpy.data.objects if q_ not in ab)
        for k in range(4):card(cap([(q*(3.2-k*.02)-q*k*.3,-2.05),(q*3.1-q*k*.32,-2.55)],.32,.28),-3.75,SK,.03,.15,.16,d=.04)
    light('SPOT',(-7,-13,8),4200,'cfd8ff',1.6,(0,0,1)).data.spot_size=1.1;G['scan']=light('AREA',(0,-1.6,-1.6),420,'a9f4ff',5,(0,-.6,4));light('AREA',(8,-3,4),900,'ff9a5a',3,(0,0,1));light('AREA',(0,-15,-6),330,'ffe2c0',7,(0,0,-4));light('AREA',(-3,4,9),500,'6f8cff',4,(0,1,0))
    cam((0,-27,-.2),(0,0,-.5),50,25.6,1.1)
    G.update(IR=IR,BR=BR,LD=LD);G['base']={q.name:q.location.copy() for q in G['head']+G['body']+G['arms']}
def raju_pose(up=0.,look=(0,0),brow=(0,0),lid=0.,scan=1.,dx=0.,tilt=0.):
    pv=Vector((.25,0,.2));c,s=math.cos(tilt),math.sin(tilt)
    for q in G['head']:q.rotation_euler=(0,tilt,0);v=G['base'][q.name]-pv;q.location=pv+Vector((v.x*c+v.z*s+dx,v.y,-v.x*s+v.z*c+up))
    for q in G['body']+G['arms']:q.location=G['base'][q.name]+Vector((0,0,min(up,0) if q in G['body'] else min(0,up*.35)))
    for q in G['IR']:q.location+=Vector((look[0]*.2,0,look[1]*.13))
    for q,b in zip(G['BR'],brow):q.location+=Vector((0,0,b*.2))
    for q in G['LD']:q.location+=Vector((0,0,-.2*lid))
    G['scan'].data.energy=700*scan;bpy.data.materials['glass'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.25+7*scan

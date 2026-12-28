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
def desk(wood=('8a5633','7d4c2c','935d38'),key='ffe0b4',ke=9500):
    reset();r=random.Random(9)
    for k in range(9):box(-9+k*2.25,2.2,0,2.2,.4,24,P(wood[k%3]),bev=.04)
    for a,b,c in((-4.2,6.6,'2f7f7c'),(-3.5,6.9,'b8503a')):cyl(a+(.9 if c=='b8503a' else 0),1.2,b,.62,1.3,P(c),(PI/2,0,0));cyl(a+(.9 if c=='b8503a' else 0),.52,b,.48,.06,simple('ink'+c,c,.08,0,0,1),(PI/2,0,0))
    for k,c in enumerate(('d0a040','b8503a','2f7f7c','8a4b62')):
        x=3.0+k*.62;cyl(x,1.6,6.4+.15*(k%2),.2,3.6,P(c),(0,.05*(k-1),0));bpy.ops.mesh.primitive_cone_add(radius1=.2,depth=.5,location=(x-.05*(k-1)*2.0,1.6,4.35+.15*(k%2)),rotation=(PI,0,0));bpy.context.object.data.materials.append(P('e8cfa0'))
    for k in range(5):box(-3.4+.06*k,1.9-.1*k,-7.2,3.4,.08,2.4,P('efe6cf'),(0,.12-.03*k,0),.01)
    G['key']=light('SPOT',(-7,-12,9),ke,key,1.4,(0,0,0));G['key'].data.spot_size=1.0;light('AREA',(7,-10,-3),900,'9fc4e8',5,(0,0,0));light('AREA',(0,-14,-8),260,'ffcf9f',6,(0,0,0))
    cam((0,-27,-.6),(0,0,-.2),50,26,1.6)
    G['live']=[]
def desk_pose(tag,lift=0.,rot=0.,pen=None,stamp=None,hand=True,SKN=('8f5c3b','7c4e31'),SLV='efe4c8'):
    for o in G['live']:bpy.data.objects.remove(o,do_unlink=True)
    pre=set(bpy.data.objects);H=P(SKN[0],trans=.05);HD=P(SKN[1],trans=.05);SL=P(SLV)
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
    sm0=set(bpy.data.objects)
    card(sm(T([(-46,128),(0,136),(72,104),(60,148),(16,172),(-26,160)])),f+.0,P('7a2f2c'),.03,.03,.1,loc=L,d=.05);card(sm(T([(-34,133),(0,140),(62,114),(54,132),(4,154),(-24,148)])),f-.06,P('f6efe0'),.02,.03,.1,loc=L,d=.05)
    G['smile']=[q for q in bpy.data.objects if q not in sm0];sm0=set(bpy.data.objects);card(sm(T([(-46,158),(0,140),(50,152),(44,164),(0,152),(-40,168)])),f-.02,P('7a2f2c'),.03,.05,.1,loc=L,d=.04);G['frown']=[q for q in bpy.data.objects if q not in sm0]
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
def raju_pose(up=0.,look=(0,0),brow=(0,0),lid=0.,scan=1.,dx=0.,tilt=0.,sad=0.,**_):
    for q in G['smile']:q.hide_render=sad>.5
    for q in G['frown']:q.hide_render=sad<=.5
    pv=Vector((.25,0,.2));c,s=math.cos(tilt),math.sin(tilt)
    for q in G['head']:q.rotation_euler=(0,tilt,0);v=G['base'][q.name]-pv;q.location=pv+Vector((v.x*c+v.z*s+dx,v.y,-v.x*s+v.z*c+up))
    for q in G['body']+G['arms']:q.location=G['base'][q.name]+Vector((0,0,min(up,0) if q in G['body'] else min(0,up*.35)))
    for q in G['IR']:q.location+=Vector((look[0]*.2,0,look[1]*.13))
    for q,b in zip(G['BR'],brow):q.location+=Vector((0,0,b*.2))
    for q in G['LD']:q.location+=Vector((0,0,-.2*lid))
    G['scan'].data.energy=700*scan;bpy.data.materials['glass'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.25+7*scan

# ---------------------------------------------------------------- second half of the film
def live(fn):                                             # everything fn builds is thrown away at the next pose
    for o in G.get('live',[]):
        try:bpy.data.objects.remove(o,do_unlink=True)
        except ReferenceError:pass
    pre=set(bpy.data.objects);fn();G['live']=[o for o in bpy.data.objects if o not in pre]
def grip(x,z,y,q,skin,sleeve):                            # a hand holding an edge from the side q
    card(cap([(x+q*5,z-2.6),(x+q*2.3,z-1.15)],2.1,1.7),y+.3,P(sleeve),.06,.5,.8,d=.06);card(cap([(x+q*3.2,z-1.6),(x+q*1.7,z-.8),(x+q*.7,z-.2)],1.25,.95),y+.45,P(skin,trans=.05),.05,.35,.5,d=.05)
    card(sm([(x+q*1.2,z-.9),(x+q*.1,z-.55),(x+q*.05,z+.45),(x+q*.8,z+.75),(x+q*1.5,z+.1)]),y+.4,P(skin,trans=.05),.05,.35,.5,d=.05)
    for k in range(4):a=(x+q*.55,z-.55+k*.36);b=(x-q*(.55+.07*math.sin(k*1.3+.4)),z-.42+k*.34);card(cap([a,((a[0]+b[0])/2,(a[1]+b[1])/2+.05),b],.38,.31),y-.35,P(skin,trans=.05),.03,.16,.18,d=.04)
def feed(q,f,tag='plain'):                                # a note coming out of Raju's rollers: f 0..1
    zc=-3.1-3.0*f;note(q*2.0,-4.12,zc,.44,-q*.05*f,tag,thread=False,bend=lambda x,z:np.where(zc+z*.44>-4.15,-(zc+z*.44+4.15)*7.,.10*np.clip(-(zc+z*.44)-4.15,0,9)**1.5+.05*np.sin(x)))
def desk_two(a,sep=2.55,s=.5,z0=.2):                      # the shuffle
    for k in(0,1):t=a+k*PI;note(math.cos(t)*sep,1.0-.35*(math.sin(t)>0)-.1*k,z0+math.sin(t)*1.75,s,.06*math.sin(t*2)-.04,'plain2',thread=False,bend=lambda x,z:.05*np.sin(x))
def desk_fan(n):
    for k in range(int(round(n))+1):x,z,r=[(0,.3,-.03),(-1.3,2.9,.22),(1.4,3.2,-.2),(-1.5,-2.6,-.18),(1.5,-2.9,.17),(-.1,5.4,.05),(.2,-5.4,-.06)][k];note(x,1.3-.13*k if k else .55,z,.72,r,'plain2',thread=False,bend=lambda x,z:.05*np.sin(x))
def glow_pose(l):                                         # the paper lifts and light leaks from inside it
    note(0,1.0-l*.9,.4,1.06,-.03,'blank',thread=False,bend=lambda x,z:l*(.10*(x+4.5)**1.55-.2));G['leak'].data.energy=900*l
def terrain(a):
    n=G['tn'];X,Z,M=G['tg'];h=.95+a*M;o=G['to'].data;co=np.empty(len(o.vertices)*3,np.float32);o.vertices.foreach_get('co',co);co=co.reshape(-1,3);k=X.size;co[:k,1]=-h.ravel();co[k:k+n,1]=-h[0];o.vertices.foreach_set('co',co.ravel());o.update()
def relief():
    reset();nx,nz=230,300;x=np.linspace(-5.6,5.6,nx);z=np.linspace(-5.35,9.2,nz);X,Z=np.meshgrid(x,z)
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,nx*4,nz*4);c=cairo.Context(s);c.set_source_rgb(0,0,0);c.paint();sc=nx*4/11.2;c.scale(sc,sc);c.translate(5.6,9.2);S=.036;c.scale(S,S);c.translate(-100,-90-62);c.set_line_cap(1);c.set_source_rgb(1,1,1)
    c.move_to(100,200);c.line_to(100,175);c.curve_to(100,155,126.7,151.6,146,128.6);c.arc_negative(100,90,60,math.atan2(38.6,46),math.atan2(5.23,-59.77)-2*PI);c.set_line_width(56);c.stroke();c.arc(100,290,37,0,2*PI);c.fill();s.flush()
    m=np.ndarray((nz*4,nx*4,4),np.uint8,s.get_data())[...,0].copy();dt=cv2.distanceTransform(255-m,cv2.DIST_L2,5)/sc;di=cv2.distanceTransform(m,cv2.DIST_L2,5)/sc;M=1.05*np.exp(-((dt-.42)/.42)**2)*(m==0)-.72*np.clip(di/.28,0,1)*(m>0)+.0;M=cv2.resize(cv2.GaussianBlur(M.astype(np.float32),(0,0),6),(nx,nz),interpolation=cv2.INTER_AREA)[::-1]
    r=np.random.default_rng(2);M=M+cv2.GaussianBlur(r.normal(0,1,(nz,nx)).astype(np.float32),(0,0),2.2)*.16;G['tg']=(X,Z,M);G['tn']=nx
    V=[(a,-1.,b) for a,b in zip(X.ravel(),Z.ravel())]+[(a,-1.,Z[0,0]) for a in x]+[(a,0.,Z[0,0]) for a in x];Fc=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(nz-1) for i in range(nx-1)];b=nx*nz;Fc+=[(b+i,b+nx+i,b+nx+i+1,b+i+1) for i in range(nx-1)]
    me=bpy.data.meshes.new('t');me.from_pydata(V,[],Fc);o=bpy.data.objects.new('t',me);bpy.context.collection.objects.link(o);me.materials.append(P('efe4cb',bump=.9,scale=.9,trans=.05));G['to']=o
    for f in me.polygons[:len(Fc)-nx+1]:f.use_smooth=True
    fb=P('d9c49a',bump=.2);q=random.Random(5)
    for k in range(150):                                  # loose fibres lying on the surface and hanging from the cut edge
        a,b,an,l=q.uniform(-5.4,5.4),q.uniform(-5.2,9),q.uniform(0,6.3),q.uniform(.5,1.7);y=-1.0-q.uniform(0,.08);tube([(a+math.cos(an)*l*(t-.5)+q.uniform(-.1,.1),y+q.uniform(-.05,.05),b+math.sin(an)*l*(t-.5)) for t in(0,.35,.7,1)],q.uniform(.014,.03),fb)
    box(0,2,0,40,.3,40,P('1d3a4c'));light('SPOT',(-13,-7,4),9500,'ffe2b4',1.0,(0,0,1)).data.spot_size=1.2;light('AREA',(9,-9,-6),700,'7fb0e0',6,(0,0,0));light('AREA',(0,-13,-12),380,'ffd7a0',5,(0,0,-4));cam((0,-19.5,-17.5),(0,0,.55),50,26,3.5)
def holdset():
    reset();box(0,6,0,30,.2,30,P('1f4450'));box(0,5.7,-6.2,30,.5,3.2,P('17343e'));bx,bz=-.2,5.4
    ball(bx,1.5,bz,.72,simple('bulb','ffd9a0',.3,0,34),(1,1,1.12));cyl(bx,1.5,bz+1.05,.36,.7,simple('sock','2a1d16',.5));tube([(bx,1.5,12),(bx,1.5,9),(bx,1.5,bz+1.3)],.045,simple('wire','120e0c',.5))
    light('POINT',(bx,1.4,bz-.1),4200,'ffb469',.5);G['front']=light('AREA',(-5,-14,3),1100,'ffe6c8',5,(0,0,-2));light('AREA',(8,-6,-2),420,'7fb0d8',4,(0,0,0));light('AREA',(0,3,11),700,'ffa860',5,(0,5,2));cam((0,-27,-.4),(0,0,0),50,26,1.6);G['live']=[]
def hold_pose(z=-1.8,rx=0.,rz=0.,rot=0.,lit=0.,**_):
    def f():
        e=bpy.data.objects.new('E',None);bpy.context.collection.objects.link(e);pre=set(bpy.data.objects);note(0,0,0,.95,0,'wm_lit' if lit>.5 else 'wm_front',thread=False,bend=lambda x,z:.12*np.sin(x*.6+.5))
        for q in(-1,1):                                    # your own hands from below, thumbs in front
            card(cap([(q*5.6,-19),(q*4.3,-4.2)],3.6,2.2),-.1,P('efe4c8'),.06,.5,.9,d=.07);card(cap([(q*4.35,-4.6),(q*4.0,-2.2),(q*3.9,-.6)],1.6,1.6),.4,P('7c4e31',trans=.05),.05,.45,.6,d=.06)
            card(cap([(q*3.95,-3.0),(q*3.45,-1.9),(q*2.95,-1.0)],.95,.62),-.35,P('8f5c3b',trans=.05),.05,.32,.33,d=.045);card(cap([(q*3.03,-1.18),(q*2.95,-1.02)],.34,.36),-.66,P('d9a98a',trans=.05),.02,.05,.15,d=.035)
        for o in set(bpy.data.objects)-pre:
            if o.parent is None:o.parent=e
        e.location=(0,-1.4,z);e.rotation_euler=(rx,rot,rz)
    live(f);G['front'].data.energy=1100*(1-.75*lit)
def lightset():
    reset();W0,H0=1300,2200;ip,tp=f'{TMP}/big_ink.png',f'{TMP}/big_t.png';cv2.imwrite(ip,np.full((H0,W0,3),(200,226,236),np.uint8));s=cairo.ImageSurface(cairo.FORMAT_RGB24,W0,H0);c=cairo.Context(s);c.set_source_rgb(.30,.30,.30);c.paint();q=np.random.default_rng(3);c.save();c.translate(650,880);c.scale(3.1,3.1);c.translate(-100,-164);c.set_line_cap(1)
    for wd,v,al in((104,.12,.5),(86,.08,.85),(58,.95,1)):
        c.new_path();c.move_to(100,200);c.line_to(100,175);c.curve_to(100,155,126.7,151.6,146,128.6);c.arc_negative(100,90,60,math.atan2(38.6,46),math.atan2(5.23,-59.77)-2*PI);c.set_line_width(wd);c.set_source_rgba(v,v,v,al);c.stroke();c.arc(100,290,wd*.62,0,2*PI);c.set_source_rgba(v,v,v,al);c.fill()
    c.restore()
    for k in range(9000):x,y,an,l=q.uniform(0,W0),q.uniform(0,H0),q.uniform(0,6.3),q.uniform(30,120);v=q.choice([.05,.9],p=[.7,.3]);c.set_line_width(q.uniform(1,3.5));c.move_to(x,y);c.curve_to(x+math.cos(an+.4)*l*.3,y+math.sin(an+.4)*l*.3,x+math.cos(an-.3)*l*.7,y+math.sin(an-.3)*l*.7,x+math.cos(an)*l,y+math.sin(an)*l);c.set_source_rgba(v,v,v,.16);c.stroke()
    s.flush();cv2.imwrite(tp,cv2.GaussianBlur(np.ndarray((H0,W0,4),np.uint8,s.get_data())[...,:3].copy(),(0,0),1.6))
    card([(-6.5,-11),(6.5,-11),(6.5,11),(-6.5,11)],0,P('ecdfc0',img=ip,tmap=tp,bump=.8,scale=.55),0,0,d=.16,uvbox=(-6.5,-11,6.5,11),bend=lambda x,z:.28*np.sin(x*.55+z*.18));G['b1']=light('AREA',(0,7,1),9500,'ff9a35',5,(0,0,.6));G['b2']=light('POINT',(-.2,3.2,1.6),2600,'ffc766',.6);G['f']=light('AREA',(-6,-12,6),120,'ffdcb0',5,(0,0,0));cam((0,-27,.4),(0,0,-.2),50,26.9,.9)
def tiltset():
    reset()
    for i in range(6):R=14-i*2.2;card(sm([(math.cos(a)*R*(1+.02*math.sin(5*a+i)),math.sin(a)*R*1.12) for a in np.linspace(0,2*PI,26)[:-1]]),7.5-i*.5,P(['123f45','174c50','1c5a5c','226a69','2a7a76','338a83'][i]),.12)
    light('AREA',(-7,-14,9),3600,'fff0d8',3,(0,0,1));light('AREA',(7,-14,-4),1700,'bfe4e8',5,(0,0,0));light('AREA',(0,3,12),1400,'9ff0e0',5,(0,2,0));cam((0,-27,1.3),(0,0,-.2),50,26.6,1.3);G['live']=[]
def shade(p,real):                                        # thread colour for a tilt phase -1..1
    if not real:return '1f9a5a'
    k=min(1,max(0,(p-.05)/.6));a,b=(31,154,90),(31,111,224);k=round(k*6)/6;return '%02x%02x%02x'%tuple(int(u+(v-u)*k) for u,v in zip(a,b))
def tilt_pose(mode=0,p=0.,z=.6,th=1.,ph=0.,dip=0.,**_):
    def f():
        B=lambda x,z:.42*np.sin(x*.42+1.2)*(1 if p>=0 else .8)+.10*z
        if mode==0:                                       # your note alone, thread being woven in
            note(-.35,0,z,1.04,-.05,'wm_front',bend=B,rz=.42*p,rx=-.16*abs(p),tcol=shade(p,True),tn=int(round(7*th)));grip(3.95-.3*abs(p),z-.55,-1.7+1.2*(p if p>0 else 0)*-1,1,'8f5c3b','efe4c8')
            if 0<th<1:zz=z+2.05-4.3*th;card(cap([(-.86,zz-2.9),(-.86,zz)],.18,.18,4),-.75,thcol('1f9a5a'),.02,d=.1)
        elif mode==1:
            for zz,real in((4.15,True),(-1.85,False)):note(-.35,0,zz,1.0,-.08,'wm_front' if real else 'fakep',bend=B,rz=.45*p,rx=-.16*abs(p),tcol=shade(p,real));grip(3.85-.35*abs(p),zz-.55,-1.7-1.1*max(p,0),1,'8f5c3b' if real else 'c08a5e','efe4c8' if real else '7a4f96')
        else:                                             # Raju's note is only a photograph
            zz_=z
            C2=lambda x,z:B(x,z)*(1-ph)+ph*(.035*x*x+.02*z)-dip*.10*np.clip(-x+1,0,9)**1.4
            if ph>.02:card([(-4.95,-2.55),(4.95,-2.55),(4.95,2.55),(-4.95,2.55)],0,P('fbfaf5',rough=.35,bump=.05),0,0,d=.2,bend=lambda x,z:C2((x+.35)/1.02,(z-zz_)/1.02)*1.02-.10,loc=(-.35,z),rot=.05)
            note(-.35,0,z,1.02,-.05,'fake_nt',thread=False,bend=C2);grip(3.95,z-.55,-1.7,1,'c08a5e','7a4f96')
    live(f)
def lady():
    reset();r=random.Random(6);SK=P('a9734c',trans=.05);SKD=P('8d5c3a',trans=.05);HR=P('1f1a20');SR=P('b0476a');SR2=P('8a3354');GO=simple('gold','d9a441',.3,1)
    box(0,7,0,30,.2,30,P('2c4a78'))
    for x,h,w in((-5.6,9,3.),(5.6,10.5,3.2),(-2.6,6.6,2.4),(2.9,7.2,2.6)):
        box(x,5.6-abs(x)*.05,-9+h/2,w,.7,h,P('22395c' if h>8 else '1b2f4e'))
        for a in range(2):
            for b in range(int(h/1.6)):
                if r.random()<.35:box(x-.55+a*1.1,5.0,-7.6+b*1.5,.45,.08,.66,simple(f'w{x}{a}{b}','ffcf7a',.6,0,1.2),bev=.01)
    card(sm([(3.1+math.cos(a)*1.05,7.3+math.sin(a)*1.05) for a in np.linspace(0,2*PI,16)[:-1]]),6.4,simple('moon','ffe9b8',.6,0,1.8),.03)
    y=.8;L=(0,.9);T=lambda p:[(a/100,-b/100) for a,b in p]
    card(sm(T([(-250,170),(-230,60),(-150,-90),(0,-140),(150,-90),(230,60),(250,170)])),y+1.0,HR,.05,.5,.9,loc=(0,2.3),d=.08)
    card(sm(T([(-370,1100),(-345,600),(-270,380),(-120,292),(0,280),(120,292),(270,380),(345,600),(370,1100)])),y+.5,SR2,.06,.7,1.4,loc=L,d=.07);card(sm(T([(-300,1100),(-240,700),(-60,420),(120,300),(215,330),(150,520),(20,760),(-60,1100)])),y-.2,SR,.05,.25,.6,loc=L,d=.07);card(sm(T([(-62,110),(-66,250),(0,318),(66,250),(62,110)])),y-.05,SKD,.05,.25,.5,loc=L)
    tube([(x,y-.75-.25*math.cos(x),L[1]-2.75-.5*math.cos(x*.9)) for x in np.linspace(-1.2,1.2,9)],.05,GO);pre=set(bpy.data.objects);hy=y-.45;f=hy-.6;o0=(0,0)
    for q in(-1,1):card(sm(T([(q*146,-30),(q*176,-50),(q*184,0),(q*160,40),(q*140,20)])),hy+.25,SK,.05,.15,.22,loc=o0);ball(q*1.68,hy-.1,-.62,.13,GO)
    card(sm(T([(-150,-110),(-158,0),(-140,100),(-86,176),(0,206),(86,176),(140,100),(158,0),(150,-110),(86,-196),(0,-214),(-86,-196)])),hy,SK,.05,.62,1.4,loc=o0,d=.06)
    for q in(-1,1):
        card(sm(T([(0,-228),(q*70,-240),(q*160,-196),(q*190,-90),(q*172,10),(q*150,-40),(q*140,-110),(q*80,-160),(0,-206)])),hy-.18,HR,.05,.3,.45,loc=o0,d=.05)
        card(sm(T([(q*28,-84),(q*66,-104),(q*112,-92),(q*108,-80),(q*66,-90),(q*30,-72)])),f-.02,HR,.03,.05,.1,loc=o0,d=.05);cyl(q*.62,f-.22,.18,.56,.08,simple('dk%d'%q,'0b0c10',.08,0,0,1),(PI/2,0,0));torus(q*.62,f-.27,.18,.56,.045,GO)
        card(sm(T([(q*62,44),(q*112,34),(q*118,78),(q*80,98)])),f+.12,P('b67d55',trans=.05),.03,.14,.3,loc=o0)
    tube([(-.08,f-.28,.24),(0,f-.36,.30),(.08,f-.28,.24)],.04,GO);card(sm(T([(-13,-30),(13,-30),(18,34),(34,58),(14,74),(-14,74),(-34,58),(-18,34)])),f+.02,P('b67d55',trans=.05),.04,.38,.36,loc=o0,d=.05)
    card(sm(T([(-46,112),(-20,122),(0,120),(20,122),(46,112),(28,140),(0,150),(-28,140)])),f-.02,P('9a3f42'),.03,.10,.16,loc=o0,d=.045);ball(0,f+.02,.98,.12,simple('bindi','c0282c',.4),(1,.5,1))
    H=bpy.data.objects.new('H',None);bpy.context.collection.objects.link(H)
    for o in [o for o in bpy.data.objects if o not in pre and o is not H]:o.location.z+=2;o.parent=H
    G['H']=H;G['Hz']=L[1]-2
    cyl(-4.35,-2.2,-3.6,.09,13,simple('cane','f4f4f0',.35),(0,.10,0));cyl(-4.9,-2.2,-8.7,.10,2.4,simple('cane2','c23a30',.35),(0,.10,0))
    light('SPOT',(-7,-13,9),6800,'cfdcff',1.6,(0,0,-1)).data.spot_size=1.0;light('AREA',(8,-6,1),1300,'ffb56e',3,(0,0,0));light('AREA',(0,-15,-6),420,'ffd8b0',7,(0,0,-3));light('AREA',(2,4,8),900,'8fb0ff',4,(0,0,2));cam((0,-27,-.6),(0,0,-.7),50,25.6,1.3);G['live']=[];G['SK']=SK
def lady_pose(tilt=0.,nod=0.,fz=0.,nz=-3.55,**_):
    h=G['H'];h.location=(0,0,G['Hz']+nod);h.rotation_euler=(0,tilt,0)
    def f():
        SK=G['SK'];note(0,-1.9,nz,.80,.02,'all5',real=True,bend=lambda x,z:.15*np.sin(x*.7+.6),tcol='1f9a5a')
        for q in(-1,1):
            w=q*3.5;card(cap([(q*3.6,-9.6),(q*3.9,nz-2.6)],1.9,1.5),-1.2,P('8a3354'),.06,.45,.7,d=.06);card(cap([(q*3.9,nz-2.9),(w,nz-1.2)],.95,.95),-1.4,SK,.05,.3,.45,d=.05)
            if q>0:
                for k in range(4):a=(w+.45,nz-.85+k*.3);b=(w-.35,nz-.75+k*.29);card(cap([a,((a[0]+b[0])/2,(a[1]+b[1])/2+.05),b],.32,.27),-2.15,SK,.03,.13,.14,d=.045)
            else:card(cap([(w-.35,nz-1.7),(w+.0,nz-.75+fz*.5),(w+.12,nz+.0+fz)],.62,.42),-2.35,SK,.04,.22,.22,d=.04);card(cap([(w+.10,nz-.12+fz),(w+.12,nz+.02+fz)],.24,.25),-2.58,P('d9a08a',trans=.05),.02,.04,.1,d=.03)
    live(f)
def touchset():
    reset();card([(-7.5,-12),(9,-12),(9,12),(-7.5,12)],0,P('d8d6bf',bump=.55,scale=.7),.05,0,d=.4);G['bars']=[]
    for i in range(5):z=4.3-i*2.05;m=P('1d4f50',bump=.2,name=f'bar{i}').copy();o=card(cap([(-4.9,z-.42),(-.9,z+.42)],.72,.72),-.02,m,.02,.42,.34,d=.05);G['bars'].append(m)
    for k in range(4):tube([(x,-.03,8.6+.45*math.sin(x*1.1+k*.5)-.0) for x in np.linspace(-7,9,40)],.035,P('2f7f7c'))
    light('SPOT',(-13,-3.2,3),7200,'ffd9a8',.35,(0,0,0)).data.spot_size=1.1;light('AREA',(8,-10,-8),240,'7fb0e0',5,(0,0,0));cam((6.2,-24.5,-3.0),(.55,0,-.2),50,24.5,1.5);G['live']=[]
def touch_pose(fz=6.,n=0.,**_):
    for i,m in enumerate(G['bars']):
        p=m.node_tree.nodes['Principled BSDF'];on=i<round(n);p.inputs['Emission Color'].default_value=lin('ffa21a');p.inputs['Emission Strength'].default_value=1.7 if on else 0
    def f():
        x=-1.15;SK=P('a9734c',trans=.05);card(cap([(x+9,fz-5.2),(x+5.2,fz-2.6),(x+2.4,fz-.75),(x,fz)],2.9,1.75),-.62,SK,.05,.85,.9,d=.07);card(cap([(x+.55,fz-.16),(x+.12,fz-.02)],1.0,1.05),-1.42,P('e0ab90',trans=.05),.02,.12,.4,d=.05)
        card(cap([(x+10,fz-8.2),(x+6.4,fz-5.4),(x+4.6,fz-4.2)],2.7,2.2),-1.0,P('9a6842',trans=.05),.05,.8,.9,d=.08)
    live(f)
def markset():
    reset();box(0,4,0,40,.3,40,P('15181d'));light('SPOT',(-7,-13,9),6500,'fff0d8',1.6,(0,0,0)).data.spot_size=.9;light('AREA',(8,-6,3),900,'7fa6e8',4,(0,0,0));light('AREA',(0,-14,-8),240,'ffd2a0',7,(0,0,0));cam((0,-27,0),(0,0,.2),50,26,2.);G['live']=[]
def mark_pose(k=0.,hop=0.,**_):
    def f():
        a=np.array([(100,200),(100,175),(112,155),(135,140),(146,128.6)]+[(100+60*math.cos(t),90+60*math.sin(t)) for t in np.linspace(math.atan2(38.6,46),math.atan2(5.23,-59.77)-2*PI,18)[1:]]);b=np.stack([np.full(len(a),100.),np.linspace(205,28,len(a))],1);p=a+(b-a)*k;s=.030;z0=.8
        tube([((u-100)*s,-1.,z0-(v-164)*s) for u,v in p],28*s,P('f4f1ea',trans=.02));ball(0,-1.,z0-(290-164)*s+hop,37*s,simple('amber','ffb224',.4,0,1.3+1.5*k))
        for o in (ball((p[0][0]-100)*s,-1.,z0-(p[0][1]-164)*s,28*s,P('f4f1ea',trans=.02)),ball((p[-1][0]-100)*s,-1.,z0-(p[-1][1]-164)*s,28*s,P('f4f1ea',trans=.02))):pass
    live(f)
def pile_pose(n=1.):
    q=random.Random(11)
    def f():
        for k in range(int(round(n))):x,z,r=(0,.5,-.04) if k==0 else (q.uniform(-2.6,2.6),q.uniform(-5.2,6.0),q.uniform(-.7,.7));note(x,1.6-.05*k,z,.62,r,'fake_nt',thread=False,bend=lambda a,b:.05*np.sin(a))
    live(f)
def phone_pose(rz=0.,x=0.,z=0.,snap=0.,**_):
    def f():
        e=bpy.data.objects.new('E',None);bpy.context.collection.objects.link(e);pre=set(bpy.data.objects);rr=lambda w,h,r:[(sx*(w-r)+r*math.cos(a),sy*(h-r)+r*math.sin(a)) for sx,sy,a0 in((1,1,0),(-1,1,PI/2),(-1,-1,PI),(1,-1,1.5*PI)) for a in np.linspace(a0,a0+PI/2,7)]
        card(rr(1.75,3.45,.36),0,simple('body','15171c',.25,.4),.28,0);im=f'{TMP}/phone_{"b" if snap>.5 else "a"}.png';m=bpy.data.materials.get('scr'+im) or None
        if m is None:
            m=bpy.data.materials.new('scr'+im);m.use_nodes=True;n=m.node_tree;pb=n.nodes['Principled BSDF'];t=n.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(im);n.links.new(t.outputs[0],pb.inputs['Emission Color']);pb.inputs['Emission Strength'].default_value=1.0;pb.inputs['Base Color'].default_value=(0,0,0,1);pb.inputs['Roughness'].default_value=.3
        card(rr(1.6,3.25,.28),-.03,m,0,0,uvbox=(-1.6,-3.25,1.6,3.25));H=P('8f5c3b',trans=.05);HD=P('7c4e31',trans=.05)
        card(cap([(3.6,-9.4),(1.9,-4.6)],2.6,2.2),.5,P('efe4c8'),.06,.5,.9,d=.07);card(cap([(2.1,-5.2),(1.3,-2.4),(1.2,-.6)],1.7,2.1),.45,H,.05,.4,.7,d=.06);card(cap([(2.3,-3.4),(1.75,-2.0),(1.45,-.9)],.95,.62),-.28,H,.05,.3,.33,d=.045)
        for k in range(4):card(cap([(-2.1,-1.9+.75*k),(-1.5,-1.75+.75*k)],.62,.55),-.22,HD if k%2 else H,.04,.22,.26,d=.045)
        for o in set(bpy.data.objects)-pre:
            if o.parent is None:o.parent=e
        e.location=(x,-8.2,z);e.rotation_euler=(-.10*abs(rz),0,rz);e.scale=(.78,.78,.78)
    live(f)

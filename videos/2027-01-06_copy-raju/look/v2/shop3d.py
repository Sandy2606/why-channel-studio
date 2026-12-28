from kit import *
import random
def build():
    reset();P=paper;r=random.Random(7)
    WALL=P('9a5a40');WOOD=P('8f5a33');WOODD=P('6b4024');SK=P('b97f55',trans=.05);SKD=P('9a6440',trans=.05);SH=P('e9dfc6');SHB=P('6fa3a8');HR=P('2a2628');HRG=P('6d6866');BLK=simple('blk','17130f',.35);BR=simple('brass','c9973d',.3,1)
    box(0,5.6,0,16,.2,26,WALL)
    cols=['c98a3c','2f7f7c','b8503a','d8c79a','5b6f3e','8a4b62','d0a040','3a5f86']
    for z in(3.3,.3,-2.7,-5.7):                                   # shelves, jars, packets
        box(0,4.6,z,14,1.9,.22,WOOD)
        x=-6.4
        while x<6.3:
            w=r.uniform(.42,.62);h=r.uniform(1.2,1.9);c=r.choice(cols)
            if r.random()<.62:cyl(x+w,4.4+r.uniform(-.2,.2),z+.11+h/2,w,h,P(c));cyl(x+w,4.4,z+.11+h+.1,w*.9,.22,P(r.choice(['2b1c1a','c9b48a'])));box(x+w,4.4-w-.005,z+.11+h*.45,w*1.05,.03,h*.4,P('efe4c8'),bev=.01)
            else:box(x+w,4.3,z+.11+h/2,w*1.7,.7,h,P(c),(0,0,r.uniform(-.12,.12)));box(x+w,3.93,z+.11+h*.55,w*1.2,.03,h*.35,P('efe4c8'),bev=.01)
            x+=2*w+r.uniform(.12,.3)
    for sx in(-4.9,-4.1,4.15,4.95):                                # hanging sachet strips, the kirana signature
        c=r.choice(cols);c2=r.choice(cols)
        for k in range(8):
            z=9.2-k*.86;a=r.uniform(-.25,.25);box(sx+.05*math.sin(k),1.9 if abs(sx)>4.5 else 2.5,z,.68,.05,.80,P(c if k%2 else c2),(0,0,a),.02);box(sx+.05*math.sin(k),(1.9 if abs(sx)>4.5 else 2.5)-.035,z,.4,.03,.34,P('f1e8d0'),(0,0,a),.01)
    # counter
    box(0,-2.0,-8.6,13,3.0,2.6,WOOD);box(0,-2.15,-7.25,13.4,3.5,.2,WOODD)
    for x,c in((-3.9,'b8503a'),(3.75,'d0a040')):
        for i in range(26):ball(x+r.uniform(-.5,.5),-1.9+r.uniform(-.45,.45),-6.95+r.uniform(0,1.2),.17,P(r.choice(cols)))
        g=cyl(x,-1.9,-6.4,.78,1.5,lens_mat());cyl(x,-1.9,-5.55,.7,.24,P(c))
    # uncle
    y=.6;cx,cy=540,1010;S=.92;T=lambda p:[(q[0]*S,q[1]*S) for q in px(p)];L=(0,(960-cy)/100)
    body=[(-430,1100),(-400,760),(-330,440),(-250,330),(-110,268),(0,256),(110,268),(250,330),(330,440),(400,760),(430,1100)]
    card(sm(T(body)),y+.5,SHB,.06,.7,1.6,loc=L,d=.07)
    card(sm(T([(-70,100),(-80,250),(0,330),(80,250),(70,100)])),y-.05,SKD,.05,.25,.5,loc=L)
    for q in(-1,1):card(sm(T([(q*58,218),(q*142,246),(q*112,372),(q*8,322)]),8),y-.32,P('5b8f95'),.05,.08,.3,loc=L)
    card(sm(T([(-20,330),(20,330),(22,900),(-22,900)]),6),y-.28,P('649aa0'),.04,.02,.2,loc=L)
    for k in range(4):cyl(0,y-.36,L[1]-3.6-k*1.15,.07,.05,P('efe4c8'),(PI/2,0,0))
    card(sm(T([(120,470),(250,470),(244,600),(186,624),(126,600)]),6),y-.28,P('649aa0'),.04,.05,.3,loc=L);box(1.95,y-.42,L[1]-4.3,.09,.07,1.0,simple('pen','a8322a',.3),bev=.02)
    HL=L;hy=y-.45
    for q in(-1,1):
        card(sm(T([(q*160,-60),(q*196,-84),(q*216,-40),(q*204,20),(q*172,52),(q*152,20)])),hy+.25,SK,.05,.18,.25,loc=HL);card(sm(T([(q*170,-40),(q*192,-54),(q*200,-22),(q*188,12),(q*172,20)])),hy+.06,SKD,.02,.03,.2,loc=HL)
    head=[(-166,-120),(-174,0),(-156,96),(-112,170),(-50,212),(0,220),(50,212),(112,170),(156,96),(174,0),(166,-120),(100,-215),(0,-235),(-100,-215)]
    card(sm(T(head)),hy,SK,.05,.62,1.5,d=.07,loc=HL)
    f=hy-.6
    for q in(-1,1):                                               # cheeks, folds, eyes looking up
        card(sm(T([(q*62,40),(q*120,20),(q*138,70),(q*100,112),(q*60,92)])),f+.1,P('c08a60',trans=.05),.03,.14,.35,loc=HL)
        ex=q*68
        card(sm(T([(ex-44,-34),(ex-22,-60),(ex+20,-61),(ex+44,-36),(ex+22,-10),(ex-20,-9)])),f+.03,P('f6efe0'),.03,.1,.3,loc=HL,d=.05)
        card(sm(T([(ex+math.cos(a)*17,-50+math.sin(a)*17) for a in np.linspace(0,2*PI,10)[:-1]])),f-.10,simple('iris','2a1a12',.15,0,0,1),.02,.03,.12,loc=HL,d=.05)
        card(sm(T([(ex-50,-36),(ex-28,-70),(ex+26,-71),(ex+50,-38),(ex+24,-56),(ex-24,-55)])),f-.10,SKD,.03,.04,.1,loc=HL,d=.05)
        card(sm(T([(ex-48,-2),(ex,14),(ex+46,-4),(ex+30,16),(ex-26,18)])),f-.02,SKD,.02,.04,.1,loc=HL,d=.05)
        card(sm(T([(ex-56,-104+(8 if q<0 else -6)),(ex-10,-126),(ex+52,-112+(-6 if q<0 else 8)),(ex+48,-94),(ex,-104),(ex-48,-88)])),f-.05,HR,.04,.06,.1,loc=HL,d=.05)
    for k in range(3):card(sm(T([(-90+k*8,-152-k*19),(0,-162-k*19),(90-k*8,-152-k*19),(0,-156-k*19)]),6),f+.12,SKD,.02,.02,.1,loc=HL,d=.05)
    card(sm(T([(-16,-44),(16,-44),(26,30),(46,56),(26,78),(0,72),(-26,78),(-46,56),(-26,30)])),f+.02,P('c38c61',trans=.05),.04,.42,.42,loc=HL,d=.05)
    for q in(-1,1):card(sm(T([(0,84),(q*44,78),(q*88,100),(q*112,132),(q*70,126),(q*30,128),(0,118)])),f-.12,HR,.05,.14,.25,loc=HL,d=.05)
    card(sm(T([(-40,140),(0,146),(40,140),(22,162),(0,166),(-22,162)])),f-.0,P('8a4a3c'),.03,.06,.1,loc=HL,d=.05)
    card(sm(T([(-184,-50),(-206,-160),(-170,-252),(-70,-306),(60,-306),(172,-250),(206,-150),(184,-50),(166,-130),(120,-172),(30,-186),(-60,-184),(-140,-150)])),hy-.12,HR,.06,.42,.7,loc=HL,d=.07)
    for q,a,b in((-1,60,250),(1,70,236)):
        for k in range(4):card(sm(T([(q*(30+k*38),-292+k*14),(q*(70+k*36),-262+k*22),(q*(86+k*34),-190+k*24),(q*(60+k*36),-214+k*20)])),hy-.42+.04*k,HR if k%2 else HRG if k==2 else HR,.04,.07,.2,loc=HL,d=.06)
        card(sm(T([(q*168,-130),(q*190,-120),(q*186,-30),(q*170,-34)])),hy-.2,HRG,.04,.06,.1,loc=HL,d=.05)
    for q in(-1,1):torus(q*.63,f-.30,HL[1]+.30,.52,.038,BLK,s=(1,.92,1));cyl(q*.63,f-.30,HL[1]+.30,.5,.02,lens_mat(),(PI/2-.18,0,0));tube([(q*1.13,f-.30,HL[1]+.36),(q*1.5,f+.1,HL[1]+.4),(q*1.72,hy+.1,HL[1]+.35)],.03,BLK)
    tube([(-.13,f-.30,HL[1]+.36),(0,f-.42,HL[1]+.42),(.13,f-.30,HL[1]+.36)],.035,BLK)
    # raised arms with brass split pins, note, fingers
    nz,ny=3.45,-1.35
    for q in(-1,1):
        sh=(q*2.55,-4.6);el=(q*4.25,-1.7);wr=(q*3.55,1.9)
        card(cap([wr,((wr[0]+el[0])/2+q*.10,(wr[1]+el[1])/2),el],.62,.82),y-1.15,SK,.05,.3,.4,d=.05)
        card(cap([el,((sh[0]+el[0])/2+q*.05,(sh[1]+el[1])/2),sh],1.15,1.7),y-.75,SHB,.06,.42,.75,d=.06)
        card(cap([(el[0]-q*.05,el[1]+.55),(el[0],el[1]-.3)],1.12,1.2),y-1.22,P('5b8f95'),.05,.3,.5,d=.05);cyl(el[0],y-1.62,el[1]-.25,.13,.1,BR,(PI/2,0,0))
        card(sm([(wr[0]-.42,wr[1]-.2),(wr[0]+.42,wr[1]-.2),(wr[0]+.5,wr[1]+.55),(wr[0]+.2,wr[1]+1.05),(wr[0]-.3,wr[1]+1.05),(wr[0]-.52,wr[1]+.5)]),ny+.55,SK,.05,.25,.4)
        for k in range(4):
            a=(wr[0]+q*(.38-.02*k),wr[1]+.42+k*.27);b=(wr[0]-q*(.42+.06*math.sin(k*1.2)),wr[1]+.50+k*.255);card(cap([a,((a[0]+b[0])/2,(a[1]+b[1])/2+.05),b],.29,.25),ny-.18,SK,.03,.13,.14,d=.05)
    tag='fake_open';ip,tp=note_tex(tag,('fakewm','thread','lines'));note(0,ny,nz,.82,-.045,'fake_open',real=False)
    return nz,ny
if __name__=='__main__':
    nz,ny=build();w=int(sys.argv[1]) if len(sys.argv)>1 else 540;spp=int(sys.argv[2]) if len(sys.argv)>2 else 64
    bx,by,bz=-1.35,1.35,5.7
    ball(bx,by,bz,.5,simple('bulb','ffd9a0',.3,0,30),(1,1,1.12));cyl(bx,by,bz+.72,.26,.5,simple('sock','2a1d16',.5));tube([(bx,by,11),(bx,by,8),(bx,by,bz+.9)],.035,simple('wire','120e0c',.5))
    light('POINT',(bx,by-.1,bz-.1),2600,'ffb469',.45);light('SPOT',(-7,-13,7),5200,'ffdcb4',1.6,(0,0,-1)).data.spot_size=1.1;light('AREA',(8,-5,5),900,'86acd8',4,(0,0,0));light('AREA',(0,1.2,9.5),900,'ffa860',5,(0,5,0));light('AREA',(0,-14,-3),260,'ffcf9f',8,(0,0,0))
    cam((0,-27,.6),(0,0,-.1),50,26.2,1.1);render(f'{HERE}/A_shop.png',w,w*16//9,spp,ws=.35,exp=.35)

    if len(sys.argv)>3:                                             # data pass for the engraving test
        for o in bpy.data.objects:
            if o.type=='LIGHT':pass
        v=bpy.context.view_layer;v.use_pass_z=True;v.use_pass_normal=True;sc=bpy.context.scene;sc.camera.data.dof.use_dof=False;sc.cycles.samples=24
        sc.render.image_settings.media_type='MULTI_LAYER_IMAGE';sc.render.image_settings.file_format='OPEN_EXR_MULTILAYER';sc.render.filepath=TMP+'/pass.exr';bpy.ops.render.render(write_still=True)

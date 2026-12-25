"""python3 set.py hall|box W H SPP out.png"""
import sys,math,random
what,MV,OUT=sys.argv[1],sys.argv[5],sys.argv[6];FR=[int(v) for v in sys.argv[7:9]];sys.argv=[sys.argv[0]]+sys.argv[2:5]+['/home/claude/leak/scr.png',OUT]
s=open('/home/claude/tv/room/room.py').read();exec(s[:s.index("box('wall'")]);random.seed(3)
AMB=(1,.45,.06)
def emis(n,c,k):
    M=mat(n,(0,0,0));b=M.node_tree.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=k;return M
def light(k,loc,e,c,size=.5,rot=(0,0,0),kind='AREA'):
    l=bpy.data.lights.new(k,kind);l.energy=e;l.color=c
    if kind=='AREA':l.size=size
    else:l.shadow_soft_size=size
    o=bpy.data.objects.new(k,l);o.location=loc;o.rotation_euler=rot;S.collection.objects.link(o)
def text(s,loc,size,M,rot,ex=.0012):
    c=bpy.data.curves.new('t','FONT');c.body=s;c.size=size;c.extrude=ex;c.align_x='CENTER';c.align_y='CENTER'
    try:c.font=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf')
    except Exception:pass
    o=bpy.data.objects.new('t',c);o.location=loc;o.rotation_euler=rot;o.data.materials.append(M);S.collection.objects.link(o)
S.world=bpy.data.worlds.new('w');C=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',C);S.collection.objects.link(co);S.camera=co;C.sensor_fit='VERTICAL';C.sensor_height=36
if what=='hall':
    seat=mat('seat',(.30,.022,.025),.8,tex='cloth');sh=mat('shell',(.018,.018,.02),.35);car=mat('car',(.045,.012,.014),.95,tex='cloth');wl=mat('wl',(.16,.07,.05),.9,tex='cloth');wood=mat('wd',(.20,.10,.05),.45,tex='wood');cl=mat('cl',(.02,.02,.022),.9);PL=mat('PL',(.80,.70,.50),.45);PL.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.80,.50,1);PL.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.22;ivory=mat('iv',(.85,.80,.68),.5);br=mat('br',(.75,.5,.2),.25,1);step=emis('stp',AMB,3)
    DY=1.0;zf=lambda r:r*.22
    for r in range(7):
        y=5.2-r*DY;box('st',(0,y,zf(r)-.3),(9.6,DY,.6),car,0)
        for c in range(13):
            if c in(3,):continue
            x=(c-6)*.60
            box('back',(x,y-.20,zf(r)+.70),(.50,.10,.74),seat,.05,rot=(math.radians(8),0,0));box('shell',(x,y-.265,zf(r)+.66),(.52,.05,.70),sh,.03,rot=(math.radians(8),0,0));box('q',(x,y+.10,zf(r)+.42),(.50,.44,.13),seat,.05)
            for q in(-1,1):box('arm',(x+q*.30,y+.02,zf(r)+.60),(.055,.42,.05),wood,.015)
            lab=f"{'GFEDCBA'[r]}{c+10}"
            if r==4 and c==6:lab='W17'
            box('pl',(x,y-.392,zf(r)+.93),(.176,.010,.086),PL,.008,rot=(math.radians(8),0,0));text(lab,(x,y-.3995,zf(r)+.9305),.066,cl,(math.radians(98),0,0))
        for q in(-1.8-.30,-1.8+.30):box('sl',(q,y-.49,zf(r)+.005),(.02,.012,.02),step,0)
    for q in(-1,1):
        box('W',(q*4.75,2,2.8),(.1,16,7),wl,0)
        for k in range(6):
            y=8.2-k*1.7;box('pan',(q*4.66,y,2.4),(.08,1.35,3.2),wood,.02);box('ln',(q*4.60,y+.74,2.4),(.02,.03,3.2),emis(f'l{q}{k}',(1,.5,.2),1.6),0)
    box('F',(0,10.4,2.8),(10,.1,8),cl,0);box('ceil',(0,2,6.0),(10,18,.1),mat('ce',(.03,.028,.03),.9),0)
    for k in range(4):
        for q in(-2.6,0,2.6):box('dl',(q,8-k*2.4,5.94),(.16,.16,.02),emis(f'd{k}{q}',(1,.72,.42),2.2),.0)
    SW=8.4;SH=SW/2.24;cz=3.45
    bpy.ops.mesh.primitive_plane_add(size=1,location=(0,10.25,cz),rotation=(math.pi/2,0,0));p=bpy.context.object;p.scale=(SW,SH,1)
    M=bpy.data.materials.new('scr');M.use_nodes=True;N=M.node_tree;N.nodes.clear();e=N.nodes.new('ShaderNodeEmission');o=N.nodes.new('ShaderNodeOutputMaterial');im=N.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load(sys.argv[4]);N.links.new(im.outputs[0],e.inputs[0]);e.inputs[1].default_value=1.15;N.links.new(e.outputs[0],o.inputs[0]);p.data.materials.append(M)
    light('scrL',(0,9.6,cz),260,(.95,.95,1),7,(math.radians(-90),0,0));light('wm',(0,-1,5.5),60,(1,.62,.36),5)
    co.location=(.25,-2.75,3.75);co.rotation_euler=(math.radians(79.5),0,0);C.lens=30;C.dof.use_dof=True;C.dof.focus_distance=3.6;C.dof.aperture_fstop=8;S.view_settings.exposure=.75
else:
    fl=mat('fl',(.030,.032,.040),.32);mt=mat('mt',(.10,.105,.12),.34,.85);ed=mat('ed',(.30,.31,.34),.25,1);am=emis('am',AMB,7);br=mat('br',(.82,.56,.22),.22,1);dk=mat('dk',(.02,.02,.022),.5)
    box('floor',(0,0,-.05),(14,14,.1),fl,0);box('back',(0,4.2,3),(14,.1,8),mat('bk',(.035,.037,.046),.9),0)
    box('case',(0,0,.62),(1.5,.92,1.16),mt,.05)
    for x in(-.70,.70):
        for y in(-.41,.41):box('cr',(x,y,.62),(.14,.14,1.20),ed,.025)
    for z in(.10,1.14):box('rim',(0,0,z),(1.56,.98,.09),ed,.02)
    # the film: a strip with an amber edge runs through the case and out of both sides
    for q in(-1,1):
        box('film',(q*2.35,-.02,.62),(3.2,.62,.010),dk,0);box('e1',(q*2.35,-.335,.62),(3.2,.022,.022),am,0);box('e2',(q*2.35,.295,.62),(3.2,.022,.022),am,0)
        for k in range(9):[box('h',(q*(.92+k*.34)+u,v,.6265),(.07,.045,.004),emis(f'h{q}{k}{u}{v}',(1,.8,.5),1.0),0) for u in(-.085,.085) for v in(-.27,.235)];box('fr',(q*(.92+k*.34),-.018,.6265),(.30,.40,.004),emis(f'f{q}{k}',(.55,.42,.28),.55+.12*math.sin(k*2)),0)
    box('slot',(0,0,.62),(1.535,.70,.06),emis('sl',AMB,2.2),0)
    bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=.23,depth=.13,location=(0,-.52,.66),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(br);bpy.context.object.modifiers.new('b','BEVEL').width=.015
    bpy.ops.mesh.primitive_torus_add(major_radius=.15,minor_radius=.032,major_segments=64,location=(0,-.50,.90),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(ed)
    bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=.042,depth=.02,location=(0,-.592,.69),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(dk);box('kh',(0,-.592,.62),(.034,.02,.11),dk,0)
    light('k',(-2.6,-2.6,3.6),190,(1,.80,.60),1.4,(math.radians(42),0,math.radians(-44)));light('r',(2.8,1.6,2.6),150,(.50,.66,1),1.2,(math.radians(-58),0,math.radians(-58)*-1+math.radians(60)));light('t',(0,-.4,4.2),70,(1,.9,.8),1.0)
    co.location=(-2.5,-5.0,2.9);co.rotation_euler=(math.radians(67.5),0,math.radians(-26.5));C.lens=40;C.dof.use_dof=True;C.dof.focus_distance=5.7;C.dof.aperture_fstop=3.2;S.view_settings.exposure=1.0
S.render.engine='CYCLES';S.cycles.samples=SPP;S.cycles.use_denoising=True;S.cycles.max_bounces=4;S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.05;S.render.use_persistent_data=True;S.render.resolution_x=W;S.render.resolution_y=H;S.view_settings.view_transform='AgX'
S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=95
from bpy_extras.object_utils import world_to_camera_view as wc
from mathutils import Vector
import os,json,time
exec(open('/home/claude/leak/moves.py').read())

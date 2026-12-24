import re,sys,math
s=open('/home/claude/tv/room/room.py').read();exec(s[:s.index("box('wall'")])
import random;random.seed(3)
blk2=mat('b2',(.012,.012,.014),.8);car=mat('car',(.05,.012,.014),.95,tex='cloth');seat=mat('seat',(.16,.018,.022),.85,tex='cloth');arm=mat('arm',(.02,.02,.022),.5);dk=mat('dk',(.03,.028,.03),.9);skin=mat('hair',(.012,.009,.008),.6);sh=[mat(f's{i}',c,.9) for i,c in enumerate([(.03,.05,.09),(.07,.06,.05),(.03,.06,.05),(.08,.03,.03)])]
RW,DY=11,1.05
def zf(r):return r*.30
for r in range(8):
    y=5.6-r*DY;box('st',(0,y,zf(r)-.25),(9.2,DY,.5),car,0)
    for c in range(RW):
        x=(c-(RW-1)/2)*.66
        box('b',(x,y-.18,zf(r)+.62),(.54,.13,.78),seat,.05);box('q',(x,y+.10,zf(r)+.40),(.54,.46,.14),seat,.05);box('a',(x+.33,y+.05,zf(r)+.52),(.06,.44,.07),arm,.015)
        if r<7 and random.random()<.62 and not(r==4 and c==5) and not(r>4):
            m=random.choice(sh)
            bpy.ops.mesh.primitive_uv_sphere_add(radius=.115,location=(x+random.uniform(-.05,.05),y-.02,zf(r)+1.16));o=bpy.context.object;o.scale=(.82,.95,1.12);o.data.materials.append(skin);[setattr(p,'use_smooth',True) for p in o.data.polygons]
            box('sho',(x,y-.01,zf(r)+.86),(.44,.22,.30),m,.10)
box('L',(-4.7,2,2.6),(.1,14,7),dk,0);box('R',(4.7,2,2.6),(.1,14,7),dk,0);box('F',(0,10.2,2.6),(10,.1,7),blk2,0);box('C',(0,2,6.1),(10,16,.1),blk2,0)
for y in(1.5,4.2,6.9):
    for x in(-4.62,4.62):
        l=bpy.data.lights.new('w','POINT');l.energy=9;l.color=(1,.5,.22);l.shadow_soft_size=.06;lo=bpy.data.objects.new('w',l);lo.location=(x*.965,y,3.2);S.collection.objects.link(lo);box('fx',(x,y,3.2),(.06,.14,.4),mat('fx',(.6,.35,.15),.4,1),.01)
SW,SH=8.2,8.2/2.24;cz=3.35
bpy.ops.mesh.primitive_plane_add(size=1,location=(0,10.1,cz),rotation=(math.pi/2,0,0));p=bpy.context.object;p.scale=(SW,SH,1)
M=bpy.data.materials.new('scr');M.use_nodes=True;N=M.node_tree;N.nodes.clear();e=N.nodes.new('ShaderNodeEmission');o=N.nodes.new('ShaderNodeOutputMaterial');im=N.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load(sys.argv[4]);N.links.new(im.outputs[0],e.inputs[0]);e.inputs[1].default_value=2.6;N.links.new(e.outputs[0],o.inputs[0]);p.data.materials.append(M)
y=5.6-4*DY;Z=zf(4);px=.0
def ball(x,yy,z,r,sc,m):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=r,location=(x,yy,z));o=bpy.context.object;o.scale=sc;o.data.materials.append(m);[setattr(p,'use_smooth',True) for p in o.data.polygons];return o
ball(px,y-.05,Z+1.24,.118,(.80,.95,1.10),skin)
for q in(-1,1):ball(px+q*.095,y-.03,Z+1.22,.026,(.5,.9,1.3),skin)
ball(px,y-.02,Z+1.08,.062,(1,1,1.5),skin);ball(px,y-.02,Z+.86,.25,(1.02,.52,.72),sh[0])
def limb(p,q,r,m):
    from mathutils import Vector
    p,q=Vector(p),Vector(q);d=q-p;bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=r,depth=d.length,location=(p+q)/2,rotation=d.to_track_quat('Z','Y').to_euler());bpy.context.object.data.materials.append(m)
hx,hy,hz=px+.27,y+.22,Z+1.36
limb((px+.20,y,Z+.92),(px+.33,y+.12,Z+1.02),.055,sh[0]);limb((px+.33,y+.12,Z+1.02),(hx+.01,hy,hz-.11),.042,sh[0]);ball(hx+.01,hy+.01,hz-.10,.046,(1,.8,1.1),skin)
box('ph',(hx,hy,hz),(.178,.012,.088),blk2,.008)
PM=bpy.data.materials.new('pm');PM.use_nodes=True;n=PM.node_tree;n.nodes.clear();e=n.nodes.new('ShaderNodeEmission');o=n.nodes.new('ShaderNodeOutputMaterial');im2=n.nodes.new('ShaderNodeTexImage');im2.image=bpy.data.images.load(sys.argv[4]);n.links.new(im2.outputs[0],e.inputs[0]);e.inputs[1].default_value=1.5;n.links.new(e.outputs[0],o.inputs[0])
bpy.ops.mesh.primitive_plane_add(size=1,location=(hx,hy-.0075,hz),rotation=(math.pi/2,0,0));p=bpy.context.object;p.scale=(.164,.0745,1);p.data.materials.append(PM)
S.world=bpy.data.worlds.new('w')
C=bpy.data.cameras.new('c');C.lens=25;C.dof.use_dof=True;C.dof.focus_distance=1.38;C.dof.aperture_fstop=9;C.sensor_fit='VERTICAL';C.sensor_height=36;co=bpy.data.objects.new('c',C);co.location=(.12,y-1.18,Z+1.62);co.rotation_euler=(math.radians(92.5),0,0);S.collection.objects.link(co);S.camera=co
S.render.engine='CYCLES';S.cycles.samples=SPP;S.cycles.use_denoising=True;S.render.resolution_x=W;S.render.resolution_y=H;S.view_settings.view_transform='AgX';S.view_settings.exposure=1.1
S.render.image_settings.file_format='PNG';S.render.filepath=sys.argv[5];bpy.ops.render.render(write_still=True)

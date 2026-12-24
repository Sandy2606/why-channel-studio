import bpy,math,sys
W,H,SPP=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
def mat(n,c,r=.6,m=0,tex=None):
    M=bpy.data.materials.new(n);M.use_nodes=True;N=M.node_tree;b=N.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    if tex=='wood':
        w=N.nodes.new('ShaderNodeTexWave');w.inputs['Scale'].default_value=1.3;w.inputs['Distortion'].default_value=9;w.inputs['Detail'].default_value=4;w.inputs['Detail Scale'].default_value=1.6
        co=N.nodes.new('ShaderNodeTexCoord');mp=N.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.35,3,3);N.links.new(co.outputs['Object'],mp.inputs[0]);N.links.new(mp.outputs[0],w.inputs[0])
        r2=N.nodes.new('ShaderNodeValToRGB');r2.color_ramp.elements[0].color=(*[x*.55 for x in c],1);r2.color_ramp.elements[1].color=(*c,1);N.links.new(w.outputs[1],r2.inputs[0]);N.links.new(r2.outputs[0],b.inputs['Base Color'])
    if tex=='cloth':
        n=N.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=180;bp=N.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.35;N.links.new(n.outputs[0],bp.inputs['Height']);N.links.new(bp.outputs[0],b.inputs['Normal'])
    return M
def box(n,loc,dim,M,bev=.01,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot);o=bpy.context.object;o.name=n;o.scale=dim;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if bev:
        m=o.modifiers.new('b','BEVEL');m.width=bev;m.segments=4
        for p in o.data.polygons:p.use_smooth=True
    o.data.materials.append(M);return o
wall=mat('wall',(.30,.27,.25),.9);floor=mat('floor',(.17,.09,.05),.35,tex='wood');wood=mat('wood',(.22,.11,.055),.4,tex='wood');blk=mat('blk',(.01,.01,.012),.25);sofa=mat('sofa',(.10,.13,.17),.95,tex='cloth');cush=mat('cush',(.55,.27,.07),.95,tex='cloth');rug=mat('rug',(.22,.18,.15),1,tex='cloth');brass=mat('brass',(.75,.5,.2),.25,1);leaf=mat('leaf',(.05,.14,.04),.5);pot=mat('pot',(.4,.2,.12),.7);cream=mat('cream',(.7,.62,.5),.8)
box('wall',(0,3,1.5),(9,.1,4),wall,0);box('floor',(0,0,-.05),(9,8,.1),floor,0);box('sideL',(-2.6,0,1.5),(.1,8,4),wall,0);box('sideR',(2.6,0,1.5),(.1,8,4),wall,0);box('ceil',(0,0,3.3),(9,8,.1),wall,0)
box('unit',(0,2.68,.32),(2.7,.44,.36),wood,.012)
for x in(-.675,.675):box('gap',(x*0+(-.45 if x<0 else .45),2.455,.32),(.008,.01,.34),blk,0)
box('rug',(0,1.2,.012),(2.6,1.7,.02),rug,.01)
# TV 65 inch-ish, screen 2.40:1 film sits inside a 16:9 panel
GL=mat('gl',(0,0,0));GL.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.62,.32,1);GL.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=9
TW,TH=1.62,.911;cz=1.18
box('tv',(0,2.88,cz),(TW+.03,.045,TH+.03),blk,.006)
bpy.ops.mesh.primitive_plane_add(size=1,location=(0,2.856,cz),rotation=(math.pi/2,0,0));p=bpy.context.object;p.scale=(TW,TH,1)
M=bpy.data.materials.new('scr');M.use_nodes=True;N=M.node_tree;N.nodes.clear();e=N.nodes.new('ShaderNodeEmission');o=N.nodes.new('ShaderNodeOutputMaterial');im=N.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load(sys.argv[4]);N.links.new(im.outputs[0],e.inputs[0]);e.inputs[1].default_value=4.5;N.links.new(e.outputs[0],o.inputs[0]);p.data.materials.append(M)
box('glow',(0,2.93,cz),(TW*.92,.01,TH*.86),GL,0)
box('bar',(0,2.62,.535),(.95,.09,.065),blk,.02)
# plant, lamp, books, sofa back in the foreground
import random;random.seed(4)
bpy.ops.mesh.primitive_cylinder_add(radius=.15,depth=.32,location=(-1.13,2.5,.16));bpy.context.object.data.materials.append(pot)
for k in range(26):
    a=random.random()*6.28;t=.25+random.random()*.7;h=.35+random.random()*.32
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=8,radius=1,location=(-1.13+math.cos(a)*t*.33,2.5+math.sin(a)*t*.28,h),rotation=(random.uniform(-.9,.9),random.uniform(-.9,.9),a));q=bpy.context.object;q.scale=(.15,.055,.006);q.data.materials.append(leaf)
    for f in q.data.polygons:f.use_smooth=True
bpy.ops.mesh.primitive_cylinder_add(radius=.012,depth=1.5,location=(1.06,2.62,.75));bpy.context.object.data.materials.append(brass)
bpy.ops.mesh.primitive_cylinder_add(radius=.14,depth=.02,location=(1.06,2.62,.02));bpy.context.object.data.materials.append(brass)
bpy.ops.mesh.primitive_cone_add(radius1=.2,radius2=.13,depth=.27,end_fill_type='NOTHING',location=(1.06,2.62,1.58));sh=bpy.context.object;SM=mat('shade',(.9,.6,.3),.9);SM.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.5,.18,1);SM.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1.3;sh.data.materials.append(SM)
for i,(w,c) in enumerate([(.035,(.4,.08,.05)),(.045,(.1,.2,.25)),(.03,(.6,.5,.3)),(.04,(.08,.1,.08))]):box('bk',(-1.12+i*.05,2.68,.62),(w,.16,.22+.02*(i%2)),mat(f'b{i}',c),.003)
box('sofaB',(0,-.62,.42),(2.5,.3,.80),sofa,.1)
for x in(-.62,.62):box('sofaC',(x,-.5,.66),(1.2,.24,.5),sofa,.1)
box('cu',(.72,-.36,.92),(.44,.16,.40),cush,.07,(-.15,.25,.1))
L=bpy.data.lights.new('l','POINT');L.energy=11;L.color=(1,.55,.25);L.shadow_soft_size=.1;lo=bpy.data.objects.new('l',L);lo.location=(1.06,2.62,1.55);S.collection.objects.link(lo)
A=bpy.data.lights.new('a','AREA');A.energy=5;A.size=3;A.color=(.45,.6,1);ao=bpy.data.objects.new('a',A);ao.location=(-1.5,-1.5,3.1);S.collection.objects.link(ao)
w=bpy.data.worlds.new('w');S.world=w
C=bpy.data.cameras.new('c');C.lens=37;C.sensor_fit='VERTICAL';C.sensor_height=36;C.dof.use_dof=True;C.dof.focus_distance=4.4;C.dof.aperture_fstop=2.2;co=bpy.data.objects.new('c',C);co.location=(0,-1.55,1.32);co.rotation_euler=(math.radians(88.2),0,0);S.collection.objects.link(co);S.camera=co
S.render.engine='CYCLES';S.cycles.samples=SPP;S.cycles.use_denoising=True;S.cycles.max_bounces=6;S.render.resolution_x=W;S.render.resolution_y=H;S.view_settings.view_transform='AgX';S.view_settings.exposure=1.0;S.render.threads_mode='AUTO'
S.render.image_settings.file_format='PNG';S.render.filepath=sys.argv[5];bpy.ops.render.render(write_still=True)
from bpy_extras.object_utils import world_to_camera_view as wc
from mathutils import Vector
print('SCR',[(round(q.x*W,1),round((1-q.y)*H,1)) for q in[wc(S,co,Vector((x,2.856,z))) for x,z in((-TW/2,cz+TH/2),(TW/2,cz+TH/2),(TW/2,cz-TH/2),(-TW/2,cz-TH/2))]])

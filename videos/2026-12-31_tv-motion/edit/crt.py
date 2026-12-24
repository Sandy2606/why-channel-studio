import re,sys
s=open('/home/claude/tv/room/room.py').read()
head=s[:s.index("box('wall'")]
exec(head)
import random
wall2=mat('w2',(.33,.40,.34),.9);dw=mat('dw',(.20,.10,.05),.45,tex='wood');pl=mat('pl',(.045,.04,.04),.35);gr=mat('gr',(.02,.02,.02),.8);cloth=mat('cl',(.75,.68,.55),1,tex='cloth');ch=mat('ch',(.7,.7,.7),.2,1);red=mat('rd',(.5,.05,.04),.4)
box('wall',(0,1.0,1),(6,.1,4),wall2,0);box('table',(0,.45,.30),(1.7,.75,.06),dw,.01);box('tf',(0,.12,.12),(1.6,.05,.32),dw,.01);box('floor',(0,0,-.05),(6,4,.02),floor,0)
box('lace',(0,.40,.334),(1.25,.72,.008),cloth,.003)
box('case',(0,.50,.72),(1.06,.5,.76),dw,.05);box('front',(0,.255,.72),(1.0,.04,.70),pl,.035)
SW,SH=.72,.54;sx=-.11;cz=.74
bpy.ops.mesh.primitive_grid_add(x_subdivisions=40,y_subdivisions=30,size=1,location=(sx,.222,cz),rotation=(math.pi/2,0,0));p=bpy.context.object;p.scale=(SW,SH,1)
box('bez',(sx,.236,cz),(SW+.05,.02,SH+.05),gr,.03)
M=bpy.data.materials.new('scr');M.use_nodes=True;N=M.node_tree;N.nodes.clear();e=N.nodes.new('ShaderNodeEmission');o=N.nodes.new('ShaderNodeOutputMaterial');im=N.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load(sys.argv[4]);N.links.new(im.outputs[0],e.inputs[0]);e.inputs[1].default_value=2.5;N.links.new(e.outputs[0],o.inputs[0]);p.data.materials.append(M)
for z in(.95,.82):
    bpy.ops.mesh.primitive_cylinder_add(radius=.042,depth=.035,location=(.385,.225,z),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(ch);box('k',(.385,.20,z),(.012,.03,.07),gr,.003)
for i in range(9):box('g',(.385,.232,.50+i*.026),(.13,.006,.010),gr,.002)
for a in(-.5,.5):
    bpy.ops.mesh.primitive_cylinder_add(radius=.005,depth=.62,location=(a*.36,.5,1.1+.27),rotation=(0,a*1.15,0));bpy.context.object.data.materials.append(ch)
bpy.ops.mesh.primitive_uv_sphere_add(radius=.05,location=(0,.5,1.10));bpy.context.object.data.materials.append(gr)
bpy.ops.mesh.primitive_cylinder_add(radius=.055,depth=.16,location=(-.66,.35,.415));bpy.context.object.data.materials.append(red)
for k in range(9):
    a=k*.7;bpy.ops.mesh.primitive_uv_sphere_add(segments=14,ring_count=8,radius=.04,location=(-.66+math.cos(a)*.055,.35+math.sin(a)*.05,.55+.035*(k%3)));bpy.context.object.data.materials.append(mat(f'fl{k}',[(.8,.35,.02),(.85,.6,.05),(.6,.05,.05)][k%3],.8))
L=bpy.data.lights.new('l','AREA');L.energy=28;L.size=.7;L.color=(1,.70,.42);lo=bpy.data.objects.new('l',L);lo.location=(1.3,-1.0,2.1);lo.rotation_euler=(math.radians(42),0,math.radians(42));S.collection.objects.link(lo)
S.world=bpy.data.worlds.new('w')
C=bpy.data.cameras.new('c');C.lens=44;C.sensor_fit='VERTICAL';C.sensor_height=36;C.dof.use_dof=True;C.dof.focus_distance=2.55;C.dof.aperture_fstop=3;co=bpy.data.objects.new('c',C);co.location=(0,-2.35,.92);co.rotation_euler=(math.radians(87.6),0,0);S.collection.objects.link(co);S.camera=co
S.render.engine='CYCLES';S.cycles.samples=SPP;S.cycles.use_denoising=True;S.render.resolution_x=W;S.render.resolution_y=H;S.view_settings.view_transform='AgX';S.view_settings.exposure=.6
S.render.image_settings.file_format='PNG';S.render.filepath=sys.argv[5];bpy.ops.render.render(write_still=True)
from bpy_extras.object_utils import world_to_camera_view as wc
from mathutils import Vector
print('SCR',[(round(q.x*W,1),round((1-q.y)*H,1)) for q in[wc(S,co,Vector((x,.222,z))) for x,z in((sx-SW/2,cz+SH/2),(sx+SW/2,cz+SH/2),(sx+SW/2,cz-SH/2),(sx-SW/2,cz-SH/2))]])

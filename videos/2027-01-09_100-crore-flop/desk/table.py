# python3 table.py out.png count [spp] [cam] : n bundles of genuine-note tops on a dark desk under one lamp
import bpy,sys,math,random
from mathutils import Vector
D='/home/claude/tbl/'
def build():
    bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.use_denoising=True;S.cycles.denoiser='OPENIMAGEDENOISE';S.cycles.max_bounces=4;S.render.use_persistent_data=True
    S.render.resolution_x,S.render.resolution_y=1080,1920;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
    def mat(name,img=None,col=(1,1,1,1),rough=.6,scale=None):
        m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree;b=n.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=rough
        if img:t=n.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(D+img);n.links.new(t.outputs[0],b.inputs['Base Color'])
        else:b.inputs['Base Color'].default_value=col
        return m
    M=[mat('note','note2.png',rough=.8),mat('edge','edge.png',rough=.9),mat('band',None,(.80,.74,.60,1),.7)];W=mat('wood','wood.png',rough=.50)
    bpy.ops.mesh.primitive_plane_add(size=3);p=bpy.context.object;p.data.materials.append(W)
    L,B,H=.150,.066,.0125
    import bmesh
    def box(l,b,h,ms):
        me=bpy.data.meshes.new('b');bm=bmesh.new();x,y=b/2,l/2;V=[bm.verts.new(v) for v in((-x,-y,0),(x,-y,0),(x,y,0),(-x,y,0),(-x,-y,h),(x,-y,h),(x,y,h),(-x,y,h))]
        uv=bm.loops.layers.uv.new()
        for idx,mi in(((4,5,6,7),ms[0]),((3,2,1,0),ms[0]),((0,1,5,4),ms[1]),((1,2,6,5),ms[1]),((2,3,7,6),ms[1]),((3,0,4,7),ms[1])):
            f=bm.faces.new([V[i] for i in idx]);f.material_index=mi
            U=((0,1),(0,0),(1,0),(1,1)) if mi==0 else ((0,0),(1,0),(1,1),(0,1))
            for lo,u in zip(f.loops,U):lo[uv].uv=u
        bm.to_mesh(me);bm.free();[me.materials.append(m) for m in M];return me
    A=box(L,B,H,(0,1));C=box(.030,B+.0012,H+.0012,(2,2));R=random.Random(7);O=[]
    bv=lambda o:None
    for i in range(100):                                    # 20 stacks of five, 5 across and 4 deep; removed from the front right
        s,k=divmod(i,5);r,c=divmod(s,5);x=(c-2)*.0775;y=(1.5-r)*.166;e=bpy.data.objects.new('e',None);bpy.context.collection.objects.link(e)
        for me in(A,C):
            o=bpy.data.objects.new('o',me);o.parent=e;bpy.context.collection.objects.link(o)
        C0=(x+R.uniform(-.002,.002),y+R.uniform(-.003,.003),k*(H+.0010)+.0004);e.location=C0;e.rotation_euler[2]=R.uniform(-.045,.045)+(math.pi if R.random()<.3 else 0);O.append(e)
    def area(loc,to,size,e,col):
        l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=size;l.color=col;o=bpy.data.objects.new('l',l);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();bpy.context.collection.objects.link(o)
    area((-.42,.42,.62),(0,0,0),.20,13,(1,.82,.60));area((.7,-.5,.9),(0,0,0),.9,5,(.62,.74,1))
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.012,.014,.020,1)
    c=bpy.data.cameras.new('c');c.lens=42;c.sensor_fit='VERTICAL';c.sensor_height=36;c.dof.use_dof=True;c.dof.aperture_fstop=5.6;co=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(co);S.camera=co
    return S,co,O
def cam(co,loc,to):
    co.location=loc;co.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();co.data.dof.focus_distance=(Vector(to)-Vector(loc)).length
def hide(e,v):
    for o in e.children:o.hide_render=v
if __name__=='__main__':
    import time;S,co,O=build();n=int(sys.argv[2]);S.cycles.samples=int(sys.argv[3])
    cam(co,(0,-.74,.92),(0,-.045,0));[hide(e,i>=n) for i,e in enumerate(O)]
    S.render.filepath=sys.argv[1];t=time.time();bpy.ops.render.render(write_still=True);print('sec',time.time()-t)

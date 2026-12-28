# 3D paper diorama kit (Blender Cycles, CPU). Units: 1 = 100 px of the 1080x1920 frame. x right, z up, camera at -y.
import bpy,math,sys,os,numpy as np,cairo,cv2
from mathutils import Vector
from scipy.spatial import Delaunay
PI=math.pi;HERE=os.path.dirname(os.path.abspath(__file__));TMP='/tmp/raju';os.makedirs(TMP,exist_ok=True)
def lin(h):return tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 if int(h[i:i+2],16)>10 else int(h[i:i+2],16)/255/12.92 for i in(0,2,4))+(1,)
U=lambda x,y:((x-540)/100,(960-y)/100)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
_m={}
def paper(col,name=None,trans=.12,rough=.85,bump=.35,img=None,tmap=None,scale=1.):
    k=(col,trans,rough,bump,img,tmap,scale)
    if k in _m:return _m[k]
    m=bpy.data.materials.new(name or 'p');m.use_nodes=True;n=m.node_tree;N=n.nodes;L=n.links;N.clear()
    o=N.new('ShaderNodeOutputMaterial');p=N.new('ShaderNodeBsdfPrincipled');p.inputs['Roughness'].default_value=rough;p.inputs['Specular IOR Level'].default_value=.25
    tc=N.new('ShaderNodeTexCoord')
    f=N.new('ShaderNodeTexNoise');f.inputs['Scale'].default_value=26*scale;f.inputs['Detail'].default_value=8;L.new(tc.outputs['Object'],f.inputs['Vector'])
    g=N.new('ShaderNodeTexNoise');g.inputs['Scale'].default_value=2.2;g.inputs['Detail'].default_value=3;L.new(tc.outputs['Object'],g.inputs['Vector'])
    mix=N.new('ShaderNodeMix');mix.data_type='RGBA';mix.blend_type='MULTIPLY';mix.inputs['Factor'].default_value=1
    if img:
        t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(img);t.extension='EXTEND';uv=N.new('ShaderNodeUVMap');L.new(uv.outputs[0],t.inputs[0]);L.new(t.outputs['Color'],mix.inputs['A'])
    else:mix.inputs['A'].default_value=lin(col)
    r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(.72,.72,.74,1);r.color_ramp.elements[1].color=(1.08,1.06,1.03,1);r.color_ramp.elements[0].position=.3;r.color_ramp.elements[1].position=.7
    a=N.new('ShaderNodeMath');a.operation='MULTIPLY_ADD';a.inputs[1].default_value=.5;L.new(f.outputs[0],a.inputs[0]);h=N.new('ShaderNodeMath');h.operation='MULTIPLY';h.inputs[1].default_value=.5;L.new(g.outputs[0],h.inputs[0]);L.new(h.outputs[0],a.inputs[2])
    L.new(a.outputs[0],r.inputs[0]);L.new(r.outputs[0],mix.inputs['B']);L.new(mix.outputs['Result'],p.inputs['Base Color'])
    b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=bump;b.inputs['Distance'].default_value=.02;L.new(f.outputs[0],b.inputs['Height']);L.new(b.outputs[0],p.inputs['Normal'])
    t=N.new('ShaderNodeBsdfTranslucent');L.new(mix.outputs['Result'],t.inputs['Color']);s=N.new('ShaderNodeMixShader');s.inputs[0].default_value=trans
    if tmap:
        q=N.new('ShaderNodeTexImage');q.image=bpy.data.images.load(tmap);q.image.colorspace_settings.name='Non-Color';uv=N.new('ShaderNodeUVMap');L.new(uv.outputs[0],q.inputs[0]);L.new(q.outputs['Color'],s.inputs[0])
    L.new(p.outputs[0],s.inputs[1]);L.new(t.outputs[0],s.inputs[2]);L.new(s.outputs[0],o.inputs[0]);_m[k]=m;return m
def simple(name,col,rough=.4,metal=0,emit=0,coat=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=lin(col);p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal;p.inputs['Coat Weight'].default_value=coat
    if emit:p.inputs['Emission Color'].default_value=lin(col);p.inputs['Emission Strength'].default_value=emit
    return m
def lens_mat():
    m=bpy.data.materials.new('lens');m.use_nodes=True;n=m.node_tree;n.nodes.clear();o=n.nodes.new('ShaderNodeOutputMaterial');s=n.nodes.new('ShaderNodeMixShader');s.inputs[0].default_value=.13;t=n.nodes.new('ShaderNodeBsdfTransparent');g=n.nodes.new('ShaderNodeBsdfGlossy');g.inputs['Roughness'].default_value=.04
    n.links.new(t.outputs[0],s.inputs[1]);n.links.new(g.outputs[0],s.inputs[2]);n.links.new(s.outputs[0],o.inputs[0]);return m
def sm(p,n=12):
    p=[np.array(q,float) for q in p];o=[];N=len(p)
    for i in range(N):
        a,b,c,d=p[i-1],p[i],p[(i+1)%N],p[(i+2)%N]
        for t in np.linspace(0,1,n,endpoint=False):o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o)
def cap(p,w0,w1=None,n=10):                               # capsule outline through points
    w1=w0 if w1 is None else w1;p=np.array(p,float);L=[];R=[];K=len(p)
    for i in range(K):
        d=p[min(i+1,K-1)]-p[max(i-1,0)];d/=np.hypot(*d);q=np.array([-d[1],d[0]]);w=(w0+(w1-w0)*i/(K-1))/2;L.append(p[i]+q*w);R.append(p[i]-q*w)
    d=p[-1]-p[-2];d/=np.hypot(*d);a=math.atan2(d[1],d[0]);e=[p[-1]+w1/2*np.array([math.cos(a+u),math.sin(a+u)]) for u in np.linspace(PI/2,-PI/2,n)[1:-1]]
    d=p[0]-p[1];d/=np.hypot(*d);a=math.atan2(d[1],d[0]);s=[p[0]+w0/2*np.array([math.cos(a+u),math.sin(a+u)]) for u in np.linspace(PI/2,-PI/2,n)[1:-1]]
    return np.array(L+e+R[::-1]+s)
def card(pts,y,mat,th=.05,puff=0.,R=.6,d=.09,loc=(0,0),rot=0,sc=1.,uvbox=None,bend=None):
    """a piece of card in the x-z plane at depth y (front face), pts in units; puff = embossed height"""
    p=np.asarray(pts,float)*sc;c,s=math.cos(rot),math.sin(rot);p=np.c_[p[:,0]*c-p[:,1]*s,p[:,0]*s+p[:,1]*c]+np.array(loc)
    q=[];n=len(p)
    for i in range(n):
        a,b=p[i],p[(i+1)%n];k=max(1,int(np.hypot(*(b-a))/d));q+=[a+(b-a)*t/k for t in range(k)]
    B=np.array(q,np.float32);x0,z0=B.min(0);x1,z1=B.max(0);C=B.reshape(-1,1,2);V=[*map(tuple,B)]
    I=[]
    if puff or bend:
        r=np.random.default_rng(1)
        for zz in np.arange(z0+d/2,z1,d):
            for xx in np.arange(x0+d/2,x1,d):
                u=(float(xx+r.uniform(-.2,.2)*d),float(zz+r.uniform(-.2,.2)*d))
                if cv2.pointPolygonTest(C,u,True)>d*.45:I.append(u)
    A=np.array(list(V)+I,float);T=Delaunay(A).simplices;ce=A[T].mean(1);T=T[[cv2.pointPolygonTest(C,(float(a),float(b)),False)>=0 for a,b in ce]]
    dist=np.array([max(0,cv2.pointPolygonTest(C,(float(a),float(b)),True)) for a,b in A]);k=np.clip(dist/R,0,1);h=puff*np.sqrt(1-(1-k)**2)
    if bend:h=h+bend(A[:,0],A[:,1])
    a=A[T];cr=(a[:,1,0]-a[:,0,0])*(a[:,2,1]-a[:,0,1])-(a[:,1,1]-a[:,0,1])*(a[:,2,0]-a[:,0,0]);T=np.where((cr<0)[:,None],T[:,::-1],T)
    m=bpy.data.meshes.new('c');m.from_pydata([(u,y-hh,v) for (u,v),hh in zip(A,h)],[],T.tolist())
    if uvbox:
        L=m.uv_layers.new();X0,Z0,X1,Z1=uvbox
        for l in m.loops:u,v=A[l.vertex_index];L.data[l.index].uv=((u-X0)/(X1-X0),(v-Z0)/(Z1-Z0))
    for f in m.polygons:f.use_smooth=True
    o=bpy.data.objects.new('c',m);bpy.context.collection.objects.link(o);m.materials.append(mat)
    if th:
        M=o.modifiers.new('s','SOLIDIFY');M.thickness=th;M.offset=-1
        if th>.03 and puff<.2:b=o.modifiers.new('b','BEVEL');b.width=.012;b.segments=2;b.limit_method='ANGLE'
    return o
def px(pts,cx=0,cy=0):return [((x-cx)/100,-(y-cy)/100) for x,y in pts]
def box(x,y,z,sx,sy,sz,mat,rot=(0,0,0),bev=.03):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z),rotation=rot);o=bpy.context.object;o.scale=(sx,sy,sz);bpy.ops.object.transform_apply(location=False,rotation=False);o.data.materials.append(mat);b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=2;return o
def cyl(x,y,z,r,h,mat,rot=(0,0,0),v=40):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=(x,y,z),rotation=rot,vertices=v);o=bpy.context.object;o.data.materials.append(mat);b=o.modifiers.new('b','BEVEL');b.width=.03;b.segments=3;bpy.ops.object.shade_auto_smooth();return o
def ball(x,y,z,r,mat,s=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=(x,y,z),segments=32,ring_count=20);o=bpy.context.object;o.scale=s;o.data.materials.append(mat);bpy.ops.object.shade_smooth();return o
def torus(x,y,z,R,r,mat,rot=(PI/2,0,0),s=(1,1,1)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,location=(x,y,z),rotation=rot,major_segments=64);o=bpy.context.object;o.scale=s;o.data.materials.append(mat);bpy.ops.object.shade_smooth();return o
def tube(pts,r,mat):
    c=bpy.data.curves.new('t','CURVE');c.dimensions='3D';c.bevel_depth=r;s=c.splines.new('NURBS');s.points.add(len(pts)-1)
    for q,p in zip(s.points,pts):q.co=(*p,1)
    s.use_endpoint_u=True;o=bpy.data.objects.new('t',c);bpy.context.collection.objects.link(o);c.materials.append(mat);return o
def light(kind,loc,e,col,size=.3,tgt=None):
    l=bpy.data.lights.new('l',kind);l.energy=e;l.color=lin(col)[:3]
    if kind=='AREA':l.size=size
    elif kind in('POINT','SPOT'):l.shadow_soft_size=size
    o=bpy.data.objects.new('l',l);o.location=loc;bpy.context.collection.objects.link(o)
    if tgt:o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    return o
def cam(loc,tgt,lens=50,f=None,fs=2.2):
    c=bpy.data.cameras.new('c');c.lens=lens;c.sensor_fit='VERTICAL';c.sensor_height=36;o=bpy.data.objects.new('c',c);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();bpy.context.collection.objects.link(o);bpy.context.scene.camera=o
    if f:c.dof.use_dof=True;c.dof.focus_distance=f;c.dof.aperture_fstop=fs
    return o
def setup(w=1120,h=1991,spp=14,world='10141c',ws=.35,exp=0.,border=None):
    s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=spp;c.use_adaptive_sampling=True;c.adaptive_threshold=.04;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=4;c.diffuse_bounces=2;c.transparent_max_bounces=6;c.caustics_reflective=c.caustics_refractive=False;c.sample_clamp_indirect=4;c.seed=1;s.render.use_persistent_data=True
    s.render.resolution_x=w;s.render.resolution_y=h;s.render.image_settings.file_format='PNG';s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=exp
    W=bpy.data.worlds.new('w');s.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=lin(world);W.node_tree.nodes['Background'].inputs[1].default_value=ws
    s.render.use_border=bool(border)
    if border:s.render.border_min_x,s.render.border_max_x,s.render.border_min_y,s.render.border_max_y=border
def shoot(name):
    import time
    t=time.time();s=bpy.context.scene;s.render.filepath=name;bpy.ops.render.render(write_still=True);return time.time()-t
# ------------------------------------------------ our invented note: ink image + light-transmission image (thin paper = more light)
def note_tex(tag='real',feat=('wm','thread','lines'),w=1800,h=840,draw=1.,num=1,tint=1.,front=False,mk=1.):
    def surf():s=cairo.ImageSurface(cairo.FORMAT_RGB24,w,h);c=cairo.Context(s);c.scale(2,2);return s,c
    C=lambda q:tuple(int(q[i:i+2],16)/255 for i in(0,2,4));s,c=surf();c.set_source_rgb(*C('e4e6d2'));c.paint()
    g=cairo.LinearGradient(0,0,900,0);g.add_color_stop_rgba(0,*C('d9c9a0'),.35*tint);g.add_color_stop_rgba(.5,*C('cfe0d2'),.5*tint);g.add_color_stop_rgba(1,*C('e2b98c'),.45*tint);c.set_source(g);c.paint();c.set_line_width(1.1)
    for k in range(34 if draw>0 else 0):
        c.new_path();[c.line_to(612+math.cos(u)*(118+50*math.cos(9*u+k*.19))*1.3,210+math.sin(u)*(108+46*math.cos(9*u+k*.19))) for u in np.linspace(0,2*PI*min(1,draw),420)];c.set_source_rgba(*C('1f6a66' if k%2 else 'b0553a'),.42);c.stroke()
    for y0 in(26,394) if draw>0 else ():
        for k in range(5):c.new_path();[c.line_to(u,y0+8*math.sin(u*.05+k*.5)) for u in range(0,max(8,int(901*min(1,draw))),4)];c.set_source_rgba(*C('1f6a66'),.65);c.stroke()
    if num:
        c.select_font_face('Archivo Black');c.set_font_size(118);e=c.text_extents('500');c.move_to(612-e[2]/2-e[0],210+e[3]/2);c.text_path('500');c.set_source_rgb(*C('1d4f50'));c.fill_preserve();c.set_source_rgba(*C('f3ead0'),.9);c.set_line_width(2);c.stroke()
        c.set_font_size(34);c.move_to(796,74);c.set_source_rgb(*C('8e4029'));c.show_text('500');c.set_font_size(17);c.move_to(486,356);c.set_source_rgb(*C('1f5a5c'));c.show_text('BANK OF WHY?  SAMPLE')
    if 'drawnwm' in feat:
        c.save();c.translate(208,204);c.scale(.98,.98);c.translate(-100,-164);c.set_line_cap(1);c.push_group()
        c.new_path();c.move_to(100,200);c.line_to(100,175);c.curve_to(100,155,126.7,151.6,146,128.6);c.arc_negative(100,90,60,math.atan2(38.6,46),math.atan2(5.23,-59.77)-2*PI);c.set_line_width(56);c.set_source_rgb(*C('c39a5c'))
        if mk<1:c.set_dash([480*min(1,mk*1.15),999],0)
        c.stroke();c.set_dash([])
        if mk>.86:c.arc(100,290,35,0,2*PI);c.fill();c.pop_group_to_source();c.paint_with_alpha(.30);c.restore()
    if 'lines' in feat:
        for q in(0,1):
            for i in range(5):y=160+i*26;x=6 if q==0 else 850;c.set_line_width(6);c.set_line_cap(1);c.move_to(x+4,y+8);c.line_to(x+42,y-8);c.set_source_rgb(*C('1d4f50'));c.stroke()
    s.flush();a=np.ndarray((h,w,4),np.uint8,s.get_data())[...,:3].copy();ip=f'{TMP}/{tag}_ink.png';cv2.imwrite(ip,a)
    s,c=surf();c.set_source_rgb(.34,.34,.34);c.paint();r=np.random.default_rng(3)
    for k in range(1500):x,y,a,l=r.uniform(0,900),r.uniform(0,420),r.uniform(0,6.3),r.uniform(6,24);v=r.choice([.28,.40]);c.set_line_width(r.uniform(.6,1.4));c.move_to(x,y);c.line_to(x+math.cos(a)*l,y+math.sin(a)*l);c.set_source_rgba(v,v,v,.5);c.stroke()
    if 'wm' in feat or 'fakewm' in feat:
        c.save();c.translate(208,204);c.scale(.98,.98);c.translate(-100,-164);c.set_line_cap(1);c.set_line_join(1)
        for wd,v,al in((100,.16,.5),(82,.12,.8),(56,.92,1)):
            c.new_path();c.move_to(100,200);c.line_to(100,175);c.curve_to(100,155,126.7,151.6,146,128.6);c.arc_negative(100,90,60,math.atan2(38.6,46),math.atan2(5.23,-59.77)-2*PI)
            c.set_line_width(wd);c.set_source_rgba(v,v,v,al);c.stroke();c.arc(100,290,wd*.62,0,2*PI);c.set_source_rgba(v,v,v,al);c.fill()
        c.restore()
    if 'thread' in feat:c.rectangle(392,0,17,420);c.set_source_rgb(.03,.03,.03);c.fill()
    s.flush();a=np.ndarray((h,w,4),np.uint8,s.get_data())[...,:3].copy()
    if 'wm' in feat:a=cv2.GaussianBlur(a,(0,0),5)
    if front:a=(66+(a.astype(float)-87)*.10).clip(0,255).astype(np.uint8)
    tp=f'{TMP}/{tag}_t.png';cv2.imwrite(tp,a);return ip,tp
_tc={}
def thcol(h):
    if h not in _tc:_tc[h]=simple('th'+h,h,.8,0,.22,0)
    return _tc[h]
def thread_mat(real,mix=None):
    return simple('th','1f6fe0' if real else '1f9a5a',.5,.15,0,.2)
def note(cx,y,cz,s=1.,rot=0,tag='real',bend=None,real=True,thread=True,rz=0,rx=0,tcol=None,tn=7):
    """9.0 x 4.2 units at s=1"""
    ip,tp=(f'{TMP}/{tag}_ink.png',f'{TMP}/{tag}_t.png')
    e=bpy.data.objects.new('n',None);bpy.context.collection.objects.link(e);R=[(-4.5,-2.1),(4.5,-2.1),(4.5,2.1),(-4.5,2.1)]
    b=bend or (lambda x,z:.18*np.sin(x*.7+.6)+.05*z)
    o=card(R,0,paper('e4e6d2',img=ip,tmap=tp,bump=.25,scale=.8,trans=.3),0,0,d=.14,uvbox=(-4.5,-2.1,4.5,2.1),bend=b);o.parent=e
    if thread:
        for k in range(tn):
            z=-1.95+k*.62;t=card([(-.58,z),(-.41,z),(-.41,z+.34),(-.58,z+.34)],-.012,thcol(tcol) if tcol else thread_mat(real),0,0,d=.1,bend=b);t.parent=e
    e.location=(cx,y,cz);e.scale=(s,s,s);e.rotation_euler=(rx,rot,rz);return e

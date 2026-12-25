es=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)));seg=lambda u,a,b:es((u-a)/(b-a))
os.makedirs(OUT,exist_ok=True);Q={}
def cam(loc,rot):co.location=loc;co.rotation_euler=[math.radians(v) for v in rot]
if what=='box':
    nm=lambda o:o.name.split('.')[0];ST=[o for o in S.objects if nm(o)in('film','e1','e2','h','fr')];X0={o.name:o.location.x for o in ST};L_=[o for o in ST if o.location.x<0];R_=[o for o in ST if o.location.x>0]
    LK=[o for o in S.objects if o.type=='MESH' and (nm(o)in('Cylinder','Torus','kh'))];Z0={o.name:tuple(o.location) for o in LK};SHK=[o for o in LK if nm(o)=='Torus'][0]
    slotE=bpy.data.materials['sl'].node_tree.nodes['Principled BSDF'].inputs
    glow=emis('gl',(.2,1,.35),0);gE=glow.node_tree.nodes['Principled BSDF'].inputs
    bpy.ops.mesh.primitive_torus_add(major_radius=.075,minor_radius=.009,major_segments=48,location=(0,-.60,.655),rotation=(math.pi/2,0,0));RG=bpy.context.object;RG.data.materials.append(glow)
    # the key
    kr=bpy.data.objects.new('kr',None);S.collection.objects.link(kr);sil=mat('sil',(.86,.80,.66),.18,1)
    def kp(o,m):o.data.materials.clear();o.data.materials.append(m);o.parent=kr
    bpy.ops.mesh.primitive_torus_add(major_radius=.105,minor_radius=.026,major_segments=48,location=(0,-.62,0),rotation=(0,math.pi/2,0));kp(bpy.context.object,sil)
    bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=.021,depth=.46,location=(0,-.29,0),rotation=(math.pi/2,0,0));kp(bpy.context.object,sil)
    for yy,h in((-.10,.10),(-.155,.075)):kp(box('kt',(0,yy,-h/2),(.022,.034,h),sil,.003),sil)
    kp(box('ka',(0,-.62,0),(.012,.05,.05),am,.004),am)
def strip(objs,sh):
    for o in objs:
        if o.name.split('.')[0]in('h','fr'):o.location.x=X0[o.name]+sh
STEP=int(os.environ.get("STEP","1"))
def span(objs,a,b,sh):      # show the strip only between a and b (distance from the middle), pictures running by sh
    for o in objs:
        n=o.name.split('.')[0];q=1 if X0[o.name]>0 else -1
        if n in('film','e1','e2'):o.location.x=q*(a+b)/2;o.scale.x=max(.001,(b-a)/3.2);o.hide_render=b-a<.02
        else:
            x=.75+((abs(X0[o.name])-.75+sh)%3.06);o.location.x=q*x;w=.15 if n=='fr' else .035;o.hide_render=not(a-.02<x-w*.2 and x+w<b+.02)
for f in range(FR[0],FR[1],STEP):
    if MV=='glide':       # through the empty hall, down towards the seat plates
        u=f/110;cam((.75-.95*u,-3.9+1.55*u,4.15-.62*u),(80.5-2.5*u,0,3.2-4.2*u))
        Q[f]=[(q.x,1-q.y) for q in[wc(S,co,Vector((x,10.25,z))) for x,z in((-SW/2,cz+SH/2),(SW/2,cz+SH/2),(SW/2,cz-SH/2),(-SW/2,cz-SH/2))]]
    if MV=='lock':        # the film runs in, the lock drops and shuts, the light goes out
        u=f/72;cam((-2.9+.5*u,-5.6+.5*u,3.0-.12*u),(68.2-.4*u,0,-27+.6*u))
        d=seg(u,.46,.68);k=seg(u,.74,.80);lp=1-seg(u,.72,.84);span(L_,.75,3.95-3.2*seg(u,.10,.46),-f*.05)
        for o in R_:o.hide_render=True
        for o in LK:x,y,z=Z0[o.name];o.location=(x,y-.55*(1-d),z+1.5*(1-d)+(.075*(1-k) if o is SHK else 0));o.hide_render=u<.42
        RG.hide_render=True;kr.location=(0,-9,-3);slotE['Emission Strength'].default_value=.05+2.4*lp;gE['Emission Strength'].default_value=0
    if MV in('open','fail'):
        u=f/60;v=es((u-.42)/.45) if MV=='open' else 0;cam((-1.05+.2*u-.25*v,-3.5-.95*v,2.02+.15*u+.25*v),(71.5-.6*u-1.0*v,0,-14.5+1.2*u-6.5*v))
        for o in L_:o.hide_render=True
        i=seg(u,.02,.30);kr.location=(0,-.60-.9*(1-i),.655+.10*(1-i))
        if MV=='open':
            t=seg(u,.36,.50);g=seg(u,.48,.56);kr.rotation_euler=(0,math.radians(90)*t,0);SHK.location.z=Z0[SHK.name][2]+.075*g
            span(R_,.75,.75+3.2*seg(u,.54,.80),f*.05)
            slotE['Emission Strength'].default_value=.05+4*g;gE['Emission Color'].default_value=(.25,1,.40,1);gE['Emission Strength'].default_value=7*g
        else:
            j=math.sin(f*1.9)*seg(u,.34,.40)*(1-seg(u,.72,.80));kr.rotation_euler=(0,math.radians(13)*j,0);g=seg(u,.36,.42)
            for o in R_:o.hide_render=True
            slotE['Emission Strength'].default_value=.05;gE['Emission Color'].default_value=(1,.10,.05,1);gE['Emission Strength'].default_value=(6+3*math.sin(f*.9))*g
    S.render.filepath=f'{OUT}/{f:04d}.jpg';t=time.time();bpy.ops.render.render(write_still=True);print('FRAME',f,round(time.time()-t,1),flush=True)
json.dump(Q,open(f'{OUT}/quad_{FR[0]}.json','w'))

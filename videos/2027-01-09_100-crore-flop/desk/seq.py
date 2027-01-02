import sys;sys.argv=['x'];exec(open('table.py').read().split("if __name__")[0]);import os,json
S,co,O=build();S.cycles.samples=9;cam(co,(0,-.74,.92),(0,-.045,0));os.makedirs('f',exist_ok=True)
from bpy_extras.object_utils import world_to_camera_view as wv
bpy.context.view_layer.update();P=[]
for e in O:
    c=e.matrix_world;q=[]
    for x,y in((-.033,-.075),(.033,-.075),(.033,.075),(-.033,.075)):
        v=wv(S,co,c@Vector((x,y,.013)));q.append((v.x*1080,(1-v.y)*1920))
    P.append(q)
json.dump(P,open('proj.json','w'));Z=[e.location.z for e in O]
def go(n,name):
    f=f'f/{name}.png'
    if os.path.exists(f):return
    S.render.filepath='/home/claude/tbl/f/_t.png';bpy.ops.render.render(write_still=True);os.replace('f/_t.png',f)
def state(n):
    for i,e in enumerate(O):hide(e,i>=n);e.location.z=Z[i]
for n in(0,58,100):state(n);go(n,f's{n:03d}')
R=random.Random(2);order=list(range(20));R.shuffle(order);T={s:k*.052+R.uniform(0,.02) for k,s in enumerate(order)}
for k in range(23):                                    # 15 poses a second: twenty stacks drop onto the desk
    t=k/15
    for i,e in enumerate(O):
        u=(t-T[i//5])/.24+(i%5)*-.10;hide(e,u<0);e.location.z=Z[i]+(.34*(1-min(1,max(0,u))**2))
    go(0,f'd{k:02d}')
for n in(97,94,91,88,85):state(n);go(n,f's{n:03d}')

# Renders the unique stop-motion poses. python3 film/shots.py te shop1|shop2|bank|desk|opp|raju  -> /tmp/raju/f/<shot>_<n>.png + film/map_<l>_<shot>.json [[t0,file],...]
import sys,json,math,os;sys.path.insert(0,'film');LG,K=sys.argv[1:3];TEST=len(sys.argv)>3
J=json.load(open(f'film/time_{LG}.json'));S=lambda k:J['p'][k][1];E=lambda k:J['p'][k][2];WD=lambda k,i:J['w'][k][i][1]
CUT=dict(shop2=S(3)-.38,zoom=E(6)+.22,desk=S(9)-.28,opp=S(13)-.22,raju=WD(14,2)-.12 if LG=='te' else 0,end=E(14)+.95)
RNG=dict(shop1=(0,CUT['shop2']),shop2=(CUT['shop2'],CUT['zoom']),desk=(CUT['desk'],CUT['opp']),opp=(CUT['opp'],CUT['raju']),raju=(CUT['raju'],CUT['end']))
ez=lambda p:p*p*(3-2*p)
def back(p):p-=1;return 1+2.2*p**3+1.2*p*p
def at(keys,t):                                         # keys: (time, dict, kind) ; kind of the move INTO the key: 'e' ease, 'b' overshoot, 'c' cut
    cur=dict(keys[0][1]);prev=keys[0][0]
    for i,(tk,d,kind,dur) in enumerate(keys[1:]):
        if t<tk:break
        p=min(1,(t-tk)/dur);p=1 if kind=='c' else ez(p) if kind=='e' else back(p)
        for k,v in d.items():
            a=cur.get(k,DEF.get(k,0));cur[k]=tuple(x+(y-x)*p for x,y in zip(a,v)) if isinstance(v,tuple) else a+(v-a)*p
    return cur
os.makedirs('/tmp/raju/f',exist_ok=True)
def run(fn,keys,key):
    a,b=RNG[key];mp=[];seen={};n=0;tot=0;ts=[a+i/12 for i in range(int((b-a)*12)+1)];P=[(t,at(keys,t+1e-4)) for t in ts];U=[]
    for t,p in P:
        h=json.dumps({k:[round(x,2) for x in v] if isinstance(v,tuple) else round(v,2) for k,v in p.items()},sort_keys=True)
        if h not in seen:seen[h]=f'/tmp/raju/f/{key}_{len(seen):03d}.png';U.append((p,seen[h]))
        if not mp or mp[-1][1]!=seen[h]:mp.append([round(t,3),seen[h]])
    json.dump(mp,open(f'film/map_{LG}_{key}.json','w'));print(key,'range',round(a,2),round(b,2),'unique poses',len(U),flush=True)
    dur={}
    for (t0,f),nx in zip(mp,[x[0] for x in mp[1:]]+[b]):dur[f]=max(dur.get(f,0),nx-t0)
    sc=bpy.context.scene;W0,H0=sc.render.resolution_x,sc.render.resolution_y;small=sum(dur[f]<.24 for _,f in U);print('small',small,'full',len(U)-small,flush=True)
    if TEST:return
    for p,f in U:
        if os.path.exists(f):continue
        q=.75 if dur[f]<.24 else 1.;sc.render.resolution_x,sc.render.resolution_y=int(W0*q),int(H0*q);fn(p);d=shoot(f+'.part.png');os.rename(f+'.part.png',f);tot+=d;n+=1
        if n%8==0:print(key,n,round(tot/n,1),'s avg',flush=True)
    print(key,'done',n,round(tot),'s',flush=True)
if K in('shop1','shop2'):
    from shop import *
    DEF=dict(nx=0,ny=-1.6,nz=3.45,rot=0.,rz=0.,rx=0.,bow=.18,look=(0,0),lid=0.,brow=(0,0),hd=(0,0,0),offer=0.,hold=1)
    static();setup(1080,1920,10,exp=.45)
    if K=='shop1':
        cam((0,-27,.6),(0,0,-.1),50,26.2,1.1)
        run(lambda p:pose(**{**p,'hold':1 if p.get('hold',1)>.5 else 0}),[(0,dict(nx=.3,nz=-3.3,ny=-2.4,rot=.06,look=(0,-1),lid=.5,offer=1,hold=0,brow=(0,0),hd=(0,0,0),bow=.1)),
            (.30,dict(hold=1),'c',.1),(.30,dict(offer=0,nz=-2.55,nx=0,rot=-.03,ny=-1.8),'e',.5),(.95,dict(hd=(0,-.12,.05),lid=.8,brow=(-.3,.5),bow=.3),'e',.25),
            (S(1)-.1,dict(hd=(.05,-.05,-.07),look=(.35,-.8),brow=(.7,-.3)),'e',.34),(S(1)+.75,dict(look=(-.35,-.8),hd=(-.05,-.05,.05)),'e',.25),
            (S(2)-.05,dict(nz=-2.8,hd=(0,-.1,0)),'e',.17),(S(2)+.12,dict(nz=3.45,rot=-.045,ny=-1.35,look=(0,1),lid=0.,brow=(.8,.8),hd=(0,.14,0),bow=.18),'b',.55),(E(2)+.1,dict(brow=(1.1,.2),lid=.35),'e',.17)],'shop1')
    else:
        cam((0,-20.5,-.2),(0,0,-.75),50,19.2,1.4);a=CUT['shop2']
        run(lambda p:pose(**p),[(0,dict(nz=1.2,ny=-1.6,rot=0,look=(0,.4),lid=.1,brow=(.2,.2),bow=.18,rz=0.,rx=-.05,hd=(0,0,0))),
            (a,dict(nz=-2.35,look=(0,-1),lid=.5),'e',.34),(S(3)-.05,dict(rz=.52,rx=-.12,rot=-.07,look=(-.35,-1),lid=.6,hd=(-.05,0,.05)),'e',.34),(WD(3,1)-.03,dict(rz=-.52,rot=.07,look=(.35,-1),hd=(.05,0,-.05),brow=(-.3,.6)),'e',.42),
            (E(3)-.05,dict(rz=0.,rx=0.,rot=0.,nz=-2.55,ny=-2.3,bow=.08,look=(0,0),lid=.25,hd=(0,0,0),brow=(.3,.3)),'e',.34),
            (S(5)-.12,dict(look=(-.75,0),brow=(.9,-.2),hd=(-.06,0,.07)),'e',.25),(WD(5,2)-.05,dict(look=(.75,0),brow=(-.3,.9),hd=(.06,0,-.07)),'e',.25),
            (S(6)-.12,dict(nz=-3.15,ny=-2.1,look=(0,0),hd=(0,0,0),brow=(0,0),lid=.3),'e',.34),(WD(6,2)-.05,dict(brow=(1.2,1.2),lid=0.,hd=(0,.14,0)),'b',.25)],'shop2')
else:
    from sets import *
    if K=='bank':
        bank('మీ బ్యాంక్' if LG=='te' else 'YOUR BANK');setup(1296,2304,14,world='1a2440',ws=.4,exp=.45)
        if not TEST:
            print('bank',round(shoot(f'/tmp/raju/f/bank_{LG}.png')),flush=True);v=bpy.context.view_layer;v.use_pass_z=v.use_pass_normal=True;s=bpy.context.scene;s.camera.data.dof.use_dof=False;s.render.resolution_x,s.render.resolution_y=1080,1920;s.cycles.samples=20
            s.render.image_settings.media_type='MULTI_LAYER_IMAGE';s.render.image_settings.file_format='OPEN_EXR_MULTILAYER';shoot(f'/tmp/raju/bank_{LG}.exr')
    if K=='desk':
        desk();setup(1080,1920,10,exp=.4);DEF=dict(lift=0.,rot=0.,draw=0.,num=0.,tint=0.,pen=(0,0),stamp=(0,0,0),pon=0.,son=0.,hand=1.);Q=[0]
        def f(p):
            Q[0]+=1;g=f'desk{Q[0]}';note_tex(g,(),draw=p['draw'],num=1 if p['num']>.5 else 0,tint=p['tint'],front=True);desk_pose(g,p['lift'],p['rot'],p['pen'] if p['pon']>.5 else None,p['stamp'] if p['son']>.5 else None,p['hand']>.5)
        d0,d1=S(10)-.05,E(10)+.25;ang=lambda u:(1.62*1.06*(1+0*u)+2.1*math.cos(u)*1.06,.4-1.75*math.sin(u)*1.06);pk=[]
        for i in range(1,9):pk.append((d0+(d1-d0)*(i-1)/8,dict(draw=i/8,pen=tuple(x+y for x,y in zip(ang(2*PI*i/8),(.42,.65)))),'c',.08))
        run(f,[(0,dict(lift=.9,rot=.25,hand=0.,draw=0.,num=0.,tint=0.,pen=(6.5,-7.),stamp=(1.72,.4,1.),pon=0.,son=0.)),(CUT['desk']+.02,dict(lift=0.,rot=0.),'b',.34),(S(9)+.35,dict(hand=1.),'c',.1),
            (S(10)-.6,dict(pon=1.),'c',.08),(S(10)-.6,dict(pen=(4.3,1.05)),'e',.42),*pk,(d1+.08,dict(pon=0.,tint=.35),'c',.08),(S(11)-.12,dict(son=1.),'c',.08),(S(11)-.02,dict(stamp=(1.72,.4,0.)),'e',.17),(S(11)+.1,dict(num=1.),'c',.08),(S(11)+.42,dict(stamp=(1.72,.4,1.)),'e',.25),(S(11)+.75,dict(son=0.),'c',.08),
            (S(12)-.05,dict(tint=1.,lift=.09),'c',.08),(S(12)+.12,dict(lift=0.),'c',.08)],'desk')
    if K=='opp':
        opposite();setup(1188,2112,10,world='1c2850',ws=.6,exp=.6);DEF=dict(x=0.,tilt=0.,flash=0.);a=CUT['opp']
        run(lambda p:opp_pose(**p),[(0,dict(x=.55,tilt=-.05,flash=0.)),(S(13)+.12,dict(flash=1.),'c',.08),(S(13)+.29,dict(flash=.45),'c',.08),(S(13)+.46,dict(flash=0.),'c',.08),(S(14)-.1,dict(x=.05,tilt=.08),'e',.25),(WD(14,1)-.05,dict(flash=1.),'c',.08),(WD(14,1)+.12,dict(flash=.5),'c',.08)],'opp')
    if K=='raju':
        raju();setup(1080,1920,10,world='1a2440',ws=.4,exp=.4);DEF=dict(up=0.,look=(0,0),brow=(0,0),lid=0.,scan=1.,dx=0.,tilt=0.);a=CUT['raju'];w=WD(14,3)
        run(lambda p:raju_pose(**p),[(0,dict(up=-4.6,look=(-.8,.2),brow=(0,0),lid=.2,scan=.12,dx=0.,tilt=0.)),(a+.02,dict(up=-2.85),'e',.25),(a+.3,dict(look=(.8,.1),brow=(.2,.5)),'c',.08),
            (w-.08,dict(up=0.,look=(0,-.1),brow=(.4,1.),scan=1.,lid=0.),'b',.34),(w+.45,dict(tilt=.07,brow=(.1,1.4),lid=.35),'e',.25),(w+.95,dict(tilt=-.03,look=(0,-.7),lid=.45,brow=(0.,.6)),'e',.25)],'raju')

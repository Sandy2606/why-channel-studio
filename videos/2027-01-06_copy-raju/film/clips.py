# Clips are rendered in their own time, so any language can cut to them. python3 film/clips.py <set> [test]  -> /tmp/raju/c/<clip>_NNN.png + film/clips/<clip>.json [[t,file],..]
import sys,json,math,os;sys.path.insert(0,'film');K=sys.argv[1];TEST=len(sys.argv)>2
ez=lambda p:p*p*(3-2*p)
def back(p):p-=1;return 1+2.2*p**3+1.2*p*p
def at(DEF,keys,t):
    cur=dict(DEF);cur.update(keys[0][1])
    for tk,d,kind,dur in keys[1:]:
        if t<tk:break
        p=min(1,(t-tk)/dur);p=1 if kind=='c' else ez(p) if kind=='e' else p if kind=='l' else back(p)
        for k,v in d.items():a=cur[k];cur[k]=tuple(x+(y-x)*p for x,y in zip(a,v)) if isinstance(v,tuple) else a+(v-a)*p
    return cur
os.makedirs('/tmp/raju/c',exist_ok=True);os.makedirs('film/clips',exist_ok=True);SHEET=[]
def clip(name,fn,DEF,keys,dur,q=1.):
    ts=[i/12 for i in range(int(round(dur*12))+1)];mp=[];seen={};U=[]
    for t in ts:
        p=at(DEF,keys,t+1e-4);h=json.dumps({k:[round(x,2) for x in v] if isinstance(v,tuple) else round(v,2) for k,v in p.items()},sort_keys=True)
        if h not in seen:seen[h]=f'/tmp/raju/c/{name}_{len(seen):03d}.png';U.append((p,seen[h]))
        if not mp or mp[-1][1]!=seen[h]:mp.append([round(t,3),seen[h]])
    dl={}
    for (t0,f),nx in zip(mp,[x[0] for x in mp[1:]]+[dur+.3]):dl[f]=max(dl.get(f,0),nx-t0)
    sc=bpy.context.scene;W0,H0=G0
    if TEST:
        pk=[U[0],U[len(U)//3],U[2*len(U)//3],U[-1]] if len(U)>3 else U
        for i,(p,f) in enumerate(pk):sc.render.resolution_x,sc.render.resolution_y=324,576;fn(p);g=f'/tmp/raju/test_{name}_{i}.png';shoot(g);SHEET.append(g)
        print(name,'poses',len(U),flush=True);return
    json.dump(mp,open(f'film/clips/{name}.json','w'));tot=0
    for p,f in U:
        if os.path.exists(f):continue
        z=(.75 if dl[f]<.24 else 1.)*q;sc.render.resolution_x,sc.render.resolution_y=int(W0*z),int(H0*z);fn(p);tot+=shoot(f+'.part.png');os.rename(f+'.part.png',f)
    print(name,'done',len(U),round(tot),'s',flush=True)
G0=(1080,1920)
if K=='shop':
    from shop import *
    static();setup(1080,1920,10,exp=.45);C=cam((0,-27,.6),(0,0,-.1),50,26.2,1.1)
    D=dict(nx=0.,ny=-1.8,nz=-2.55,rot=-.03,rz=0.,rx=0.,bow=.3,look=(0.,-1.),lid=.6,brow=(0.,0.),hd=(0.,-.12,0.));f=lambda p:pose(**p)
    clip('sniff',f,D,[(0,{}),(.02,dict(nz=-1.95,hd=(0.,-.42,.03),lid=1.5,brow=(-.6,-.6),ny=-2.0),'e',.25),(.36,dict(hd=(.02,-.34,.03),brow=(-.8,-.3)),'c',.08),(.46,dict(hd=(0.,-.42,.03),brow=(-.6,-.6)),'c',.08),(.60,dict(nz=-2.75,hd=(0.,.22,-.06),lid=0.,brow=(1.1,1.1),look=(0.,-.2),ny=-1.8),'b',.30)],1.0)
    note_tex('fake_nt',('drawnwm',),front=True);D2=dict(D,ny=-1.35,nz=3.45,rot=-.045,bow=.18,look=(0.,1.),lid=.2,brow=(.3,.3),hd=(0.,.14,0.));f2=lambda p:pose(**p,tag='fake_nt',thr=0)
    clip('nod',f2,D2,[(0,{}),(.10,dict(brow=(1.1,1.1),lid=0.),'e',.17),(.42,dict(look=(0.,.0),hd=(0.,-.12,0.),brow=(.4,.4),lid=.5),'e',.17),(.62,dict(hd=(0.,.16,.03)),'e',.17),(.82,dict(hd=(0.,-.10,.03)),'e',.17),(1.0,dict(hd=(0.,.10,.05),lid=1.2),'e',.17)],1.25)
    bpy.data.objects.remove(C);cam((0,-20.5,-.2),(0,0,-.75),50,19.2,1.4);D3=dict(D,nz=-2.55,ny=-2.3,rot=0.,bow=.08,look=(.9,-.9),lid=.6,brow=(.2,-.2),hd=(.05,-.05,-.05),thumb=.0)
    clip('feel',f,D3,[(0,{}),(.02,dict(thumb=1.5),'e',.34),(.40,dict(thumb=.1),'e',.34),(.62,dict(brow=(1.0,1.0),look=(.2,-.4)),'e',.17)],.85)
else:
    from sets import *
    if K=='raju':
        raju();setup(1080,1920,10,world='1a2440',ws=.4,exp=.4);note_tex('plain',(),front=True);G['live']=[]
        D=dict(up=0.,look=(0.,0.),brow=(.2,.6),lid=0.,scan=1.,dx=0.,tilt=0.,sad=0.,f1=0.,f2=0.,f3=0.)
        def f(p):
            raju_pose(**p)
            def g():
                if p['f1']>.02:feed(-1,p['f1'])
                if p['f2']>.02:feed(1,p['f2'])
            live(g)
        clip('rcopy',f,D,[(0,dict(scan=.3,look=(0.,-.9),lid=.5)),(.25,dict(scan=1.6),'c',.1),(.42,dict(scan=.7),'c',.1),(.58,dict(scan=1.6),'c',.1),(.75,dict(scan=1.),'c',.1),(.72,dict(f1=1.),'e',.62),(1.05,dict(look=(-.5,-1.)),'e',.17),(1.38,dict(f2=1.),'e',.58),(1.6,dict(look=(.5,-1.)),'e',.17),(2.02,dict(look=(0.,0.),lid=0.,brow=(.5,1.4),up=.12,tilt=.05),'b',.25)],2.4)
        clip('rthink',f,D,[(0,dict(look=(0.,0.),brow=(-.4,-.4),lid=.6,scan=.35)),(.15,dict(look=(-.8,.9),tilt=-.08,brow=(.5,-.3)),'e',.25),(.65,dict(look=(.8,.9),tilt=.05),'e',.25),(1.12,dict(look=(0.,-.1),tilt=0.,brow=(1.3,1.5),up=.25,lid=0.,scan=1.2),'b',.25)],1.45)
        clip('laugh',f,D,[(0,dict(brow=(.9,1.2),lid=.3)),(.02,dict(up=.28,tilt=-.10,lid=1.3),'e',.17),(.2,dict(up=-.08),'e',.17),(.38,dict(up=.28,tilt=.10),'e',.17),(.56,dict(up=-.08),'e',.17),(.74,dict(up=.24,tilt=-.05),'e',.17),(.92,dict(up=0.,tilt=.06,lid=.35,brow=(.2,1.5)),'e',.17)],1.35)
        clip('rsad',f,D,[(0,dict(brow=(.3,.9))),(.18,dict(sad=1.,lid=0.,brow=(1.2,1.2),look=(0.,-.6)),'c',.08),(.42,dict(look=(-.7,-.6)),'c',.08),(.66,dict(look=(.7,-.6)),'c',.08),(.85,dict(look=(0.,-.2),up=-1.1,brow=(-.2,-.2),lid=.45),'e',.42)],1.4)
        clip('rjam',f,D,[(0,dict(sad=1.,brow=(.9,.9),look=(0.,-.8),scan=1.,f1=.55)),(.2,dict(scan=.15),'c',.08),(.36,dict(scan=1.1),'c',.08),(.52,dict(scan=.2),'c',.08),(.66,dict(scan=.6),'c',.08),(.8,dict(scan=0.),'c',.08),(.95,dict(up=-1.6,tilt=.12,lid=.7,brow=(-.6,-.6),look=(0.,-1.)),'e',.5)],1.7)
        im=cv2.imread('/tmp/raju/f/raju_014.png');im=im[230:1190,300:773];cv2.imwrite(f'{TMP}/phone_a.png',im);b=cv2.convertScaleAbs(im,alpha=1.12,beta=8);cv2.imwrite(f'{TMP}/phone_b.png',b)
        P0=dict(D,rz=0.,px=.2,pz=-10.,snap=0.,sad=0.,brow=(.4,1.2));D4=P0
        def fp(p):raju_pose(**{k:v for k,v in p.items() if k in D and k[0]!='f'});phone_pose(p['rz'],p['px'],p['pz'],p['snap'])
        clip('phone',fp,D4,[(0,{}),(.02,dict(pz=-3.6),'b',.34),(.45,dict(lid=.35,tilt=.05),'e',.17),(1.15,dict(snap=1.),'c',.08),(1.35,dict(rz=.42,px=.0),'e',.34),(1.9,dict(rz=-.42,px=.5),'e',.42),(2.55,dict(rz=.30,px=.1),'e',.34),(2.85,dict(tilt=.30,look=(-.9,-.1),dx=.7,lid=0.,brow=(1.2,.4)),'e',.34),(3.4,dict(tilt=-.26,dx=1.2,look=(-.9,-.2),brow=(.3,1.3)),'e',.42)],4.1)
    if K=='desk':
        desk();setup(1080,1920,10,exp=.55);note_tex('plain2',(),front=True);note_tex('blank',(),draw=0,num=0,tint=.3,front=True);G['live']=[]
        clip('shuffle',lambda p:live(lambda:desk_two(p['a'])),dict(a=0.),[(0,{}),(.02,dict(a=PI),'e',.42),(.46,dict(a=2*PI),'e',.42),(.90,dict(a=3*PI),'e',.42)],1.4)
        clip('fan',lambda p:live(lambda:desk_fan(p['n'])),dict(n=0.),[(0,{})]+[(.12+.11*i,dict(n=float(i)),'c',.05) for i in range(1,7)],.9)
        clip('pile',lambda p:pile_pose(p['n']),dict(n=1.),[(0,{})]+[(.10*i,dict(n=float(n)),'c',.05) for i,n in enumerate((2,4,7,11,16,22,30,40),1)],.95)
        G['key'].data.energy=1300;G['leak']=light('AREA',(-1.8,1.9,.6),0,'ffab3a',3.2,(-1.8,-8,.6));G['live'],old=[],G['live']
        for o in old:bpy.data.objects.remove(o,do_unlink=True)
        clip('peek',lambda p:live(lambda:glow_pose(p['l'])),dict(l=0.),[(0,{}),(.05,dict(l=1.),'b',.5)],.6)
    if K=='rdesk':
        desk(('3b4468','333b5c','424c74'),'dfe2ff',8000);setup(1080,1920,10,world='1a2440',exp=.55);Q=[0]
        def f(p):Q[0]+=1;g=f'rd{Q[0]}';note_tex(g,('drawnwm',) if p['m']>.02 else (),front=True,mk=p['m']);desk_pose(g,0,0,p['pen'],None,True,('c08a5e','a06c44'),'7a4f96')
        pts=[(100+60*math.cos(t),90+60*math.sin(t)) for t in np.linspace(2.88,6.98,7)]+[(112,155),(100,190),(100,290)];pp=[((208+(u-100)*.98-450)*.0106+.42,.4-(204+(v-164)*.98-210)*.0106+.65) for u,v in pts]
        clip('rdraw',f,dict(m=0.,pen=pp[0]),[(0,{})]+[(.08+.10*i,dict(m=(i+1)/9 if i<8 else 1.,pen=pp[min(i+1,9)]),'c',.05) for i in range(9)]+[(1.1,dict(pen=(3.2,-1.5)),'e',.25)],1.4)
    if K=='relief':
        relief();setup(1080,1920,14,world='1a2c38',ws=.35,exp=.35);clip('relief',lambda p:terrain(p['a']),dict(a=0.),[(0,{}),(.05,dict(a=1.),'e',.8)],1.0,1.2)
    if K=='hold':
        holdset();setup(1080,1920,10,world='1a2c38',ws=.3,exp=.4);note_tex('wm_front',(),front=True);note_tex('wm_lit',('wm',))
        clip('hold',lambda p:hold_pose(**p),dict(z=-3.0,rx=0.,rz=0.,rot=0.,lit=0.),[(0,dict(z=-9.)),(.02,dict(z=-3.0),'b',.34),(.40,dict(rz=.35),'e',.25),(.72,dict(rz=-.3),'e',.25),(1.0,dict(rz=0.),'e',.17),(1.6,dict(z=.6),'e',.34),(1.95,dict(z=3.2,rx=.05),'e',.34),(2.12,dict(lit=1.),'c',.05),(2.3,dict(z=4.4),'b',.25)],2.75)
    if K=='light':
        lightset();setup(1296,2304,16,ws=.15,exp=-.45);G0=(1296,2304)
        def f(p):
            k=p['k'];G['b1'].data.energy=9500*k;G['b2'].data.energy=2600*k;G['f'].data.energy=120+260*(1-k)
        clip('light',f,dict(k=1.),[(0,{})],.1)
    if K=='tilt':
        tiltset();setup(1080,1920,10,world='1a3a40',ws=.4,exp=.55);note_tex('wm_front',(),front=True);note_tex('fakep',('drawnwm',),front=True);note_tex('fake_nt',('drawnwm',),front=True)
        D=dict(mode=0.,p=0.,z=.6,th=0.,ph=0.,dip=0.);f=lambda p:tilt_pose(**{**p,'mode':int(round(p['mode']))})
        clip('photo',f,dict(D,mode=2.),[(0,{}),(.05,dict(z=.9),'e',.25),(.95,dict(ph=1.),'b',.3),(1.35,dict(dip=.5),'e',.34)],1.75)
        clip('thread',f,D,[(0,{}),(.10,dict(th=1.),'l',.85),(1.15,dict(p=-1.),'e',.34),(1.95,dict(p=1.),'e',.50),(2.75,dict(p=.15),'e',.34)],3.1)
        clip('two',f,dict(D,mode=1.),[(0,{}),(.10,dict(p=1.),'e',.42),(.75,dict(p=-1.),'e',.50),(1.40,dict(p=1.),'e',.50)],2.1)
        note_tex('real3',('lines',),front=True);clip('three',lambda p:live(lambda:note(0,0,.6,1.10,0,'real3',bend=lambda x,z:.16*np.sin(x*.7+.6),tcol=shade(p['p'],True))),dict(p=-1.),[(0,{}),(.1,dict(p=1.),'l',.5)],.7)
    if K=='lady':
        lady();setup(1080,1920,10,world='22345c',ws=.5,exp=.5);note_tex('all5',('lines',),front=True)
        clip('lady',lambda p:lady_pose(**p),dict(tilt=.06,nod=0.,fz=0.,nz=-3.55),[(0,dict(nz=-8.5)),(.02,dict(nz=-3.55),'e',.42),(.5,dict(tilt=-.07,nod=-.06),'e',.34),(1.0,dict(fz=.9),'e',.42),(1.5,dict(fz=-.2),'e',.42),(2.0,dict(tilt=.08),'e',.34)],2.4)
        clip('ladysmile',lambda p:lady_pose(**p),dict(tilt=.0,nod=0.,fz=.9,nz=-3.55),[(0,{}),(.05,dict(nod=.12,tilt=.08),'b',.3),(.45,dict(nod=-.05),'e',.17),(.65,dict(nod=.06),'e',.17)],.9)
    if K=='touch':
        touchset();setup(1080,1920,10,world='0c1218',ws=.15,exp=.35)
        for i in range(6):pass
        zz=[4.3-i*2.05 for i in range(5)];clip('touch',lambda p:touch_pose(**p),dict(fz=7.6,n=0.),[(0,{})]+sum([[(.5*i+.25,dict(fz=zz[i]+.15),'e',.25),(.5*i+.42,dict(n=float(i+1)),'c',.05)] for i in range(5)],[])+[(2.85,dict(fz=-7.5),'e',.34)],3.2)
    if K=='mark':
        markset();setup(1080,1920,10,world='15181d',ws=.5,exp=.4);clip('mark',lambda p:mark_pose(**p),dict(k=0.,hop=0.),[(0,{}),(.10,dict(hop=.8),'e',.17),(.27,dict(k=1.),'b',.42),(.34,dict(hop=0.),'e',.25)],.9)
if TEST:
    A=[cv2.imread(g) for g in SHEET];n=6;A+=[np.zeros_like(A[0])]*(-len(A)%n);cv2.imwrite(f'/tmp/raju/sheet_{K}.jpg',np.vstack([np.hstack(A[i:i+n]) for i in range(0,len(A),n)]))

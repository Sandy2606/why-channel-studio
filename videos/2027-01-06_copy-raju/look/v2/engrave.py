# engraving test: the same shop scene redrawn as ink lines that follow the form (needs /tmp/raju/pass.exr from `shop3d.py 720 24 x`)
import OpenEXR,cv2,numpy as np
f=OpenEXR.File('/tmp/raju/pass.exr');ch={}
for p in f.parts:
    for k,v in p.channels.items():ch[k]=v.pixels
print({k:v.shape for k,v in ch.items()})
g=lambda s:next((v for k,v in ch.items() if s in k),None)
W,H=1080,1920;S=2
col=g('Combined')[...,:3];N=np.dstack([ch['ViewLayer.Normal.'+a] for a in'XZY']);N[...,2]*=-1;Z=ch['ViewLayer.Depth.Z']
up=lambda a:cv2.resize(a.astype(np.float32),(W*S,H*S),interpolation=cv2.INTER_CUBIC)
L=up(np.clip(col@np.array([.2,.7,.1]),0,4));L=(L/(L+.35));L=np.clip((L-.08)/.72,0,1)
L=cv2.createCLAHE(2.0,(6,8)).apply((L*255).astype(np.uint8))/255.
N=up(N);z=up(np.nan_to_num(Z.squeeze(),posinf=60,neginf=60).clip(0,60))
yy,xx=np.mgrid[0:H*S,0:W*S].astype(np.float32);nx=cv2.GaussianBlur(N[...,0],(0,0),6);nz=cv2.GaussianBlur(N[...,2],(0,0),6)
dark=1-L
def hatch(ang,per,bow,thr,gain):
    a=np.radians(ang);u=(xx*np.sin(a)+yy*np.cos(a))/S+bow*(nz*34+nx*20);p=np.abs(((u/per)%1)-.5)*2;w=np.clip((dark-thr)*gain,0,.93);return np.clip((p-(1-w))*per*.9+.5,0,1)*(w>.02)
ink=np.maximum.reduce([hatch(8,7.2,1,.06,1.0),hatch(-52,7.2,-.8,.52,1.2),hatch(64,7.2,.6,.74,1.8)])
ed=np.abs(cv2.Laplacian(cv2.GaussianBlur(z,(0,0),1.2),cv2.CV_32F))+np.linalg.norm(cv2.GaussianBlur(N,(0,0),1.)-np.roll(cv2.GaussianBlur(N,(0,0),1.),2,(0,1)),axis=-1)*.5
ink=np.maximum(ink,np.clip((cv2.dilate(ed,np.ones((3,3)))-.16)*4,0,1))
ink=cv2.resize(ink.astype(np.float32),(W,H),interpolation=cv2.INTER_AREA)[...,None]
pap=np.full((H,W,3),(206,228,232),np.float32);pap+=cv2.GaussianBlur(np.random.default_rng(1).normal(0,1,(H,W)).astype(np.float32),(0,0),1.5)[...,None]*14
c1,c2=np.array((74,66,22),np.float32),np.array((46,62,150),np.float32);m=cv2.resize(col.astype(np.float32),(W,H));warm=np.clip((m[...,0]-m[...,2]*1.6)*1.2,0,1)[...,None]
o=pap*(1-ink)+ink*(c1*(1-warm*.75)+c2*warm*.75)
g=np.exp(-(((np.mgrid[0:H,0:W][1]-405)/430.)**2+((np.mgrid[0:H,0:W][0]-390)/430.)**2))[...,None];o=o*(1-g*.35)+np.array((120,200,255))*g*.35*(o/255)**.4
cv2.imwrite('C_engraved.png',o.clip(0,255).astype(np.uint8))

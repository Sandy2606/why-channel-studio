import cv2,numpy as np
D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);D.setFinestScale(0);D.setPatchSize(12);D.setPatchStride(4);D.setGradientDescentIterations(40)
R=lambda k:cv2.imread(f'seq/glide/{k:04d}.jpg');g=lambda i:cv2.createCLAHE(3,(8,8)).apply(cv2.cvtColor(i,6))
Y,X=np.mgrid[0:1440,0:810].astype(np.float32)
def wp(i,f,s):
    # flow at the target position: one fixed-point step
    u=f.copy()
    for _ in range(4):u=cv2.remap(f,X-s*u[...,0],Y-s*u[...,1],1,borderMode=cv2.BORDER_REPLICATE)
    return cv2.remap(i,X-s*u[...,0],Y-s*u[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
for k in range(0,111,3):
    a,b=R(k),R(k+3);A,B=g(a),g(b);f=D.calc(A,B,None);r=D.calc(B,A,None);cv2.imwrite(f'seq/glide_i/{k:04d}.jpg',a,[1,96])
    for j in(1,2):
        s=j/3;p=wp(a,f,s);q=wp(b,r,1-s);d=cv2.GaussianBlur(cv2.absdiff(p,q).max(2).astype(np.float32),(0,0),2)[...,None];w=1-s;m=cv2.addWeighted(p,w,q,1-w,0).astype(np.float32);n=(p if s<.5 else q).astype(np.float32);t=np.clip((d-6)/14,0,1);cv2.imwrite(f'seq/glide_i/{k+j:04d}.jpg',(m*(1-t)+n*t).astype(np.uint8),[1,96])
from functools import lru_cache
R=lru_cache(6)(lambda k:cv2.imread(f'/home/claude/leak/seq/glide/{k:04d}.jpg'))
@lru_cache(3)
def fl(k):A,B=g(R(k)),g(R(k+3));return D.calc(A,B,None),D.calc(B,A,None)
@lru_cache(4)
def at(x):
    x=min(111.,max(0.,x));k=min(108,int(x//3)*3);s=(x-k)/3
    if s<.004:return R(k)
    if s>.996:return R(k+3)
    f,r=fl(k);p=wp(R(k),f,s);q=wp(R(k+3),r,1-s);d=cv2.GaussianBlur(cv2.absdiff(p,q).max(2).astype(np.float32),(0,0),2)[...,None];m=cv2.addWeighted(p,1-s,q,s,0).astype(np.float32);n=(p if s<.5 else q).astype(np.float32);t=np.clip((d-6)/14,0,1);return (m*(1-t)+n*t).astype(np.uint8)

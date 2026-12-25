"""Put our film on the green screens. python3 clipfx.py n [test]  -> clips/c<n>/%04d.jpg (1080x1920, 24 fps, exact slot length)"""
import sys,os
A=sys.argv[:];sys.argv=['x','no'];sys.path.insert(0,'/home/claude/tv')
from film import cv2,np,f4;sys.argv=A
from keyer import rd
import json
s_=lambda x,a,b:np.clip((x-a)/(b-a),0,1)
def crop(im,ar):
    h,w=im.shape[:2]
    if w>1300:im=cv2.resize(im,(1280,int(h*1280/w)),interpolation=cv2.INTER_AREA);h,w=im.shape[:2]
    if w/h>ar:n=int(h*ar);x=(w-n)//2;return im[:,x:x+n]
    n=int(w/ar);y=(h-n)//2;return im[y:y+n]
def warp(pic,q,shape):
    h,w=pic.shape[:2];M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32(q));o=cv2.warpPerspective(pic,M,shape[::-1],flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE);m=cv2.warpPerspective(np.full((h,w),255,np.uint8),M,shape[::-1]);return o.astype(np.float32),m.astype(np.float32)/255
def grow(q,k):q=np.float32(q);c=q.mean(0);return c+(q-c)*k
def despill(f,k=1.,warm=(1.,.0)):
    b,g,r=[f[...,i] for i in range(3)];lim=np.maximum(r,b)*.55+np.minimum(r,b)*.45;ex=np.maximum(0,g-lim)*k;o=f.copy();o[...,1]=g-ex;L=o.mean(2)*.96;w=np.clip(ex/22,0,1)*.8;c=(.86,.98,1.12)
    for i in range(3):o[...,i]=o[...,i]*(1-w)+L*c[i]*w
    return o
def fin(o,extra=1.):
    o=np.clip(o,0,255).astype(np.uint8);o=cv2.resize(o,(1080,1920),interpolation=cv2.INTER_LANCZOS4);return cv2.addWeighted(o,1.28,cv2.GaussianBlur(o,(0,0),1.6),-.28,0)
# slot: length s, source start, source end
SL={1:(6.59,.6,7.2),2:(2.26,3.42,5.3),3:(1.53,2.95,4.7),4:(2.85,3.45,6.1),5:(3.54,3.2,6.75),6:(5.45,3.0,8.45)}
QA={80:[(152,120),(200,98),(386,291),(347,332)],88:[(78,122),(127,99),(316,292),(278,334)],96:[(8,118),(62,95),(247,290),(203,332)],104:[(-50,118),(5,95),(188,285),(142,332)],112:[(-108,118),(-52,95),(127,280),(80,330)],120:[(-178,118),(-122,92),(57,276),(10,326)],128:[(-250,118),(-190,90),(-10,276),(-60,326)]}
QB={80:[(765,95),(855,62),(1130,340),(1035,375)],88:[(645,95),(735,62),(1010,340),(915,375)],96:[(528,85),(612,55),(890,340),(800,375)],104:[(425,82),(520,52),(805,340),(707,375)],112:[(318,86),(410,56),(690,345),(592,382)],120:[(204,86),(300,56),(578,345),(480,380)],128:[(85,88),(185,58),(468,345),(370,385)],136:[(-22,90),(78,54),(360,345),(262,385)],144:[(-130,92),(-30,50),(253,345),(155,390)],152:[(-243,92),(-143,50),(140,342),(42,390)]}
LG=os.environ.get('LG','te');OD='clips/en_c' if LG=='en' else 'clips/c'
if LG=='en':SL={int(k):(d,)+SL[int(k)][1:] for k,d in json.load(open('slots_en.json')).items()}
if LG=='en':SL[1]=(SL[1][0],.6,8.6);SL[4]=(SL[4][0],3.34,6.15);SL[3]=(SL[3][0],2.9,4.87)
def src(n,i,N):
    d,a,b=SL[n];x=(a+(b-a)*i/max(1,N-1))*24;k=int(x);return k,x-k
def boxfit():      # smooth box of the cinema screen over the whole clip (left, top, bottom are never covered)
    pass
def scr(F,n):
    P=[]
    for f in F:
        b,g,r=[f[...,i].astype(int) for i in range(3)];m=((g>150)&(g-r>70)&(g-b>30)&((b>85) if n==2 else (b>120))).astype(np.uint8)*255
        m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8));k,l,st,_=cv2.connectedComponentsWithStats(m);j=1+np.argmax(st[1:,4]);m=l==j
        cs=np.where(m.sum(0)>40)[0];x0=cs[0];x1=cs[-1];col=m[:,x0+15:x0+110];rs=np.where(col.sum(1)>50)[0];P.append((x0,rs[0],rs[-1],x1))
    return np.float32(P)
def run(n,test=False):
    F=rd(n);N=round(SL[n][0]*24);os.makedirs(f'{OD}{n}',exist_ok=True);T=np.arange(len(F));Q=None
    if n in(1,2):
        P=scr(F,n);pf=[np.polyval(np.polyfit(T[8:],P[8:,j],3),T) for j in range(3)];w=T<64 if n==2 else T>=0;ar=np.median((P[w,3]-P[w,0])/(P[w,2]-P[w,1]));print(n,'aspect',ar)
        x0,y0,y1=pf;x1=x0+(y1-y0)*ar;Q=lambda k:[[x0[k],y0[k]],[x1[k],y0[k]],[x1[k],y1[k]],[x0[k],y1[k]]]
    for i in (range(0,N,max(1,N//5)) if test else range(N)):
        k,fr=src(n,i,N);k=min(k,len(F)-1);f=F[k].astype(np.float32);b,g,r=[f[...,j] for j in range(3)]
        if n in(1,2):
            a=s_(g-np.maximum(r,b),18 if n==1 else 25,42 if n==1 else 60)*s_(g,110,165)
            film=crop(f4('walk',(i+(0 if n==1 else 8))%180),ar);q=Q(k);w,m=warp(film,grow(q,1.02),f.shape[:2]);reg=cv2.dilate(m,np.ones((5,5)))
            if n==2:      # the phone: its own brighter green, inside a dark frame
                pm=((g>120)&(g-r>70)&(g-b>45)&(r>30)).astype(np.uint8);pm=cv2.morphologyEx(pm,cv2.MORPH_OPEN,np.ones((5,5),np.uint8));pm[:480]=0;kk,l,st,_=cv2.connectedComponentsWithStats(pm);ph=None;st[:,4]=np.where((st[:,0]<x0[k]+60)|(st[:,3]<50),0,st[:,4]);st[0,4]=0
                if kk>1:
                    j=int(np.argmax(st[:,4]))
                    if st[j,4]>1200 and k>=85 or (test and st[j,4]>1200):
                        cs,_=cv2.findContours((l==j).astype(np.uint8),0,2);c=max(cs,key=cv2.contourArea);rc=cv2.boxPoints(cv2.minAreaRect(c));s=rc.sum(1);d=rc[:,1]-rc[:,0];ph=np.float32([rc[s.argmin()],rc[d.argmin()],rc[s.argmax()],rc[d.argmax()]]);pw=np.zeros(l.shape,np.uint8);cv2.fillConvexPoly(pw,cv2.convexHull(c),1);pw=cv2.dilate(pw,np.ones((5,5),np.uint8)).astype(np.float32)
            dk=despill(f)
            lit=film.mean()/255
            o=dk*(1-(a*reg)[...,None])+(w*1.06+5)*(a*reg)[...,None]
            if n==2 and ph is not None:
                pa=s_(g-np.maximum(r,b),25,60)*pw;pp,_=warp(crop(f4('walk',(i+8)%180),1.9),grow(ph,1.03),f.shape[:2]);o=o*(1-pa[...,None])+(pp*1.12+8)*pa[...,None]
        elif n==6:
            m=((g>105)&(g-r>60)&(g-b>55)).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8));kk,l,st,_=cv2.connectedComponentsWithStats(m);j=1+np.argmax(st[1:,4]);c=max(cv2.findContours((l==j).astype(np.uint8),0,2)[0],key=cv2.contourArea);rc=cv2.boxPoints(cv2.minAreaRect(c));o0=rc[rc[:,0].argsort()];L=o0[:2][o0[:2,1].argsort()];R=o0[2:][o0[2:,1].argsort()]
            q=[L[0],R[0],R[1],L[1]];w,_=warp(crop(f4('girl',i%100),2.3),grow(q,1.03),f.shape[:2]);a=s_(g-np.maximum(r,b),18,55)*cv2.dilate((l==j).astype(np.uint8),np.ones((7,7),np.uint8));o=despill(f)*(1-a[...,None])+(w*1.15+12)*a[...,None]
        elif n==4:
            o=f.copy()
            for K,(clip,off) in ((QA,('walk',30)),(QB,('walk',95))):
                ks=sorted(K);x=k
                if not ks[0]<=x<=ks[-1]:continue
                q=np.float32([[np.interp(x,ks,[K[z][c][d]+(520 if d else 0) for z in ks]) for d in(0,1)] for c in range(4)])
                w,_=warp(crop(f4(clip,(i+off)%180),.50),grow(q,1.05),f.shape[:2]);pl=np.zeros(f.shape[:2],np.uint8);cv2.fillConvexPoly(pl,np.int32(grow(q,1.03)),255);pl=cv2.GaussianBlur(pl,(0,0),1).astype(np.float32)/255
                gr=s_(g-r,6,20)*s_(g,60,100);wh=s_(g,165,190)*s_(g-r,-6,3);a=np.maximum(gr,wh);a=cv2.morphologyEx(a.astype(np.float32),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))*pl
                near=cv2.dilate(pl,np.ones((61,61),np.uint8));ds=despill(o);o=o*(1-near[...,None])+ds*near[...,None];o=o*(1-a[...,None])+(w*.92+g[...,None]*.10)*a[...,None]
        else:o=f
        cv2.imwrite(f'/tmp/f{n}_{i:03d}.jpg' if test else f'{OD}{n}/{i:04d}.jpg',fin(o),[1,95])
if __name__=='__main__':
    for n in map(int,sys.argv[1].split(',')):run(n,len(sys.argv)>2)

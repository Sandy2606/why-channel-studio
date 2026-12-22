import cv2,numpy as np
rng=np.random.default_rng(4)
F=cv2.imread('/home/claude/kailasa_research/img/A_full.jpg')   # full real photo, 3840x2560
A=cv2.resize(cv2.imread('img/f3400ad2-image.jpg'),(1080,1920),interpolation=cv2.INTER_AREA)
T=F[1640:2540,20:920].copy()                                    # the real hill rock beside the temple
cv2.imwrite('sheets/tex.jpg',T)
# flatten lighting, then quilt a large sheet of that same rock
L=cv2.GaussianBlur(T.astype(np.float32),(0,0),120);T=np.clip(T.astype(np.float32)*(L.mean((0,1))/L),0,255)
bs,ov=300,90;st=bs-ov;N=13;S=st*N+ov;out=np.zeros((S,S,3),np.float32)
def cut(e):
    c=e.copy()
    for i in range(1,len(c)): c[i]+=cv2.erode(c[i-1][None],np.ones((1,3)))[0]
    p=[int(c[-1].argmin())]
    for i in range(len(c)-2,-1,-1):
        a=max(0,p[-1]-1);p.append(a+int(c[i,a:p[-1]+2].argmin()))
    return p[::-1]
for r in range(N):
    for q in range(N):
        y,x=r*st,q*st;best=None
        for _ in range(60):
            a,b=rng.integers(0,900-bs,2);P=T[a:a+bs,b:b+bs]
            if rng.random()<.5:P=P[:,::-1]
            e=0
            if q:e+=((P[:,:ov]-out[y:y+bs,x:x+ov])**2).mean()
            if r:e+=((P[:ov]-out[y:y+ov,x:x+bs])**2).mean()
            if best is None or e<best[0]:best=(e,P)
        P=best[1];m=np.ones((bs,bs),np.float32)
        if q:
            for i,j in enumerate(cut(((P[:,:ov]-out[y:y+bs,x:x+ov])**2).sum(2))):m[i,:j]=0
        if r:
            for i,j in enumerate(cut(((P[:ov]-out[y:y+ov,x:x+bs])**2).sum(2).T)):m[:j,i]=0
        m=cv2.GaussianBlur(m,(0,0),3)[...,None];out[y:y+bs,x:x+bs]=out[y:y+bs,x:x+bs]*(1-m)+P*m
# lay it on the slope: far edge follows the real cliff top, near edge meets the foreground rock
src=np.float32([[0,0],[S,0],[S,S],[0,S]]);dst=np.float32([[-420,470],[1320,130],[3000,2700],[-1900,2700]])
G=cv2.warpPerspective(out,cv2.getPerspectiveTransform(src,dst),(1080,1920),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT)
# broad relief: ridges and hollows, lit from the left like the photo
def noise(sx,sy,s):
    n=np.random.default_rng(s).normal(size=(1920//sy+3,1080//sx+3)).astype(np.float32);return cv2.resize(n,(1080,1920),interpolation=cv2.INTER_CUBIC)
yy,xx=np.mgrid[0:1920,0:1080].astype(np.float32)
dep=np.clip((yy-300)/1600,0,1)
h=noise(300,170,1)*1.0+noise(130,70,2)*.45+noise(50,28,3)*.16
gx=cv2.Sobel(cv2.GaussianBlur(h,(0,0),5),cv2.CV_32F,1,0,ksize=5);gy=cv2.Sobel(cv2.GaussianBlur(h,(0,0),5),cv2.CV_32F,0,1,ksize=5)
r_=(-gx*.9+gy*.9);r_/=r_.std();sh=1+.13*np.tanh(r_*.8)+.05*np.tanh(noise(420,260,11))
r2=noise(38,17,21);r2=cv2.Sobel(cv2.GaussianBlur(r2,(0,0),2),cv2.CV_32F,0,1,ksize=3);r2/=r2.std();sh+=.075*np.tanh(r2*.9)*(noise(170,90,22)>0)
G=G*sh[...,None]
G=G*(np.array([.80,.82,.86])*.86)                       # real hill tone (cooler, darker, dry)
# dry grass in the hollows, tint only
gr=np.clip(noise(150,60,7)*.8+noise(30,12,8)*.45-.45,0,1)*np.clip(1.25-dep*1.4,0,1)
blade=np.clip(np.abs(cv2.GaussianBlur(np.random.default_rng(9).normal(size=(1920,1080)).astype(np.float32),(0,0),sigmaX=1.1,sigmaY=4))*9,.45,1.6)
gc=np.stack([62*blade,96*blade,124*blade],2);G=G*(1-gr[...,None]*.22)+np.array([84.,112.,132.])*gr[...,None]*.22
# haze with distance
G=G*(.86+.14*dep[...,None])+np.array([150,146,140])*(.14*(1-dep[...,None]))
# mask: everything between the cliff-top path and the foreground rock
top=np.interp(np.arange(1080),[0,60,150,280,420,500,600,700,800,900,1000,1080],[540,520,505,470,455,450,430,405,385,350,318,300])
top+=cv2.GaussianBlur(rng.normal(size=(1,1080)).astype(np.float32),(0,0),6)[0]*16
m=np.zeros((1920,1080),np.float32)
for x in range(1080):m[int(top[x]):,x]=1
fg=np.array([[0,1555],[60,1590],[110,1600],[180,1640],[240,1700],[330,1745],[440,1790],[520,1850],[590,1920],[0,1920]]);k=np.ones_like(m);cv2.fillPoly(k,[fg],0);m*=k
m=cv2.GaussianBlur(m,(0,0),2.2)[...,None]
O=np.clip(A*(1-m)+G*m,0,255).astype(np.uint8)
cv2.imwrite('A0.png',O);cv2.imwrite('sheets/A0.jpg',cv2.resize(O,(720,1280)))

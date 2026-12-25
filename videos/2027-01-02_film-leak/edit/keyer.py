import cv2,numpy as np,sys
def rd(n):
    c=cv2.VideoCapture(f'/home/claude/leak/clips/src{n}.mp4');o=[]
    while 1:
        k,f=c.read()
        if not k:return o
        o.append(f)
def green(f,bright=120,d=45):
    b,g,r=[f[...,i].astype(int) for i in range(3)];return ((g>bright)&(g-r>d)&(g-b>d*.6)).astype(np.uint8)*255
if __name__=='__main__':
    for n in(1,2):
        F=rd(n)
        for t in range(0,240,24):
            m=green(F[t]);cs,_=cv2.findContours(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9))),0,2);cs=sorted(cs,key=cv2.contourArea,reverse=True)[:3]
            for c in cs:
                if cv2.contourArea(c)<1500:continue
                x,y,w,h=cv2.boundingRect(c);mm=np.zeros_like(m);cv2.drawContours(mm,[c],-1,255,-1);print(n,t/24,'box',(x,y,w,h),'area',int(cv2.contourArea(c)),'bgr',[int(v) for v in cv2.mean(F[t],mm)[:3]])

# The watermark window of a genuine note (Pexels 18070270, t=30 s), set upright. The portrait in the light is an ILLUSTRATION made from the note's own printed portrait.
import cv2,numpy as np
C='/home/claude/real_cache/';a=cv2.imread(C+'b0.png');M=cv2.getRotationMatrix2D((2700,1500),-114,1.0);M[:,2]+=(200,300);r=cv2.warpAffine(a,M,(4200,3600),flags=cv2.INTER_CUBIC)
q=np.float32([(985,478),(1524,455),(1498,1022),(913,1046)])/.4;W,H=1500,1400;P=cv2.warpPerspective(r,cv2.getPerspectiveTransform(q,np.float32([(0,0),(W,0),(W,H),(0,H)])),(W,H),flags=cv2.INTER_CUBIC);cv2.imwrite(C+'plate.png',P)
g=cv2.cvtColor(cv2.imread(C+'g0.png'),cv2.COLOR_BGR2GRAY)[430:2060,640:2360][:,::-1].astype(np.float32);g=cv2.GaussianBlur(g,(0,0),13);h,w=g.shape
y,x=np.mgrid[0:h,0:w].astype(np.float32);m=np.clip(1.25-np.hypot((x-w*.50)/(w*.40),(y-h*.47)/(h*.50))**2.6*1.25,0,1);m=cv2.GaussianBlur(m,(0,0),40)
d=(g-g[m>.5].mean())/g[m>.5].std();d=np.clip(d,-1.9,1.7)*m;k=700/h;d=cv2.resize(d,(int(w*k),700));o=np.zeros((H,W),np.float32);x0,y0=150,95;o[y0:y0+700,x0:x0+d.shape[1]]=d;np.save(C+'wm.npy',o)
p=P.astype(np.float32)/255;lit=np.clip(p**1.25*np.array((.62,.90,1.16),np.float32)*1.15*(1+.20*o[...,None]),0,1);cv2.imwrite('/tmp/s.jpg',np.hstack([P,(lit*255).astype(np.uint8)]))

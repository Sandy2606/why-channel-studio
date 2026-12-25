import sys;sys.path.insert(0,'/home/claude/tv');sys.argv=['x','no']
from film import *
hall=cv2.resize(cv2.imread('/home/claude/leak/hall.png'),(W,H),interpolation=cv2.INTER_CUBIC)
def back(k=.34):return dim(cv2.GaussianBlur(hall,(0,0),24),k)
def ticket(im,y,n,city,scr,dev,show,st=0):   # st 0 open, 1 wrong, 2 right
    h=292;a=1. if st!=1 else .42;plate(im,70,y,940,h,26,(38,32,28) if st!=2 else (40,52,62),.94)
    for q in(1010-250,):cv2.line(im,(q,y+26),(q,y+h-26),(70,62,56),2,cv2.LINE_AA)
    for yy in(y,y+h):cv2.circle(im,(760,yy),17,(14,13,14),-1,cv2.LINE_AA)
    put(im,str(n),885,y+h/2,150,a*(.9 if st==2 else .45),AMB if st==2 else WHT,'i',False)
    put(im,city,122,y+62,54,a,WHT,'s',False,'l');put(im,scr,122,y+122,34,a*.75,CRM,'s',False,'l')
    put(im,'మెషిన్',122,y+190,27,a*.6,CRM,'s',False,'l');put(im,dev,122,y+240,50,a,AMB if st==2 else WHT,'i',False,'l')
    put(im,'షో టైమ్',430,y+190,27,a*.6,CRM,'s',False,'l');put(im,show,430,y+240,50,a,AMB if st==2 else WHT,'i',False,'l')
    if st==2:cv2.polylines(im,[np.int32([[70+26,y],[1010-26,y]])],False,AMB,5,cv2.LINE_AA);cv2.polylines(im,[np.int32([[70+26,y+h],[1010-26,y+h]])],False,AMB,5,cv2.LINE_AA)
    if st==1:
        x=122 if dev!='M472' else 430;w=170 if x==122 else 215;cv2.line(im,(x,y+242),(x+w,y+242),(90,90,235),5,cv2.LINE_AA)
def board(st):
    im=back();plate(im,70,140,940,150,26,(20,18,17),.95);put(im,'మీ కాపీలో దొరికింది',540,176,30,.8,CRM,'s',False);put(im,'*M472*   ·   *09:45*',540,240,66,1,WHT,'i',False)
    for i,(r,s) in enumerate(zip(((1,'హైదరాబాద్','స్క్రీన్ 2','M427','09:45'),(2,'బెంగళూరు','స్క్రీన్ 3','M472','09:45'),(3,'బెంగళూరు','స్క్రీన్ 3','M472','13:15')),st)):ticket(im,340+i*322,*r,s)
    put(im,'లిస్ట్, మెషిన్ నంబర్లు ఊహాత్మకం',540,1668,26,.65);return im
a=board((0,0,0));put(a,'ఈ మూడింట్లో... మీ దొంగ కాపీ\n*ఎక్కడిది?*',540,1500,58)
b=board((1,2,1));put(b,'అంటే... *రెండోది!* పట్టేశారు!',540,1500,58)
# the mark, really read back out of a compressed copy
B=12;r=np.random.default_rng(1);pn=np.kron(r.integers(0,2,(H//B,W//B))*2-1,np.ones((B,B),int));s=cv2.imread('/home/claude/tv/fr/walk_4k/0060.jpg');g=cv2.resize(s[:,1100:2064],(W,H),interpolation=cv2.INTER_AREA)
c=cv2.VideoCapture('/home/claude/leak/marks/e2.mp4');A=[]
while 1:
    k,f=c.read()
    if not k:break
    A.append(f.astype(np.float32))
q=((np.mean(A,0)-g).mean(2)*pn).reshape(H//B,B,W//B,B).mean((1,3)).astype(np.float32);m=cv2.resize(cv2.GaussianBlur(q,(0,0),1.15),(W,H),interpolation=cv2.INTER_CUBIC);m=np.clip((m-.45)/.75,0,1)[...,None]
sw=.55;x=np.arange(W)[None,:,None]/W;y=np.arange(H)[:,None,None]/H;w=np.clip((sw+.10*(y-.5)-x)/.004,0,1)
d=g.astype(np.float32);gray=cv2.cvtColor(cv2.cvtColor(g,6),8)*.22;rev=gray*(1-m)+np.float32(AMB)*m;e=(d*(1-w)+rev*w).astype(np.uint8)
p0,p1=(int(W*(sw-.05)),0),(int(W*(sw+.05)),H);lay=e.copy();cv2.line(lay,p0,p1,AMB,5,cv2.LINE_AA);e=lay
put(e,'ఇదిగో... ఈ బొమ్మలో మేమొక\n*గుర్తు దాచాం.*',540,1525,60);put(e,'మేము చేసిన చిన్న డెమో',540,1668,26,.7)
for n,i in(('Puzzle_1',a),('Puzzle_2',b),('Mark_reveal',e)):cv2.imwrite(f'/home/claude/leak/{n}.png',i)
cv2.imwrite('/tmp/bd.jpg',np.hstack([cv2.resize(i,(540,960),interpolation=cv2.INTER_AREA) for i in(e,a,b)]))

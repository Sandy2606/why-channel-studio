from film import cv2,np,put,plate,dim,mix,BG,AMB,CRM,WHT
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
BK=None
def board(st,al=1.):
    global BK
    if BK is None:BK=dim(cv2.GaussianBlur(cv2.imread("/home/claude/leak/Hall_reference.png"),(0,0),24),.34)
    im=BK.copy();plate(im,70,140,940,150,26,(20,18,17),.95);put(im,'మీ కాపీలో దొరికింది',540,176,30,.8,CRM,'s',False);put(im,'*M472*   ·   *09:45*',540,240,66,1,WHT,'i',False)
    for i,(r,s) in enumerate(zip(((1,'హైదరాబాద్','స్క్రీన్ 2','M427','09:45'),(2,'బెంగళూరు','స్క్రీన్ 3','M472','09:45'),(3,'బెంగళూరు','స్క్రీన్ 3','M472','13:15')),st)):ticket(im,340+i*322,*r,s)
    put(im,'లిస్ట్, మెషిన్ నంబర్లు ఊహాత్మకం',540,1690,26,.65);return mix(BG,im,al)

# Look frames for "Copy Raju" (free, our own paper-cut engine). python3 look.py
import os,sys;G='/home/claude/why-channel-studio/videos/2027-01-04_behind-you/gt';OUT=os.path.dirname(os.path.abspath(__file__));os.chdir(G);sys.path.insert(0,G)
from film import *
TEAL,TEALD,CLAY,CLAYD,WOOD,WOODD,NIGHT=C('2f7f7c'),C('1f5a5c'),C('b8593a'),C('8e4029'),C('8a5a34'),C('5f3b22'),C('16222e')
PAPER,GRN,BLU=C('dfe6d3'),C('2fae6b'),C('2f73d6')
def grad(c,stops):
    g=cairo.LinearGradient(0,0,0,H);[g.add_color_stop_rgb(k,*C(h)) for k,h in stops];c.set_source(g);c.paint()
def rr(c,x,y,w,h,r):
    c.new_path();[c.arc(px,py,r,a,a+PI/2) for px,py,a in((x+w-r,y+r,-PI/2),(x+w-r,y+h-r,0),(x+r,y+h-r,PI/2),(x+r,y+r,PI))];c.close_path()
def num(c,s,x,y,px,col,a=1):
    c.select_font_face('Archivo Black');c.set_font_size(px);e=c.text_extents(s);c.move_to(x-e[2]/2-e[0],y-e[3]/2-e[1]);c.set_source_rgba(*col,a);c.show_text(s);c.new_path()
def note(c,x,y,s,rot=0,thread=GRN,light=0,wm=1,flat=0,lines=0,plain=0,sk=0,nums=1):
    """our invented note, 900x420. light = backlight 0..1, wm = hidden mark strength"""
    c.save();c.translate(x,y);c.rotate(rot);c.transform(cairo.Matrix(1,sk,0,1,0,0));c.scale(s,s)
    rr(c,-450,-210,900,420,16);base=tuple(lerp(u,v,light) for u,v in zip(PAPER,C('ffe2a0')));cut(c,base,1.5,.5);rr(c,-450,-210,900,420,16);c.save();c.clip()
    if light:
        glow(c,-235,0,620,C('ffcf70'),.55*light)
    ink=1-.45*light
    if not plain:
        c.set_line_width(2.4)
        for k in range(26):                                   # guilloche rosette
            c.new_path();[c.line_to(150+math.cos(u)*(112+46*math.cos(9*u+k*.24))*1.25,math.sin(u)*(112+46*math.cos(9*u+k*.24))) for u in np.linspace(0,2*PI,260)];c.set_source_rgba(*(TEAL if k%2 else CLAY),.22*ink);c.stroke()
        for yy in(-176,176):
            c.new_path();[c.line_to(u,yy+10*math.sin(u*.06)) for u in range(-450,451,5)];c.set_line_width(7);c.set_source_rgba(*TEAL,.55*ink);c.stroke();c.set_line_width(2.4)
        if nums:num(c,'500',150,0,128,TEALD,.95*ink);num(c,'500',368,-128,46,CLAYD,.9*ink)
        for i in range(3):line(c,[(40,108+i*17),(262,108+i*17)],4,TEALD,.4*ink)
    # the hidden mark: thin paper = bright, thick rim = dark
    if light and wm:
        c.save();c.translate(-235,-6);c.scale(.98,.98);c.translate(-100,-164);c.set_line_cap(1);c.set_line_join(1)
        for w,cc,a in((104,(.42,.22,.05),.18),(84,(.42,.22,.05),.32),(60,(1,.98,.86),1)):
            hook(c);c.set_line_width(w);c.set_source_rgba(*cc,a*light*wm);c.stroke();dot(c,100,290,w*.62,w*.62,cc,a*light*wm)
        c.restore();glow(c,-235,0,260,(1,.95,.7),.4*light*wm)
    if thread:
        for k in range(7) if light<.5 else [0]:
            h=34 if light<.5 else 420;yy=-196+k*62 if light<.5 else -210
            c.rectangle(-58,yy,17,h);c.set_source_rgb(*(thread if light<.5 else tuple(q*.35 for q in thread)));c.fill()
            if light<.5 and not flat:c.rectangle(-58,yy,5,h);c.set_source_rgba(1,1,1,.45);c.fill()
    for q in(-1,1):
        for i in range(0 if plain or not thread else 5):
            xx=q*444;yy=-60+i*30;lit=clamp(lines-i) if q<0 else 0
            c.set_line_cap(1);c.set_line_width(9 if lines else 6);c.move_to(xx,yy+10);c.line_to(xx-q*44,yy-10);c.set_source_rgba(*(GOLD if lit else TEALD),1 if lit else .75);c.stroke()
    c.restore();c.restore()
def bulb(c,x,y,r=1,pw=1):
    line(c,[(x,-20),(x,y-70*r)],8,C('0c1118'));glow(c,x,y,900*r,C('ffb95a'),.5*pw);glow(c,x,y,330*r,C('ffe0a0'),.8*pw)
    rr(c,x-26*r,y-92*r,52*r,46*r,8);cut(c,C('3a2a22'),.5,.2);ell(c,x,y,56*r,62*r);cut(c,C('fff0c4'),.4,.6)
def shop(c):
    grad(c,((0,'3d2a2c'),(.55,'6b3d2e'),(1,'2a1a1c')))
    r=np.random.default_rng(5);cols=['c98a3c','2f7f7c','b8593a','d8c79a','5b6f3e','8a4b62']
    for j,y in enumerate((470,760,1050)):
        x=20
        while x<1080:
            w=r.uniform(76,120);h=r.uniform(120,190);rr(c,x,y-h,w,h,16);cut(c,tuple(v*(.55+.1*j) for v in C(cols[r.integers(6)])),.8,.14);rr(c,x+8,y-h-20,w-16,26,6);cut(c,C('2b1c1a'),.4,.2);x+=w+r.uniform(8,22)
        c.rectangle(-20,y,1120,34);cut(c,WOODD,1.3,.2)
def glasses(c,x,y,s):
    for q in(-1,1):ell(c,x+q*76*s,y-30*s,66*s,62*s);c.set_source_rgba(1,1,1,.10);c.fill_preserve();c.set_source_rgb(*C('1a1416'));c.set_line_width(9*s);c.stroke()
    line(c,[(x-12*s,y-34*s),(x+12*s,y-34*s)],9*s,C('1a1416'))
def raju(c,x,y,s,t=1.,look=(-.8,.2)):
    c.save();c.translate(x,y);c.scale(s,s)
    smooth(c,[(-230,620),(-210,330),(-120,250),(120,250),(210,330),(230,620)]);cut(c,C('6b4a86'),1.4,.2)
    smooth(c,[(-150,-130),(-160,20),(-110,150),(0,215),(110,150),(160,20),(150,-130),(0,-200)]);cut(c,C('b87c50'),1.3,.25)
    smooth(c,[(-170,-90),(-190,-190),(-90,-270),(30,-262),(150,-250),(196,-170),(170,-84),(90,-150),(-60,-140)]);cut(c,C('20181f'),1,.25)
    smooth(c,[(40,-250),(110,-340),(190,-300),(150,-235)]);cut(c,C('20181f'),.6,.25)
    for q in(-1,1):
        ell(c,q*64,-20,42,34);cut(c,C('fdf8ec'),.3,0);dot(c,q*64+look[0]*18,-20+look[1]*12,17,17,(.08,.06,.08));line(c,[(q*108,-86),(q*24,-62)],15,C('20181f'))
    smooth(c,[(-14,0),(-26,58),(0,72),(26,58),(14,0)]);cut(c,C('96603a'),0,0)
    line(c,[(-96,64),(-52,98),(0,84),(52,98),(96,64)],20,C('20181f'));smooth(c,[(-58,118),(0,130),(66,104),(38,158),(-24,160)]);cut(c,C('fdf8ec'),0,0);c.restore()
def cap(c,words,hi,y=1500,px=58):
    ws=words.split(' ');w=[label(q,px)[1]-60 for q in ws];sp=18;x=W/2-(sum(w)+sp*(len(w)-1))/2
    for i,q in enumerate(ws):write(c,q,x+w[i]/2,y,px,1,(255,178,36) if i==hi else (246,236,214));x+=w[i]+sp
def save(s,n):
    s.flush();a=np.ndarray((H,W,4),np.uint8,s.get_data())[...,:3];a=cv2.addWeighted(a,1,GR3[:H,:W],.36,-46.1);cv2.imwrite(f'{OUT}/{n}.png',a);print(n);return a
def uncle(c,y=1010,look=(-.35,-.95)):
    man(c,540,y,.92,2.,look,1,'calm',0.95,0.95);glasses(c,540,y,.92)
F=[]
# 1 the shop
s,c=surf();shop(c);bulb(c,430,300,1.1);uncle(c);limb(c,[(250,1760),(95,1180),(205,700)],92,RED);limb(c,[(830,1760),(985,1180),(885,700)],92,RED)
note(c,540,610,.80,-.05,GRN,.9,1)
for q in(-1,1):
    x=540+q*350;smooth(c,[(x-44,600),(x+44,600),(x+52,690),(x,730),(x-52,690)]);cut(c,SKIN,.7,.25);limb(c,[(x+q*4,690),(x-q*44,628)],34,SKIN,.4)
c.rectangle(-20,1660,1120,300);cut(c,WOOD,1.6,.25);cap(c,'ఏం వెతుకుతున్నాడు?',1,1560);F.append(save(s,'1_shop'))
# 2 Copy Raju
s,c=surf();grad(c,((0,'22304a'),(.6,'4a4a7a'),(1,'1b1f35')))
for i,(x,h,w) in enumerate(((40,700,260),(330,520,220),(600,640,260),(900,460,260))):
    rr(c,x-30,1100-h,w,h+200,6);cut(c,C(['1a2440','202c4c'][i%2]),1.2,.12)
    for a in range(3):
        for b in range(5):
            if (a*3+b*5+i)%4==0:c.rectangle(x+a*66,1150-h+b*92,34,46);c.set_source_rgba(1,.8,.4,.75);c.fill()
raju(c,560,640,1.25);rr(c,110,960,860,360,34);cut(c,C('39424f'),1.8,.25);rr(c,150,900,780,90,20);cut(c,C('566272'),1.2,.3);glow(c,540,985,620,C('9ff0ff'),.55);c.rectangle(170,976,740,16);c.set_source_rgb(.8,1,1);c.fill()
rr(c,190,1040,700,40,10);cut(c,C('10151c'),0,.1)
for k in range(3):dot(c,800+k*46,1240,14,14,[GOLD,GRN,CLAY][k])
note(c,300,1290,.52,-.10,None);note(c,780,1310,.52,.09,None)
cap(c,'మీది ఏదో... మీకే తెలియదు!',3,1540);F.append(save(s,'2_raju'))
# 3 the light moment: the whole screen is the paper
s,c=surf();g=cairo.RadialGradient(540,800,40,540,800,1250);[g.add_color_stop_rgb(k,*C(h)) for k,h in((0,'fff3cc'),(.35,'ffcf73'),(.75,'c9782e'),(1,'5a2a14'))];c.set_source(g);c.paint()
r=np.random.default_rng(2)
for k in range(900):                                          # real paper has fibres
    x,y=r.uniform(0,W),r.uniform(0,H);a=r.uniform(0,6.3);l=r.uniform(20,70);line(c,[(x,y),(x+math.cos(a)*l*.5+r.uniform(-6,6),y+math.sin(a)*l*.5),(x+math.cos(a)*l,y+math.sin(a)*l)],r.uniform(1,2.4),(.35,.16,.03),r.uniform(.05,.2))
c.save();c.translate(540,820);c.scale(3.0,3.0);c.translate(-100,-164);c.set_line_cap(1);c.set_line_join(1)
for w,cc,a in((112,(.36,.16,.03),.10),(98,(.36,.16,.03),.16),(82,(.36,.16,.03),.30),(60,(1,.985,.9),.96)):hook(c);c.set_line_width(w);c.set_source_rgba(*cc,a);c.stroke();dot(c,100,290,w*.62,w*.62,cc,a)
c.restore();glow(c,540,760,760,(1,.95,.7),.35);c.rectangle(925,-10,44,H+20);c.set_source_rgba(.12,.28,.16,.9);c.fill()
cap(c,'వచ్చేసింది!',0,1540,84);F.append(save(s,'3_light'))
# 4 tilt: real vs photo
s,c=surf();grad(c,((0,'0f3a40'),(.5,'1f6a6a'),(1,'0c2a30')))
for i in range(5):ell(c,540,960,900-i*150,1060-i*180);cut(c,tuple(v*(.62+.09*i) for v in C('1f6a6a')),1,.08)
note(c,540,520,1.02,-.03,BLU,sk=-.12);glow(c,488,520,330,BLU,.55);note(c,540,1120,1.02,-.03,GRN,flat=1,sk=-.12)
hand(c,890,640,.85,1,.1);hand(c,890,1240,.85,1,.1,('b87c50','96603a','6b4a86'))
write(c,'మీ నోటు',250,250,56);write(c,'కాపీ',215,850,56);cap(c,'ఫోటో మారదు కదా!',1,1540);F.append(save(s,'4_tilt'))
# 5 the dark: a finger reads
s,c=surf();c.set_source_rgb(.015,.02,.03);c.paint();glow(c,250,900,620,C('8a5a20'),.35);c.push_group();note(c,900,900,1.9,0,None,lines=3.2,nums=0,plain=1);c.pop_group_to_source();c.paint_with_alpha(.38)
for i in range(5):
    x,y=62,900+(-60+i*30)*1.9;L=clamp(3.2-i)
    y=690+i*110
    if L>0:glow(c,150,y,170,GOLD,.5*L)
    c.set_line_cap(1);c.set_line_width(26);c.move_to(80,y+26);c.line_to(250,y-26);c.set_source_rgba(*(GOLD if L>=1 else C('4a4438')),1);c.stroke();c.set_line_width(5);c.move_to(84,y+16);c.line_to(248,y-34);c.set_source_rgba(1,1,1,.5*L+.08);c.stroke()
limb(c,[(262,932),(480,1010),(760,1080)],116,C('8d5a3a'));smooth(c,[(700,980),(900,960),(1150,1040),(1150,1400),(860,1380),(720,1220)]);cut(c,C('8d5a3a'),1.5,.15);limb(c,[(760,1180),(610,1230),(560,1310)],100,C('7a4c30'));smooth(c,[(216,898),(262,880),(292,918),(262,956),(220,944)]);cut(c,C('e8b893'),.2,.3)
write(c,'3',760,690,190,1,(255,178,36));cap(c,'ఒకటి... రెండు... మూడు...',2,1540);F.append(save(s,'5_touch'))
# 6 the question left behind
s,c=surf();shop(c);c.set_source_rgba(.03,.02,.03,.55);c.paint();bulb(c,540,230,.9,.8);note(c,540,760,1.08,-.05,GRN,0,1)
hook_y=1180;mark(c,360,1190,.72,1,-.05,(0,0),1,1.);write(c,'అసలుదా?',690,1110,78);write(c,'దొంగదా?',690,1250,78,1,(255,178,36));cap(c,'ఇంకోసారి ఇవ్వండి...',1,1540);F.append(save(s,'6_loop'))
w,h=540,960;o=np.full((h*2+60,w*3+80,3),18,np.uint8)
for i,a in enumerate(F):y,x=20+(i//3)*(h+20),20+(i%3)*(w+20);o[y:y+h,x:x+w]=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA)
cv2.imwrite(OUT+'/CopyRaju_Look_Board.jpg',o,[1,92])

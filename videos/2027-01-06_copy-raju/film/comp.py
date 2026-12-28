# The edit: python3 film/comp.py te yt sheet t1,t2,.. | python3 film/comp.py te yt video [end]
import sys,json,math,os,subprocess,functools,numpy as np,cv2,cairo
from PIL import Image,ImageDraw,ImageFont
LG,PLAT,MODE=sys.argv[1:4];W,H,FPS=1080,1920,24;PI=math.pi
J=json.load(open(f'film/time_{LG}.json'));S=lambda k:J['p'][k][1];E=lambda k:J['p'][k][2];WD=lambda k,i:J['w'][k][i][1]
C2,CZ,CD,CO,CR,CE=S(3)-.38,E(6)+.22,S(9)-.28,S(13)-.22,WD(14,2)-.12,E(14)+.95;BW=WD(8,3)
cl=lambda x,a=0.,b=1.:max(a,min(b,x));pr=lambda t,a,b:cl((t-a)/(b-a));io=lambda p:p*p*(3-2*p);lerp=lambda a,b,k:a+(b-a)*k
MP={k:json.load(open(f'film/map_{LG}_{k}.json')) for k in('shop1','shop2','desk','opp','raju')}
_y,_x=np.mgrid[0:H//4,0:W//4].astype(np.float32);VG=1-.30*np.clip((np.hypot((_x/(W/4)-.5)*1.15,(_y/(H/4)-.47)*1.0)-.32)/.45,0,1)**1.6;VG=cv2.resize(VG,(W,H));VG=(np.dstack([VG]*3)*255).astype(np.uint8)
_g=np.random.default_rng(1);GR=[np.dstack([np.clip(128+cv2.resize(cv2.GaussianBlur(_g.normal(0,1,(H//2+8,W//2+8)).astype(np.float32),(0,0),.7),(W+16,H+16))*9,0,255).astype(np.uint8)]*3) for _ in range(6)]
@functools.lru_cache(12)
def src(f):                                                       # graded pose: gentle bloom, a little more colour
    a=cv2.imread(f)
    if a.shape[1]<W:a=cv2.resize(a,(W,H),interpolation=cv2.INTER_LANCZOS4);a=cv2.addWeighted(a,1.35,cv2.GaussianBlur(a,(0,0),1.4),-.35,0)
    s=cv2.resize(cv2.subtract(a,(168,168,168)),None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA);b=cv2.addWeighted(cv2.GaussianBlur(s,(0,0),10),.55,cv2.GaussianBlur(s,(0,0),38),.6,0)
    a=cv2.add(a,cv2.resize(b,(a.shape[1],a.shape[0])));h=cv2.cvtColor(a,cv2.COLOR_BGR2HSV);h[...,1]=cv2.LUT(h[...,1],np.clip(np.arange(256)*.99,0,255).astype(np.uint8));return cv2.LUT(cv2.cvtColor(h,cv2.COLOR_HSV2BGR),np.clip(255*(np.arange(256)/255)**.94,0,255).astype(np.uint8))
def pick(k,t):
    f=MP[k][0][1]
    for a,g in MP[k]:
        if a<=t+1e-3:f=g
    return f
def view(a,z,cx,cy,dx=0,dy=0):                                    # z=1 shows the whole picture; (cx,cy) = point (0..1) that stays put
    h,w=a.shape[:2];s=W/w*z;M=np.float32([[s,0,cx*W-cx*w*s+dx],[0,s,cy*H-cy*h*s+dy]]);return cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_AREA if s<.8 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
# where the note's rosette sits in the last shop picture
def proj(p,cam=(0,-20.5,-.2),tg=(0,0,-.75)):
    c=np.array(cam,float);f=np.array(tg,float)-c;f/=np.linalg.norm(f);r=np.array([1.,0,0]);u=np.cross(r,f);d=np.array(p,float)-c;k=50/36*H/(d@f);return W/2+(d@r)*k,H/2-(d@u)*k,k
def ink(s,ox,oy,a=1.):                                            # the note's own lines as a vector drawing: point (ox,oy) of the note at the centre, s px per note unit
    sf=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(sf);C=lambda q:tuple(int(q[i:i+2],16)/255 for i in(0,2,4));c.set_source_rgb(*C('d9cfb2'));c.paint();c.translate(W/2,H/2);c.scale(s,s);c.translate(-ox,-oy);c.set_line_width(1.1)
    R=max(W,H)/s
    for k in range(34):
        u=np.linspace(0,2*PI,1400);X=612+np.cos(u)*(118+50*np.cos(9*u+k*.19))*1.3;Y=210+np.sin(u)*(108+46*np.cos(9*u+k*.19));on=(abs(X-ox)<R)&(abs(Y-oy)<R);c.new_path();pen=False
        for x,y,o in zip(X,Y,on):
            if o:(c.line_to if pen else c.move_to)(x,y);pen=True
            else:pen=False
        c.set_source_rgba(*C('1f6a66' if k%2 else 'b0553a'),lerp(.42,.95,cl((s-2)/12)));c.stroke()
    c.select_font_face('Archivo Black');c.set_font_size(118);e=c.text_extents('500');c.move_to(612-e[2]/2-e[0],210+e[3]/2);c.set_source_rgb(*C('1d4f50'));c.show_text('500');sf.flush();return np.ndarray((H,W,4),np.uint8,sf.get_data())[...,:3].copy()
@functools.lru_cache(2)
def engraved():
    import OpenEXR
    f=OpenEXR.File(f'/tmp/raju/bank_{LG}.exr');ch={k:v.pixels for p in f.parts for k,v in p.channels.items()};L=ch['ViewLayer.Combined'][...,:3]@np.array([.2,.7,.1],np.float32);S2=2;up=lambda a:cv2.resize(np.nan_to_num(a.astype(np.float32),posinf=60),(W*S2,H*S2),interpolation=cv2.INTER_CUBIC)
    L=up(np.clip(L,0,4));L=L/(L+.30);L=np.clip((L-.05)/.70,0,1);L=cv2.createCLAHE(1.6,(6,8)).apply((L*255).astype(np.uint8))/255.
    nx=cv2.GaussianBlur(up(ch['ViewLayer.Normal.X']),(0,0),5);nz=cv2.GaussianBlur(-up(ch['ViewLayer.Normal.Y']),(0,0),5);z=up(np.clip(np.nan_to_num(ch['ViewLayer.Depth.Z'],posinf=60),0,60));yy,xx=np.mgrid[0:H*S2,0:W*S2].astype(np.float32);d=1-L
    def ht(an,per,bow,thr,gn):a=math.radians(an);u=(xx*math.sin(a)+yy*math.cos(a))/S2+bow*(nz*30+nx*22);p=np.abs(((u/per)%1)-.5)*2;w=np.clip((d-thr)*gn,0,.86);return np.clip((p-(1-w))*per*.9+.5,0,1)*(w>.02)
    i=np.maximum(np.maximum(ht(6,8.5,1,.05,.9),ht(-50,8.5,-.8,.55,1.1)),ht(62,8.5,.6,.80,1.5));ed=np.abs(cv2.Laplacian(cv2.GaussianBlur(z,(0,0),1.2),cv2.CV_32F));i=np.maximum(i,np.clip((cv2.dilate(ed,np.ones((3,3)))-.10)*4,0,1));i=cv2.resize(i.astype(np.float32),(W,H),interpolation=cv2.INTER_AREA)[...,None]
    return (np.array((178,207,217),np.float32)*(1-i)+i*np.array((74,66,22),np.float32)).clip(0,255).astype(np.uint8)
# ---------------------------------------------------------------- captions: small, the spoken word in amber
FN='/home/claude/why-channel-studio/brand/fonts/'+('NotoSansTelugu.ttf' if LG=='te' else 'library/English/Inter/Inter[opsz,wght].ttf')
@functools.lru_cache(400)
def lab(s,px,col):
    f=ImageFont.truetype(FN,px,layout_engine=ImageFont.Layout.RAQM)
    try:f.set_variation_by_axes([700,100] if LG=='te' else [28,700])
    except Exception:pass
    w=int(f.getlength(s))+70;h=int(px*2.2);m=Image.new('L',(w,h));ImageDraw.Draw(m).text((w//2,h//2),s,font=f,fill=255,anchor='mm');a=np.asarray(m,np.float32)/255;b=np.clip(cv2.GaussianBlur(a,(0,0),px*.15)*2.1,0,1)*.85;return a[...,None],(a+b*(1-a))[...,None],np.array(col[::-1],np.float32),w-70
def blit(o,s,px,col,x,y,al):
    a,A,c,w=lab(s,px,col);h,ww=a.shape[:2];x0,y0=int(x-ww/2),int(y-h/2);xa,xb=max(0,x0),min(W,x0+ww)
    if xb<=xa:return
    r=o[y0:y0+h,xa:xb].astype(np.float32);q=slice(xa-x0,xb-x0);o[y0:y0+h,xa:xb]=(r*(1-A[:,q]*al)+c*a[:,q]*al).astype(np.uint8)
def capw(ws,px=56):return sum(lab(w,px,(244,241,234))[3] for w,_ in ws)+px*.27*(len(ws)-1)
CAP=[]
for k,(l,a,b,x) in enumerate(J['p']):
    n=S(k+1) if k+1<len(J['p']) else b+.9;ws=J['w'][k];b=min(n-.05,b+.25);m=math.ceil(capw(ws)/880);g=[]
    for w in ws:
        if not g or(len(g)<m and capw(g[-1]+[w])>min(880,capw(ws)/m*1.12)):g.append([w])
        else:g[-1].append(w)
    for i,x in enumerate(g):CAP.append((a-.04 if i==0 else x[0][1]-.04,b if i+1==len(g) else g[i+1][0][1]-.05,x))
def caption(o,t):
    for a,b,ws in CAP:
        if a<=t<b:
            px=56;y=1610 if C2<=t<CZ+.3 else 1500 if t>=CR else 1420 if CD<=t<CO else 1545;al=pr(t,a,a+.1)*(1-pr(t,b-.08,b));wd=[lab(w,px,(244,241,234))[3] for w,_ in ws];g=px*.27;x=540-(sum(wd)+g*(len(wd)-1))/2
            for i,((w,t0),q) in enumerate(zip(ws,wd)):on=t>=t0-.03 and(i+1==len(ws) or t<ws[i+1][1]-.03);blit(o,w,px,(255,178,36) if on else (246,243,236),x+q/2,y-6*(1-pr(t,a,a+.12)),al);x+=q+g
def frame(t):
    if t<C2:a=view(src(pick('shop1',t)),1+.10*io(pr(t,.45,S(2)-.1))*(1-io(pr(t,S(2)+.02,S(2)+.45)))+.03*pr(t,S(2)+.45,C2),.5,.50)
    elif t<CZ+.42:
        X,Y,k=proj((1.62*.82,-2.1-.08,-3.15));z=1.0+.05*io(pr(t,S(4)-.2,E(4)))-.03*io(pr(t,S(5)-.2,S(5)+.3))+1.6*pr(t,CZ-.05,CZ+.42)**2.2;q=io(pr(t,CZ-.05,CZ+.4));a=view(src(pick('shop2',min(t,CZ-.01))),z,lerp(.5,X/W,min(1,q*2)),lerp(.6,Y/H,min(1,q*2)),(W/2-X)*q,(H/2-Y)*q)
        if t>CZ+.18:
            s=k*.82/100*z*1.0;b=ink(s,612,210);m=io(pr(t,CZ+.18,CZ+.40));a=cv2.addWeighted(a,1-m,b,m,0)
    elif t<CD:
        if t<CZ+1.5:
            X,Y,k=proj((1.62*.82,-2.18,-3.15));s=k*.82/100*2.6*math.exp((t-CZ-.42)*3.4);w=io(pr(t,CZ+.42,CZ+.9));a=ink(s,lerp(612,612+171,w),lerp(210,210-4,w))
            u=pr(t,CZ+.75,CZ+1.5)
            if u>0:
                e=engraved();fk=io(pr(u,.72,1.));fm=np.clip(np.minimum(np.minimum(_x,W/4-1-_x)/46,np.minimum(_y,H/4-1-_y)/80),0,1);fm=cv2.resize(fm,(W,H))[...,None];fm=fm+(1-fm)*fk;e=(e*fm+np.array((178,207,217),np.float32)*(1-fm)).astype(np.uint8);sc=lerp(.10,1.0,io(u)**1.25);b=cv2.warpAffine(e,np.float32([[sc,0,W/2*(1-sc)],[0,sc,H*.45*(1-sc)]]),(W,H),flags=cv2.INTER_AREA,borderValue=(178,207,217));m=np.zeros((H//4,W//4),np.float32);cv2.ellipse(m,(W//8,int(H*.45/4)),(int(W/8*sc*1.5)+1,int(H/8*sc*1.5)+1),0,0,360,1,-1);m=cv2.resize(cv2.GaussianBlur(m,(0,0),6+14*sc),(W,H))[...,None]*min(1,u*5);a=(a*(1-m)+b*m).astype(np.uint8)
        else:a=engraved()
        if t>=CZ+1.5:
            z=1+.05*pr(t,CZ+1.5,CD);a=view(a,z,.5,.4);g=pr(t,BW-.06,BW+.50)
            if g>0:
                b=view(src(f'/tmp/raju/f/bank_{LG}.png'),z,.5,.4);R=2300*io(g)**1.4;cy=573
                if g<1:
                    d=np.hypot(_x*4-540,_y*4-cy);m=np.clip((R-d)/46,0,1);rim=np.clip(1-abs(R-d-20)/52,0,1);m=cv2.resize(m,(W,H))[...,None];rim=cv2.resize(rim,(W,H))[...,None];a=(a*(1-m)+b*m+rim*np.array((36,150,235),np.float32)*.85).clip(0,255).astype(np.uint8)
                else:a=b
    elif t<CO:
        st=S(11)+.13;sh=math.exp(-(t-st)*16)*math.sin((t-st)*70)*9 if t>st else 0;a=view(src(pick('desk',t)),1.015+.035*io(pr(t,CD,CO)),.62,.47,0,sh);a=cv2.convertScaleAbs(a,alpha=1.14)
    elif t<CR:
        u=pr(t,CO,CR);z=1+.10*u+2.4*pr(t,CR-.38,CR)**2.6;a=view(src(pick('opp',t)),z,.5,.462)
    else:
        w=WD(14,3);z=1.10-.10*io(pr(t,w-.1,w+.25))+.03*pr(t,w+.25,CE);a=view(src(pick('raju',t)),z,.5,.42);f=1-pr(t,CR,CR+.17)
        if f>0:a=cv2.addWeighted(a,1,np.full_like(a,(255,250,205)),.6*f,0)
    i=int(t*12);a=cv2.multiply(a,VG,scale=1/255.)
    a=cv2.convertScaleAbs(a,alpha=1+.010*math.sin(i*2.3)+.006*math.sin(i*5.1),beta=0);ox,oy=(i*7)%16,(i*5)%16;a=cv2.addWeighted(a,1,GR[i%6][oy:oy+H,ox:ox+W],.34,-43.5);caption(a,t);return a
if __name__=='__main__':
    if MODE=='sheet':
        T=[float(eval(x)) for x in sys.argv[4].split(';')];n=6;o=[cv2.resize(frame(t),(324,576),interpolation=cv2.INTER_AREA) for t in T];o+=[np.zeros_like(o[0])]*(-len(o)%n);cv2.imwrite('/tmp/s.jpg',np.vstack([np.hstack(o[i:i+n]) for i in range(0,len(o),n)]))
    else:
        end=float(sys.argv[4]) if len(sys.argv)>4 else CE;out=f'/tmp/raju/pic_{LG}_{PLAT}.mp4';p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for f in range(int(end*FPS)):p.stdin.write(frame(f/FPS).tobytes())
        p.stdin.close();sys.exit(p.wait())

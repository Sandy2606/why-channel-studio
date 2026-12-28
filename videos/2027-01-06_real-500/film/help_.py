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
    n=S(k+1) if k+1<len(J['p']) else b+.9;ws=J['w'][k];b=min(n-.05,b+.25);m=math.ceil(capw(ws)/790);g=[]
    for w in ws:
        if not g or(len(g)<m and capw(g[-1]+[w])>min(790,capw(ws)/m*1.12)):g.append([w])
        else:g[-1].append(w)
    for i,x in enumerate(g):CAP.append((a-.04 if i==0 else x[0][1]-.04,b if i+1==len(g) else g[i+1][0][1]-.05,x))
@functools.lru_cache(64)
def _pl(tw):
    m=np.zeros((60,W//4),np.float32);cv2.rectangle(m,(int((540-tw/2)/4),24),(int((540+tw/2)/4),36),1.,-1);m=cv2.GaussianBlur(m,(0,0),7);return cv2.resize(m/max(m.max(),1e-6),(W,240))
def shade_(o,y,tw,al):                                            # a soft shadow under the words, never a box
    y0=int(y-120);k=255-cv2.convertScaleAbs(_pl(int(tw)//20*20),alpha=255*.52*al);o[y0:y0+240]=cv2.multiply(o[y0:y0+240],cv2.merge([k]*3),scale=1/255.)
def caption(o,t):
    for a,b,ws in CAP:
        if a<=t<b:
            px=56;y=1545;al=pr(t,a,a+.1)*(1-pr(t,b-.08,b));wd=[lab(w,px,(244,241,234))[3] for w,_ in ws];g=px*.27;tw=sum(wd)+g*(len(wd)-1);x=540-tw/2;shade_(o,y,tw,al)
            for i,((w,t0),q) in enumerate(zip(ws,wd)):on=t>=t0-.03 and(i+1==len(ws) or t<ws[i+1][1]-.03);blit(o,w,px,(255,178,36) if on else (246,243,236),x+q/2,y-6*(1-pr(t,a,a+.12)),al);x+=q+g
# ---------------------------------------------------------------- small graphics on top of the pictures
TX=lambda te,en:te if LG=='te' else en
pop=lambda t,a:1+2.2*(pr(t,a,a+.28)-1)**3+1.2*(pr(t,a,a+.28)-1)**2
def paint(o,fn,y0=0,y1=H,al=1.):                                  # fn(cairo context) blended over rows y0..y1
    sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,y1-y0);c=cairo.Context(sf);c.translate(0,-y0);fn(c);sf.flush();b=np.ndarray((y1-y0,W,4),np.uint8,sf.get_data());m=(255-b[...,3]).astype(np.float32)/255;xs=np.where(b[...,3].any(0))[0]
    if len(xs)==0:return
    x0,x1=xs[0],xs[-1]+1;r=o[y0:y1,x0:x1].astype(np.float32);n=r*m[:,x0:x1,None]+b[:,x0:x1,:3];o[y0:y1,x0:x1]=(r+(n-r)*al).clip(0,255).astype(np.uint8)
def pill(o,t,a,b,y,txt,icon,px=42):
    if not a<=t<b:return
    al=pr(t,a,a+.12)*(1-pr(t,b-.15,b));w=lab(txt,px,(246,243,236))[3];bw=w+150;x0=540-bw/2;dy=26*(1-pop(t,a))
    def d(c):
        c.set_source_rgba(0,0,0,.35);CTA.rrect(c,x0+3,y-44+dy+8,bw,88,44);c.fill();c.set_source_rgb(.075,.075,.085);CTA.rrect(c,x0,y-44+dy,bw,88,44);c.fill();c.set_source_rgba(1,1,1,.10);c.set_line_width(2);CTA.rrect(c,x0,y-44+dy,bw,88,44);c.stroke()
        c.save();c.translate(x0+58,y+dy);k=1+.16*math.sin(PI*pr(t,a+.3,a+.55));c.scale(k,k);icon(c);c.restore()
    paint(o,d,int(y-100),int(y+110),al);blit(o,txt,px,(246,243,236),x0+100+w/2,y+dy-1,al)
def heart(c):c.move_to(0,20);c.curve_to(-34,-4,-22,-28,0,-10);c.curve_to(22,-28,34,-4,0,20);c.set_source_rgb(.96,.27,.33);c.fill()
def bubble(c):CTA.rrect(c,-22,-20,44,32,10);c.set_source_rgb(1,.70,.14);c.fill();c.move_to(-12,10);c.line_to(-14,24);c.line_to(4,10);c.fill();c.set_source_rgb(.08,.08,.09);[(c.arc(x,-4,3.2,0,7),c.fill()) for x in(-10,0,10)]
def plane(c):c.move_to(-22,2);c.line_to(24,-20);c.line_to(8,22);c.line_to(0,6);c.close_path();c.set_source_rgb(1,.70,.14);c.fill()
def leader(o,t,a,p,q,txt,al=1.,px=44):                            # a word with a thin line to the exact place it names
    if t<a:return
    u=io(pr(t,a,a+.3));e=(p[0]+(q[0]-p[0])*u,p[1]+(q[1]-p[1])*u);n=30 if q[1]>p[1] else -34
    def d(c):
        c.set_line_width(4);c.set_source_rgba(0,0,0,.4);c.move_to(p[0]+2,p[1]+n+3);c.line_to(e[0]+2,e[1]+3);c.stroke();c.set_source_rgb(1,.70,.14);c.move_to(p[0],p[1]+n);c.line_to(*e);c.stroke();c.arc(e[0],e[1],9*u,0,7);c.fill()
    paint(o,d,int(min(p[1],q[1])-60),int(max(p[1],q[1])+60),al);blit(o,txt,px,(250,247,240),p[0],p[1],al*pr(t,a,a+.12))
def glow(o,x,y,rx,ry,k,col=(120,200,255)):
    if k<=0:return
    m=np.exp(-(((_x*4-x)/rx)**2+((_y*4-y)/ry)**2));g=cv2.resize((m[...,None]*np.array(col,np.float32)*k).clip(0,255).astype(np.uint8),(W,H));cv2.add(o,g,o)
def rupee(n):s=str(n);return s if len(s)<4 else (s[:-5]+',' if len(s)>5 else '')+s[-5:-3]+','+s[-3:]

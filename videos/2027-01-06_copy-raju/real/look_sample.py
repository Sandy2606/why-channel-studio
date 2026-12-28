import cv2,numpy as np,subprocess
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H,F=1080,1920,30
import glob
R='/home/claude/why-channel-studio/'
FN=(glob.glob(R+'**/NotoSansTelugu*Bold*.ttf',recursive=True)+glob.glob(R+'**/NotoSansTelugu*.ttf',recursive=True)+glob.glob(R+'pipeline/why_engine/engine/fonts/*Telugu*.ttf'))[0];print(FN)
def cap(im,t,y,px=56,small=None):
    f=lambda z:ImageFont.truetype(FN,z,layout_engine=ImageFont.Layout.RAQM)
    o=Image.new('RGBA',(W,H));d=ImageDraw.Draw(o);d.text((540,y),t,font=f(px),fill=(0,0,0,235),anchor='mm',stroke_width=8,stroke_fill=(0,0,0,200))
    if small:d.text((540,small[1]),small[0],font=f(28),fill=(0,0,0,220),anchor='mm',stroke_width=5,stroke_fill=(0,0,0,200))
    o=o.filter(ImageFilter.GaussianBlur(9));d=ImageDraw.Draw(o);d.text((540,y),t,font=f(px),fill=(250,246,238),anchor='mm')
    if small:d.text((540,small[1]),small[0],font=f(28),fill=(220,220,220),anchor='mm')
    p=Image.fromarray(im[...,::-1]).convert('RGBA');p.alpha_composite(o);return np.asarray(p.convert('RGB'))[...,::-1].copy()
def grade(a):
    a=a.astype(np.float32)/255;a=np.clip((a-.5)*1.10+.49,0,1);g=a.mean(2,keepdims=True);a=np.clip(g+(a-g)*1.12,0,1);a[...,0]*=.965;y,x=np.mgrid[-1:1:H*1j,-1:1:W*1j];return (a*(1-.20*(x*x+y*y)/2)[...,None]*255).astype(np.uint8)
def crop(a,cx,cy,z):
    h,w=a.shape[:2];ch=h/z;cw=ch*9/16;x=min(max(cx*w,cw/2),w-cw/2);y=min(max(cy*h,ch/2),h-ch/2);M=np.float32([[H/ch,0,-(x-cw/2)*H/ch],[0,H/ch,-(y-ch/2)*H/ch]]);return cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_AREA if H/ch<1 else cv2.INTER_CUBIC)
def clip(f,t0,t1,dur,cxs,cy,z,txt):
    c=cv2.VideoCapture(f);fps=c.get(5);c.set(1,int(t0*fps));cur=int(t0*fps)-1;im=None
    for i in range(int(dur*F)):
        t=t0+(t1-t0)*i/(dur*F);n=int(t*fps)
        while cur<n:
            ok,b=c.read();cur+=1
            if ok:im=b
        u=i/(dur*F);a=crop(im,np.interp(t,[k[0] for k in cxs],[k[1] for k in cxs]),cy,z[0]+(z[1]-z[0])*u);yield cap(grade(a),txt(t) if callable(txt) else txt,1545)
def photo(dur):
    s=cv2.imread('fake_real.jpg')[:,:835];s=cv2.resize(s,(1080,int(776*1080/835)),interpolation=cv2.INTER_CUBIC);h=s.shape[0]
    for i in range(int(dur*F)):
        a=np.full((H,W,3),(24,20,18),np.uint8);bg=cv2.GaussianBlur(cv2.resize(s,(W,H)),(0,0),40);a=cv2.addWeighted(a,.65,bg,.35,0);y=430;a[y:y+h]=s;u=i/(dur*F);a=crop(a,.5,.5,1+.05*u);a=cap(a,'పైన అసలు నోటు',350,50);a=cap(a,'కింద దొంగ నోటు',1545,50,('పాత ₹500 నోటు (2016 వరకు) · Wikimedia Commons, CC BY-SA 3.0',1630));yield a
P=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','v.mp4'],stdin=subprocess.PIPE)
TH=[(4.17,.93),(5,.90),(5.83,.83),(6.67,.72),(7.5,.51),(8.33,.375),(9.17,.25)]
import itertools
n=0
for a in itertools.chain(clip('p15534764.mp4',.5,3,2.5,[(0,.52),(9,.52)],.45,(1.25,1.4),'మీ చేతిలో ఉన్న ఐదొందల నోటు...'),clip('uhd.mp4',4.9,9.0,6.2,TH,.5,(1.0,1.12),lambda t:'దారం... నీలం' if t<6.6 else 'పచ్చ!' if t>7.3 else 'కొంచెం వంచితే...'),clip('uhd.mp4',48.55,49.75,3.4,[(48.55,.52),(49.1,.36),(49.75,.24)],.5,(1.0,1.1),'అంచుల్లో ఉబ్బెత్తు గీతలు'),photo(4)):
    P.stdin.write(a.tobytes());n+=1
P.stdin.close();P.wait();print(n/F)

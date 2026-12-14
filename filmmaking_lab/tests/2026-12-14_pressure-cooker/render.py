import math, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from pathlib import Path
P=Path(__file__).parent; W,H=540,960; FPS=24; D=12
A='#FFB224'; C='#F4F1EA'; font='/usr/share/fonts/truetype/lato/Lato-Heavy.ttf'; mono='/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
def s(x):x=max(0,min(1,x));return x*x*(3-2*x)
def T(d,x,y,v,n,c=C,anchor='mm',m=False):d.text((x,y),v,font=ImageFont.truetype(mono if m else font,n),fill=c,anchor=anchor)
def metal(im,b,r=10,dark=False):
 x,y,X,Y=map(int,b); w=X-x;h=Y-y
 a=np.interp(np.linspace(0,1,w),[0,.12,.28,.47,.65,.84,1],[65,135,212,147,222,113,52]);a=np.tile(a,(h,1))*(.52 if dark else 1); a=np.stack([a*.95,a,a*1.03],-1).astype('uint8'); mask=Image.new('L',(w,h));ImageDraw.Draw(mask).rounded_rectangle((0,0,w-1,h-1),radius=r,fill=255);im.paste(Image.fromarray(a),(x,y),mask);ImageDraw.Draw(im).rounded_rectangle((x,y,X-1,Y-1),radius=r,outline='#7D8D8D',width=2)
y,x=np.mgrid[0:H,0:W]; q=np.exp(-2*((x-270)/420)**2-2*((y-440)/560)**2);bg=Image.fromarray(np.stack([12+29*q,17+39*q,19+41*q],-1).astype('uint8'));rng=np.random.default_rng(31); particles=rng.random((120,5)); bubbles=rng.random((60,4))
def frame(t):
 opening=math.exp(-((t-.48)/.39)**4) if t<1.5 else 0; build=s((t-2)/4.8); release=s((t-7.1)/.24)*(1-s((t-8.25)/.6)); plume=max(opening,release); lift=17*plume;cut=s((t-1.5)/.8)
 im=bg.copy();d=ImageDraw.Draw(im);d.rectangle((0,690,W,H),fill='#202A2B');d.line((0,690,W,690),fill='#52605D',width=2)
 sh=Image.new('RGBA',(W,H));ImageDraw.Draw(sh).ellipse((70,645,470,720),fill=(0,0,0,180));sh=sh.filter(ImageFilter.GaussianBlur(15));im.paste(sh,(0,0),sh);d=ImageDraw.Draw(im)
 d.rounded_rectangle((90,646,450,697),radius=17,fill='#151B1C',outline='#64706F',width=2);d.ellipse((142,628,398,681),fill='#121617',outline='#7C7567',width=3)
 for j in range(10):
  xx=168+j*22;h=8+5*math.sin(j*2+t*8);d.polygon([(xx-5,651),(xx,651-h),(xx+5,651)],fill='#D99543')
 metal(im,(45,413,140,452),10,True);metal(im,(400,413,535,452),10,True);d=ImageDraw.Draw(im);d.rounded_rectangle((26,409,102,456),radius=12,fill='#202728',outline='#576465',width=2);d.rounded_rectangle((443,409,535,456),radius=12,fill='#202728',outline='#576465',width=2)
 metal(im,(112,393,428,652),31);d=ImageDraw.Draw(im);d.ellipse((112,377,428,432),fill='#8D9C9A',outline='#CCD6D1',width=3)
 if cut>.06:
  l=int(270-134*cut);r=int(270+134*cut);inter=Image.new('RGBA',(W,H));p=ImageDraw.Draw(inter);p.rounded_rectangle((l,416,r,631),radius=min(20,(r-l)//3),fill='#23383B',outline='#CFD9D1',width=2);p.rounded_rectangle((l+3,535,r-3,628),radius=min(14,(r-l)//3),fill='#376A73');p.rectangle((l+3,535,r-3,551),fill='#376A73');p.line([(i,535+2*math.sin(i*.09+t*5)) for i in range(l+3,r-2,2)],fill='#91DBD9',width=2)
  for a,b,c,e in bubbles:
   xx=139+a*263;yy=623-((b+t*(.14+c*.18))%1)*83;rr=2+e*4
   if l+5<xx<r-5:p.ellipse((xx-rr,yy-rr,xx+rr,yy+rr),outline=(150,217,215,190),width=1)
  for i,(a,b,c,e,f) in enumerate(particles[:95]):
   if i>16+int(78*build*(1-.7*s((t-7.1)/1.2))):continue
   xx=139+a*262;yy=531-((b+t*(.13+c*.1))%1)*108;rr=1+f*3
   if l+5<xx<r-5:p.ellipse((xx-rr,yy-rr,xx+rr,yy+rr),fill=(224,234,211,120))
  im.paste(inter,(0,0),inter)
 metal(im,(103,376,437,411),11);d=ImageDraw.Draw(im);d.rounded_rectangle((109,401,431,413),radius=5,fill='#151C1D',outline='#64706C',width=2);metal(im,(240,359,300,379),6);metal(im,(258,300,282,371),4);d=ImageDraw.Draw(im)
 if cut>.75:d.rectangle((267,303,273,370),fill='#203134')
 cy=280-lift;metal(im,(237,cy,303,cy+33),10,True);metal(im,(245,cy+29,295,cy+57),6);d=ImageDraw.Draw(im);d.rounded_rectangle((241,cy+4,299,cy+24),radius=7,fill='#262D2C',outline='#687775',width=1)
 if cut>.75 and 3<t<8.9:
  for j in range(5):
   yy=365-((j*14+t*27)%57);d.ellipse((268,yy-2,272,yy+2),fill=A)
 if 4.5<t<7.5:
  for xx in [250,290]:d.line((xx,360,xx,337),fill=A,width=3);d.polygon([(xx,330),(xx-5,340),(xx+5,340)],fill=A)
 if plume>.01:
  ov=Image.new('RGBA',(W,H));p=ImageDraw.Draw(ov)
  for i,(a,b,c,e,f) in enumerate(particles):
   age=(a+t*1.7)%1;xx=270+(-1 if i%2 else 1)*(18+age*(75+105*b)); yy=cy+48-age*(27+85*c)+math.sin(i+t*8)*age*7;rr=(3+age*(8+f*10))*plume;p.ellipse((xx-rr,yy-rr*.7,xx+rr,yy+rr*.7),fill=(228,240,232,int(105*(1-age)**.7*plume)))
  ov=ov.filter(ImageFilter.GaussianBlur(2));im.paste(ov,(0,0),ov)
 z=1+1.05*s((t-4.5)/1.4)-.55*s((t-9.2)/1.8);yc=480-155*s((t-4.5)/1.4)+105*s((t-9.2)/1.8);im=im.crop((int(270-W/2/z),int(yc-H/2/z),int(270+W/2/z),int(yc+H/2/z))).resize((W,H),Image.Resampling.BICUBIC);d=ImageDraw.Draw(im)
 T(d,30,74,'WHY?',25,A,'lm');T(d,510,74,'MECHANISM TEST',12,C,'rm',True);d.line((30,96,510,96),fill='#52615E')
 if t<1.65: title=['WHY DOES IT','WHISTLE?'];sub=''
 elif t<4.5:title=['STEAM BUILDS','PRESSURE'];sub='SIMPLIFIED CUTAWAY'
 elif t<7.1:title=['PRESSURE PUSHES','ON THE WEIGHT'];sub=''
 elif t<9.1:title=['THE WEIGHT LIFTS'];sub='STEAM ESCAPES'
 else:title=['PRESSURE FALLS'];sub='THE WEIGHT SETTLES'
 for i,v in enumerate(title):T(d,270,142+39*i,v,36,C if i==0 else A)
 if sub:T(d,270,731,sub,21,A,m=True)
 if t>1.7:
  lev=build*(1-.65*s((t-7.15)/1.1));d.rounded_rectangle((130,770,410,779),radius=4,fill='#485653');d.rounded_rectangle((130,770,130+max(2,int(280*lev)),779),radius=4,fill=A);T(d,270,801,'RELATIVE PRESSURE',12,C,m=True)
 T(d,270,864,'ILLUSTRATIVE  /  TIME COMPRESSED',12,'#B3BFBB',m=True)
 return im
raw=P/'picture.mp4';p=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',str(raw)],stdin=subprocess.PIPE)
for k in range(FPS*D):
 im=frame(k/FPS);p.stdin.write(im.tobytes());
 if k in [12,85,150,185,255]:im.save(P/f'frame{k}.jpg')
p.stdin.close();assert p.wait()==0
sr=48000;t=np.arange(sr*D)/sr;rng=np.random.default_rng(6);n=rng.normal(size=len(t));from scipy.signal import butter,sosfilt
steam=sosfilt(butter(2,[1000,8500],fs=sr,btype='bandpass',output='sos'),n)
def env(a,b,r=.15):return np.clip((t-a)/r,0,1)*np.clip((b-t)/r,0,1)
burst=env(.04,1.15)+env(7.12,8.85);build=env(2,7.15,1.4)*np.clip((t-2)/5,0,1);sound=.008*n+.018*steam*build+.19*steam*burst+.105*np.sin(2*np.pi*(1670*t+4*np.sin(2*np.pi*8*t)))*burst
for ts in [.08,.16,.25,.95,7.15,7.25,7.38,8.73]:
 dt=t-ts;hit=np.exp(-np.maximum(dt,0)*68)*(dt>=0)*(dt<.15);sound+=.065*hit*(np.sin(2*np.pi*710*dt)+.45*np.sin(2*np.pi*1250*dt))
sound*=np.minimum(1,np.minimum(t*30,(D-t)*12));st=np.stack([sound,np.roll(sound,11)],1)
with wave.open(str(P/'audio.wav'),'wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(st,-.95,.95)*32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',str(raw),'-i',str(P/'audio.wav'),'-c:v','copy','-af','loudnorm=I=-16:TP=-1.5:LRA=7','-c:a','aac','-b:a','160k','-ar','48000','-movflags','+faststart','-shortest',str(P.parent/'WHY_Pressure_Cooker_Test.mp4')],check=True)

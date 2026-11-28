from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
W,H=1080,1920; FD='/home/claude/bag/work/fonts/'; AMBER=(255,176,32); CREAM=(244,241,234)
def F(n,s): return ImageFont.truetype(FD+n,s)
def txt(im,s,xy,font,fill,anchor='ma',sw=0):
    d=ImageDraw.Draw(im); sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).text(xy,s,font=font,fill=(0,0,0,170),anchor=anchor)
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10))); d.text(xy,s,font=font,fill=fill,anchor=anchor,stroke_width=sw,stroke_fill=(0,0,0))
def fit(s,name,size,maxw):
    while ImageFont.truetype(FD+name,size).getlength(s)>maxw: size-=4
    return F(name,size)
def cover(lang,out):
    im=Image.open('/home/claude/v3/chk/base.jpg').convert('RGBA'); eng=Image.open('/home/claude/v3/chk/eng.jpg').convert('RGBA')
    cx,cy,r=540,820,360
    eng=eng.resize((int(W*1.25),int(H*1.25))); ex,ey=int(cx*1.25-cx+ (540*1.25-540)*0),0
    eng=eng.crop((int(540*1.25-cx), int(900*1.25-cy), int(540*1.25-cx)+W, int(900*1.25-cy)+H))
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).ellipse((cx-r,cy-r,cx+r,cy+r),fill=255); m=m.filter(ImageFilter.GaussianBlur(6))
    im=Image.composite(eng,im,m)
    gl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(gl).ellipse((cx-r,cy-r,cx+r,cy+r),outline=(255,178,36,255),width=22); im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(14)))
    ImageDraw.Draw(im).ellipse((cx-r,cy-r,cx+r,cy+r),outline=(255,226,168,255),width=6)
    g=np.zeros((H,W,4),np.uint8); y=np.linspace(0,1,H); g[...,3]=(np.clip((y-.56)/.2,0,1)*230)[:,None]; im.alpha_composite(Image.fromarray(g))
    top=np.zeros((H,W,4),np.uint8); top[...,3]=(np.clip((.16-y)/.16,0,1)*150)[:,None]; im.alpha_composite(Image.fromarray(top))
    d=ImageDraw.Draw(im); wf=F('ArchivoBlack-Regular.ttf',64)
    d.text((80,120),'WHY',font=wf,fill=CREAM); d.text((80+wf.getlength('WHY'),120),'?',font=wf,fill=AMBER)
    tag='HOW IT WORKS' if lang=='en' else 'ఇది ఎలా పనిచేస్తుంది'
    tf=F('SpaceMono-Bold.ttf',34) if lang=='en' else F('WhyTeluguBlack.ttf',34); tw=tf.getlength(tag)
    d.rounded_rectangle((W-80-tw-56,118,W-80,190),radius=36,fill=(10,10,10,235),outline=(120,90,30),width=2); d.text((W-80-tw/2-28,154),tag,font=tf,fill=AMBER,anchor='mm')
    if lang=='en':
        txt(im,'AFTER CHECK-IN',(W//2,1290),F('SpaceMono-Bold.ttf',46),CREAM)
        for i,l in enumerate(['WHERE DOES','YOUR BAG GO?']): txt(im,l,(W//2,1370+i*140),fit(l,'ArchivoBlack-Regular.ttf',124,940),AMBER)
        txt(im,'SEE INSIDE THE MACHINES',(W//2,1680),F('SpaceMono-Bold.ttf',42),CREAM)
    else:
        txt(im,'చెక్-ఇన్ తర్వాత',(W//2,1270),F('WhyTeluguBlack.ttf',56),CREAM)
        for i,l in enumerate(['మీ బ్యాగ్','ఎక్కడికి వెళ్తుంది?']): txt(im,l,(W//2,1355+i*160),fit(l,'WhyTeluguBlack.ttf',128,960),AMBER)
        txt(im,'యంత్రాల లోపలికి చూడండి',(W//2,1690),F('WhyTeluguBlack.ttf',50),CREAM)
    im.convert('RGB').save(out,quality=92)
cover('en','/home/claude/v3/cover_BagJourney_V3_EN.jpg'); cover('te','/home/claude/v3/cover_BagJourney_V3_TE.jpg')

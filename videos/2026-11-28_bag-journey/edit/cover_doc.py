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
    im=Image.open('/home/claude/final/chk/c_sort.jpg').convert('RGBA')
    g=np.zeros((H,W,4),np.uint8); y=np.linspace(0,1,H); g[...,3]=(np.clip((y-.42)/.3,0,1)*225)[:,None]; im.alpha_composite(Image.fromarray(g))
    top=np.zeros((H,W,4),np.uint8); top[...,3]=(np.clip((.16-y)/.16,0,1)*150)[:,None]; im.alpha_composite(Image.fromarray(top))
    d=ImageDraw.Draw(im); wf=F('ArchivoBlack-Regular.ttf',64)
    d.text((80,120),'WHY',font=wf,fill=CREAM); d.text((80+wf.getlength('WHY'),120),'?',font=wf,fill=AMBER)
    tag='HOW IT WORKS' if lang=='en' else 'ఇది ఎలా పనిచేస్తుంది'
    tf=F('SpaceMono-Bold.ttf',34) if lang=='en' else F('WhyTeluguBlack.ttf',34); tw=tf.getlength(tag)
    d.rounded_rectangle((W-80-tw-56,118,W-80,190),radius=36,fill=(10,10,10,235),outline=(120,90,30),width=2); d.text((W-80-tw/2-28,154),tag,font=tf,fill=AMBER,anchor='mm')
    if lang=='en':
        txt(im,'AFTER CHECK-IN',(W//2,1180),F('SpaceMono-Bold.ttf',46),CREAM)
        for i,l in enumerate(['WHERE DOES','YOUR BAG GO?']): txt(im,l,(W//2,1270+i*150),fit(l,'ArchivoBlack-Regular.ttf',124,940),AMBER)
        txt(im,'FOLLOW ONE SUITCASE',(W//2,1600),F('SpaceMono-Bold.ttf',42),CREAM)
    else:
        txt(im,'చెక్-ఇన్ తర్వాత',(W//2,1170),F('WhyTeluguBlack.ttf',56),CREAM)
        for i,l in enumerate(['మీ బ్యాగ్','ఎక్కడికి వెళ్తుంది?']): txt(im,l,(W//2,1260+i*165),fit(l,'WhyTeluguBlack.ttf',128,960),AMBER)
        txt(im,'ఒక సూట్‌కేస్ ప్రయాణం',(W//2,1610),F('WhyTeluguBlack.ttf',50),CREAM)
    im.convert('RGB').save(out,quality=92)
cover('en','/home/claude/final/covers/cover_BagJourney_EN.jpg'); cover('te','/home/claude/final/covers/cover_BagJourney_TE.jpg')

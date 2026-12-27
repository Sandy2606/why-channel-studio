import json,sys,subprocess,textwrap
from PIL import Image,ImageDraw,ImageFont
l=sys.argv[1];R='../../brand/fonts/';d=json.load(open(f'edit/timing_{l}.json'))
T=[x.split('\t')[1] for x in open(f'script_{l}_final.txt').read().strip().split('\n')]
B=lambda s:ImageFont.truetype(R+'ArchivoBlack-Regular.ttf',s)
def fnt(s):
    f=ImageFont.truetype(R+('NotoSansTelugu.ttf' if l=='te' else 'SpaceMono-Regular.ttf'),s,layout_engine=ImageFont.Layout.RAQM)
    return f
f=fnt(54 if l=='te' else 42)
ev={1:'WALKING PAST',4:'FLAT, THEN AROUND YOU',5:'CENTRE',6:'LEFT?',9:'BEHIND',11:'TOUCH YOUR EAR',12:'FRONT, THEN BEHIND',16:'ALL ROUND',19:'WHERE IS THE THIRD?'}
seg=[(a,b,k,T[k-1],None) for k,a,b in d['lines']]+[(a,b,k,None,ev[k]) for k,a,b in d['events'] if k in ev];seg.sort();L=[]
for i,(a,b,k,t,e) in enumerate(seg):
    end=seg[i+1][0] if i+1<len(seg) else d['dur'];im=Image.new('RGB',(1080,1920),(10,10,10));q=ImageDraw.Draw(im)
    q.text((540,150),'SOUND CUT · NOT THE VIDEO LOOK',font=B(32),fill=(150,146,138),anchor='mm');q.text((540,330),f'{k}/20',font=B(44),fill=(255,178,36),anchor='mm')
    if e:q.text((540,900),e,font=B(62),fill=(255,178,36),anchor='mm');assert q.textlength(e,font=B(62))<1040
    else:
        ls=[];c=''
        for w in t.split():
            if q.textlength(c+' '+w,font=f)>900:ls.append(c);c=w
            else:c=(c+' '+w).strip()
        ls.append(c);y=920-len(ls)*45
        for s in ls:q.text((540,y),s,font=f,fill=(244,241,234),anchor='mm');y+=92
    im.save(f'/tmp/r_{l}{i:02}.png');L+=[f"file '/tmp/r_{l}{i:02}.png'",f'duration {end-(a if i else 0):.3f}']
open(f'/tmp/l_{l}.txt','w').write('\n'.join(L+[L[-2]]))
af=f'/tmp/mix_{l}.wav'
import re
m=json.loads(re.search(r'\{[^{}]*\}\s*$',subprocess.run(['ffmpeg','-hide_banner','-i',af,'-af','loudnorm=I=-14:TP=-1.5:print_format=json','-f','null','-'],capture_output=True,text=True).stderr).group())
g=-14-float(m['input_i']);print('in',m['input_i'],'gain',g)
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'/tmp/l_{l}.txt','-i',af,'-af',f'volume={g+.4}dB,alimiter=limit=0.8:level=0:attack=2:release=60,aresample=48000','-vf','fps=25,format=yuv420p','-t',str(d['dur']),'-c:v','libx264','-tune','stillimage','-crf','22','-c:a','aac','-b:a','256k','-movflags','+faststart',f'BehindYou_{l.upper()}_Sound_Cut.mp4'],check=True)

import json,subprocess,re
from PIL import Image,ImageDraw,ImageFont
R='../../brand/fonts/';d=json.load(open('edit/fear_timing_te.json'));L=[];f=ImageFont.truetype(R+'NotoSansTelugu.ttf',50,layout_engine=ImageFont.Layout.RAQM);B=ImageFont.truetype(R+'ArchivoBlack-Regular.ttf',28)
def card(n,t):
    im=Image.new('RGB',(1080,1920),(6,7,9));q=ImageDraw.Draw(im);q.text((540,150),'SOUND ONLY · EARPHONES ON · EYES CLOSED',font=B,fill=(120,117,110),anchor='mm');ls=[];c=''
    for w in (t or '').split():
        if q.textlength(c+' '+w,font=f)>860:ls.append(c);c=w
        else:c=(c+' '+w).strip()
    if c:ls.append(c)
    y=980-len(ls)*42
    for s in ls:q.text((540,y),s,font=f,fill=(214,210,202),anchor='mm');y+=84
    im.save(n)
t=0;k=0
def add(txt,dur):
    global k
    card(f'/tmp/w{k:03}.png',txt);L.extend([f"file '/tmp/w{k:03}.png'",f'duration {dur:.3f}']);k+=1
for _,a,z,x in d['phr']:
    if a>t:add('',a-t)
    add(x,z-a+.25 if z+.25<d['dur'] else d['dur']-a);t=min(z+.25,d['dur'])
add('',max(.05,d['dur']-t));open('/tmp/lw.txt','w').write('\n'.join(L+[L[-2]]))
a='/tmp/world_te.wav';m=json.loads(re.search(r'\{[^{}]*\}\s*$',subprocess.run(['ffmpeg','-hide_banner','-i',a,'-af','loudnorm=I=-14:TP=-1.5:print_format=json','-f','null','-'],capture_output=True,text=True).stderr).group());g=-14-float(m['input_i']);print('gain',g,'LRA',m['input_lra'])
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','/tmp/lw.txt','-i',a,'-af',f'volume={g+.2}dB,alimiter=limit=0.72:level=0:attack=3:release=80,aresample=48000','-vf','fps=25,format=yuv420p','-t',str(d['dur']),'-c:v','libx264','-tune','stillimage','-crf','22','-c:a','aac','-b:a','256k','-movflags','+faststart','BehindYou_TE_Fear_First_Cut.mp4'],check=True)

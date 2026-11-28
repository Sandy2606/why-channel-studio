import subprocess,sys,os
from PIL import Image,ImageDraw
v,tag,wins=sys.argv[1],sys.argv[2],sys.argv[3]
W=[tuple(map(float,w.split(':'))) for w in wins.split()]
rows=[]
for a,b in W:
    for t0 in (a-0.1, b-0.6):
        ts=[t0+k*0.1 for k in range(8)]
        rows.append(ts)
S=Image.new('RGB',(8*135,len(rows)*250),'black'); d=ImageDraw.Draw(S)
for r,ts in enumerate(rows):
    for c,t in enumerate(ts):
        b=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',v,'-frames:v','1','-vf','scale=135:240','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
        S.paste(Image.frombytes('RGB',(135,240),b),(c*135,r*250)); d.text((c*135+3,r*250+228),f'{t:.1f}',fill='yellow')
S.save(f'qc/lens_{tag}.jpg',quality=88)

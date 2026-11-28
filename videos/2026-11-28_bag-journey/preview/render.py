import json, subprocess, sys, os
lang=sys.argv[1]
L=0.15  # lead
A='/home/claude/bag/raw/clipA.mp4'; B='/home/claude/bag/raw/clipB.mp4'
# footage segments (src, in, out) and output anchor times (voice time, before lead)
if lang=='en':
    segs=[(A,0,3.5,0,3.9),(A,3.5,15.08,3.9,14.86),(B,0,5.0,14.86,20.4),(B,5.0,10.12,20.4,25.1)]
    vend=25.1
else:
    segs=[(A,0,3.5,0,3.9),(A,3.5,15.08,3.9,17.49),(B,0,5.0,17.49,24.9),(B,5.0,10.12,24.9,28.8)]
    vend=28.8
os.makedirs(f'seg_{lang}',exist_ok=True)
lst=[]
for i,(src,a,b,o0,o1) in enumerate(segs):
    f=(o1-o0)/(b-a); out=f'seg_{lang}/s{i}.mp4'
    if i==0: f=(o1-o0+L)/(b-a)
    vf=f"trim={a}:{b},setpts=PTS-STARTPTS"
    if f>1.12: vf+=",minterpolate=fps=40:mi_mode=mci:mc_mode=aobmc:vsbmc=1"
    vf+=f",setpts={f:.5f}*PTS,fps=30,scale=1097:1920:flags=lanczos,crop=1080:1920,setsar=1,format=yuv420p"
    af=f"atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={1/f:.5f}"
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-vf',vf,'-af',af,'-c:v','libx264','-crf','18','-preset','veryfast','-c:a','aac','-ar','44100','-ac','2',out+'.tmp.mp4'],check=True)
    os.replace(out+'.tmp.mp4',out); lst.append(out); print(i,round(f,3))
open(f'seg_{lang}/list.txt','w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in lst))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'seg_{lang}/list.txt','-c','copy',f'body_{lang}.mp4'],check=True)
print(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'body_{lang}.mp4'],capture_output=True,text=True).stdout)

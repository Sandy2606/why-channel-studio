import numpy as np, soundfile as sf, subprocess, json, sys
SR=44100
def load(p):
    out=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(out,dtype=np.float32).copy()
def tighten(x,cap=0.38,thr_db=-40,minsil=0.25):
    win=int(0.01*SR); n=len(x)//win
    rms=np.sqrt(np.mean(x[:n*win].reshape(n,win)**2,axis=1)+1e-12)
    voiced=20*np.log10(rms)>thr_db
    idx=np.where(voiced)[0]
    s,e=idx[0],idx[-1]+1
    x=x[max(0,s*win-int(0.04*SR)):min(len(x),e*win+int(0.08*SR))]
    voiced=voiced[max(0,s-4):e+8]
    segs=[];i=0;out=[];cur=0
    # find silent runs
    runs=[];j=0
    while j<len(voiced):
        if not voiced[j]:
            k=j
            while k<len(voiced) and not voiced[k]: k+=1
            runs.append((j,k)); j=k
        else: j+=1
    keep=np.ones(len(x),bool)
    for a,b in runs:
        dur=(b-a)*0.01
        if dur>minsil and dur>cap and a>0 and b<len(voiced):
            cut=int((dur-cap)*SR); mid=(a*win+b*win)//2
            keep[mid-cut//2:mid-cut//2+cut]=False
    return x[keep]
lang=sys.argv[1]; names=sys.argv[2:]
parts=[];gap=np.zeros(int(0.30*SR),np.float32);marks=[];t=0
for i,nm in enumerate(names):
    y=tighten(load(f'/home/claude/bag/raw/{nm}.mp3'))
    marks.append((nm,t,t+len(y)/SR)); parts.append(y); t+=len(y)/SR
    if i<len(names)-1: parts.append(gap); t+=0.30
v=np.concatenate(parts)
sf.write(f'/home/claude/bag/work/voice_{lang}.wav',v,SR)
json.dump(marks,open(f'/home/claude/bag/work/marks_{lang}.json','w'))
print(lang, round(len(v)/SR,2), [(m[0],round(m[1],2),round(m[2],2)) for m in marks])

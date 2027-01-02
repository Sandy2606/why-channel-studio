# python3 film/edit_voice.py te -> film/voice_te.wav, film/time_te.json (edited word times, per script line)
import json,sys,subprocess,re,numpy as np,soundfile as sf
l=sys.argv[1];SR=44100;W=json.load(open('film/words_raw.json'))
rd=lambda n:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'film/{n}.mp3','-af','highpass=f=70','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
L=[x.rstrip('\n').split('\t')[1].split() for x in open(f'script_{l}_v2.txt',encoding='utf8')]
# hold (s) after a script line: 4 = "right?", 5 and 9 = knocks follow, 8 = silent count, 13 = interview clip goes here
HOLD={4:.9,5:1.3,6:.9,8:2.0,9:1.1,11:.6,13:.6,18:.45}
PARTS=[(f'raw_{l}1',range(1,11)),(f'raw_{l}2',range(11,20))]
out=[];T=[];t=0
add=lambda s:(out.append(s))
for n,ln in PARTS:
    a=rd(n);a*=.1/np.sqrt((a[abs(a)>.01]**2).mean());ws=[];tag=False
    for w,s,e in W[n]:
        w=w.strip()
        if w.startswith('['):tag=not w.endswith(']');continue
        if tag:tag=not w.endswith(']');continue
        ws.append((w,s,e))
    # line starts: match on the last word of each line
    k=0
    for i in ln:
        end=re.sub(r'[^\w\u0c00-\u0c7f]','',L[i-1][-1]);j=k
        # spoken years have more words than the script, so search forward for the closing word
        need=max(1,len(L[i-1])-1)
        j=k+need-1
        while re.sub(r'[^\w\u0c00-\u0c7f]','',ws[j][0])!=end:j+=1
        seg=ws[k:j+1]
        if i==14:                                       # he says 68, 35-40 and 18 himself: keep only the last sentence
            c0=next(q for q,w in enumerate(seg) if w[0]==('దాంతో' if l=='te' else 'And'));seg=seg[c0:]
        a0=max(0,seg[0][1]-.06);a1=(ws[j+1][1]-.05) if j+1<len(ws) else len(a)/SR
        s=a[int(a0*SR):int(a1*SR)].copy();h=441;r=np.sqrt((s[:len(s)//h*h].reshape(-1,h)**2).mean(1));lo=r<.008;keep=[];cuts=[];m=0
        while m<len(lo):
            if lo[m]:
                q=m
                while q<len(lo) and lo[q]:q+=1
                edge=q>=len(lo)-1;lim=12 if edge else (8 if i==1 else 36)
                if q-m>lim:cuts.append((m+lim//2 if not edge else m+lim,q-(lim-lim//2) if not edge else len(lo)))
                m=q
            else:m+=1
        p=0;wt=[[w,x-a0] for w,x,_ in seg];sh=0;res=[];new=[v[1] for v in wt]
        for c0,c1 in cuts:
            res.append(s[p*h:c0*h]);d=(c1-c0)*h/SR
            new=[x-d if v[1]>c0*h/SR else x for x,v in zip(new,wt)];p=c1
        if p*h<len(s):res.append(s[p*h:])
        s=np.concatenate(res)
        if i==1:
            sf.write("/tmp/l1.wav",s,SR);s=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i","/tmp/l1.wav","-af","atempo="+("1.08" if l=="te" else "1.16")+"","-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float).copy();new=[x/(1.08 if l=="te" else 1.16) for x in new]
        f=220;s[:f]*=np.linspace(0,1,f);s[-f:]*=np.linspace(1,0,f)
        T.append({'line':i,'start':round(t,2),'end':round(t+len(s)/SR,2),'words':[[w[0],round(t+x,2)] for w,x in zip(wt,new)]})
        out.append(s);g=.25 if i==13 else HOLD.get(i,.32);out.append(np.zeros(int(g*SR)));t+=len(s)/SR+int(g*SR)/SR;k=j+1
        if i==13:
            c=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss','12.32','-t','6.25','-i','/home/claude/clips/01-naga-vamsi-interview-29-42-30-13.mp4','-vn','-af','highpass=f=80','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float).copy();c*=.1/np.sqrt((c[abs(c)>.01]**2).mean());f=900;c[:f]*=np.linspace(0,1,f);c[-f:]*=np.linspace(1,0,f)
            T.append({'line':'clip','start':round(t,2),'end':round(t+len(c)/SR,2),'words':[]});out+=[c,np.zeros(int(.45*SR))];t+=(len(c)+int(.45*SR))/SR
    assert k==len(ws),(n,k,len(ws))
v=np.concatenate(out);sf.write('/tmp/v.wav',v,SR)
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/v.wav','-af','acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,loudnorm=I=-15:TP=-2:LRA=9','-ar',str(SR),f'film/voice_{l}.wav'],check=True)
json.dump(T,open(f'film/time_{l}.json','w'),ensure_ascii=False)
print('dur',round(t,1));[print(x['line'],x['start'],x['end'],x['words'][0][0] if x['words'] else 'INTERVIEW','…',x['words'][-1][0] if x['words'] else '') for x in T]

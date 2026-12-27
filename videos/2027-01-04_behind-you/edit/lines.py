# cut each take into script lines (start,end in the raw take)
import json,re,difflib,subprocess,numpy as np
from faster_whisper import WhisperModel
A=lambda f,sr=16000:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
out={}
W=json.load(open('voice/words.json'))
nz=lambda s:re.sub(r"[^a-z0-9]","",s.lower())
m=WhisperModel('/home/claude/models/small_en',device='cpu',compute_type='int8',cpu_threads=2)
for l in('te','en'):
    T=[x.split('\t')[1] for x in open(f'script_{l}_final.txt').read().strip().split('\n')];L=[]
    for h in(1,2):
        lo=(h-1)*10;a=A(f'voice/raw_{l}{h}.mp3');sp=[]
        if l=='te':
            w=[x for x in W[f'te{h}'] if x['type']=='word' and not re.fullmatch(r'\[?[a-z ]+\]?',x['text'].strip())]
            q=0
            for i in range(lo,lo+10):
                n=len(T[i].replace('1998లో','a b c d').replace('710','a b c').split());sp.append([w[q]['start'],w[q+n-1]['end'],w[q]['text'],w[q+n-1]['text']]);q+=n
            print(h,'words',len(w),'used',q)
        else:
            r,_=m.transcribe(a,beam_size=5,word_timestamps=True,condition_on_previous_text=False)
            w=[(nz(x.word),x.start,x.end) for s in r for x in s.words if nz(x.word)]
            t=[(nz(x),i) for i in range(lo,lo+10) for x in T[i].split() if nz(x)]
            mp={}
            for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,[x[0] for x in t],[x[0] for x in w],autojunk=False).get_opcodes():
                if op in('equal','replace'):
                    for q in range(i1,i2):mp[q]=min(j2-1,j1+int((q-i1)*(j2-j1)/(i2-i1)))
            for i in range(lo,lo+10):
                q=[mp[k] for k,x in enumerate(t) if x[1]==i and k in mp];sp.append([w[min(q)][1],w[max(q)][2],w[min(q)][0],w[max(q)][0]])
        db=20*np.log10(np.sqrt((a[:len(a)//160*160].reshape(-1,160)**2).mean(1))+1e-9);on=np.where(db>-45)[0]
        cut=[]
        for j in range(9):
            c0=int((sp[j][1]-.15)*100);c1=max(int((sp[j+1][0]+.15)*100),c0+8);e=np.convolve(db,np.ones(3)/3,'same')[c0:c1]
            low=np.where(e<max(-46,e.min()+4))[0];b=max(np.split(low,np.where(np.diff(low)>1)[0]+1),key=len);cut.append((c0+b[0],c0+b[-1]+1))
        for j in range(10):
            s=(cut[j-1][1] if j else on[0])/100;e=(cut[j][0] if j<9 else on[-1]+1)/100
            L.append([h,max(0,s-.03),e+.05]);print(l,lo+j+1,round(s,2),round(e,2),sp[j][2],'…',sp[j][3])
    out[l]=L
json.dump(out,open('edit/lines.json','w'))

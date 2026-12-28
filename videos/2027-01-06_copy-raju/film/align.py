# word times for a take without them: python3 film/align.py raw_te2 te 9 18
import sys,json,difflib,re,subprocess,numpy as np
from faster_whisper import WhisperModel
n,l,a,b=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
T=[x.rstrip('\n').split('\t')[1] for x in open(f'script_{l}_v2.txt',encoding='utf8') if '\t' in x];T[16]=T[16].replace('2025-26లో','రెండు వేల ఇరవై ఐదు, ఇరవై ఆరులో').replace('In 2025-26,','In twenty twenty-five twenty-six,')
tk=[w for t in T[a:b] for w in t.split()]
m=WhisperModel('/home/claude/models/te_med' if l=='te' else '/home/claude/models/en_small',compute_type='int8',cpu_threads=2);X=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'film/{n}.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
w=1600;e=np.sqrt((X[:len(X)//w*w].reshape(-1,w)**2).mean(1));R=[];p=0;N=len(e)
while p<N:                                                 # pieces of 5-9 s, cut at the quietest tenth of a second
    q=N if N-p<95 else p+50+int(np.argmin(np.convolve(e,np.ones(3)/3,'same')[p+50:p+90]));seg,_=m.transcribe(X[p*w:q*w],language=l,word_timestamps=True,beam_size=4,condition_on_previous_text=False)
    R+=[(x.word.strip(),x.start+p/10,x.end+p/10) for s in seg for x in s.words];p=q
print(' '.join(w for w,_,_ in R))
cl=lambda s:re.sub(r'[^\u0c00-\u0c7fa-z0-9]','',s.lower());A='';ta=[]
NUM={'500':'fivehundred','1':'one','2':'two','3':'three','4':'four','5':'five','2025':'twentytwentyfive','26':'twentysix','140':'onelakhforty','000':'thousand'}
for w,s,e in R:
    c=cl(w);c=NUM.get(c,c)
    for i,ch in enumerate(c):A+=ch;ta.append((s+(e-s)*i/max(1,len(c)),s+(e-s)*(i+1)/max(1,len(c))))
B='';own=[]
for i,w in enumerate(tk):
    for ch in cl(w):B+=ch;own.append(i)
st=[None]*len(tk);en=[None]*len(tk);ok=0
for x,y,k in difflib.SequenceMatcher(None,A,B,autojunk=False).get_matching_blocks():
    for j in range(k):
        i=own[y+j];ok+=1;s,e=ta[x+j];st[i]=s if st[i] is None else min(st[i],s);en[i]=e if en[i] is None else max(en[i],e)
print('matched',round(ok/len(B),3),'missing',[tk[i] for i in range(len(tk)) if st[i] is None])
json.dump([[w,s,e] for w,s,e in zip(tk,st,en)],open(f'/tmp/raju/al_{n}.json','w'),ensure_ascii=False)

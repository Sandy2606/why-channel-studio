"""Vizag Harbour revision (Dec 18, 2026): splice the approved pickups into the approved narration. Nothing is sped up.
python3 revise_voice.py te|en  -> VO2/voice_<L>.wav, timeline_words_<L>.json (g = line id - 1; new lines 31, 32, 181)"""
import sys,json,subprocess,numpy as np,soundfile as sf
L=sys.argv[1]; A='/tmp/vo/'; B='/tmp/vo2/'; SR=48000
v,_=sf.read(A+f'voice_{L}.wav'); W=json.load(open(A+f'timeline_words_{L}.json'))
chain='highpass=f=70,afftdn=nr=8:nf=-50,deesser=i=0.35,equalizer=f=250:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1.0:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2,alimiter=limit=0.89,loudnorm=I=-14:TP=-1.5:LRA=9'
subprocess.run(['ffmpeg','-v','error','-y','-i',B+L+'.mp3','-af',chain,'-ar',str(SR),'-ac','1',B+L+'_p.wav'],check=True); p,_=sf.read(B+L+'_p.wav')
def act(x):
    n=SR//50; r=np.sqrt(np.mean(x[:len(x)//n*n].reshape(-1,n)**2,1)); return 20*np.log10(np.sqrt(np.mean(r[r>r.max()*.1]**2)))
g=act(v)-act(p); p=p*10**(g/20); print('pickup gain',round(g,2),'dB')
P=json.load(open(B+f'words_{L}_pick.json'))   # [word,start,end]
# pauses inside the pickup match the narration's own sentence gap: long silences are shortened, speech is untouched
KEEP=.26; n=SR//100; db=20*np.log10(np.sqrt(np.mean(p[:len(p)//n*n].reshape(-1,n)**2,1))+1e-9); q=db<-42; i=0; cuts=[]
while i<len(q):
    j=i
    while j<len(q) and q[j]: j+=1
    if (j-i)*.01>KEEP and i>0 and j<len(q): cuts.append((i*.01+KEEP/2,j*.01-KEEP/2))
    i=max(j,i+1)
sh=lambda t:t-sum(min(t,b)-a for a,b in cuts if t>a); P=[[w,sh(s),sh(e)] for w,s,e in P]; m=np.ones(len(p),bool)
for a,b in cuts: m[int(a*SR):int(b*SR)]=False
p=p[m]
def quiet(x,a,b):
    n=SR//200; i0,i1=int(a*SR),int(b*SR); k=min(range(i0,max(i0+1,i1-n),n//2),key=lambda i:np.abs(x[i:i+n]).mean()); return (k+n/2)/SR
O=lambda id,n0,n1=None:('o',id,n0,n1)
def ow(id): return [w for w in W if w['g']==id-1]
out=[np.zeros(0)]; WT=[]; T=0.
def put(x,a,b,words,id,gap):
    """append x[a:b] then gap seconds of silence"""
    global T
    seg=x[int(a*SR):int(b*SR)].copy(); f=int(.008*SR); seg[:f]*=np.linspace(0,1,f); seg[-f:]*=np.linspace(1,0,f); out.append(seg); out.append(np.zeros(int(gap*SR)))
    for w,s,e,i in words: WT.append({'w':w,'s':round(T+s-a,3),'e':round(T+e-a,3),'g':i-1})
    T+=len(seg)/SR+int(gap*SR)/SR
allw=[(w['w'],w['s'],w['e'],w['g']+1) for w in W]
def orig(i0,i1,gap):
    """words i0..i1 (indexes in the original narration) with the room around them"""
    a=0 if i0==0 else quiet(v,allw[i0-1][2]-.12,allw[i0][1]+.03); b=len(v)/SR if i1==len(allw)-1 else quiet(v,allw[i1][2]-.10,allw[i1+1][1]+.04); put(v,a,b,allw[i0:i1+1],None,gap)
def pick(i0,i1,id,gap):
    a=0 if i0==0 else quiet(p,P[i0-1][2]-.10,P[i0][1]+.03); b=len(p)/SR if i1==len(P)-1 else quiet(p,P[i1][2]-.10,P[i1+1][1]+.03); put(p,a,b,[(w,s,e,id) for w,s,e in P[i0:i1+1]],id,gap)
def at(id,word,n=0): return [i for i,w in enumerate(allw) if w[3]==id and w[0].startswith(word)][n]
first=lambda id:min(i for i,w in enumerate(allw) if w[3]==id); last=lambda id:max(i for i,w in enumerate(allw) if w[3]==id)
pk=lambda word,n=0:[i for i,w in enumerate(P) if w[0].strip('.,?!')==word][n]
# fix None ids: words of original pieces keep their own id
_put=put
def put(x,a,b,words,id,gap): _put(x,a,b,words,id,gap)
if L=='te':
    orig(0,at(3,'అడిగారు'),0); orig(at(3,'అందుకే'),last(3),.16)
    pick(0,pk('వెళ్తాయి'),31,.10); pick(pk('మీరు'),pk('కొట్టండి'),32,.16); pick(pk('ఇప్పుడు'),pk('వెళ్దాం'),4,.06)
    orig(at(4,'వైజాగ్'),last(4),.45); orig(at(5,'కానీ'),last(6),.50); pick(pk('ఆ'),pk('గుర్తుందా'),7,.10)
    orig(at(7,'వెనకాల'),last(15),0); orig(at(16,'గోడ'),last(18),.20); pick(pk('మీకు'),pk('పంపండి'),181,.22)
    orig(first(19),at(20,'పట్టుకున్నారు'),.08); pick(pk('ఇప్పుడు',1),len(P)-1,20,2.35); orig(first(21),last(21),.45); orig(first(22),last(22),0)
else:
    orig(0,last(3),.18); pick(0,pk('it'),31,.08); pick(pk('Watching'),pk('like'),32,.18); pick(pk('Now'),pk('years'),4,.10)
    orig(at(4,'Vizag'),last(4),.50); orig(first(5),last(6),.60); pick(pk('Remember'),pk('it',1),7,.10); orig(at(7,'A'),last(18),.22)
    pick(pk('Got'),pk('them'),181,.25); orig(first(19),at(20,'harbour'),.12); pick(pk('Today'),len(P)-1,20,2.3); orig(first(21),last(21),.60); orig(first(22),last(22),0)
x=np.concatenate(out); sf.write(B+f'voice_{L}.wav',x,SR); json.dump(WT,open(B+f'timeline_words_{L}.json','w'),ensure_ascii=False)
S={}
for w in WT: S.setdefault(w['g']+1,[w['s'],0]); S[w['g']+1][1]=w['e']
print(L,'voice',round(len(x)/SR,2),' '.join(f'{k}:{a:.1f}-{b:.1f}' for k,(a,b) in S.items()))

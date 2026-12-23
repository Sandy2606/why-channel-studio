"""Voice edit (ED-01). python3 prep.py te|en : joins the two takes, aligns each line, re-times the pauses (never the speech), cleans, writes voice_<L>.wav, timeline_words_<L>.json, beats.json"""
import sys,os,json,re,difflib,subprocess,numpy as np,soundfile as sf
H=os.path.dirname(os.path.abspath(__file__))+'/';sys.path.insert(0,H);V=H+'../voice/'
from lines import L as LN
from faster_whisper import WhisperModel
L=sys.argv[1];TE=L=='te';SR=48000;BR={'te':.15,'en':.14}[L];INM=.42;V0=.12
def load(p,sr=SR): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
nz=lambda s:re.sub(r'[^\w]','',s.lower().replace('\u200c',''))
m=None if all(os.path.exists(V+f'words_{L}_{p}.json') for p in(1,2)) else WhisperModel('/home/claude/models/te_med' if TE else 'small.en',device='cpu',compute_type='int8',cpu_threads=2)
def segs(a,thr=-41,mn=.16):
    fr=int(.01*SR);n=len(a)//fr;db=20*np.log10(np.sqrt((a[:n*fr].reshape(n,fr)**2).mean(1))+1e-9);on=db>thr;o=[];s=None;last=0
    for i in range(n):
        if on[i]:
            if s is None:s=i
            last=i
        elif s is not None and (i-last)*.01>=mn: o.append((s*.01,(last+1)*.01));s=None
    if s is not None:o.append((s*.01,(last+1)*.01))
    return [x for x in o if x[1]-x[0]>.05]
out=[];words=[];S,E={},{};T=V0;out.append(np.zeros(int(V0*SR),np.float32));rep=[]
for part,rng in((1,range(0,13)),(2,range(13,26))):
    a=load(V+f'raw_{L}_{part}.mp3');a16=load(V+f'raw_{L}_{part}.mp3',16000);sg=segs(a);heard=[]
    wf=V+f'words_{L}_{part}.json'
    if os.path.exists(wf): heard=[tuple(x) for x in json.load(open(wf))]   # the voice engine's own word times
    elif TE:
        for s,e in sg:
            r,_=m.transcribe(a16[max(0,int((s-.06)*16000)):int((e+.1)*16000)],language='te',beam_size=5,condition_on_previous_text=False,without_timestamps=True);tk=' '.join(q.text.strip() for q in r).split();n=sum(map(len,tk)) or 1;t=s
            for w in tk: d=(e-s)*len(w)/n;heard.append((w,t,t+d));t+=d
    else:
        r,_=m.transcribe(a16,word_timestamps=True,beam_size=5,condition_on_previous_text=False);heard=[(w.word.strip(),w.start,w.end) for q in r for w in q.words]
    json.dump(heard,open(V+f'heard_{L}_{part}.json','w'),ensure_ascii=False)
    sw=[(w,i) for i in rng for w in LN[i][1 if TE else 2].split()];x=[nz(w) for w,_ in sw];y=[nz(w) for w,_,_ in heard];cm=[]
    for (w,s,e),z in zip(heard,y): cm+=[s+(e-s)*j/max(1,len(z)) for j in range(len(z))]
    sa=''.join(x);am=[None]*len(sa);sm=difflib.SequenceMatcher(None,sa,''.join(y),autojunk=False)
    for b in sm.get_matching_blocks():
        for j in range(b.size): am[b.a+j]=cm[b.b+j]
    rep.append(round(sm.ratio(),3));tm=[];k=0
    for z in x: q=[am[j] for j in range(k,k+len(z)) if am[j] is not None];tm.append((min(q),max(q)+.07) if len(q)*2>=len(z) or len(q)>2 else None);k+=len(z)
    for i in range(len(tm)):
        if tm[i] is None:
            p=next((j for j in range(i-1,-1,-1) if tm[j]),None);n=next((j for j in range(i+1,len(tm)) if tm[j]),None);s=tm[p][1] if p is not None else 0;e=tm[n][0] if n is not None else sg[-1][1];c=(n if n is not None else len(tm))-(p if p is not None else -1)-1;tm[i]=(s,s+(e-s)/c)
    # line boundaries: the longest silence near each expected change of line
    bounds=[sg[0][0]]
    for i in list(rng)[1:]:
        j=next(q for q,(w,g) in enumerate(sw) if g==i);t=(tm[j-1][1]+tm[j][0])/2;c=[(sg[q][1],sg[q+1][0]) for q in range(len(sg)-1)];g=max(c,key=lambda z:(z[1]-z[0])-abs((z[0]+z[1])/2-t)*.9);bounds.append(g)
    for n_,i in enumerate(rng):
        s=bounds[0] if n_==0 else bounds[n_][1];e=bounds[n_+1][0] if n_+1<len(rng) else sg[-1][1];ls=[z for z in sg if z[0]>=s-.02 and z[1]<=e+.02];S[i]=round(T,3);mp=[]
        for q,(u,v) in enumerate(ls):
            u0=max(0,u-.03);v0=v+.07;ch=a[int(u0*SR):int(v0*SR)].copy();f=int(.012*SR);ch[:f]*=np.linspace(0,1,f);ch[-f*3:]*=np.linspace(1,0,f*3);out.append(ch);mp.append((u0,v0,T));T+=len(ch)/SR
            if q+1<len(ls): gp=max(.02,min(INM,ls[q+1][0]-v)-.10);out.append(np.zeros(int(gp*SR),np.float32));T+=int(gp*SR)/SR
        E[i]=round(T-.06,3)
        def sh(t):
            for u,v,z in mp:
                if t<=v: return z+max(0,t-u)
            return T
        lw=[(w,tm[q]) for q,(w,g) in enumerate(sw) if g==i]
        for w,(p,q) in lw: words.append({'w':w,'s':round(max(S[i],sh(p)),3),'e':round(sh(q),3),'g':i})
        g=max(0,BR+LN[i][3]-.05);out.append(np.zeros(int(g*SR),np.float32));T+=int(g*SR)/SR
for p,q in zip(words,words[1:]): q['s']=max(q['s'],p['s']+.05)
raw=V+f'join_{L}.wav';sf.write(raw,np.concatenate(out),SR)
subprocess.run(['ffmpeg','-v','error','-y','-i',raw,'-af','highpass=f=70,afftdn=nr=6:nf=-52,deesser=i=0.3,equalizer=f=250:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=2.3:attack=8:release=120:makeup=2,loudnorm=I=-15:TP=-1.5:LRA=9','-ar',str(SR),'-ac','1',V+f'voice_{L}.wav'],check=True);os.remove(raw)
json.dump(words,open(V+f'timeline_words_{L}.json','w'),ensure_ascii=False)
b=json.load(open(V+'beats.json')) if os.path.exists(V+'beats.json') else {};b[L]={'S':{str(k):v for k,v in S.items()},'E':{str(k):v for k,v in E.items()},'end':round(T+.05,3)};json.dump(b,open(V+'beats.json','w'),indent=1)
print(L,'match',rep,'length',round(T,1));print(' '.join(f'{LN[i][0]}:{S[i]:.1f}-{E[i]:.1f}' for i in S))

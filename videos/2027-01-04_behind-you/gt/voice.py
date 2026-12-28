# python3 gt/voice.py te|en  -> gt/voice_<l>.wav, gt/time_<l>.json (77 phrases p[0..76], the Why? question q, word times w)
import json,glob,sys,subprocess,numpy as np,soundfile as sf
l=sys.argv[1];SR=44100;NEW={'6GqQfEly8REf3YILnkhb':'raw_te','7a3oCVzYxSr9VqJwYoOh':'raw_te_why','M8kslBKGhcB7j9JyTBpo':'raw_te2'}
if len(sys.argv)>2:NEW[sys.argv[2]]='raw_en'
WF='gt/words_raw.json'
try:ST=json.load(open(WF))
except Exception:ST={}
for f in glob.glob('/tmp/claude-tool-results/*/*.txt'):
    try:d=json.load(open(f))
    except Exception:continue
    for x in d.get('generation_links',[]):
        if x['generation_id'] in NEW:subprocess.run(['curl','-sSf','-o',f"gt/{NEW[x['generation_id']]}.mp3",x['download_url']])
    for m in d.get('media',[]):
        if m['generation_id'] in NEW and m.get('words'):ST[NEW[m['generation_id']]]=[[w['text'],w['start'],w['end']] for w in m['words'] if w['type']=='word' and w['text'].strip('[] ').lower() not in('slightly','serious','curious','excited')]
json.dump(ST,open(WF,'w'),ensure_ascii=False)
TQ={'te':'అసలు... మనకి రెండు చెవులే ఎందుకు?','en':'So... why do we have only two ears?'}[l]
T=[x.split('\t')[1] for x in open(f'script_{l}_gt_v1.txt').read().strip().split('\n')];SP={'te':1.08,'en':1.06}[l]
rd=lambda n:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'gt/{n}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
rq=lambda z:np.sqrt((z[abs(z)>.01]**2).mean())
def cutup(n,txt):                                            # [(line, audio, [word,time in clip])] for every spoken phrase
    a=rd(n);a*=.1/rq(a);W=ST[n];tk=[(i,w) for i,t in txt for w in t.split()];assert len(tk)==len(W),(n,len(tk),len(W));P=[];cur=[]
    for (i,w),x in zip(tk,W):
        cur.append((w,x[1],x[2]))
        if w[-1] in '.!?':P.append((i,cur));cur=[]
    e=np.sqrt((a[:len(a)//441*441].reshape(-1,441)**2).mean(1))
    def q(x,y):i,j=int(x*100),max(int(x*100)+2,int(y*100));return(i+int(np.argmin(e[i:j])))/100
    B=[max(0,P[0][1][0][1]-.05)]+[q(P[k][1][-1][2]-.06,P[k+1][1][0][1]+.06) for k in range(len(P)-1)]+[len(a)/SR];o=[]
    for k,(i,c) in enumerate(P):
        s=a[int(B[k]*SR):int(B[k+1]*SR)];on=np.where(abs(s)>.011)[0];i0=max(0,on[0]-600);s=s[i0:on[-1]+1800].copy();f=300;s[:f]*=np.linspace(0,1,f);s[-f:]*=np.linspace(1,0,f);sf.write('/tmp/x.wav',s,SR)
        y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','/tmp/x.wav','-af',f'atempo={SP},highpass=f=70','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).astype(float)
        o.append((i,y,[[w,max(0,s0-B[k]-i0/SR)/SP] for w,s0,_ in c]))
    return o
L=[(i+1,t.replace(TQ,'').strip()) for i,t in enumerate(T)]
if l=='te':A=cutup('raw_te',L[:9])+cutup('raw_te2',L[9:]);QQ=cutup('raw_te_why',[(0,TQ)])
else:
    X=cutup('raw_en',[(i+1,t) for i,t in enumerate(T)]);A=X[:6]+X[8:];QQ=X[6:8]
assert len(A)==77,len(A)
GAP={4:.25,6:.25,40:1.5,41:.15,43:.55,50:.55,51:.15,52:.5,53:.35,54:.1,56:.15,60:1.1,61:.15,63:.75,65:.45,66:.45,68:.35,69:.05,70:.95,71:.5,72:.1,73:.45,74:.1,75:.25,76:1.25}      # air for the picture to act
y=[np.zeros(int(.35*SR))];t=.35;out=[];WT=[];Q=None
def add(s,g):
    global t
    y.append(s);z=np.zeros(int(g*SR));y.append(z);t+=(len(s)+len(z))/SR
for k,(i,s,w) in enumerate(A):
    if k==6:
        y.append(np.zeros(int(.45*SR)));t+=int(.45*SR)/SR;q0=t;qw=[]
        for n,(_,qs,ww) in enumerate(QQ):qw+=[[a,round(t+b,3)] for a,b in ww];q1=t+len(qs)/SR;add(qs,.12 if n+1<len(QQ) else .75)
        Q=[round(q0,3),round(q1,3),qw]
    WT.append([[a,round(t+b,3)] for a,b in w]);out.append([i,round(t,3),round(t+len(s)/SR,3),' '.join(a for a,_ in w)])
    add(s,.16+(.35 if k<40 and A[k+1][0]!=i else 0)+GAP.get(k,0))
v=np.concatenate(y);v*=.115/rq(v);sf.write(f'gt/voice_{l}.wav',v,SR);json.dump({'p':out,'q':Q,'w':WT,'dur':len(v)/SR},open(f'gt/time_{l}.json','w'),ensure_ascii=False)
print('Q',Q[:2],'dur',round(len(v)/SR,2))
for k,o in enumerate(out):print(k,o[1:],end='; ')

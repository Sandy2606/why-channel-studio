# python3 film/voice.py te  (from the video folder) -> film/voice_te.wav + film/time_te.json {p:[[line,start,end,text]], w:[[word,t]]}
import json,sys,subprocess,numpy as np,soundfile as sf
l=sys.argv[1];SR=44100;ST=json.load(open('film/words_raw.json'));T=[x.rstrip('\n').split('\t')[1] for x in open(f'script_{l}_v2.txt',encoding='utf8') if '\t' in x]
T[16]=T[16].replace('2025-26లో','రెండు వేల ఇరవై ఐదు, ఇరవై ఆరులో');SP={'te':1.17,'en':1.12}[l]
T[16]=T[16].replace('In 2025-26,','In twenty twenty-five twenty-six,');RAW={'te':[('raw_te1',0,9),('raw_te2',9,18)],'en':[('raw_en1',0,9),('raw_en2',9,18)]}[l]
rd=lambda n:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'film/{n}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
rq=lambda z:np.sqrt((z[abs(z)>.01]**2).mean());A=[]
for n,i0,i1 in RAW:
    if n not in ST:continue
    a=rd(n);a*=.1/rq(a);tk=[(i+1,w) for i in range(i0,i1) for w in T[i].split()];W=[];tag=False
    for w in ST[n]:
        s=w[0].strip()
        if s.startswith('['):tag=not s.endswith(']');continue
        if tag:tag=not s.endswith(']');continue
        W.append(w)
    assert len(tk)==len(W),(n,len(tk),len(W),[(x[1],y[0]) for x,y in zip(tk,W) if x[1]!=y[0]][:4])
    P=[];cur=[]
    for (i,w),x in zip(tk,W):
        cur.append((w,x[1],x[2]))
        if w[-1] in '.!?':P.append((i,cur));cur=[]
    e=np.sqrt((a[:len(a)//441*441].reshape(-1,441)**2).mean(1))
    def q(x,y):i,j=int(x*100),max(int(x*100)+2,int(y*100));return(i+int(np.argmin(e[i:j])))/100
    wd=.10 if ST.get(n+'_al') is None else .30 if l=='te' else .14;B=[max(0,P[0][1][0][1]-.05)]+[q(P[k][1][-1][2]-wd,P[k+1][1][0][1]+max(.05,wd)) for k in range(len(P)-1)]+[len(a)/SR]
    for k,(i,c) in enumerate(P):
        s=a[int(B[k]*SR):int(B[k+1]*SR)];on=np.where(abs(s)>.011)[0];j0=max(0,on[0]-600);s=s[j0:on[-1]+1800].copy();f=300;s[:f]*=np.linspace(0,1,f);s[-f:]*=np.linspace(1,0,f);sf.write('/tmp/x.wav',s,SR)
        y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','/tmp/x.wav','-af',f'atempo={SP},highpass=f=70','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).astype(float)
        w0=[[w,max(0,s0-B[k]-j0/SR)/SP] for w,s0,_ in c];h=441;ee=np.sqrt((y[:len(y)//h*h].reshape(-1,h)**2).mean(1));lo=ee<.008;out_=[];p0=0;m=0
        while m<len(lo):
            if lo[m]:
                m1=m
                while m1<len(lo) and lo[m1]:m1+=1
                if m1-m>14 and m>0 and m1<len(lo):
                    a0,a1=(m+7)*h,(m1-7)*h;out_.append(y[p0:a0]);cutd=(a1-a0)/SR;w0=[[w,t-cutd if t>a0/SR else t] for w,t in w0];sh=a1-a0;p0=a1
                m=m1
            else:m+=1
        out_.append(y[p0:]);A.append((i,np.concatenate(out_),w0))
GAP=json.load(open(f'film/gaps_{l}.json')) if __import__('os').path.exists(f'film/gaps_{l}.json') else {}
lead=.30;y=[np.zeros(int(lead*SR))];t=lead;out=[];WT=[]
for k,(i,s,w) in enumerate(A):
    out.append([i,round(t,3),round(t+len(s)/SR,3),' '.join(a for a,_ in w)]);WT.append([[a,round(t+b,3)] for a,b in w])
    g=.06+(.14 if k+1<len(A) and A[k+1][0]!=i else 0)+GAP.get(str(k),0);y+=[s,np.zeros(int(g*SR))];t+=(len(s)+int(g*SR))/SR
v=np.concatenate(y);v*=.115/rq(v);sf.write(f'film/voice_{l}.wav',v,SR);json.dump({'p':out,'w':WT,'dur':len(v)/SR},open(f'film/time_{l}.json','w'),ensure_ascii=False)
print('dur',round(len(v)/SR,2));[print(k,o) for k,o in enumerate(out)]

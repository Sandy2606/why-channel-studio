# python3 film/edit3.py te|en -> film/voice3_{l}.wav, film/time3_{l}.json     interview first, then the approved final script; pauses tightened, drama pauses added
import json,sys,subprocess,re,difflib,numpy as np,soundfile as sf
l=sys.argv[1];SR=44100
def rd(f,*o):return np.frombuffer(subprocess.run(['ffmpeg','-v','error',*o,'-i',f,'-vn','-af','highpass=f=70','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float).copy()
a=rd(f'film/raw3_{l}.mp3');a*=.1/np.sqrt((a[abs(a)>.01]**2).mean())
AS=[w for w in json.load(open('film/asr3.json'))[l]['words'] if w[0] not in('ఎస్','ఏమి','లేదు') and w[0]]
N={'thirty-five':'35','forty':'40','forty-three':'43','sixty-four':'64','ten':'10','eighteen':'18','thirty-six':'36','sixty-eight':'68','fifteen':'15','fifty':'50','seventy':'70','hundred':'100'}
n=lambda w:re.sub(r'[^\w\u0c00-\u0c7f]','',w.lower());m=lambda w:N.get(w.lower().strip('.,!?'),n(w))
L=[x.rstrip('\n').split('\t')[1].split() for x in open(f'script_{l}_final.txt',encoding='utf8')][1:]
S=[(i,k,w) for i,x in enumerate(L) for k,w in enumerate(x)]
# monotone alignment of script words to heard words
P,Q=len(S),len(AS);D=np.full((P+1,Q+1),1e9);D[0]=np.arange(Q+1)*.6;D[:,0]=np.arange(P+1)*.6;B=np.zeros((P+1,Q+1),int);B[0]=2;B[:,0]=1
for i in range(1,P+1):
    for j in range(1,Q+1):
        r=difflib.SequenceMatcher(None,m(S[i-1][2]),n(AS[j-1][0])).ratio();c=[D[i-1,j-1]+(1-r)*1.15,D[i-1,j]+.6,D[i,j-1]+.6];B[i,j]=int(np.argmin(c));D[i,j]=min(c)
i,j=P,Q;T=[None]*P;miss=[]
while i or j:
    b=B[i,j]
    if b==0:T[i-1]=AS[j-1][1];i-=1;j-=1
    elif b==1:miss.append(S[i-1][2]);i-=1
    else:j-=1
print('not matched:',miss[::-1])
k=0
while k<P:                                                       # words the checker merged: share the time out
    if T[k] is None:
        e=k
        while e<P and T[e] is None:e+=1
        t0=T[k-1] if k else 0.;t1=T[e] if e<P else len(a)/SR-.3
        for q in range(k,e):T[q]=t0+(t1-t0)*(q-k+1)/(e-k+1)
        k=e
    else:k+=1
h=441;rms=np.sqrt((a[:len(a)//h*h].reshape(-1,h)**2).mean(1));quiet=rms<.008
START=[next(q for q,s in enumerate(S) if s[0]==i) for i in range(len(L))]+[P]
# seconds of silence after a line; 10 = the guess
HOLD={2:.30,3:.25,7:.40,8:.30,9:.30,10:2.0,11:.35,12:.35,13:.75,14:.35,15:.30,16:.25}
# extra drama before a word of line 7: the small print, the subtraction, the result
X=(lambda w:{6:next(q for q,s in enumerate(w) if s.startswith('జీఎస్టీ' if l=='te' else 'including')),7:next(q for q,s in enumerate(w) if s.startswith('పద్దెని' if l=='te' else 'Assume')),8:next(q for q,s in enumerate(w) if s.startswith('సుమారు' if l=='te' else 'about')),9:next(q for q,s in enumerate(w) if s.startswith('అంటే' if l=='te' else 'Right'))})(L[5]);EXTRA={X[6]:.45,X[7]:.35,X[8]:.55,X[9]:.35}
out=[];R=[];t=0.
c=rd('/home/claude/clips/01-naga-vamsi-interview-29-42-30-13.mp4','-ss','12.32','-t','6.25');c*=.1/np.sqrt((c[abs(c)>.01]**2).mean());c[:200]*=np.linspace(0,1,200);c[-900:]*=np.linspace(1,0,900)
R.append(dict(line=1,start=0.,end=round(len(c)/SR,2),words=[]));out+=[c,np.zeros(int(.28*SR))];t=(len(c)+int(.28*SR))/SR
def back(x):                                                     # the silence just before a word
    i=int(x*100);lo=max(0,i-45)
    for q in range(min(len(quiet)-1,i+6),lo,-1):
        if quiet[q]:return q*.01
    return x-.03
for i,ws in enumerate(L):
    w0=[T[q] for q in range(START[i],START[i+1])];s0=back(w0[0]);s1=back(T[START[i+1]]) if i+1<len(L) else len(a)/SR
    s=a[int(s0*SR):int(s1*SR)].copy();z=quiet[int(s0*100):int(s0*100)+len(s)//h];cut=[];q=0
    while q<len(z):
        if z[q]:
            e=q
            while e<len(z) and z[e]:e+=1
            last=e>=len(z)-1;lim=6 if last or q==0 else 30
            if e-q>lim:cut.append((q+lim-3 if not last else q+lim,e-3 if not last else len(z)))
            q=e
        else:q+=1
    ins=[(int((back(w0[k])-s0)*SR),v) for k,v in EXTRA.items()] if i==5 else []
    ev=sorted([(c0*h,c1*h,0) for c0,c1 in cut]+[(p,p,v) for p,v in ins]);o=[];p=0;new=[x-s0 for x in w0]
    sh=np.zeros(len(new))
    for c0,c1,v in ev:
        c0=max(c0,p);o.append(s[p:c0])
        if v:o.append(np.zeros(int(v*SR)))
        d=v-(max(c1,c0)-c0)/SR;sh+=np.array([d if x+.07>=c1/SR else 0 for x in new]);p=max(c1,c0)
    o.append(s[p:]);s=np.concatenate(o);new=[max(0,x+y) for x,y in zip(new,sh)];s[:200]*=np.linspace(0,1,200);s[-300:]*=np.linspace(1,0,300)
    R.append(dict(line=i+2,start=round(t,2),end=round(t+len(s)/SR,2),words=[[w,round(t+x,2)] for w,x in zip(ws,new)]));g=HOLD.get(i+2,.28);out+=[s,np.zeros(int(g*SR))];t+=len(s)/SR+int(g*SR)/SR
sf.write(f'/tmp/v3{l}.wav',np.concatenate(out),SR);subprocess.run(['ffmpeg','-v','error','-y','-i',f'/tmp/v3{l}.wav','-af','acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,loudnorm=I=-15:TP=-2:LRA=9','-ar',str(SR),f'film/voice3_{l}.wav'],check=True)
json.dump(R,open(f'film/time3_{l}.json','w'),ensure_ascii=False);print('total',round(t,2))
for x in R:print(x['line'],x['start'],x['end'],' '.join(f'{w}@{v}' for w,v in x['words']))

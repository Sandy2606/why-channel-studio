import json,glob,os,subprocess,numpy as np,soundfile as sf
g='6GqQfEly8REf3YILnkhb';gq='7a3oCVzYxSr9VqJwYoOh';W=WQ=None
for f in glob.glob('/tmp/claude-tool-results/*/*.txt'):
    try:d=json.load(open(f))
    except Exception:continue
    for x in d.get('generation_links',[]):
        if x['generation_id']==g:subprocess.run(['curl','-sSf','-o','gt/raw_te.mp3',x['download_url']])
        if x['generation_id']==gq:subprocess.run(['curl','-sSf','-o','gt/raw_te_why.mp3',x['download_url']])
    for m in d.get('media',[]):
        if m['generation_id']==gq and m.get('words'):WQ=[w for w in m['words'] if w['type']=='word' and not w['text'].strip('[] ').isascii()]
        if m['generation_id']==g and m.get('words'):W=[w for w in m['words'] if w['type']=='word' and not w['text'].strip('[] ').isascii() ]
assert W;T=[x.split('\t')[1] for x in open('script_te_gt_v1.txt').read().strip().split('\n')][:9]
# phrases: split each line at sentence ends, keep word times
SR=44100;a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','gt/raw_te.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
q=0;P=[]
for i,t in enumerate(T):
    cur=[]
    for w in t.split():
        cur.append(W[q]);q+=1
        if w[-1] in '.!?' :P.append([i+1,cur]);cur=[]
    if cur:P.append([i+1,cur])
print(len(W),q,len(P));w=441;e=np.sqrt((a[:len(a)//w*w].reshape(-1,w)**2).mean(1))
def quiet(x,y):
    i,j=int(x*100),max(int(x*100)+2,int(y*100));return (i+int(np.argmin(e[i:j])))/100
B=[max(0,P[0][1][0]['start']-.05)]+[quiet(P[k][1][-1]['end']-.06,P[k+1][1][0]['start']+.06) for k in range(len(P)-1)]+[len(a)/SR]
EX={}                                       # extra air after a phrase (index) for the picture to act
for k,(l,_) in enumerate(P):
    if k+1<len(P) and P[k+1][0]!=l:EX[k]=.35
def tidy(s,g=1.):
    on=np.where(abs(s)>.012)[0];i0=max(0,on[0]-600);s=s[i0:on[-1]+1800].copy();f=300;s[:f]*=np.linspace(0,1,f);s[-f:]*=np.linspace(1,0,f)
    sf.write('/tmp/x.wav',s,SR);return i0/SR,np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','/tmp/x.wav','-af','atempo=1.08,highpass=f=70','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).astype(float)
rq=lambda z:np.sqrt((z[abs(z)>.01]**2).mean())
aq=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','gt/raw_te_why.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float);aq*=rq(a)/rq(aq)
Q=None;WT=[]
out=[];t=.35;y=[np.zeros(int(.35*SR))]
for k,(l,ws) in enumerate(P):
    if k==6:
        i0,s=tidy(aq);y.append(np.zeros(int(.45*SR)));t+=.45;Q=[round(t,3),round(t+len(s)/SR,3),[[w['text'],round(t+max(0,w['start']-i0)/1.08,3)] for w in WQ]];y+=[s,np.zeros(int(.75*SR))];t+=len(s)/SR+.75
    i0,s=tidy(a[int(B[k]*SR):int(B[k+1]*SR)]);WT.append([[w['text'],round(t+max(0,w['start']-B[k]-i0)/1.08,3)] for w in ws])
    out.append([l,round(t,3),round(t+len(s)/SR,3),' '.join(x['text'] for x in ws)]);y.append(s);t+=len(s)/SR;gap=.16+EX.get(k,0)
    if ' '.join(x['text'] for x in ws).startswith(('ఈ మనిషిని','చీకట్లో')):gap+=.25
    if 'మూడో చెవి' in out[-1][3]:gap+=1.6
    y.append(np.zeros(int(gap*SR)));t+=gap
v=np.concatenate(y);v*=.115/np.sqrt((v[abs(v)>.01]**2).mean());sf.write('gt/voice.wav',v,SR);print('Q',Q);json.dump({'p':out,'q':Q,'w':WT,'dur':len(v)/SR},open('gt/time.json','w'),ensure_ascii=False,indent=0)
for k,o in enumerate(out):print(k,o)
print(len(v)/SR)

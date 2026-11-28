import json, difflib, re, numpy as np, soundfile as sf
EN=["You hand over your suitcase… and in seconds, it's gone.","Out of thousands of bags here, how does yours end up on the same plane as you?",
"Come, let's follow it.","The journey starts with something you've probably never looked at twice.","This little sticker.",
"Its barcode carries a 10-digit number that ties this suitcase to your name and your flight.","But before it goes anywhere near a plane, it has to get past this machine."]
TE=[("te1",["కౌంటర్‌లో మీ సూట్‌కేస్ ఇచ్చేస్తారు…","సెకన్లలో అది కనిపించకుండా పోతుంది.","ఇక్కడున్న వేల బ్యాగుల్లో, మీ బ్యాగ్ మాత్రం సరిగ్గా మీ విమానంలోకే ఎలా వెళ్తుంది?"]),
("te2",["రండి, దాని వెనకే వెళ్దాం.","ఈ ప్రయాణం మొదలయ్యేది మనం ఎప్పుడూ పెద్దగా పట్టించుకోని ఒక చిన్న దాంతోనే.","ఈ స్టిక్కర్."]),
("te3",["దీని బార్‌కోడ్‌లో ఒక 10 అంకెల నంబర్ ఉంటుంది.","అదే ఈ సూట్‌కేస్‌ని మీ పేరుకి, మీ ఫ్లైట్‌కి కలుపుతుంది.","కానీ విమానం దగ్గరికి వెళ్లేముందు, ఈ మెషీన్ దాటాలి."])]
norm=lambda w: re.sub(r"[^a-z0-9']","",w.lower().replace('ten','10'))
# EN: snap script words to whisper words
raw=json.load(open('words_en_raw.json'))
sw=[];sent_id=[]
for i,s in enumerate(EN):
    for w in s.split(): sw.append(w); sent_id.append(i)
a=[norm(w) for w in sw]; b=[norm(w[0]).replace('tendigit','10digit') for w in raw]
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
T=[None]*len(sw)
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag=='equal':
        for k in range(i2-i1): T[i1+k]=(raw[j1+k][1],raw[j1+k][2])
    elif tag=='replace' and j2>j1:
        s0,e0=raw[j1][1],raw[j2-1][2]; n=i2-i1
        for k in range(n): T[i1+k]=(s0+(e0-s0)*k/n, s0+(e0-s0)*(k+1)/n)
for k in range(len(T)):
    if T[k] is None:
        p=T[k-1][1] if k>0 and T[k-1] else 0
        T[k]=(p,p+0.2)
json.dump([{"w":w,"s":round(t[0],2),"e":round(t[1],2),"g":g} for w,t,g in zip(sw,T,sent_id)],open('cap_en.json','w'),ensure_ascii=False)
# TE: spread words over voiced frames per sentence
SR=44100; v,_=sf.read('voice_te.wav'); marks=dict((m[0],(m[1],m[2])) for m in json.load(open('marks_te.json')))
win=int(0.01*SR); n=len(v)//win; rms=np.sqrt(np.mean(v[:n*win].reshape(n,win)**2,1)+1e-12); vo=20*np.log10(rms)>-40
out=[];g=0
for nm,sents in TE:
    s0,e0=marks[nm]; fr=[i for i in range(int(s0*100),int(e0*100)) if vo[i]]
    # split voiced frames into sentences by pauses >0.2s
    groups=[];cur=[fr[0]]
    for f in fr[1:]:
        if f-cur[-1]>20: groups.append(cur);cur=[f]
        else: cur.append(f)
    groups.append(cur)
    # merge groups to match sentence count by largest gaps
    while len(groups)>len(sents):
        gaps=[groups[i+1][0]-groups[i][-1] for i in range(len(groups)-1)]
        i=int(np.argmin(gaps)); groups[i]=groups[i]+groups[i+1]; del groups[i+1]
    for sent,gr in zip(sents,groups):
        words=sent.split(); L=[len(w) for w in words]; tot=sum(L); t=gr[0]/100; dur=(gr[-1]-gr[0]+1)/100
        for w,l in zip(words,L):
            d=dur*l/tot; out.append({"w":w,"s":round(t,2),"e":round(t+d,2),"g":g}); t+=d
        g+=1
json.dump(out,open('cap_te.json','w'),ensure_ascii=False)
print(len(out), out[0], out[-1])

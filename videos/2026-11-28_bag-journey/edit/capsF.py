import json, difflib, re, numpy as np, soundfile as sf
EN=[["You hand over your suitcase… and in seconds, it's gone.","Out of thousands of bags here, how does yours end up on the same plane as you?"],
["Come, let's follow it.","The journey starts with something you've probably never looked at twice.","This little sticker."],
["Its barcode carries a 10-digit number that ties this suitcase to your name and your flight.","But before it goes anywhere near a plane, it has to get past this machine."],
["A CT scanner builds a 3D image of everything inside and checks it for explosives.","If anything looks odd, an officer takes a closer look.","Sometimes, they even call the owner to open it."],
["Once it's cleared, your suitcase joins what looks like a giant highway.","Except nobody's driving.","So how does it know where to turn?"],
["At Delhi's Terminal 1, this system can move 6,000 bags an hour."],
["A scanner reads your tag… a tray tilts… and your suitcase turns one way, while the bag right behind it goes another."],
["At the end of its route, handlers scan it again and drive it out to your plane.","So while you're finding your seat, your suitcase may be going in right beneath you."],
["And when you land, the journey isn't over.","It's unloaded, scanned once more, and sent to the belt for your flight."],
["Here's what surprised me.","In 2025, around the world, on average, fewer than 5 bags per 1,000 passengers were delayed, damaged or lost."],
["And even when one goes missing, that same number is where the search begins."],
["So next time you pick up your suitcase, remember.","You flew with a boarding pass.","And that little sticker? It was your suitcase's boarding pass."]]
TE=[["కౌంటర్‌లో మీ సూట్‌కేస్ ఇచ్చేస్తారు…","సెకన్లలో అది కనిపించకుండా పోతుంది.","ఇక్కడున్న వేల బ్యాగుల్లో, మీ బ్యాగ్ మాత్రం సరిగ్గా మీ విమానంలోకే ఎలా వెళ్తుంది?"],
["రండి, దాని వెనకే వెళ్దాం.","ఈ ప్రయాణం మొదలయ్యేది మనం ఎప్పుడూ పెద్దగా పట్టించుకోని ఒక చిన్న దాంతోనే.","ఈ స్టిక్కర్."],
["దీని బార్‌కోడ్‌లో ఒక 10 అంకెల నంబర్ ఉంటుంది.","అదే ఈ సూట్‌కేస్‌ని మీ పేరుకి, మీ ఫ్లైట్‌కి కలుపుతుంది.","కానీ విమానం దగ్గరికి వెళ్లేముందు, ఈ మెషీన్ దాటాలి."],
["ఈ CT స్కానర్ బ్యాగ్ లోపల ఉన్నవన్నీ 3Dలో చూపిస్తుంది, పేలుడు పదార్థాలు ఉన్నాయేమో చెక్ చేస్తుంది.","ఏదైనా తేడాగా కనిపిస్తే, ఒక ఆఫీసర్ దగ్గరగా చూస్తారు. అవసరమైతే ఓనర్‌ని పిలిపించి మరీ తెరిపిస్తారు."],
["క్లియర్ అయిపోయాక, మీ సూట్‌కేస్ ఒక పెద్ద హైవే లాంటి దాంట్లోకి ఎక్కుతుంది.","కాకపోతే ఇక్కడ ఎవరూ డ్రైవ్ చేయరు.","మరి ఎటు తిరగాలో దానికి ఎలా తెలుస్తుంది?"],
["ఢిల్లీ టెర్మినల్ 1లో ఈ సిస్టమ్ గంటకి 6,000 బ్యాగుల్ని పంపించగలదు."],
["ఒక స్కానర్ మీ ట్యాగ్ చదువుతుంది… ట్రే పక్కకి వంగుతుంది… మీ సూట్‌కేస్ ఒక వైపు వెళ్తే, దాని వెనకే ఉన్న బ్యాగ్ ఇంకో వైపు వెళ్తుంది."],
["దారి చివర్లో సిబ్బంది దాన్ని మళ్ళీ స్కాన్ చేసి, విమానం దగ్గరికి తీసుకెళ్తారు.","మీరు లోపల సీటు వెతుక్కుంటుంటే, మీ సూట్‌కేస్ సరిగ్గా మీ కిందే లోపలికి ఎక్కుతూ ఉండొచ్చు."],
["దిగాక కూడా ఈ ప్రయాణం అయిపోదు.","విమానంలోంచి దించి, ఇంకోసారి స్కాన్ చేసి, మీ ఫ్లైట్ బెల్ట్ దగ్గరికి పంపిస్తారు."],
["నాకు ఆశ్చర్యం కలిగించింది ఇదే.","2025లో ప్రపంచవ్యాప్తంగా, ప్రతి 1,000 మంది ప్రయాణికులకి, సగటున, ఆలస్యమైనవి, పాడైనవి, పోయినవి అన్నీ కలిపినా 5 బ్యాగులు కూడా లేవు."],
["ఒకవేళ బ్యాగ్ కనిపించకపోయినా, వెతకడం మొదలయ్యేది అదే నంబర్‌తో."],
["సో, ఈసారి బెల్ట్ మీద నుంచి మీ సూట్‌కేస్ తీసుకునేటప్పుడు ఒక్కటి గుర్తుపెట్టుకోండి.","మీరు బోర్డింగ్ పాస్‌తో ప్రయాణించారు.","ఆ చిన్న స్టిక్కర్? అదే మీ సూట్‌కేస్ బోర్డింగ్ పాస్."]]
NUMW={'10-digit':'ten digit','6,000':'six thousand','2025':'twenty twenty five','1,000':'thousand','5':'five','3D':'3d','CT':'ct'}
def norm(w):
    w=w.lower(); w=re.sub(r"[^a-z0-9']","",w); return w
# EN
raw=json.load(open('words_enF_raw.json'))
sw=[];g=[];li=[];gi=0
for L,sents in enumerate(EN):
    for s in sents:
        for w in s.split(): sw.append(w); g.append(gi); li.append(L)
        gi+=1
a=[];amap=[]
for k,w in enumerate(sw):
    rep=NUMW.get(w.strip('.,?…'),None)
    toks=rep.split() if rep else [w]
    for t in toks: a.append(norm(t)); amap.append(k)
b=[norm(w[0]).replace('tendigit','ten') for w in raw]
sm=difflib.SequenceMatcher(None,a,b,autojunk=False); T=[[None,None] for _ in sw]
def put(ai,s,e):
    k=amap[ai]
    if T[k][0] is None or s<T[k][0]: T[k][0]=s
    if T[k][1] is None or e>T[k][1]: T[k][1]=e
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag=='equal':
        for q in range(i2-i1): put(i1+q,raw[j1+q][1],raw[j1+q][2])
    elif tag=='replace':
        s0,e0=raw[j1][1],raw[j2-1][2]; n=i2-i1
        for q in range(n): put(i1+q,s0+(e0-s0)*q/n,s0+(e0-s0)*(q+1)/n)
for k in range(len(T)):
    if T[k][0] is None:
        p=T[k-1][1] if k else 0; nx=next((T[j][0] for j in range(k+1,len(T)) if T[j][0] is not None),p+0.3)
        T[k]=[p,min(nx,p+0.3)]
json.dump([{"w":w,"s":round(t[0],2),"e":round(t[1],2),"g":gg,"l":l} for w,t,gg,l in zip(sw,T,g,li)],open('capF_en.json','w'),ensure_ascii=False)
# TE: voiced frames per line, split into sentences by pauses
SR=44100; v,_=sf.read('voice_teF.wav'); marks=[m for m in json.load(open('marks_teF.json'))]
win=int(0.01*SR); n=len(v)//win; rms=np.sqrt(np.mean(v[:n*win].reshape(n,win)**2,1)+1e-12); vo=20*np.log10(rms)>-40
out=[];gi=0
for L,(nm,s0,e0) in enumerate(marks):
    sents=TE[L]; fr=[i for i in range(int(s0*100),min(n,int(e0*100))) if vo[i]]
    groups=[];cur=[fr[0]]
    for f in fr[1:]:
        if f-cur[-1]>20: groups.append(cur);cur=[f]
        else: cur.append(f)
    groups.append(cur)
    while len(groups)>len(sents):
        gaps=[groups[i+1][0]-groups[i][-1] for i in range(len(groups)-1)]; i=int(np.argmin(gaps)); groups[i]=groups[i]+groups[i+1]; del groups[i+1]
    while len(groups)<len(sents): sents=[' '.join(sents[:2])]+sents[2:]
    for sent,gr in zip(sents,groups):
        words=sent.split(); Lw=[len(w) for w in words]; tot=sum(Lw); t=gr[0]/100; dur=(gr[-1]-gr[0]+1)/100
        for w,l in zip(words,Lw):
            d=dur*l/tot; out.append({"w":w,"s":round(t,2),"e":round(t+d,2),"g":gi,"l":L}); t+=d
        gi+=1
json.dump(out,open('capF_te.json','w'),ensure_ascii=False)
print(len(sw),len(out))

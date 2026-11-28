import json, sys, re
lang=sys.argv[1]; L=0.15
W=json.load(open(f'cap_{lang}.json'))
def t(x):
    h=int(x//3600); m=int(x%3600//60); s=x%60; return f"{h}:{m:02d}:{s:05.2f}"
CREAM='&H00EAF1F4'; AMBER='&H0024B2FF'
font='Archivo Black' if lang=='en' else 'Noto Sans Telugu'
size=70 if lang=='en' else 74
hdr=f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{font},{size},{CREAM},{CREAM},&H00000000,&H96000000,{1 if lang=='te' else 0},0,0,0,100,100,0,0,1,5,3,5,60,60,0,1
Style: Chip,{'Space Mono' if lang=='en' else 'Noto Sans Telugu'},{44 if lang=='en' else 46},{CREAM},{CREAM},&H330A0A0A,&H00000000,1,0,0,0,100,100,1,0,3,18,0,4,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev=[]
# chunks
maxw=4 if lang=='en' else 3
chunks=[];cur=[]
for i,w in enumerate(W):
    cur.append(i)
    endp=re.search(r'[.,?…!]$',w['w']) is not None
    last=(i==len(W)-1) or W[i+1]['g']!=w['g']
    if len(cur)>=maxw or last or (endp and len(cur)>=2):
        chunks.append(cur);cur=[]
for c in chunks:
    for k,i in enumerate(c):
        s=W[i]['s']+L; e=(W[c[k+1]]['s'] if k+1<len(c) else W[i]['e']+0.12)+L
        if k+1==len(c):
            nxt=[x for x in chunks if x[0]==c[-1]+1]
            if nxt: e=min(max(e,W[i]['e']+L+0.05),W[nxt[0][0]]['s']+L)
        txt=' '.join((('{\\c'+AMBER+'}'+W[j]['w']+'{\\c'+CREAM+'}') if j==i else W[j]['w']) for j in c)
        ev.append(f"Dialogue: 0,{t(s)},{t(e)},Cap,,0,0,0,,{{\\pos(540,1446)}}{txt}")
# chips
def find(pred):
    for w in W:
        if pred(w['w']): return w['s']+L
if lang=='en':
    items=[('● 10 DIGITS',find(lambda x:'digit' in x)),('● YOUR NAME',find(lambda x:x.startswith('name'))),('● YOUR FLIGHT',find(lambda x:x.startswith('flight')))]
    end=20.4+L
else:
    items=[('● 10 అంకెలు',find(lambda x:x=='10')),('● మీ పేరు',find(lambda x:x.startswith('పేరు'))),('● మీ ఫ్లైట్',find(lambda x:x.startswith('ఫ్లైట్')))]
    end=24.9+L
for k,(txt,s) in enumerate(items):
    y=330+k*120
    ev.append(f"Dialogue: 1,{t(s)},{t(end)},Chip,,0,0,0,,{{\\pos(560,{y})\\fad(180,200)\\1c&H00EAF1F4&}}{txt.replace('●','{\\c'+AMBER+'}●{\\c'+CREAM+'}')}")
open(f'cap_{lang}.ass','w',encoding='utf-8').write(hdr+'\n'.join(ev)+'\n')
print(len(ev),items)

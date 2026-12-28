import json,glob,subprocess
M={'d2f0bUOG2vY6FsTnbl5U':'raw_te1','Z3ULuj36dC2H3GzEIHfH':'raw_te2','ZPyXr32Ucqg2MsY3c1ve':'sfx_note','qzRh6cpOVMfQJphPrlm7':'sfx_copier','RaQ2PDvBPoabjHluOrau':'raw_en1','fpy5hR9LNf0Y2j4yaVFl':'raw_en2'}
try:W=json.load(open('film/words_raw.json'))
except Exception:W={}
got=set()
for f in glob.glob('/tmp/claude-tool-results/*/*.txt'):
    try:d=json.load(open(f))
    except Exception:continue
    for x in d.get('generation_links',[]):
        n=M.get(x['generation_id'])
        if n and n not in got and not __import__('os').path.exists(f'film/{n}.mp3'):subprocess.run(['curl','-sSf','-o',f'film/{n}.mp3',x['download_url']],check=True);got.add(n)
    for m in d.get('media',[]):
        n=M.get(m['generation_id'])
        if n and n!='raw_te2' and m.get('words'):W[n]=[[w['text'],w['start'],w['end']] for w in m['words'] if w['type']=='word']
json.dump(W,open('film/words_raw.json','w'),ensure_ascii=False);print(got,{k:len(v) for k,v in W.items()})

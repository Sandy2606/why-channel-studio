import json,glob,subprocess
N={'2YOwY81aGHr3p9Pk39jU':'te1','jhxFAn90qv8yFxWoaEJM':'te2','ItSOLizqeYqtlRS5D1Uw':'en1','P1cTHoLqGMxdy7iFg88e':'en2'}
W={}
for f in glob.glob('/tmp/claude-tool-results/*/*.txt'):
    try:d=json.load(open(f))
    except Exception:continue
    for g in d.get('generation_links',[]):
        n=N.get(g['generation_id'])
        if n:subprocess.run(['curl','-sSf','-o',f'voice/raw_{n}.mp3',g['download_url']])
    for m in d.get('media',[]):
        n=N.get(m['generation_id'])
        if n and m.get('words'):W[n]=m['words'];print(n,m.get('duration_secs'),len(m['words']),m['words'][:3])
json.dump(W,open('voice/words.json','w'),ensure_ascii=False)

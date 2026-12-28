# the English take came without word times: get them from a speech model and match them to the script
import json,re,subprocess,difflib,numpy as np
from faster_whisper import WhisperModel
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','gt/raw_en.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
s,_=WhisperModel('/home/claude/models/small_en',compute_type='int8').transcribe(a,language='en',beam_size=5,word_timestamps=True);H=[w for x in s for w in x.words]
T=[w for x in open('script_en_gt_v1.txt').read().strip().split('\n') for w in x.split('\t')[1].split()];n=lambda w:re.sub(r'[^a-z0-9]','',w.lower());O=[None]*len(T)
for b in difflib.SequenceMatcher(None,[n(w) for w in T],[n(h.word) for h in H],autojunk=False).get_matching_blocks():
    for i in range(b.size):h=H[b.b+i];O[b.a+i]=[T[b.a+i],float(h.start),float(h.end)]
print('unmatched',[(i,T[i]) for i in range(len(T)) if O[i] is None],'| heard',' '.join(h.word.strip() for h in H)[:4000])
for i in range(len(T)):
    if O[i] is None:
        j=next(k for k in range(i,len(T)) if O[k]);p=O[i-1][2] if i else 0;O[i]=[T[i],p,p+(O[j][1]-p)/(j-i+1)]
d=json.load(open('gt/words_raw.json'));d['raw_en']=O;json.dump(d,open('gt/words_raw.json','w'),ensure_ascii=False)

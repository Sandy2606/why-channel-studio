"""Transcribe every narration line (EN small.en, TE te_med) with word times; save JSON for QC and captions."""
import json, sys, glob, os, subprocess
import numpy as np
def load(f):
    b=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(b,np.float32)
from faster_whisper import WhisperModel

out = {}
for lang, model_id, lang_code in [('te', '/home/claude/models/te_med', 'te'), ('en', 'small.en', 'en')]:
    m = WhisperModel(model_id, device='cpu', compute_type='int8')
    for f in sorted(glob.glob(f'/home/claude/flush_prod/voice/{lang}/{lang}??.mp3')):
        segs, _ = m.transcribe(load(f), language=lang_code, word_timestamps=True, beam_size=5, vad_filter=False)
        words = []
        text = []
        for s in segs:
            text.append(s.text.strip())
            for w in (s.words or []):
                words.append([round(w.start, 3), round(w.end, 3), w.word])
        out[os.path.basename(f)[:-4]] = {'text': ' '.join(text), 'words': words}
        print(os.path.basename(f), ' '.join(text), flush=True)
json.dump(out, open('/home/claude/flush_prod/voice/asr.json', 'w'), ensure_ascii=False, indent=1)
print('DONE')

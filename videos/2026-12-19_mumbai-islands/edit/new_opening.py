"""Swap the first three lines for the new opening (owner, Dec 12: open on real Mumbai).
Joins open_<L>.mp3 + 0.55 s + the old take from line 3, and rebuilds the heard-word lists for prep.py. Run from the work dir."""
import json, subprocess, numpy as np
from faster_whisper import WhisperModel
SR = 16000; GAP = .55
NEW = {'en': ["This is Mumbai.", "But the land beneath this city was once... seven separate islands.", "Imagine I gave you those seven islands. How would you turn them into this?"],
       'te': ["ఇది మన ముంబై.", "కానీ ఒకప్పుడు ఇదంతా ఒకే నేల కాదు... ఏడు వేర్వేరు దీవులు.", "సరే, ఈ ఏడు దీవులూ మీకిస్తే... వీటిని కలిపి ఈ నగరాన్ని ఎలా కడతారు?"]}
CUT = {'en': 6.83, 'te': 7.41}          # just before line 3 in the old takes
def load(p, sr=SR): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).copy()
for L in ('en', 'te'):
    op = load(f'open_{L}.mp3', 44100); old = load(f'v3_vo_{L}.mp3', 44100)
    joined = np.concatenate([op, np.zeros(int(GAP * 44100), np.float32), old[int(CUT[L] * 44100):]])
    p = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', '44100', '-ac', '1', '-i', '-', '-c:a', 'libmp3lame', '-b:a', '192k', f'vo_{L}.mp3'], input=joined.tobytes(), check=True)
    shift = len(op) / 44100 + GAP - CUT[L]
    for kind in ('tts', 'script'):
        lines = [l for l in open(f'v3_{kind}_{L}.txt').read().split('\n') if l.strip()]
        new = (['[curious] ' + NEW[L][0]] if kind == 'tts' else [NEW[L][0]]) + NEW[L][1:] + lines[3:]
        open(f'{kind}_{L}.txt', 'w').write('\n'.join(new) + '\n')
    a = load(f'open_{L}.mp3')
    if L == 'en':
        m = WhisperModel('small.en', device='cpu', compute_type='int8'); segs, _ = m.transcribe(a, language='en', word_timestamps=True)
        ow = [[w.word.strip(), round(w.start, 2), round(w.end, 2)] for s in segs for w in s.words]
        old_w = [[w, s + shift, e + shift] for w, s, e in json.load(open('v3_words_en.json')) if s >= CUT[L]]
        json.dump(ow + old_w, open('words_en.json', 'w')); print('en open words', ow)
    else:
        m = WhisperModel('/home/claude/models/te_med', device='cpu', compute_type='int8')
        cuts = [0, 1.68, 4.43, 6.32, 9.1, len(a) / SR]; oc = []
        for s0, e0 in zip(cuts, cuts[1:]):
            segs, _ = m.transcribe(a[int(s0 * SR):int(e0 * SR)], language='te', beam_size=3); oc.append([s0, e0, ' '.join(x.text.strip() for x in segs)])
        old_c = [[s + shift, e + shift, t] for s, e, t in json.load(open('v3_chunks_te.json')) if s >= CUT[L] - .05]
        json.dump(oc + old_c, open('chunks_te.json', 'w'), ensure_ascii=False); print('te open chunks', oc)

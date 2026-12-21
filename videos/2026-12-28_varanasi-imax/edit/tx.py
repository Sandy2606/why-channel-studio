"""Varanasi IMAX Short: transcribe the two narration takes for checking and alignment (ED-04).
python3 tx.py <work_dir> en|te
en -> words_en.json [(word, start, end)] from faster-whisper small.en word timestamps.
te -> chunks_te.json [(start, end, text)]: phrases split at pauses, each transcribed by the te_med model."""
import sys, json, subprocess, numpy as np
from faster_whisper import WhisperModel
WD, L = sys.argv[1], sys.argv[2]; SR = 16000
o = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{WD}/vo_{L}.mp3', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                   capture_output=True, check=True).stdout
a = np.frombuffer(o, np.float32).copy()
if L == 'en':
    m = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=2)
    r, _ = m.transcribe(a, word_timestamps=True, beam_size=5, condition_on_previous_text=False)
    out = [(w.word.strip(), round(w.start, 3), round(w.end, 3)) for s in r for w in s.words]
    json.dump(out, open(f'{WD}/words_en.json', 'w')); print(len(out), 'words;', ' '.join(w for w, _, _ in out)[:400])
else:
    # pauses: 20 ms RMS frames below -40 dBFS for >= 0.22 s split phrases
    fr = 320; n = len(a) // fr; rms = np.sqrt(np.mean(a[:n * fr].reshape(n, fr) ** 2, 1) + 1e-12)
    quiet = 20 * np.log10(rms) < -40; segs, s, k = [], None, 0
    while k < n:
        if not quiet[k]:
            if s is None: s = k
            k += 1; continue
        j = k
        while j < n and quiet[j]: j += 1
        if s is not None and (j - k) * .02 >= .22: segs.append((s * .02, k * .02)); s = None
        k = j
    if s is not None: segs.append((s * .02, n * .02))
    m = WhisperModel('/home/claude/models/te_med', device='cpu', compute_type='int8', cpu_threads=2)
    out = []
    for s, e in segs:
        x = a[max(0, int((s - .08) * SR)):int((e + .12) * SR)]
        r, _ = m.transcribe(x, language='te', beam_size=5, condition_on_previous_text=False, without_timestamps=True)
        t = ' '.join(q.text.strip() for q in r); out.append((round(s, 3), round(e, 3), t)); print(f'{s:7.2f}-{e:7.2f} {t}', flush=True)
    json.dump(out, open(f'{WD}/chunks_te.json', 'w'), ensure_ascii=False)

"""v3 word timings in voice-track time. EN: faster-whisper per segment mapped to script tokens. TE: pause-anchored (as v2 words.py)."""
import json, re, subprocess, difflib, numpy as np, soundfile as sf
from faster_whisper import WhisperModel
V2 = json.load(open('/home/claude/upi/script.json')); N = json.load(open('/home/claude/upi/script_v3_new.json'))
N['en']['1b'] = "Just two seconds. Simple, right? But what's happening behind that payment isn't so simple. Come, let's follow Ravi's fifteen rupees. Let's start the timer."
N['te']['1b'] = "అంతే! రెండు సెకన్లు. చాలా సింపుల్ కదా? కానీ దీని వెనకాల జరిగేది అంత సింపుల్ కాదు. రండి, ఆ పదిహేను రూపాయలతో పాటు మనమూ వెళ్దాం. టైమర్ స్టార్ట్ చేద్దాం."
def text(L, nm):
    if nm in ('box1', 'box2'): return N[L]['box']
    if nm == '8t':
        t = V2[L][7]; k = t.index('Ravi' if L == 'en' else 'రవిదీ'); z = t.rindex("Ravi's bank now" if L == 'en' else 'రవి బ్యాంక్'); return t[k:z].strip()
    if nm == '9o': return V2[L][8]
    if nm in ('3', '4', '5', '6', '10'): return V2[L][int(nm) - 1]
    return N[L][nm]
m = WhisperModel('small', device='cpu', compute_type='int8'); res = {}; SCRIPT = {}
for L in ('en', 'te'):
    marks = json.load(open(f'/home/claude/upi/work/marks3_{L}.json')); a, sr = sf.read(f'/home/claude/upi/work/voice3_{L}.wav', dtype='float32')
    out = []
    for nm, s, e in marks:
        words = text(L, nm).split(); SCRIPT[f'{L}{nm}'] = text(L, nm)
        seg = a[int(s * sr):int(e * sr)]
        if L == 'en':
            import scipy.signal as ss; seg16 = ss.resample_poly(seg, 160, 441).astype(np.float32)
            wl = [w for sg in m.transcribe(seg16, language='en', word_timestamps=True, beam_size=1)[0] for w in sg.words]
            nz = lambda x: re.sub(r"[^a-z0-9]", "", x.lower()); A = [nz(w) for w in words]; Bt = [nz(w.word) for w in wl]
            idx = {}
            for blk in difflib.SequenceMatcher(None, A, Bt).get_matching_blocks():
                for j in range(blk.size): idx[blk.a + j] = blk.b + j
            known = sorted(idx); st = list(np.interp(range(len(A)), known, [s + wl[idx[i]].start for i in known])) if known else list(np.linspace(s, e, len(A) + 1)[:-1])
            print(nm, ' '.join(w.word.strip() for w in wl)[:160])
        else:
            hop = int(sr * .01); env = np.array([np.sqrt(np.mean(seg[i:i + hop] ** 2)) for i in range(0, len(seg) - hop, hop)])
            thr = max(env.max() * .04, 1e-4); q = env < thr; gaps = []; i = 0
            while i < len(q):
                if q[i]:
                    j = i
                    while j < len(q) and q[j]: j += 1
                    if j - i >= 8 and i > 5 and j < len(q) - 5: gaps.append((s + i / 100, s + j / 100))
                    i = j
                else: i += 1
            brk = [i for i, w in enumerate(words[:-1]) if re.search(r'[,.…?!:]$', w)]
            import itertools
            gaps = sorted(gaps); best = None
            cl = [len(w) for w in words]
            if len(gaps) >= len(brk) and brk:
                for comb in itertools.combinations(range(len(gaps)), len(brk)):
                    gs = [gaps[i] for i in comb]; t0 = s; w0 = 0; rates = []
                    for g, b in zip(gs, brk): rates.append(sum(cl[w0:b + 1]) / max(.05, g[0] - t0)); t0 = g[1]; w0 = b + 1
                    rates.append(sum(cl[w0:]) / max(.05, e - t0)); r = np.log(np.array(rates))
                    cost = r.var() - .15 * sum(g[1] - g[0] for g in gs)
                    if best is None or cost < best[0]: best = (cost, gs)
                use = best[1]
            else: use = sorted(sorted(gaps, key=lambda g: g[0] - g[1])[:len(brk)]); brk = brk[:len(use)]
            if len(use) < len([i for i, w in enumerate(words[:-1]) if re.search(r'[,.…?!:]$', w)]):
                # keep the breaks whose pauses we found: pick breaks proportionally
                allb = [i for i, w in enumerate(words[:-1]) if re.search(r'[,.…?!:]$', w)]; cum = np.cumsum([len(w) for w in words]) / sum(len(w) for w in words)
                brk = sorted(min(allb, key=lambda b: abs(cum[b] - (g[0] - s) / (e - s))) for g in use)
            chunks = []; w0 = 0; t0 = s
            for g, b in zip(use, brk): chunks.append((w0, b + 1, t0, g[0])); w0 = b + 1; t0 = g[1]
            chunks.append((w0, len(words), t0, e)); st = []
            for a0, a1, ta, tb in chunks:
                Ls = [len(w) for w in words[a0:a1]]; tot = sum(Ls) or 1; c = ta
                for l in Ls: st.append(c); c += (tb - ta) * l / tot
        ws = [[w, round(st[i], 3), round(st[i + 1] if i + 1 < len(st) else e, 3)] for i, w in enumerate(words)]
        out.append({'line': nm, 's': s, 'e': e, 'words': ws})
    res[L] = out
json.dump(res, open('/home/claude/upi/work/words3.json', 'w'), ensure_ascii=False)
json.dump(SCRIPT, open('/home/claude/upi/work/script3.json', 'w'), ensure_ascii=False, indent=1)

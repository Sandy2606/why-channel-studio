"""Word timings in voice-track time. EN: faster-whisper word stamps (parsed from the align run). TE: pause-anchored proportional
timing (silences > 0.12 s inside a line are matched to the script's punctuation, words spread by character length within each chunk)."""
import json, re, numpy as np, soundfile as sf
OUT = '/home/claude/el/work/align_en.out'
S = json.load(open('/home/claude/el/script.json'))
res = {}
marks = {l: json.load(open(f'/home/claude/el/work/marks_{l}.json')) for l in ('en', 'te')}
# EN
en = []
for ln in open(OUT):
    m = re.match(r'^(en\d+) (.*)', ln)
    if not m: continue
    name = m.group(1); s = [x for x in marks['en'] if x[0] == name][0]
    toks = [t.rsplit('@', 1) for t in m.group(2).split(' ') if '@' in t]
    st = [s[1] + max(0, float(b)) for a, b in toks]
    script_words = S['en'][int(name[2:]) - 1].split()
    # map script words to whisper starts by index where counts match, else proportional fallback
    import difflib
    nz = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
    A = [nz(w) for w in script_words]; Bt = [nz(a) for a, b in toks]
    sm_ = difflib.SequenceMatcher(None, A, Bt); idx = {}
    for blk in sm_.get_matching_blocks():
        for j in range(blk.size): idx[blk.a + j] = blk.b + j
    known = sorted(idx); kt = [st[idx[i]] for i in known]
    st = list(np.interp(range(len(A)), known, kt)) if known else st
    ws = [[w, round(st[i], 3), round(st[i + 1] if i + 1 < len(st) else s[2], 3)] for i, w in enumerate(script_words)]
    en.append({'line': name, 's': s[1], 'e': s[2], 'words': ws})
res['en'] = en
# TE
a, sr = sf.read('/home/claude/el/work/voice_te.wav', dtype='float32'); a = a if a.ndim == 1 else a.mean(1)
hop = int(sr * .01); env = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a) - hop, hop)])
te = []
for k, (name, s, e) in enumerate(marks['te']):
    seg = env[int(s * 100):int(e * 100)]; thr = max(seg.max() * .04, 1e-4); quiet = seg < thr
    gaps = []; i = 0
    while i < len(quiet):
        if quiet[i]:
            j = i
            while j < len(quiet) and quiet[j]: j += 1
            if j - i >= 12 and i > 5 and j < len(quiet) - 5: gaps.append((s + i / 100, s + j / 100))
            i = j
        else: i += 1
    words = S['te'][k].split(); brk = [i for i, w in enumerate(words[:-1]) if re.search(r'[,.…?!:]$', w)]
    # use the longest gaps, as many as there are punctuation breaks, in time order
    use = sorted(sorted(gaps, key=lambda g: g[0] - g[1])[:len(brk)])
    if len(use) < len(brk): brk = brk[:len(use)]  # fewer pauses than marks: anchor the first ones
    bounds = [(s, None)] + [(g, b) for g, b in zip(use, brk)]
    chunks = []; w0 = 0; t0 = s
    for g, b in zip(use, brk): chunks.append((w0, b + 1, t0, g[0])); w0 = b + 1; t0 = g[1]
    chunks.append((w0, len(words), t0, e))
    ws = []
    for a0, a1, ta, tb in chunks:
        L = [len(w) for w in words[a0:a1]]; tot = sum(L); c = ta
        for w, l in zip(words[a0:a1], L): d = (tb - ta) * l / tot; ws.append([w, round(c, 3), round(c + d, 3)]); c += d
    te.append({'line': name, 's': s, 'e': e, 'words': ws, 'gaps': use})
res['te'] = te
json.dump(res, open('/home/claude/el/work/words.json', 'w'), ensure_ascii=False)
for l in ('en', 'te'):
    for x in res[l]: print(x['line'], ' '.join(f"{w}@{a - x['s']:.2f}" for w, a, b in x['words'])[:260])

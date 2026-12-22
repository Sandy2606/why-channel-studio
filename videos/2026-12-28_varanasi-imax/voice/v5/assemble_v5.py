# v5 narration: the v4 takes (no new generation), lines 9, 11, 29, 30, 32 dropped, TE line 18 trimmed,
# breathing pauses where the picture should play, natural tempo.
# usage: python3 assemble_v5.py te|en  -> voice/vo_<lg>_v5.wav, voice/line_times_v5_<lg>.csv, voice/words_<lg>_v5.json
import sys, os, csv, json, subprocess, numpy as np, scipy.io.wavfile as wf
lg = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__)) + '/'; V = HERE + '../'; SR = 48000; NEW = V + 'v4/'
DROP = {9, 11, 29, 30, 32}
# pause added AFTER a line (seconds of extra silence on top of the normal gap)
BREATH = {8: 1.55, 24: 1.35, 28: 2.2}
def load(p):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()
old = load(V + f'vo_{lg}.mp3'); S, E = {}, {}
for r in csv.DictReader(open(V + 'line_times.csv')): S[int(r['line'])] = float(r[f'{lg}_start']); E[int(r['line'])] = float(r[f'{lg}_end'])
man = json.load(open(NEW + 'manifest.json'))
L4 = {int(a): b.strip() for a, b in (l.rstrip('\n').split('\t', 1) for l in open(V + f'../script_{lg}_v4.txt') if l.strip())}
hop = SR // 100; fr = old[:len(old) // hop * hop].reshape(-1, hop); rms = np.convolve(np.sqrt((fr ** 2).mean(1)), np.ones(5) / 5, 'same')
thr = 10 ** (-42 / 20)
def quiet(c, w=.35):
    a, b = max(0, int((c - w) * 100)), min(len(rms) - 1, int((c + w) * 100)); return (a + int(np.argmin(rms[a:b]))) / 100
def bounds(a, b):
    idx = np.where(rms[int(a * 100):int(b * 100)] > thr)[0]
    return (a + idx[0] / 100 - .05, a + (idx[-1] + 1) / 100 + .12) if len(idx) else (a, b)
# old word timings (seconds in the old take)
OW = {}
if lg == 'en':
    ws = json.load(open(V + 'words_en.json'))
    for n in range(1, 32): OW[n] = [(s, e, w) for w, s, e in ws if S[n] - .08 <= s < E[n] + .05]
else:
    ws = [(x['start'], x['end'], x['text']) for x in json.load(open(V + 'words_te_part1_el.json')) if x.get('type') == 'word' and not x['text'].startswith('[')]
    for n in range(1, 17): OW[n] = [x for x in ws if S[n] - .08 <= x[0] < E[n] + .05]
    CH = json.load(open(V + 'chunks_te.json'))
    old_text = {int(a): b.strip() for a, b in (l.rstrip('\n').split('\t', 1) for l in open(V + '../script_te_v3.txt') if l.strip())}
    for n in range(17, 32):   # spread the script words over the transcript chunks of the line
        ch = [c for c in CH if c[1] > S[n] + .05 and c[0] < E[n] - .05]; wds = old_text[n].split()
        if not ch: OW[n] = []; continue
        cl = np.array([max(1, len(c[2].replace(' ', ''))) for c in ch], float); cb = np.concatenate([[0], np.cumsum(cl) / cl.sum()])
        wl = np.array([max(1, len(w)) for w in wds], float); wc = (np.cumsum(wl) - wl / 2) / wl.sum()
        out = []
        for k, c in enumerate(ch):
            g = [j for j in range(len(wds)) if cb[k] <= wc[j] < cb[k + 1] or (k == len(ch) - 1 and wc[j] >= cb[k + 1])]
            if not g: continue
            gl = wl[g]; gc = np.concatenate([[0], np.cumsum(gl) / gl.sum()])
            for i, j in enumerate(g): out.append((c[0] + gc[i] * (c[1] - c[0]), c[0] + gc[i + 1] * (c[1] - c[0]), wds[j]))
        OW[n] = out
def chunk_end(n, key, exact=False):   # old-time end of the transcript chunk / word group that ends with key
    if lg == 'te':
        for c in json.load(open(V + 'chunks_te.json')):
            if S[n] - .1 <= c[0] < E[n] and ((c[2].strip() == key) if exact else (key in c[2])): return c[1]
    for s, e, w in OW[n]:
        if key in w: return e
    raise SystemExit(f'no {key} in line {n}')
# extra cuts and pauses inside old lines (old-time)
CUT = {}; INNER = {}
if lg == 'te':
    CUT[18] = (chunk_end(18, 'చేయొచ్చు', True) + .12, None)                 # drop "బొమ్మని, సౌండ్‌ని ... మెరుగుపరచొచ్చు."
    INNER[27] = [(chunk_end(27, 'ఎత్తినప్పుడు'), .45), (chunk_end(27, 'దూకినప్పుడు'), .85)]
else:
    INNER[27] = [(chunk_end(27, 'Bahubali'), .45), (chunk_end(27, 'interval'), .85)]
keep = [n for n in sorted(L4) if n not in DROP]
segs = []   # each: dict(kind, audio, words=[(line, s, e, w)], lines=[(line, s, e)])
for n in keep:
    if f'{lg}_{n:02d}.mp3' in man:
        f = f'{lg}_{n:02d}.mp3'; a = load(NEW + f); w = [x for x in man[f]['words'] if x['type'] == 'word' and not x['text'].startswith('[')]
        s0 = max(0, w[0]['start'] - .05); s1 = min(len(a) / SR, w[-1]['end'] + .12)
        segs.append(dict(audio=a[int(s0 * SR):int(s1 * SR)], lines=[(n, w[0]['start'] - s0, w[-1]['end'] - s0)], words=[(n, x['start'] - s0, x['end'] - s0, x['text']) for x in w]))
        continue
    on = n if n <= 29 else n - 1   # v4 lines 31 = old 30
    a0 = 0 if on == 1 else quiet((E[on - 1] + S[on]) / 2); a1 = len(old) / SR if on == 31 else quiet((E[on] + S[on + 1]) / 2)
    a0, a1 = bounds(a0, a1); a0 = max(0, a0)
    if n in CUT: a1 = CUT[n][0]
    pieces = [(a0, a1)]; extra = {}
    for c, d in INNER.get(n, []):
        cc = quiet(c + .1, .25); new = []
        for p0, p1 in pieces:
            if p0 < cc < p1: new += [(p0, cc), (cc, p1)]; extra[cc] = d
            else: new.append((p0, p1))
        pieces = new
    au = []; tmap = []; t = 0
    for p0, p1 in pieces:
        au.append(old[int(p0 * SR):int(p1 * SR)]); tmap.append((p0, p1, t)); t += p1 - p0
        if p1 in extra: au.append(np.zeros(int(extra[p1] * SR), np.float32)); t += extra[p1]
    def m(x):
        for p0, p1, tt in tmap:
            if x <= p1 + 1e-6: return tt + max(0, x - p0)
        return tmap[-1][2] + tmap[-1][1] - tmap[-1][0]
    w = [(s, e, x) for s, e, x in OW.get(on, []) if a0 - .05 <= s < a1]
    ls, le = (m(w[0][0]), m(w[-1][1])) if w else (0, t)
    segs.append(dict(audio=np.concatenate(au), lines=[(n, ls, le)], words=[(n, m(s), m(e), x) for s, e, x in w]))
GAP = .45; out = [np.zeros(int(.16 * SR), np.float32)]; T = .16; LT = []; WT = []
for k, sg in enumerate(segs):
    n = sg['lines'][0][0]
    if k: out.append(np.zeros(int(GAP * SR), np.float32)); T += GAP
    au = sg['audio'].copy(); r = np.linspace(0, 1, 288, dtype=np.float32); au[:288] *= r; au[-288:] *= r[::-1]
    LT += [(nn, T + a, T + b) for nn, a, b in sg['lines']]; WT += [[nn, w, round(T + s, 3), round(T + e, 3)] for nn, s, e, w in sg['words']]
    out.append(au); T += len(au) / SR
    if n in BREATH: out.append(np.zeros(int(BREATH[n] * SR), np.float32)); T += BREATH[n]
out.append(np.zeros(int(.3 * SR), np.float32)); y = np.concatenate(out)
wf.write(V + f'vo_{lg}_v5.wav', SR, (np.clip(y, -1, 1) * 32767).astype(np.int16))
with open(V + f'line_times_v5_{lg}.csv', 'w') as f:
    f.write('line,start,end\n'); [f.write(f'{n},{a:.3f},{b:.3f}\n') for n, a, b in LT]
json.dump(WT, open(V + f'words_{lg}_v5.json', 'w'), ensure_ascii=False)
print(lg, 'duration', round(len(y) / SR, 2), 'lines', len(LT), 'words', len(WT))

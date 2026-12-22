# Splice the Dec 21 v4 takes into the existing narration (script v4, 32 lines).
# usage: python3 assemble.py te|en  -> voice/vo_<lg>_v4.wav, voice/line_times_v4_<lg>.csv, voice/words_<lg>_v4.json
import sys, os, csv, json, subprocess, numpy as np, scipy.io.wavfile as wf
lg = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__)) + '/'; V = HERE + '../'; SR = 48000
CHG = {6, 7, 8, 9, 10, 12, 16, 19, 28}
def load(p):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()
old = load(V + f'vo_{lg}.mp3'); S, E = {}, {}
for r in csv.DictReader(open(V + 'line_times.csv')): S[int(r['line'])] = float(r[f'{lg}_start']); E[int(r['line'])] = float(r[f'{lg}_end'])
man = json.load(open(HERE + 'manifest.json'))
hop = SR // 100; rms = np.sqrt(np.convolve(np.pad(old[:len(old) // hop * hop].reshape(-1, hop) ** 2, ((0, 0), (0, 0))).mean(1), np.ones(5) / 5, 'same'))
def quiet(c, w=.45):   # lowest-energy point near c (seconds)
    a, b = max(0, int((c - w) * 100)), min(len(rms) - 1, int((c + w) * 100)); return (a + int(np.argmin(rms[a:b]))) / 100
thr = 10 ** (-42 / 20)
def speech_bounds(a, b):
    seg = rms[int(a * 100):int(b * 100)]; idx = np.where(seg > thr)[0]
    return (a + idx[0] / 100, a + (idx[-1] + 1) / 100) if len(idx) else (a, b)
# old word timings (global seconds in the old take)
if lg == 'en': OW = [(s, e, w) for w, s, e in json.load(open(V + 'words_en.json'))]
else: OW = [(x['start'], x['end'], x['text']) for x in json.load(open(V + 'words_te_part1_el.json')) if x.get('type') == 'word' and not x['text'].startswith('[')]
def old_words(n):
    if lg == 'te' and n > 16: return []
    return [x for x in OW if S[n] - .08 <= x[0] < E[n] + .05]
# order of the new script: (new line, source)
order = [(n, ('new', n) if n in CHG else ('old', n)) for n in range(1, 30)] + [(30, ('new', 30)), (31, ('old', 30)), (32, ('old', 31))]
pieces = []; i = 0
while i < len(order):
    n, (kind, src) = order[i]
    if kind == 'new':
        f = f'{lg}_{src:02d}.mp3'; a = load(HERE + f); ws = [w for w in man[f]['words'] if w['type'] == 'word' and not w['text'].startswith('[')]
        s0 = max(0, ws[0]['start'] - .05); s1 = min(len(a) / SR, ws[-1]['end'] + .12)
        pieces.append(dict(audio=a[int(s0 * SR):int(s1 * SR)], lines=[(n, ws[0]['start'] - s0, ws[-1]['end'] - s0, [(w['start'] - s0, w['end'] - s0, w['text']) for w in ws])]))
        i += 1; continue
    j = i   # a run of consecutive old lines
    while j + 1 < len(order) and order[j + 1][1][0] == 'old' and order[j + 1][1][1] == order[j][1][1] + 1: j += 1
    a_n, b_n = order[i][1][1], order[j][1][1]
    c0 = 0 if a_n == 1 else quiet((E[a_n - 1] + S[a_n]) / 2); c1 = len(old) / SR if b_n == 31 else quiet((E[b_n] + S[b_n + 1]) / 2)
    sp0, sp1 = speech_bounds(c0, c1); c0 = max(c0, sp0 - .05); c1 = min(c1, sp1 + .12) if b_n != 31 else min(c1, sp1 + .6)
    lines = []
    for k in range(i, j + 1):
        nn, (_, on) = order[k]; ws = old_words(on)
        ls = max(S[on], c0) - c0; le = min(E[on], c1) - c0
        if ws: ls, le = ws[0][0] - c0, ws[-1][1] - c0
        lines.append((nn, ls, le, [(s - c0, e - c0, w) for s, e, w in ws]))
    pieces.append(dict(audio=old[int(c0 * SR):int(c1 * SR)], lines=lines)); i = j + 1
GAP = .45; MAXP, KEEP = .70, .50; TARGET = float(os.environ.get('TARGET', '176'))
def squeeze(au):
    """shorten long pauses inside a piece; returns audio and a time map"""
    n = len(au) // hop; r = np.sqrt((au[:n * hop].reshape(-1, hop) ** 2).mean(1)); q = r < thr
    cuts = []; k = 0
    while k < n:
        if q[k]:
            m = k
            while m < n and q[m]: m += 1
            if k > 0 and m < n and (m - k) / 100 > MAXP: cuts.append(((k / 100) + KEEP / 2, (m / 100) - KEEP / 2))
            k = m
        else: k += 1
    if not cuts: return au, lambda x: x
    keep = []; prev = 0
    for a, b in cuts: keep.append(au[int(prev * SR):int(a * SR)]); prev = b
    keep.append(au[int(prev * SR):])
    def tmap(x):
        d = 0
        for a, b in cuts:
            if x >= b: d += b - a
            elif x > a: d += x - a
        return x - d
    return np.concatenate(keep), tmap
out = [np.zeros(int(.16 * SR), np.float32)]; t = .16; LT = []; WT = []
for k, p in enumerate(pieces):
    if k: out.append(np.zeros(int(GAP * SR), np.float32)); t += GAP
    au, tm = squeeze(p['audio'])
    for n, ls, le, ws in p['lines']:
        LT.append((n, t + tm(ls), t + tm(le))); WT += [[n, w, t + tm(s), t + tm(e)] for s, e, w in ws]
    au = au.copy(); r = np.linspace(0, 1, 288, dtype=np.float32); au[:288] *= r; au[-288:] *= r[::-1]
    out.append(au); t += len(au) / SR
out.append(np.zeros(int(.4 * SR), np.float32)); y = np.concatenate(out); dur = len(y) / SR
tempo = min(1.05, max(1.0, dur / TARGET))
tmp = V + f'_vo_{lg}_raw.wav'; wf.write(tmp, SR, (np.clip(y, -1, 1) * 32767).astype(np.int16))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', f'atempo={tempo:.4f}', '-ar', str(SR), V + f'vo_{lg}_v4.wav'], check=True); os.remove(tmp)
with open(V + f'line_times_v4_{lg}.csv', 'w') as f:
    f.write('line,start,end\n'); [f.write(f'{n},{a / tempo:.3f},{b / tempo:.3f}\n') for n, a, b in sorted(LT)]
json.dump([[n, w, round(s / tempo, 3), round(e / tempo, 3)] for n, w, s, e in WT], open(V + f'words_{lg}_v4.json', 'w'), ensure_ascii=False)
print(lg, 'raw', round(dur, 2), 'tempo', round(tempo, 3), 'final', round(dur / tempo, 2), 'lines', len(LT), 'words', len(WT))

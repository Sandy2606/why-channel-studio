"""Hampi Short: voice edit + timing for both languages (WF-01 step 6, ED-01/ED-03/ED-04).
python3 prep.py <work_dir>
Reads vo_<L>.mp3 (one take per language; TE is the main take with beat 15 replaced by the pickup take, see splice_te),
words_en.json and chunks_te.json (tx.py), and the script in lines.py.
- Aligns every script word to the voice (character-level, as in the Mumbai prep).
- Pauses: every silent gap in the take is re-timed by what it sits between, never by speeding the voice:
  inside a sentence (the "..." beats) -> kept up to IN_MAX; between sentences -> BREATH; between beats -> BREATH + HOLD[beat].
- Cleans the voice: light de-noise of the gaps, de-ess, presence EQ, gentle compression, limiter, loudnorm -14 LUFS / -1 dBTP.
- Writes voice_<L>.wav (starts at V0), timeline_words_<L>.json (script words on the video timeline, g = beat) and beats.json (S/E per beat)."""
import json, re, sys, difflib, subprocess, os
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lines import SCRIPT
WD = sys.argv[1]; SR = 48000; V0 = 0.20
BREATH = {'en': .14, 'te': .16}; IN_MAX = .38
# extra hold after a beat (0-based beat index): the reveal, the question, the turn, the fall, the silence, the payoff
HOLD = {0: .10, 1: .25, 2: .45, 4: .15, 7: .35, 8: .20, 9: .20, 10: .70, 11: .45, 12: .40, 13: .35}
norm = lambda s: re.sub(r'[^\w]', '', s.lower().replace('‌', ''))

def load(p):
    o = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(o, np.float32).copy()

def heard(L):
    if L == 'en': return [(w, s, e) for w, s, e in json.load(open(f'{WD}/words_en.json'))]
    out = []
    for c0, c1, txt in json.load(open(f'{WD}/chunks_te.json')):
        toks = txt.split(); n = sum(len(t) for t in toks) or 1; t = c0
        for tk in toks: d = (c1 - c0) * len(tk) / n; out.append((tk, t, t + d)); t += d
    return out

def align(L):
    sw = [(w, gi) for gi, line in enumerate(SCRIPT[L]) for w in line.split()]
    hw = heard(L); a = [norm(w) for w, _ in sw]; b = [norm(w) for w, _, _ in hw]
    # English years/numbers are heard as digits ("1520"); map them back so the characters can match
    sa, sb = ''.join(a), ''.join(b); cmap = []
    for (w, s, e), x in zip(hw, b): cmap += [s + (e - s) * j / max(1, len(x)) for j in range(len(x))]
    sm = difflib.SequenceMatcher(None, sa, sb, autojunk=False); amap = [None] * len(sa)
    for blk in sm.get_matching_blocks():
        for j in range(blk.size): amap[blk.a + j] = cmap[blk.b + j]
    times, k = [], 0
    for x in a:
        ts = [amap[j] for j in range(k, k + len(x)) if amap[j] is not None]; times.append((min(ts), max(ts) + .1) if ts else None); k += len(x)
    for i in range(len(times)):          # words not matched (spelled-out numbers): spread between neighbours
        if times[i] is None:
            j0 = i - 1
            while j0 >= 0 and times[j0] is None: j0 -= 1
            j1 = i + 1
            while j1 < len(times) and times[j1] is None: j1 += 1
            s = times[j0][1] if j0 >= 0 else 0; e = times[j1][0] if j1 < len(times) else s + .4
            n = j1 - j0 - 1; idx = i - j0 - 1; times[i] = (s + (e - s) * idx / n, s + (e - s) * (idx + 1) / n)
    return sw, times

def gaps(vo, thr=-42, mn=.09):
    fr = int(.01 * SR); n = len(vo) // fr
    db = 20 * np.log10(np.sqrt(np.mean(vo[:n * fr].reshape(n, fr) ** 2, 1)) + 1e-9); q = db < thr; out, k = [], 0
    while k < n:
        if q[k]:
            j = k
            while j < n and q[j]: j += 1
            if (j - k) * .01 >= mn: out.append((k * .01, j * .01))
            k = j
        else: k += 1
    return out

def build(L):
    vo = load(f'{WD}/vo_{L}.mp3'); sw, times = align(L)
    nb = len(SCRIPT[L]); bs = [min(t[0] for (w, g), t in zip(sw, times) if g == b) for b in range(nb)]
    # word-end positions that close a sentence
    send = [t[1] for (w, g), t in zip(sw, times) if re.search(r'[.?!:]["”]?$', w)]
    plan = []   # (gap start, gap end, new length)
    for a, b in gaps(vo):
        if a < .05 or b > len(vo) / SR - .05: continue
        mid = (a + b) / 2
        nxt = [k for k in range(nb) if bs[k] >= mid - .15]
        if nxt and abs(bs[nxt[0]] - b) < .45 and nxt[0] > 0:
            new = BREATH[L] + HOLD.get(nxt[0] - 1, 0)
        elif any(abs(e - a) < .45 for e in send):
            new = BREATH[L]
        else:
            new = min(b - a, .15 if a < 3 else IN_MAX)   # opening line stays tight: diamonds vs ruins inside 3 s (owner v2.1)
        plan.append((a, b, new))
    # head and tail
    lead = gaps(vo)[0][1] if gaps(vo) and gaps(vo)[0][0] < .05 else 0
    parts, prev, shifts = [], lead, []
    for a, b, new in plan:
        keep = new / 2   # keep the room tone next to the words, drop the middle
        parts += [vo[int(prev * SR):int((a + keep) * SR)]]; cut0, cut1 = a + keep, b - keep
        shifts.append((cut0, cut1 - cut0)); prev = cut1
    parts.append(vo[int(prev * SR):]); ed = np.concatenate(parts)
    shift = lambda t: t - lead - sum(d for c, d in shifts if t > c)
    out = np.concatenate([np.zeros(int(V0 * SR), np.float32), ed, np.zeros(int(.4 * SR), np.float32)])
    raw = f'{WD}/voice_{L}_raw.wav'; sf.write(raw, out, SR)
    chain = ('highpass=f=70,afftdn=nr=8:nf=-50,deesser=i=0.35,'
             'equalizer=f=250:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1.0:g=2,'
             'acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2,'
             'alimiter=limit=0.89,loudnorm=I=-14:TP=-1.5:LRA=9')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', chain, '-ar', str(SR), '-ac', '1', f'{WD}/voice_{L}.wav'], check=True)
    words = [{'w': w, 's': round(shift(s) + V0, 3), 'e': round(shift(e) + V0, 3), 'g': g} for (w, g), (s, e) in zip(sw, times)]
    json.dump(words, open(f'{WD}/timeline_words_{L}.json', 'w'), ensure_ascii=False)
    S = {b: round(min(x['s'] for x in words if x['g'] == b), 3) for b in range(nb)}
    E = {b: round(max(x['e'] for x in words if x['g'] == b), 3) for b in range(nb)}
    return {'S': S, 'E': E, 'voiceEnd': round(len(out) / SR, 3), 'rawTake': round(len(vo) / SR, 2),
            'removed': round(len(vo) / SR - len(ed) / SR, 2)}

beats = {L: build(L) for L in ('en', 'te')}
json.dump(beats, open(f'{WD}/beats.json', 'w'), indent=1)
for L, b in beats.items():
    print(L, 'take', b['rawTake'], 's -> voice', b['voiceEnd'], 's (removed', b['removed'], 's)',
          '| beats', ' '.join(f"{k + 1}:{b['S'][k]:.1f}" for k in range(len(b['S']))))

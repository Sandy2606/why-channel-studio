"""Mumbai Short: voice edit + timing for both languages.
python3 prep.py <work_dir>
Reads vo_<L>.mp3, words_en.json, chunks_te.json, tts_<L>.txt (exact voiced lines) and the caption script (script_<L>.txt, as shown on screen).
- Aligns every script word to the voice (character-level, robust to split/merged tokens).
- Voice edit (ED-01): a short breath after every line, plus holds after the decision/result lines so the picture can land.
  Splices happen inside the natural pause after each line, never mid-word, never by speeding the voice.
- Writes voice_<L>.wav (edited narration, starts at V0), caps_<L>.json (word times on the video timeline, g = line),
  and the beat table pipeline/why_engine/productions/mumbai/media/beats.js: S[k], E[k] = start/end of semantic line k."""
import json, re, sys, difflib, subprocess
import numpy as np, soundfile as sf
WD = sys.argv[1]; REPO = '/home/claude/why-channel-studio'; SR = 48000; V0 = 1.0
BREATH = {'en': .12, 'te': .26}
# holds after semantic lines (seconds): decisions and their results get time to land
# v2 (owner, Dec 12: "feel the transformation"): the sea gets time to be a threat, the closing of the wall gets a beat,
# the drain plays with no words, and the 400 acres get a moment before the city starts.
HOLD = {8: 1.2, 9: .5, 11: .4, 12: 2.0, 13: 1.4, 14: 2.4, 15: 1.0, 16: 3.2, 17: 1.8, 18: 1.4, 22: 1.0, 25: .6, 27: 1.3, 29: 1.0, 32: 1.8, 33: .6, 37: 1.2}
# Telugu has one extra line ("notice its shape") before "Look familiar?": map TE line -> semantic key
SEM = {'en': lambda i: i, 'te': lambda i: i if i <= 31 else (31.5 if i == 32 else i - 1)}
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

def align(L, lines):
    sw = [(w, gi) for gi, line in enumerate(lines) for w in line.split()]
    hw = heard(L); a = [norm(w) for w, _ in sw]; b = [norm(w) for w, _, _ in hw]
    sa, sb = ''.join(a), ''.join(b); cmap = []
    for (w, s, e), x in zip(hw, b): cmap += [s + (e - s) * j / max(1, len(x)) for j in range(len(x))]
    sm = difflib.SequenceMatcher(None, sa, sb, autojunk=False); amap = [None] * len(sa)
    for blk in sm.get_matching_blocks():
        for j in range(blk.size): amap[blk.a + j] = cmap[blk.b + j]
    times, k = [], 0
    for x in a:
        ts = [amap[j] for j in range(k, k + len(x)) if amap[j] is not None]; times.append((min(ts), max(ts) + .12) if ts else None); k += len(x)
    for i in range(len(times)):
        if times[i] is None:
            j0 = i - 1
            while j0 >= 0 and times[j0] is None: j0 -= 1
            j1 = i + 1
            while j1 < len(times) and times[j1] is None: j1 += 1
            s = times[j0][1] if j0 >= 0 else 0; e = times[j1][0] if j1 < len(times) else s + .4
            n = j1 - j0 - 1; idx = i - j0 - 1; times[i] = (s + (e - s) * idx / n, s + (e - s) * (idx + 1) / n)
    return sw, times

def build(L):
    tts = [l for l in open(f'{WD}/tts_{L}.txt').read().split('\n') if l.strip()]
    tts = [re.sub(r'^\[[a-z ]+\]\s*', '', l) for l in tts]
    shown = [l for l in open(f'{WD}/script_{L}.txt').read().split('\n') if l.strip()]
    assert len(tts) == len(shown), (L, len(tts), len(shown))
    sw, times = align(L, tts)
    vo = load(f'{WD}/vo_{L}.mp3'); dur = len(vo) / SR
    nl = len(tts); ls = [None] * nl; le = [None] * nl
    for (w, g), (s, e) in zip(sw, times):
        ls[g] = s if ls[g] is None else min(ls[g], s); le[g] = e if le[g] is None else max(le[g], e)
    # cut points: middle of the gap after each line; added time = breath + hold
    cuts, add = [], []
    for i in range(nl - 1):
        a0, a1 = min(le[i] - .12, ls[i + 1]) - .05, max(le[i] - .12, ls[i + 1]) + .05   # search the quietest 20 ms between the lines
        best, cp = 9, (a0 + a1) / 2
        for k in np.arange(a0, a1, .01):
            r = float(np.sqrt(np.mean(vo[int(k * SR):int(k * SR) + 960] ** 2) + 1e-12))
            if r < best: best, cp = r, k + .01
        cuts.append(cp); add.append(BREATH[L] + HOLD.get(SEM[L](i), 0))
    shift = lambda t: t + sum(a for c, a in zip(cuts, add) if t > c)
    # edited voice
    parts, prev = [], 0
    for c, a in zip(cuts, add):
        parts += [vo[int(prev * SR):int(c * SR)], np.zeros(int(a * SR), np.float32)]; prev = c
    parts.append(vo[int(prev * SR):]); ed = np.concatenate(parts)
    out = np.concatenate([np.zeros(int(V0 * SR), np.float32), ed])
    sf.write(f'{WD}/voice_{L}.wav', out, SR)
    # captions: words shown exactly as the on-screen script (numbers as digits); voiced/spelled-out words are matched per line
    caps = []
    for g in range(nl):
        idx = [i for i, (w, gg) in enumerate(sw) if gg == g]; s0, e0 = times[idx[0]][0], times[idx[-1]][1]
        words = shown[g].split(); n = sum(len(w) for w in words) or 1
        if len(words) == len(idx):   # same tokens: use real word times
            for w, i in zip(words, idx): caps.append({'w': w, 's': round(shift(times[i][0]) + V0, 3), 'e': round(shift(times[i][1]) + V0, 3), 'g': g})
        else:                        # spelled-out years etc.: spread by length across the line
            t = s0
            for w in words: d = (e0 - s0) * len(w) / n; caps.append({'w': w, 's': round(shift(t) + V0, 3), 'e': round(shift(t + d) + V0, 3), 'g': g}); t += d
    json.dump(caps, open(f'{WD}/caps_{L}.json', 'w'), ensure_ascii=False)
    S, E = {}, {}
    for i in range(nl):
        k = SEM[L](i); S[str(k)] = round(shift(ls[i]) + V0, 3); E[str(k)] = round(shift(le[i]) + V0, 3)
    end = shift(dur) + V0
    return {'S': S, 'E': E, 'end': round(end, 3), 'voiceEnd': round(len(out) / SR, 3)}

beats = {}
for L in ('en', 'te'):
    b = build(L); cl = {'en': 2.85, 'te': 3.87}[L]
    b['cl'] = round(b['E']['37'] + .9, 3); b['D'] = round(b['cl'] + cl + 2.6, 2); beats[L] = b
    print(L, 'D', b['D'], 'S0', b['S']['0'], 'S13', b['S']['13'], 'S32', b['S']['32'])
open(f'{REPO}/pipeline/why_engine/productions/mumbai/media/beats.js', 'w').write('window.MB_BEATS=' + json.dumps(beats) + ';\n')
